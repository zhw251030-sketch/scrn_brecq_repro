"""Generate full-shot sliding-window visual recovery figures for Shots0001."""

from __future__ import annotations

import argparse
from datetime import datetime
import hashlib
import json
import os
from pathlib import Path
import sys
import time
from typing import Any, Mapping, Sequence

import numpy as np

os.environ.setdefault("MPLCONFIGDIR", "runs/paper_artifacts/matplotlib_cache")

SCRIPT_PATH = Path(__file__).resolve()
EXPERIMENT_DIR = SCRIPT_PATH.parents[1]
EXPERIMENTS_DIR = SCRIPT_PATH.parents[2]
PAPER_ARTIFACTS_DIR = SCRIPT_PATH.parents[3]
REPO_ROOT = SCRIPT_PATH.parents[4]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import torch  # noqa: E402

from scrn_brecq.cli.evaluate_quantized_scrn_grid import stable_degradation_seed  # noqa: E402
from scrn_brecq.cli.evaluate_quantized_scrn_multi import (  # noqa: E402
    load_eval_model,
    select_eval_device,
)
from scrn_brecq.cli.visualize_quantized_scrn_grid import symmetric_abs_limit  # noqa: E402
from scrn_brecq.data.paper_scrn_datasets import (  # noqa: E402
    PAPER_TEST_SOURCES,
    PaperTestSource,
    read_shot_matrices_from_segy,
)
from scrn_repro.data import degrade_patch  # noqa: E402
from scrn_repro.utils import snr_db, ssim_score  # noqa: E402


DEFAULT_SEGY_PATH = REPO_ROOT / "data" / "raw_segy" / "shots0001_0200.segy"
DEFAULT_W4A32_INFO = (
    EXPERIMENTS_DIR / "ch4_2_exp01_w4a32_visual_recovery" / "experiment_info.json"
)
DEFAULT_OUTPUT_ROOT = EXPERIMENT_DIR / "candidates"
DEFAULT_VERSION = 1
DEFAULT_SHOT_INDEX = 3
DEFAULT_PATCH_SIZE = (128, 128)
DEFAULT_STRIDE = (48, 48)
DEFAULT_SEED = 20260507
DEFAULT_TESTSET_ID = "shots0001_full_shot"
DEFAULT_BATCH_SIZE = 32
DEFAULT_CONDITION = {
    "condition_index": 12,
    "snr_setting_db": 1.0,
    "missing_rate": 0.18,
}


class PatchBatch:
    def __init__(
        self,
        *,
        clean_norm: np.ndarray,
        degraded_norm: np.ndarray,
        scales: np.ndarray,
        tiny_scale_count: int,
    ) -> None:
        self.clean_norm = clean_norm
        self.degraded_norm = degraded_norm
        self.scales = scales
        self.tiny_scale_count = int(tiny_scale_count)


