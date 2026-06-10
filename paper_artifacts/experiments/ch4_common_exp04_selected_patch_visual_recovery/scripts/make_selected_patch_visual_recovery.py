"""Generate final paper visual recovery PNGs for selected test patches."""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import sys
import time
from typing import Any, Mapping, Sequence

os.environ.setdefault("MPLCONFIGDIR", "runs/paper_artifacts/matplotlib_cache")

SCRIPT_PATH = Path(__file__).resolve()
EXPERIMENT_DIR = SCRIPT_PATH.parents[1]
REPO_ROOT = SCRIPT_PATH.parents[4]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import torch  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib import pyplot as plt  # noqa: E402

from scrn_brecq.cli.evaluate_quantized_scrn_grid import (  # noqa: E402
    DegradationCondition,
    load_degraded_batch,
    load_manifest_source_map,
)
from scrn_brecq.cli.evaluate_quantized_scrn_multi import (  # noqa: E402
    load_eval_model,
    select_eval_device,
)
from scrn_repro.utils import snr_db, ssim_score  # noqa: E402


EXPERIMENT_INFO_PATH = EXPERIMENT_DIR / "experiment_info.json"
FINAL_FIGURE_DIR = REPO_ROOT / "paper_artifacts" / "final_figures"
FIGURE_SETS = ("w4a32", "w4a8", "w4a4")
FINAL_FIGURE_FILENAMES = {
    "w4a32": "w4a32_visual_results.png",
    "w4a8": "w4a8_visual_results.png",
    "w4a4": "w4a4_visual_results.png",
}
PAPER_FINAL_PATCH_FILES_BY_FIGURE_SET = {
    "w4a32": ("test_000376.npy", "test_000388.npy", "test_000397.npy"),
    "w4a8": ("test_000320.npy", "test_000344.npy", "test_000359.npy"),
    "w4a4": ("test_000376.npy", "test_000388.npy", "test_000397.npy"),
}
DEFAULT_TESTSET_ID = "paper5_energy_filtered_perpatch_absmax_478"
DEFAULT_SEED = 20260507
DEFAULT_CONDITION_INDEX = 12
DEFAULT_SNR_SETTING_DB = 1.0
DEFAULT_MISSING_RATE = 0.18
W4A32_COLUMNS = [
    ("clean", "Clean"),
    ("degraded", "Degraded input"),
    ("fp32", "FP32"),
    ("w4a32_pre", "W4A32 pre"),
    ("w4a32_final", "W4A32 final"),
]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--figure-set", choices=["all", *FIGURE_SETS], default="all")
    parser.add_argument("--experiment-info", default=str(EXPERIMENT_INFO_PATH))
    parser.add_argument("--output-dir", default=str(FINAL_FIGURE_DIR))
    parser.add_argument("--condition-index", type=int, default=DEFAULT_CONDITION_INDEX)
    parser.add_argument("--snr-setting-db", type=float, default=DEFAULT_SNR_SETTING_DB)
    parser.add_argument("--missing-rate", type=float, default=DEFAULT_MISSING_RATE)
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED)
    parser.add_argument("--device", choices=["auto", "cpu", "cuda"], default="cuda")
    parser.add_argument("--cuda-device-index", type=int, default=1)
    parser.add_argument("--row-label-style", choices=["metadata", "compact", "none"], default="none")
    parser.add_argument("--panel-metric-style", choices=["snr", "none"], default="snr")
    parser.add_argument("--column-label-style", choices=["labels", "none"], default="labels")
    parser.add_argument("--colorbar-style", choices=["per_row", "none"], default="per_row")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    started = time.time()
    device = select_eval_device(
        str(args.device),
        cuda_device_index_for_eval(str(args.device), int(args.cuda_device_index)),
    )
    if device.type == "cuda":
        torch.cuda.set_device(device)

    generated: list[dict[str, Any]] = []
    with torch.no_grad():
        for figure_set in requested_figure_sets(str(args.figure_set)):
            generated.append(generate_figure_set(args=args, figure_set=figure_set, device=device))
    if device.type == "cuda":
        torch.cuda.empty_cache()

    elapsed = time.time() - started
    print(f"generated_sets={len(generated)} elapsed={elapsed:.2f}s", flush=True)
    for item in generated:
        print(
            "figure_set={figure_set} patches={patches} output_png={output_png}".format(
                **item
            ),
            flush=True,
        )