class FusionAccumulator:
    """Accumulate overlapping restored patches into one full-shot image."""

    def __init__(self, image_shape: tuple[int, int], *, patch_size: tuple[int, int], min_weight: float = 1e-3) -> None:
        self.image = np.zeros(tuple(int(value) for value in image_shape), dtype=np.float32)
        self.weight_sum = np.zeros_like(self.image, dtype=np.float32)
        self.weight = hann_weight(patch_size, min_weight=min_weight)

    def add(self, patch: np.ndarray, patch_meta: Mapping[str, int]) -> None:
        top = int(patch_meta["top"])
        left = int(patch_meta["left"])
        height = int(patch_meta["height"])
        width = int(patch_meta["width"])
        restored = np.asarray(patch, dtype=np.float32)
        if restored.shape != (height, width):
            raise ValueError(f"patch shape {restored.shape} does not match metadata {(height, width)}")
        self.image[top : top + height, left : left + width] += restored * self.weight
        self.weight_sum[top : top + height, left : left + width] += self.weight

    def finish(self) -> np.ndarray:
        if float(self.weight_sum.min()) <= 0.0:
            raise ValueError("Fusion weight_sum contains uncovered pixels")
        return (self.image / self.weight_sum).astype(np.float32)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--figure-set", choices=["w4a32"], default="w4a32")
    parser.add_argument("--segy-path", default=str(DEFAULT_SEGY_PATH))
    parser.add_argument("--w4a32-experiment-info", default=str(DEFAULT_W4A32_INFO))
    parser.add_argument("--output-root", default=str(DEFAULT_OUTPUT_ROOT))
    parser.add_argument("--version", type=int, default=DEFAULT_VERSION)
    parser.add_argument("--shot-index", type=int, default=DEFAULT_SHOT_INDEX)
    parser.add_argument("--patch-size", type=int, nargs=2, default=DEFAULT_PATCH_SIZE, metavar=("HEIGHT", "WIDTH"))
    parser.add_argument("--stride", type=int, nargs=2, default=DEFAULT_STRIDE, metavar=("HEIGHT", "WIDTH"))
    parser.add_argument("--snr-setting-db", type=float, default=DEFAULT_CONDITION["snr_setting_db"])
    parser.add_argument("--missing-rate", type=float, default=DEFAULT_CONDITION["missing_rate"])
    parser.add_argument("--condition-index", type=int, default=DEFAULT_CONDITION["condition_index"])
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED)
    parser.add_argument("--batch-size", type=int, default=DEFAULT_BATCH_SIZE)
    parser.add_argument("--device", choices=["auto", "cpu", "cuda"], default="cuda")
    parser.add_argument("--cuda-device-index", type=int, default=1)
    parser.add_argument("--panel-metric-style", choices=["snr", "none"], default="snr")
    parser.add_argument("--column-label-style", choices=["labels", "none"], default="labels")
    parser.add_argument("--colorbar-style", choices=["single", "none"], default="single")
    return parser


def cuda_device_index_for_eval(device_arg: str, cuda_device_index: int) -> int | None:
    if device_arg != "cuda":
        return None
    return int(cuda_device_index)


def main() -> None:
    args = build_parser().parse_args()
    started = time.time()
    source = default_test_source()
    patch_size = positive_pair(args.patch_size, "patch_size")
    stride = positive_pair(args.stride, "stride")
    condition = {
        "condition_index": int(args.condition_index),
        "snr_setting_db": float(args.snr_setting_db),
        "missing_rate": float(args.missing_rate),
    }
    if int(args.batch_size) <= 0:
        raise ValueError("--batch-size must be positive")

    device = select_eval_device(
        str(args.device),
        cuda_device_index_for_eval(str(args.device), int(args.cuda_device_index)),
    )
    if device.type == "cuda":
        torch.cuda.set_device(device)

    shot = read_shot_matrices_from_segy(
        Path(args.segy_path),
        shot_indices=[int(args.shot_index)],
        samples=source.samples,
        traces=source.traces,
        normalize=True,
    )[0]
    patch_plan = build_patch_plan(shot.shape, patch_size=patch_size, stride=stride)
    source_artifacts = read_json(Path(args.w4a32_experiment_info))["source_artifacts"]
    bundles = load_w4a32_bundles(source_artifacts, device)
    panels, metrics, tiny_scale_count = run_w4a32_full_shot(
        shot,
        patch_plan=patch_plan,
        bundles=bundles,
        device=device,
        batch_size=int(args.batch_size),
        seed=int(args.seed),
        testset_id=DEFAULT_TESTSET_ID,
        source_name=source.name,
        shot_index=int(args.shot_index),
        patch_size=patch_size,
        condition=condition,
    )

    version = f"v{int(args.version):03d}"
    output_dir = Path(args.output_root) / "w4a32_full_shot"
    file_stem = f"fig_ch4_full_shot_shots0001_w4a32_{version}"
    png_path = output_dir / f"{file_stem}.png"
    pdf_path = output_dir / f"{file_stem}.pdf"
    metrics_path = output_dir / f"metrics_{version}.json"
    manifest_path = output_dir / f"manifest_{version}.json"
    summary_path = output_dir / f"selection_summary_{version}.md"

    save_w4a32_figure(
        png_path,
        panels=panels,
        metrics=metrics,
        panel_metric_style=str(args.panel_metric_style),
        column_label_style=str(args.column_label_style),
        colorbar_style=str(args.colorbar_style),
    )
    save_w4a32_figure(
        pdf_path,
        panels=panels,
        metrics=metrics,
        panel_metric_style=str(args.panel_metric_style),
        column_label_style=str(args.column_label_style),
        colorbar_style=str(args.colorbar_style),
    )
    write_json(metrics_path, metrics)
    write_manifest(
        manifest_path,
        version=version,
        figure_set=str(args.figure_set),
        source=source,
        segy_path=Path(args.segy_path),
        shot_index=int(args.shot_index),
        shot_shape=shot.shape,
        patch_size=patch_size,
        stride=stride,
        condition=condition,
        seed=int(args.seed),
        patch_count=len(patch_plan),
        tiny_scale_count=tiny_scale_count,
        figure_files={"png": png_path, "pdf": pdf_path},
        metrics_path=metrics_path,
        metrics=metrics,
        source_artifacts=source_artifacts,
    )
    write_selection_summary(
        summary_path,
        version=version,
        figure_files={"png": png_path, "pdf": pdf_path},
        metrics=metrics,
        source=source,
        shot_index=int(args.shot_index),
        patch_count=len(patch_plan),
        tiny_scale_count=tiny_scale_count,
        condition=condition,
    )
    elapsed = time.time() - started
    print(
        "figure_set=w4a32 version={version} source={source} shot_index={shot} patches={patches} "
        "tiny_scale={tiny} elapsed={elapsed:.2f}s png={png} manifest={manifest}".format(
            version=version,
            source=source.name,
            shot=int(args.shot_index),
            patches=len(patch_plan),
            tiny=tiny_scale_count,
            elapsed=elapsed,
            png=png_path,
            manifest=manifest_path,
        ),
        flush=True,
    )


def default_test_source() -> PaperTestSource:
    for source in PAPER_TEST_SOURCES:
        if source.name == "Shots0001":
            return source
    raise ValueError("PAPER_TEST_SOURCES does not contain Shots0001")


def default_condition() -> dict[str, float | int]:
    return dict(DEFAULT_CONDITION)


def positive_pair(values: Sequence[int], name: str) -> tuple[int, int]:
    if len(values) != 2:
        raise ValueError(f"{name} must contain exactly two integers")
    first, second = int(values[0]), int(values[1])
    if first <= 0 or second <= 0:
        raise ValueError(f"{name} values must be positive")
    return first, second


def sliding_starts(length: int, patch: int, stride: int) -> list[int]:
    length = int(length)
    patch = int(patch)
    stride = int(stride)
    if length < patch:
        raise ValueError(f"patch={patch} exceeds length={length}")
    if stride <= 0:
        raise ValueError("stride must be positive")
    end = length - patch
    starts = list(range(0, end + 1, stride))
    if not starts or starts[-1] != end:
        starts.append(end)
    return starts


def build_patch_plan(
    image_shape: tuple[int, int],
    *,
    patch_size: tuple[int, int],
    stride: tuple[int, int],
) -> list[dict[str, int]]:
    height, width = int(image_shape[0]), int(image_shape[1])
    patch_h, patch_w = int(patch_size[0]), int(patch_size[1])
    starts_h = sliding_starts(height, patch_h, int(stride[0]))
    starts_w = sliding_starts(width, patch_w, int(stride[1]))
    plan: list[dict[str, int]] = []
    for top in starts_h:
        for left in starts_w:
            plan.append(
                {
                    "patch_index": len(plan),
                    "top": int(top),
                    "left": int(left),
                    "height": patch_h,
                    "width": patch_w,
                }
            )
    return plan


def hann_weight(patch_size: tuple[int, int], *, min_weight: float = 1e-3) -> np.ndarray:
    h, w = int(patch_size[0]), int(patch_size[1])
    wy = np.hanning(h).astype(np.float32)
    wx = np.hanning(w).astype(np.float32)
    weight = np.outer(wy, wx).astype(np.float32)
    return np.maximum(weight, np.float32(min_weight))