def requested_figure_sets(figure_set: str) -> list[str]:
    if figure_set == "all":
        return list(FIGURE_SETS)
    if figure_set not in FIGURE_SETS:
        raise ValueError(f"Unsupported figure_set: {figure_set}")
    return [figure_set]


def patch_files_for_figure_set(figure_set: str) -> tuple[str, ...]:
    if figure_set not in PAPER_FINAL_PATCH_FILES_BY_FIGURE_SET:
        raise ValueError(f"Unsupported figure_set: {figure_set}")
    return PAPER_FINAL_PATCH_FILES_BY_FIGURE_SET[figure_set]


def cuda_device_index_for_eval(device_arg: str, cuda_device_index: int) -> int | None:
    if device_arg != "cuda":
        return None
    return int(cuda_device_index)


def generate_figure_set(*, args: argparse.Namespace, figure_set: str, device: torch.device) -> dict[str, Any]:
    info = read_json(Path(args.experiment_info))
    figure_info = info["figure_sets"][figure_set]
    source_artifacts = figure_info["source_artifacts"]
    activation_label = str(figure_info.get("activation_label", ""))
    metrics_path = repo_path(source_artifacts["per_sample_metrics"])
    eval_dataset_dir = repo_path(source_artifacts["test_dataset"])
    rows = read_jsonl_rows(metrics_path)
    patch_files = patch_files_for_figure_set(figure_set)
    selected_rows = select_patch_rows(
        rows,
        patch_files=patch_files,
        snr_setting_db=float(args.snr_setting_db),
        missing_rate=float(args.missing_rate),
        condition_index=int(args.condition_index),
    )
    output_png = final_figure_path(repo_path(args.output_dir), figure_set=figure_set)
    source_map, source_warnings = load_manifest_source_map(eval_dataset_dir)
    scale_map, scale_warnings = load_manifest_scale_map(eval_dataset_dir)

    if figure_set == "w4a32":
        bundles = load_w4a32_bundles(source_artifacts, device)
        render_row = render_w4a32_row
    else:
        bundles = load_activation_bundles(source_artifacts, device)
        render_row = render_activation_row

    display_rows: list[dict[str, Any]] = []
    for selected in selected_rows:
        rendered = render_row(
            selected,
            eval_dataset_dir=eval_dataset_dir,
            testset_id=DEFAULT_TESTSET_ID,
            seed=int(args.seed),
            source_map=source_map,
            scale_map=scale_map,
            bundles=bundles,
            device=device,
        )
        display_rows.append(rendered)

    save_compact_grid(
        output_png,
        display_rows=display_rows,
        figure_set=figure_set,
        activation_label=activation_label,
        row_label_style=str(args.row_label_style),
        panel_metric_style=str(args.panel_metric_style),
        column_label_style=str(args.column_label_style),
        colorbar_style=str(args.colorbar_style),
    )
    if source_warnings or scale_warnings:
        print(
            f"figure_set={figure_set} warnings={len(source_warnings) + len(scale_warnings)}",
            flush=True,
        )
    del bundles
    if device.type == "cuda":
        torch.cuda.empty_cache()
    return {
        "figure_set": figure_set,
        "patches": ",".join(str(item) for item in patch_files),
        "output_png": output_png,
    }


def final_figure_path(output_dir: Path, *, figure_set: str) -> Path:
    if figure_set not in FINAL_FIGURE_FILENAMES:
        raise ValueError(f"Unsupported figure_set: {figure_set}")
    return output_dir / FINAL_FIGURE_FILENAMES[figure_set]


def render_w4a32_row(
    selected: Mapping[str, Any],
    *,
    eval_dataset_dir: Path,
    testset_id: str,
    seed: int,
    source_map: Mapping[str, str],
    scale_map: Mapping[str, float],
    bundles: Mapping[str, Mapping[str, Any]],
    device: torch.device,
) -> dict[str, Any]:
    patch_file = str(selected["patch_file"])
    clean_batch, degraded_batch = load_selected_degraded_batch(
        selected,
        eval_dataset_dir=eval_dataset_dir,
        testset_id=testset_id,
        seed=seed,
        source_map=source_map,
    )
    clean = clean_batch[0]
    degraded = degraded_batch[0]
    input_tensor = torch.from_numpy(degraded_batch[:, None, :, :]).float().to(device)
    predictions = predict_w4a32_panels(bundles, input_tensor)
    scale = float(scale_map[patch_file])
    panels = {
        "clean": restore_amplitude(clean, scale),
        "degraded": restore_amplitude(degraded, scale),
        "fp32": restore_amplitude(predictions["fp32"], scale),
        "w4a32_pre": restore_amplitude(predictions["w4a32_pre"], scale),
        "w4a32_final": restore_amplitude(predictions["w4a32_final"], scale),
    }
    metrics = {
        "degraded": metric_pair(degraded, clean),
        "fp32": metric_pair(predictions["fp32"], clean),
        "w4a32_pre": metric_pair(predictions["w4a32_pre"], clean),
        "w4a32_final": metric_pair(predictions["w4a32_final"], clean),
    }
    return rendered_row(selected, patch_file=patch_file, normalization_scale=scale, panels=panels, metrics=metrics)


def render_activation_row(
    selected: Mapping[str, Any],
    *,
    eval_dataset_dir: Path,
    testset_id: str,
    seed: int,
    source_map: Mapping[str, str],
    scale_map: Mapping[str, float],
    bundles: Mapping[str, Mapping[str, Any]],
    device: torch.device,
) -> dict[str, Any]:
    patch_file = str(selected["patch_file"])
    clean_batch, degraded_batch = load_selected_degraded_batch(
        selected,
        eval_dataset_dir=eval_dataset_dir,
        testset_id=testset_id,
        seed=seed,
        source_map=source_map,
    )
    clean = clean_batch[0]
    degraded = degraded_batch[0]
    input_tensor = torch.from_numpy(degraded_batch[:, None, :, :]).float().to(device)
    predictions = predict_activation_panels(bundles, input_tensor)
    scale = float(scale_map[patch_file])
    panels = {
        "clean": restore_amplitude(clean, scale),
        "degraded": restore_amplitude(degraded, scale),
        "fp32": restore_amplitude(predictions["fp32"], scale),
        "w4a32_final": restore_amplitude(predictions["w4a32_final"], scale),
        "activation_pre": restore_amplitude(predictions["activation_pre"], scale),
        "activation_final": restore_amplitude(predictions["activation_final"], scale),
    }
    metrics = {
        "degraded": metric_pair(degraded, clean),
        "fp32": metric_pair(predictions["fp32"], clean),
        "w4a32_final": metric_pair(predictions["w4a32_final"], clean),
        "activation_pre": metric_pair(predictions["activation_pre"], clean),
        "activation_final": metric_pair(predictions["activation_final"], clean),
    }
    return rendered_row(selected, patch_file=patch_file, normalization_scale=scale, panels=panels, metrics=metrics)


def load_selected_degraded_batch(
    selected: Mapping[str, Any],
    *,
    eval_dataset_dir: Path,
    testset_id: str,
    seed: int,
    source_map: Mapping[str, str],
) -> tuple[np.ndarray, np.ndarray]:
    condition = DegradationCondition(
        condition_index=int(selected["condition_index"]),
        snr_setting_db=float(selected["snr_setting_db"]),
        missing_rate=float(selected["missing_rate"]),
    )
    clean_batch, degraded_batch, _meta = load_degraded_batch(
        [eval_dataset_dir / str(selected["patch_file"])],
        testset_id=testset_id,
        condition=condition,
        seed=seed,
        offset=int(selected["patch_index"]),
        source_map=source_map,
    )
    return clean_batch, degraded_batch


def rendered_row(
    selected: Mapping[str, Any],
    *,
    patch_file: str,
    normalization_scale: float,
    panels: Mapping[str, np.ndarray],
    metrics: Mapping[str, Mapping[str, float]],
) -> dict[str, Any]:
    return {
        "row_label": selected["selection"]["row_label"],
        "source": str(selected.get("source", "unknown")),
        "patch_file": patch_file,
        "patch_index": int(selected["patch_index"]),
        "condition_index": int(selected["condition_index"]),
        "snr_setting_db": float(selected["snr_setting_db"]),
        "missing_rate": float(selected["missing_rate"]),
        "normalization_scale": float(normalization_scale),
        "panels": dict(panels),
        "computed_panel_metrics": dict(metrics),
    }