def extract_patch(image: np.ndarray, patch_meta: Mapping[str, int]) -> np.ndarray:
    top = int(patch_meta["top"])
    left = int(patch_meta["left"])
    height = int(patch_meta["height"])
    width = int(patch_meta["width"])
    return np.ascontiguousarray(np.asarray(image, dtype=np.float32)[top : top + height, left : left + width])


def prepare_patch_batch(
    shot: np.ndarray,
    patch_plan: Sequence[Mapping[str, int]],
    *,
    seed: int,
    testset_id: str,
    source_name: str,
    shot_index: int,
    condition: Mapping[str, float | int],
) -> PatchBatch:
    clean_items: list[np.ndarray] = []
    degraded_items: list[np.ndarray] = []
    scales: list[float] = []
    tiny_count = 0
    for patch_meta in patch_plan:
        patch = extract_patch(shot, patch_meta)
        scale = float(np.max(np.abs(patch)))
        if scale < 1e-12:
            tiny_count += 1
            scale = 1.0
            clean_norm = np.zeros_like(patch, dtype=np.float32)
        else:
            clean_norm = (patch / np.float32(scale)).astype(np.float32)
        patch_seed = stable_full_shot_degradation_seed(
            seed=seed,
            testset_id=testset_id,
            source_name=source_name,
            shot_index=shot_index,
            top=int(patch_meta["top"]),
            left=int(patch_meta["left"]),
            condition_index=int(condition["condition_index"]),
        )
        rng = np.random.default_rng(patch_seed)
        degraded_norm, _mask, _info = degrade_patch(
            clean_norm,
            missing_rate=float(condition["missing_rate"]),
            snr_db=float(condition["snr_setting_db"]),
            rng=rng,
        )
        clean_items.append(clean_norm.astype(np.float32))
        degraded_items.append(degraded_norm.astype(np.float32))
        scales.append(scale)
    return PatchBatch(
        clean_norm=np.stack(clean_items, axis=0),
        degraded_norm=np.stack(degraded_items, axis=0),
        scales=np.asarray(scales, dtype=np.float32),
        tiny_scale_count=tiny_count,
    )


def stable_full_shot_degradation_seed(
    *,
    seed: int,
    testset_id: str,
    source_name: str,
    shot_index: int,
    top: int,
    left: int,
    condition_index: int,
) -> int:
    payload = f"{seed}:{testset_id}:{source_name}:{shot_index}:{top}:{left}:{condition_index}".encode("utf-8")
    digest = hashlib.sha256(payload).digest()
    return int.from_bytes(digest[:8], byteorder="little", signed=False)


def run_w4a32_full_shot(
    shot: np.ndarray,
    *,
    patch_plan: Sequence[Mapping[str, int]],
    bundles: Mapping[str, Mapping[str, Any]],
    device: torch.device,
    batch_size: int,
    seed: int,
    testset_id: str,
    source_name: str,
    shot_index: int,
    patch_size: tuple[int, int],
    condition: Mapping[str, float | int],
) -> tuple[dict[str, np.ndarray], dict[str, dict[str, float]], int]:
    accumulators = {
        "degraded": FusionAccumulator(shot.shape, patch_size=patch_size),
        "fp32": FusionAccumulator(shot.shape, patch_size=patch_size),
        "w4a32_pre": FusionAccumulator(shot.shape, patch_size=patch_size),
        "w4a32_final": FusionAccumulator(shot.shape, patch_size=patch_size),
    }
    tiny_scale_count = 0

    for start in range(0, len(patch_plan), int(batch_size)):
        chunk = list(patch_plan[start : start + int(batch_size)])
        batch = prepare_patch_batch(
            shot,
            chunk,
            seed=seed,
            testset_id=testset_id,
            source_name=source_name,
            shot_index=shot_index,
            condition=condition,
        )
        tiny_scale_count += batch.tiny_scale_count
        input_tensor = torch.from_numpy(batch.degraded_norm[:, None, :, :]).float().to(device)
        predictions = predict_w4a32_batch(bundles, input_tensor)
        restored = {
            "degraded": batch.degraded_norm * batch.scales[:, None, None],
            "fp32": predictions["fp32"] * batch.scales[:, None, None],
            "w4a32_pre": predictions["w4a32_pre"] * batch.scales[:, None, None],
            "w4a32_final": predictions["w4a32_final"] * batch.scales[:, None, None],
        }
        for local_index, patch_meta in enumerate(chunk):
            for key, accumulator in accumulators.items():
                accumulator.add(restored[key][local_index], patch_meta)

    panels = {"clean": np.asarray(shot, dtype=np.float32)}
    panels.update({key: accumulator.finish() for key, accumulator in accumulators.items()})
    metrics = {
        key: metric_pair(panel, panels["clean"])
        for key, panel in panels.items()
        if key != "clean"
    }
    return panels, metrics, tiny_scale_count