def predict_w4a32_panels(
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


def predict_activation_panels(
    bundles: Mapping[str, Mapping[str, Any]],
    input_tensor: torch.Tensor,
) -> dict[str, np.ndarray]:
    w4a32_bundle = bundles["w4a32_final"]
    pre_bundle = bundles["activation_pre"]
    final_bundle = bundles["activation_final"]

    w4a32_model = w4a32_bundle["model"]
    w4a32_model.set_quant_state(False, False)
    fp32 = tensor_prediction(w4a32_model, input_tensor)
    w4a32_model.set_quant_state(bool(w4a32_bundle["weight_quant"]), bool(w4a32_bundle["act_quant"]))
    w4a32_final = tensor_prediction(w4a32_model, input_tensor)

    pre_model = pre_bundle["model"]
    pre_model.set_quant_state(bool(pre_bundle["weight_quant"]), bool(pre_bundle["act_quant"]))
    activation_pre = tensor_prediction(pre_model, input_tensor)

    final_model = final_bundle["model"]
    final_model.set_quant_state(bool(final_bundle["weight_quant"]), bool(final_bundle["act_quant"]))
    activation_final = tensor_prediction(final_model, input_tensor)

    return {
        "fp32": fp32,
        "w4a32_final": w4a32_final,
        "activation_pre": activation_pre,
        "activation_final": activation_final,
    }


def load_w4a32_bundles(source_artifacts: Mapping[str, Any], device: torch.device) -> dict[str, Mapping[str, Any]]:
    return {
        "w4a32_pre": load_eval_model(repo_path(source_artifacts["w4a32_pre_recon_checkpoint"]), device),
        "w4a32_final": load_eval_model(repo_path(source_artifacts["w4a32_final_checkpoint"]), device),
    }


def load_activation_bundles(source_artifacts: Mapping[str, Any], device: torch.device) -> dict[str, Mapping[str, Any]]:
    return {
        "w4a32_final": load_eval_model(repo_path(source_artifacts["w4a32_final_checkpoint"]), device),
        "activation_pre": load_eval_model(repo_path(source_artifacts["activation_pre_act_checkpoint"]), device),
        "activation_final": load_eval_model(repo_path(source_artifacts["activation_final_checkpoint"]), device),
    }


def tensor_prediction(model: torch.nn.Module, input_tensor: torch.Tensor) -> np.ndarray:
    return model(input_tensor).squeeze(1).detach().cpu().numpy().astype(np.float32)[0]


def metric_pair(prediction: np.ndarray, clean: np.ndarray) -> dict[str, float]:
    return {"snr_db": float(snr_db(prediction, clean)), "ssim": float(ssim_score(prediction, clean))}


def save_compact_grid(
    path: Path,
    *,
    display_rows: Sequence[Mapping[str, Any]],
    figure_set: str,
    activation_label: str,
    row_label_style: str,
    panel_metric_style: str,
    column_label_style: str,
    colorbar_style: str,
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    row_count = len(display_rows)
    columns = display_columns_for_figure_set(figure_set, activation_label=activation_label)
    spacing = compact_grid_spacing(row_count=row_count)
    fig, axes = plt.subplots(
        row_count,
        len(columns),
        figsize=grid_figsize(figure_set, row_count=row_count),
        constrained_layout=False,
        gridspec_kw={"wspace": spacing["wspace"], "hspace": spacing["hspace"]},
    )
    fig.subplots_adjust(
        left=spacing["left"],
        right=spacing["right"],
        bottom=spacing["bottom"],
        top=spacing["top"],
        wspace=spacing["wspace"],
        hspace=spacing["hspace"],
    )
    axes_array = np.asarray(axes)
    if axes_array.ndim == 1:
        axes_array = axes_array[None, :]

    for row_index, row in enumerate(display_rows):
        panels = row["panels"]
        row_limit = symmetric_abs_limit([panels[key] for key, _label in columns])
        image = None
        for col_index, (key, label) in enumerate(columns):
            axis = axes_array[row_index, col_index]
            image = axis.imshow(panels[key], cmap="seismic", aspect=compact_panel_aspect(), vmin=-row_limit, vmax=row_limit)
            title_text = column_title_text(label, row_index=row_index, style=column_label_style)
            if key != "clean" and panel_metric_style == "snr":
                metric = row["computed_panel_metrics"][key]
                title_text = f"{title_text}\nSNR {metric['snr_db']:.2f} dB" if title_text else f"SNR {metric['snr_db']:.2f} dB"
            axis.set_title(title_text, fontsize=8, pad=2)
            axis.axis("off")
        side_label = row_side_label(row, style=row_label_style)
        if side_label:
            axes_array[row_index, 0].text(
                -0.02,
                0.5,
                side_label,
                transform=axes_array[row_index, 0].transAxes,
                ha="right",
                va="center",
                fontsize=8,
            )
        if image is not None and should_draw_colorbar(colorbar_style):
            colorbar = fig.colorbar(
                image,
                ax=axes_array[row_index, :].ravel().tolist(),
                shrink=spacing["colorbar_shrink"],
                fraction=spacing["colorbar_fraction"],
                pad=spacing["colorbar_pad"],
                ticks=colorbar_ticks(row_limit),
            )
            colorbar.set_ticklabels([format_colorbar_tick(tick) for tick in colorbar_ticks(row_limit)])
            colorbar.ax.tick_params(labelsize=7, pad=1)
    fig.savefig(path, dpi=300)
    plt.close(fig)


def display_columns_for_figure_set(figure_set: str, *, activation_label: str) -> list[tuple[str, str]]:
    if figure_set == "w4a32":
        return W4A32_COLUMNS
    if figure_set in {"w4a8", "w4a4"}:
        return display_activation_columns(activation_label)
    raise ValueError(f"Unsupported figure_set: {figure_set}")


def display_activation_columns(activation_label: str) -> list[tuple[str, str]]:
    return [
        ("clean", "Clean"),
        ("degraded", "Degraded input"),
        ("fp32", "FP32"),
        ("w4a32_final", "W4A32 final"),
        ("activation_pre", f"{activation_label} pre-act"),
        ("activation_final", f"{activation_label} final"),
    ]


def grid_figsize(figure_set: str, *, row_count: int) -> tuple[float, float]:
    if figure_set == "w4a32":
        return (14.2, 7.2)
    if figure_set in {"w4a8", "w4a4"}:
        return (16.8, 6.8)
    raise ValueError(f"Unsupported figure_set: {figure_set}")


def compact_grid_spacing(*, row_count: int) -> dict[str, float]:
    if row_count == 1:
        return {
            "left": 0.008,
            "right": 0.962,
            "bottom": 0.04,
            "top": 0.74,
            "wspace": 0.0,
            "hspace": 0.0,
            "colorbar_shrink": 0.88,
            "colorbar_fraction": 0.014,
            "colorbar_pad": 0.004,
        }
    return {
        "left": 0.008,
        "right": 0.962,
        "bottom": 0.02,
        "top": 0.92,
        "wspace": 0.0,
        "hspace": 0.08,
        "colorbar_shrink": 0.84,
        "colorbar_fraction": 0.012,
        "colorbar_pad": 0.004,
    }


def compact_panel_aspect() -> str:
    return "auto"


def colorbar_ticks(row_limit: float) -> list[float]:
    limit = float(row_limit)
    return [float(item) for item in np.linspace(-limit, limit, 7)]


def format_colorbar_tick(value: float) -> str:
    if abs(float(value)) < 0.0005:
        return "0.000"
    return f"{float(value):.3f}"


def select_patch_rows(
    rows: Sequence[Mapping[str, Any]],
    *,
    patch_files: Sequence[str],
    snr_setting_db: float,
    missing_rate: float,
    condition_index: int | None = None,
) -> list[dict[str, Any]]:
    selected: list[dict[str, Any]] = []
    for patch_file in patch_files:
        matches = [
            dict(row)
            for row in rows
            if str(row.get("patch_file")) == str(patch_file)
            and nearly_equal(float(row["snr_setting_db"]), float(snr_setting_db))
            and nearly_equal(float(row["missing_rate"]), float(missing_rate))
            and (condition_index is None or int(row["condition_index"]) == int(condition_index))
        ]
        if not matches:
            raise ValueError(
                "No metric row found for patch_file={patch_file}, snr_setting_db={snr}, missing_rate={missing}, condition_index={condition}".format(
                    patch_file=patch_file,
                    snr=float(snr_setting_db),
                    missing=float(missing_rate),
                    condition="any" if condition_index is None else int(condition_index),
                )
            )
        if len(matches) > 1:
            raise ValueError(f"Multiple metric rows found for {patch_file}; selection would be ambiguous")
        row = matches[0]
        row["selection"] = {
            "row_label": Path(str(patch_file)).stem,
            "method": "manual_user_selected_patch_medium_condition",
            "selection_note": "Selected by user for the final paper visual comparison.",
        }
        selected.append(row)
    return selected


def load_manifest_scale_map(dataset_dir: str | Path) -> tuple[dict[str, float], list[str]]:
    root = Path(dataset_dir)
    manifest_path = root / "manifest.json"
    if not manifest_path.is_file():
        return {}, [f"manifest.json not found in {root}; normalization scales will be unavailable"]
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    scale_map: dict[str, float] = {}
    warnings: list[str] = []
    for index, sample in enumerate(manifest.get("samples", [])):
        output_file = sample.get("output_file")
        normalization_scale = sample.get("normalization_scale")
        if not output_file or normalization_scale is None:
            warnings.append(f"manifest sample {index} lacks output_file or normalization_scale")
            continue
        scale_map[str(output_file)] = float(normalization_scale)
    if not scale_map:
        warnings.append(f"manifest.json in {root} did not provide any normalization scales")
    return scale_map, warnings


def restore_amplitude(image: np.ndarray, normalization_scale: float) -> np.ndarray:
    return np.asarray(image, dtype=np.float32) * np.float32(normalization_scale)


def symmetric_abs_limit(images: Sequence[np.ndarray]) -> float:
    absmax = 0.0
    for image in images:
        if np.asarray(image).size == 0:
            continue
        absmax = max(absmax, float(np.nanmax(np.abs(np.asarray(image, dtype=np.float32)))))
    return absmax if absmax > 0.0 else 1.0


def column_title_text(label: str, *, row_index: int, style: str) -> str:
    if style == "none":
        return ""
    if style == "labels":
        return label if row_index == 0 else ""
    raise ValueError(f"Unknown column label style: {style}")


def should_draw_colorbar(style: str) -> bool:
    if style == "none":
        return False
    if style == "per_row":
        return True
    raise ValueError(f"Unknown colorbar style: {style}")


def row_side_label(row: Mapping[str, Any], *, style: str = "metadata") -> str:
    if style == "none":
        return ""
    if style == "compact":
        return compact_row_label(str(row["row_label"]))
    if style == "metadata":
        return (
            f"{row['row_label']}\n"
            f"{row['source']}\n"
            f"{row['patch_file']}\n"
            f"SNR={float(row['snr_setting_db']):g}, miss={float(row['missing_rate']):g}"
        )
    raise ValueError(f"Unknown row label style: {style}")


def compact_row_label(label: str) -> str:
    mapping = {"light": "Light", "medium": "Medium", "heavy": "Heavy"}
    if label in mapping:
        return mapping[label]
    match = re.fullmatch(r"sample_(\d+)", label)
    if match:
        return f"Sample {match.group(1)}"
    return label.replace("_", " ").title()


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def read_jsonl_rows(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            if not line.strip():
                continue
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError as exc:
                raise ValueError(f"Invalid JSONL at {path}:{line_number}") from exc
    return rows


def repo_path(path: str | Path) -> Path:
    candidate = Path(path)
    return candidate if candidate.is_absolute() else REPO_ROOT / candidate


def nearly_equal(left: float, right: float, *, tolerance: float = 1e-9) -> bool:
    return abs(float(left) - float(right)) <= float(tolerance)


if __name__ == "__main__":
    main()