def predict_w4a32_batch(
    bundles: Mapping[str, Mapping[str, Any]],
    input_tensor: torch.Tensor,
) -> dict[str, np.ndarray]:
    final_bundle = bundles["w4a32_final"]
    pre_bundle = bundles["w4a32_pre"]
    final_model = final_bundle["model"]
    pre_model = pre_bundle["model"]

    final_model.set_quant_state(False, False)
    fp32 = tensor_prediction(final_model, input_tensor)

    pre_model.set_quant_state(bool(pre_bundle["weight_quant"]), bool(pre_bundle["act_quant"]))
    pre = tensor_prediction(pre_model, input_tensor)

    final_model.set_quant_state(bool(final_bundle["weight_quant"]), bool(final_bundle["act_quant"]))
    final = tensor_prediction(final_model, input_tensor)
    return {"fp32": fp32, "w4a32_pre": pre, "w4a32_final": final}


def tensor_prediction(model: torch.nn.Module, input_tensor: torch.Tensor) -> np.ndarray:
    return model(input_tensor).squeeze(1).detach().cpu().numpy().astype(np.float32)


def metric_pair(prediction: np.ndarray, clean: np.ndarray) -> dict[str, float]:
    return {"snr_db": float(snr_db(prediction, clean)), "ssim": float(ssim_score(prediction, clean))}


def save_w4a32_figure(
    path: Path,
    *,
    panels: Mapping[str, np.ndarray],
    metrics: Mapping[str, Mapping[str, float]],
    panel_metric_style: str,
    column_label_style: str,
    colorbar_style: str,
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    columns = [
        ("clean", "Clean"),
        ("degraded", "Degraded input"),
        ("fp32", "FP32"),
        ("w4a32_pre", "W4A32 pre"),
        ("w4a32_final", "W4A32 final"),
    ]
    limit = symmetric_abs_limit([panels[key] for key, _label in columns])
    fig, axes = plt.subplots(1, len(columns), figsize=(18.0, 4.15), constrained_layout=True)
    image = None
    for col_index, (key, label) in enumerate(columns):
        axis = axes[col_index]
        image = axis.imshow(panels[key], cmap="seismic", aspect="auto", vmin=-limit, vmax=limit)
        title_text = label if column_label_style == "labels" else ""
        if key != "clean" and panel_metric_style == "snr":
            metric = metrics[key]
            metric_text = f"SNR {metric['snr_db']:.2f} dB"
            title_text = f"{title_text}\n{metric_text}" if title_text else metric_text
        axis.set_title(title_text, fontsize=8)
        axis.axis("off")
    if image is not None and colorbar_style == "single":
        fig.colorbar(image, ax=list(axes), shrink=0.78, fraction=0.018, pad=0.01)
    elif colorbar_style != "none":
        raise ValueError(f"Unknown colorbar style: {colorbar_style}")
    fig.savefig(path, dpi=300)
    plt.close(fig)


def write_manifest(
    path: str | Path,
    *,
    version: str,
    figure_set: str,
    source: PaperTestSource,
    segy_path: Path,
    shot_index: int,
    shot_shape: tuple[int, int],
    patch_size: tuple[int, int],
    stride: tuple[int, int],
    condition: Mapping[str, float | int],
    seed: int,
    patch_count: int,
    tiny_scale_count: int,
    figure_files: Mapping[str, Path],
    metrics_path: Path,
    metrics: Mapping[str, Mapping[str, float]],
    source_artifacts: Mapping[str, Any],
) -> None:
    manifest = {
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "experiment_id": "ch4_common_exp03_shots0001_full_shot_recovery",
        "version": version,
        "figure_set": figure_set,
        "source": source.name,
        "source_file": source.filename,
        "source_kind": source.kind,
        "samples": int(source.samples),
        "traces": int(source.traces),
        "train_shots_before_test": int(source.train_shots_before_test),
        "shot_index": int(shot_index),
        "shot_shape": [int(shot_shape[0]), int(shot_shape[1])],
        "segy_path": relpath_or_str(segy_path),
        "patch_size": [int(patch_size[0]), int(patch_size[1])],
        "stride": [int(stride[0]), int(stride[1])],
        "patch_count": int(patch_count),
        "tiny_scale_count": int(tiny_scale_count),
        "condition": {
            "condition_index": int(condition["condition_index"]),
            "snr_setting_db": float(condition["snr_setting_db"]),
            "missing_rate": float(condition["missing_rate"]),
        },
        "seed": int(seed),
        "display_protocol": {
            "layout": "1 row x 5 columns",
            "columns": ["Clean", "Degraded input", "FP32", "W4A32 pre", "W4A32 final"],
            "colormap": "seismic",
            "amplitude_space": "shot-normalized full-shot amplitude after patch-scale restoration",
            "color_scaling": "symmetric across all five full-shot panels",
            "metric_space": "shot-normalized full-shot fused output",
            "fusion": "hann_window_with_positive_floor",
        },
        "figure_files": {key: relpath_or_str(value) for key, value in figure_files.items()},
        "metrics_path": relpath_or_str(metrics_path),
        "metrics": {key: dict(value) for key, value in metrics.items()},
        "source_artifacts": dict(source_artifacts),
        "notes": [
            "This is a sliding-window patch-normalized full-shot visual recovery figure.",
            "It is not an end-to-end full-shot model evaluation protocol.",
            "The main quantitative thesis claims should continue to use the fixed 478 x 25 patch-grid metrics.",
        ],
    }
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    write_json(Path(path), manifest)


def write_selection_summary(
    path: Path,
    *,
    version: str,
    figure_files: Mapping[str, Path],
    metrics: Mapping[str, Mapping[str, float]],
    source: PaperTestSource,
    shot_index: int,
    patch_count: int,
    tiny_scale_count: int,
    condition: Mapping[str, float | int],
) -> None:
    lines = [
        f"# W4A32 full shot {version}",
        "",
        "## 图件文件",
        "",
        f"- PNG：`{relpath_or_str(figure_files['png'])}`",
        f"- PDF：`{relpath_or_str(figure_files['pdf'])}`",
        "",
        "## 样本来源",
        "",
        f"- source：`{source.name}`",
        f"- source file：`{source.filename}`",
        f"- shot_index：`{int(shot_index)}`",
        f"- patch_count：`{int(patch_count)}`",
        f"- tiny_scale_count：`{int(tiny_scale_count)}`",
        f"- degradation：SNR `{float(condition['snr_setting_db']):.1f}` dB，missing `{float(condition['missing_rate']):.2f}`",
        "",
        "## 整炮辅助指标",
        "",
        "| panel | SNR/dB | SSIM |",
        "|---|---:|---:|",
    ]
    for key in ("degraded", "fp32", "w4a32_pre", "w4a32_final"):
        metric = metrics[key]
        lines.append(f"| {key} | {float(metric['snr_db']):.4f} | {float(metric['ssim']):.6f} |")
    lines.append("")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")


def load_w4a32_bundles(source_artifacts: Mapping[str, str], device: torch.device) -> dict[str, Mapping[str, Any]]:
    return {
        "w4a32_pre": load_eval_model(repo_path(source_artifacts["w4a32_pre_recon_checkpoint"]), device),
        "w4a32_final": load_eval_model(repo_path(source_artifacts["w4a32_final_checkpoint"]), device),
    }


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, payload: Mapping[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def repo_path(path: str | Path) -> Path:
    candidate = Path(path)
    return candidate if candidate.is_absolute() else REPO_ROOT / candidate


def relpath_or_str(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(REPO_ROOT))
    except ValueError:
        return str(path)


if __name__ == "__main__":
    main()
