"""Generate visual recovery figure packages for manually selected test patches."""

from __future__ import annotations

import argparse
from datetime import datetime
import importlib.util
import json
import os
from pathlib import Path
import sys
import time
from typing import Any, Mapping, Sequence

os.environ.setdefault("MPLCONFIGDIR", "runs/paper_artifacts/matplotlib_cache")

SCRIPT_PATH = Path(__file__).resolve()
EXPERIMENT_DIR = SCRIPT_PATH.parents[1]
EXPERIMENTS_DIR = SCRIPT_PATH.parents[2]
REPO_ROOT = SCRIPT_PATH.parents[4]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

import torch  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib import pyplot as plt  # noqa: E402

BASE_SCRIPT_PATH = (
    EXPERIMENTS_DIR
    / "ch4_2_exp01_w4a32_visual_recovery"
    / "scripts"
    / "make_w4a32_visual_recovery.py"
)
ACTIVATION_SCRIPT_PATH = (
    EXPERIMENTS_DIR
    / "ch4_3_exp01_w4a8_visual_recovery"
    / "scripts"
    / "make_activation_visual_recovery.py"
)
DEFAULT_W4A32_INFO = EXPERIMENTS_DIR / "ch4_2_exp01_w4a32_visual_recovery" / "experiment_info.json"
DEFAULT_W4A8_INFO = EXPERIMENTS_DIR / "ch4_3_exp01_w4a8_visual_recovery" / "experiment_info.json"
DEFAULT_W4A4_INFO = EXPERIMENTS_DIR / "ch4_3_exp02_w4a4_visual_recovery" / "experiment_info.json"
FIGURE_SETS = ("w4a32", "w4a8", "w4a4")
SHARED_PATCH_FILES = ("test_000376.npy", "test_000388.npy", "test_000397.npy")
PAPER_FINAL_PATCH_FILES_BY_FIGURE_SET = {
    "w4a32": SHARED_PATCH_FILES,
    "w4a8": ("test_000320.npy", "test_000344.npy", "test_000359.npy"),
    "w4a4": SHARED_PATCH_FILES,
}
DEFAULT_PATCH_FILES = SHARED_PATCH_FILES
DEFAULT_TESTSET_ID = "paper5_energy_filtered_perpatch_absmax_478"
DEFAULT_SEED = 20260507
DEFAULT_CONDITION_INDEX = 12
DEFAULT_SNR_SETTING_DB = 1.0
DEFAULT_MISSING_RATE = 0.18
_ACTIVATION_MODULE = None


def load_base_module():
    spec = importlib.util.spec_from_file_location("make_w4a32_visual_recovery", BASE_SCRIPT_PATH)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


BASE = load_base_module()


def load_activation_module():
    global _ACTIVATION_MODULE
    if _ACTIVATION_MODULE is None:
        spec = importlib.util.spec_from_file_location("make_activation_visual_recovery", ACTIVATION_SCRIPT_PATH)
        module = importlib.util.module_from_spec(spec)
        assert spec.loader is not None
        spec.loader.exec_module(module)
        _ACTIVATION_MODULE = module
    return _ACTIVATION_MODULE


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--figure-set", choices=["all", *FIGURE_SETS], default="all")
    parser.add_argument("--w4a32-experiment-info", default=str(DEFAULT_W4A32_INFO))
    parser.add_argument("--w4a8-experiment-info", default=str(DEFAULT_W4A8_INFO))
    parser.add_argument("--w4a4-experiment-info", default=str(DEFAULT_W4A4_INFO))
    parser.add_argument(
        "--patch-preset",
        choices=["paper-final", "shared"],
        default="paper-final",
        help="paper-final follows the final paper figure manifests; shared keeps the legacy common three-patch set.",
    )
    parser.add_argument("--patch-files", nargs="+", default=None)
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
    device = BASE.select_eval_device(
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
            "figure_set={figure_set} version={version} patches={patches} combined_png={combined_png} manifest={manifest}".format(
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


def patch_files_for_figure_set(args: argparse.Namespace, figure_set: str) -> tuple[str, ...]:
    if args.patch_files is not None:
        return tuple(str(item) for item in args.patch_files)
    if str(args.patch_preset) == "paper-final":
        return PAPER_FINAL_PATCH_FILES_BY_FIGURE_SET[figure_set]
    if str(args.patch_preset) == "shared":
        return SHARED_PATCH_FILES
    raise ValueError(f"Unsupported patch_preset: {args.patch_preset}")


def cuda_device_index_for_eval(device_arg: str, cuda_device_index: int) -> int | None:
    if device_arg != "cuda":
        return None
    return int(cuda_device_index)


def generate_figure_set(*, args: argparse.Namespace, figure_set: str, device: torch.device) -> dict[str, Any]:
    info = read_json(experiment_info_path(args, figure_set))
    source_artifacts = info["source_artifacts"]
    metrics_path = repo_path(source_artifacts["per_sample_metrics"])
    eval_dataset_dir = repo_path(source_artifacts["test_dataset"])
    rows = BASE.read_jsonl_rows(metrics_path)
    patch_files = patch_files_for_figure_set(args, figure_set)
    selected_rows = select_patch_rows(
        rows,
        patch_files=patch_files,
        snr_setting_db=float(args.snr_setting_db),
        missing_rate=float(args.missing_rate),
        condition_index=int(args.condition_index),
    )
    version = BASE.next_version(candidate_paths(EXPERIMENT_DIR, figure_set=figure_set, version="v001")["candidate_dir"])
    paths = candidate_paths(EXPERIMENT_DIR, figure_set=figure_set, version=version, patch_files=patch_files)
    source_map, source_warnings = BASE.load_manifest_source_map(eval_dataset_dir)
    scale_map, scale_warnings = BASE.load_manifest_scale_map(eval_dataset_dir)
    metadata_map = load_patch_metadata_map(eval_dataset_dir)

    if figure_set == "w4a32":
        bundles = BASE.load_w4a32_bundles(source_artifacts, device)
        render_row = BASE.render_row
        columns = ["Clean", "Degraded input", "FP32", "W4A32 pre", "W4A32 final"]
    else:
        activation = load_activation_module()
        bundles = activation.load_bundles(source_artifacts, device)
        render_row = activation.render_row
        columns = [label for _key, label in activation.display_columns(str(info["activation_label"]))]

    display_rows: list[dict[str, Any]] = []
    manifest_rows: list[dict[str, Any]] = []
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
        manifest_row = manifest_row_for_figure_set(
            figure_set=figure_set,
            selected=selected,
            rendered=rendered,
        )
        manifest_row.update(metadata_map.get(str(selected["patch_file"]), {}))
        manifest_rows.append(manifest_row)

    save_compact_grid(
        paths["combined_png"],
        display_rows=display_rows,
        figure_set=figure_set,
        activation_label=str(info.get("activation_label", "")),
        row_label_style=str(args.row_label_style),
        panel_metric_style=str(args.panel_metric_style),
        column_label_style=str(args.column_label_style),
        colorbar_style=str(args.colorbar_style),
    )
    save_compact_grid(
        paths["combined_pdf"],
        display_rows=display_rows,
        figure_set=figure_set,
        activation_label=str(info.get("activation_label", "")),
        row_label_style=str(args.row_label_style),
        panel_metric_style=str(args.panel_metric_style),
        column_label_style=str(args.column_label_style),
        colorbar_style=str(args.colorbar_style),
    )
    for row in display_rows:
        patch_file = str(row["patch_file"])
        save_single_row_grid(
            paths["row_pngs"][patch_file],
            row=row,
            figure_set=figure_set,
            activation_label=str(info.get("activation_label", "")),
            row_label_style=str(args.row_label_style),
            panel_metric_style=str(args.panel_metric_style),
            column_label_style=str(args.column_label_style),
            colorbar_style=str(args.colorbar_style),
        )
        save_single_row_grid(
            paths["row_pdfs"][patch_file],
            row=row,
            figure_set=figure_set,
            activation_label=str(info.get("activation_label", "")),
            row_label_style=str(args.row_label_style),
            panel_metric_style=str(args.panel_metric_style),
            column_label_style=str(args.column_label_style),
            colorbar_style=str(args.colorbar_style),
        )

    figure_files = build_figure_files(paths)
    manifest = build_manifest(
        version=version,
        figure_set=figure_set,
        figure_files=figure_files,
        source_artifacts=source_artifacts,
        selected_patch_files=patch_files,
        condition={
            "condition_index": int(args.condition_index),
            "snr_setting_db": float(args.snr_setting_db),
            "missing_rate": float(args.missing_rate),
        },
        seed=int(args.seed),
        rows=manifest_rows,
        manifest_warnings=source_warnings + scale_warnings,
        row_label_style=str(args.row_label_style),
        panel_metric_style=str(args.panel_metric_style),
        column_label_style=str(args.column_label_style),
        colorbar_style=str(args.colorbar_style),
        columns=columns,
    )
    write_json(paths["manifest"], manifest)
    write_selection_summary(paths["summary"], manifest=manifest)
    del bundles
    if device.type == "cuda":
        torch.cuda.empty_cache()
    return {
        "figure_set": figure_set,
        "version": version,
        "patches": ",".join(str(item) for item in patch_files),
        "combined_png": paths["combined_png"],
        "manifest": paths["manifest"],
    }


def experiment_info_path(args: argparse.Namespace, figure_set: str) -> Path:
    if figure_set == "w4a32":
        return Path(args.w4a32_experiment_info)
    if figure_set == "w4a8":
        return Path(args.w4a8_experiment_info)
    if figure_set == "w4a4":
        return Path(args.w4a4_experiment_info)
    raise ValueError(f"Unsupported figure_set: {figure_set}")


def manifest_row_for_figure_set(
    *,
    figure_set: str,
    selected: Mapping[str, Any],
    rendered: Mapping[str, Any],
) -> dict[str, Any]:
    selection = selected["selection"]
    if figure_set == "w4a32":
        manifest_row = BASE.manifest_row_from_metrics(
            selected,
            row_label=str(selection["row_label"]),
            selection_method=str(selection["method"]),
        )
    else:
        activation = load_activation_module()
        manifest_row = activation.manifest_row_from_metrics(
            selected,
            row_label=str(selection["row_label"]),
            selection_method=str(selection["method"]),
            w4a32_final_snr_db=float(rendered["computed_panel_metrics"]["w4a32_final"]["snr_db"]),
        )
    manifest_row["normalization_scale"] = rendered["normalization_scale"]
    manifest_row["computed_panel_metrics"] = rendered["computed_panel_metrics"]
    return manifest_row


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
        row_limit = BASE.symmetric_abs_limit([panels[key] for key, _label in columns])
        image = None
        for col_index, (key, label) in enumerate(columns):
            axis = axes_array[row_index, col_index]
            image = axis.imshow(panels[key], cmap="seismic", aspect=compact_panel_aspect(), vmin=-row_limit, vmax=row_limit)
            title_text = BASE.column_title_text(label, row_index=row_index, style=column_label_style)
            if key != "clean" and panel_metric_style == "snr":
                metric = row["computed_panel_metrics"][key]
                title_text = f"{title_text}\nSNR {metric['snr_db']:.2f} dB" if title_text else f"SNR {metric['snr_db']:.2f} dB"
            axis.set_title(title_text, fontsize=8, pad=2)
            axis.axis("off")
        side_label = BASE.row_side_label(row, style=row_label_style)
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
        if image is not None and BASE.should_draw_colorbar(colorbar_style):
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


def save_single_row_grid(
    path: Path,
    *,
    row: Mapping[str, Any],
    figure_set: str,
    activation_label: str,
    row_label_style: str,
    panel_metric_style: str,
    column_label_style: str,
    colorbar_style: str,
) -> None:
    save_compact_grid(
        path,
        display_rows=[row],
        figure_set=figure_set,
        activation_label=activation_label,
        row_label_style=row_label_style,
        panel_metric_style=panel_metric_style,
        column_label_style=column_label_style,
        colorbar_style=colorbar_style,
    )


def display_columns_for_figure_set(figure_set: str, *, activation_label: str) -> list[tuple[str, str]]:
    if figure_set == "w4a32":
        return [
            ("clean", "Clean"),
            ("degraded", "Degraded input"),
            ("fp32", "FP32"),
            ("w4a32_pre", "W4A32 pre"),
            ("w4a32_final", "W4A32 final"),
        ]
    if figure_set in {"w4a8", "w4a4"}:
        activation = load_activation_module()
        return activation.display_columns(activation_label)
    raise ValueError(f"Unsupported figure_set: {figure_set}")


def single_row_figsize(figure_set: str) -> tuple[float, float]:
    if figure_set == "w4a32":
        return (14.2, 2.65)
    if figure_set in {"w4a8", "w4a4"}:
        return (16.8, 2.55)
    raise ValueError(f"Unsupported figure_set: {figure_set}")


def grid_figsize(figure_set: str, *, row_count: int) -> tuple[float, float]:
    if row_count == 1:
        return single_row_figsize(figure_set)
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


def single_row_colorbar_ticks(row_limit: float) -> list[float]:
    return colorbar_ticks(row_limit)


def colorbar_ticks(row_limit: float) -> list[float]:
    limit = float(row_limit)
    return [float(item) for item in np.linspace(-limit, limit, 7)]


def format_colorbar_tick(value: float) -> str:
    if abs(float(value)) < 0.0005:
        return "0.000"
    return f"{float(value):.3f}"


def load_patch_metadata_map(dataset_dir: str | Path) -> dict[str, dict[str, Any]]:
    manifest = read_json(Path(dataset_dir) / "manifest.json")
    metadata: dict[str, dict[str, Any]] = {}
    fields = (
        "source",
        "source_file",
        "region_index",
        "top",
        "left",
        "normalization_scale",
        "zero_or_tiny_scale",
        "input_file",
        "output_sha256",
    )
    for sample in manifest.get("samples", []):
        patch_file = str(sample.get("output_file", ""))
        if not patch_file:
            continue
        metadata[patch_file] = {field: sample[field] for field in fields if field in sample}
    return metadata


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
            and BASE.nearly_equal(float(row["snr_setting_db"]), float(snr_setting_db))
            and BASE.nearly_equal(float(row["missing_rate"]), float(missing_rate))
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
            "selection_note": "Selected by user from clean patch atlas for visual effect display.",
        }
        selected.append(row)
    return selected


def candidate_paths(
    experiment_dir: Path,
    *,
    figure_set: str,
    version: str,
    patch_files: Sequence[str] = DEFAULT_PATCH_FILES,
) -> dict[str, Any]:
    if figure_set not in FIGURE_SETS:
        raise ValueError(f"Unsupported figure_set: {figure_set}")
    candidate_dir = experiment_dir / "candidates" / f"{figure_set}_selected_patches"
    stem = f"fig_ch4_selected_patches_{figure_set}_{version}"
    row_pngs = {
        str(patch_file): candidate_dir / f"{stem}_{Path(str(patch_file)).stem}.png"
        for patch_file in patch_files
    }
    row_pdfs = {
        str(patch_file): candidate_dir / f"{stem}_{Path(str(patch_file)).stem}.pdf"
        for patch_file in patch_files
    }
    return {
        "candidate_dir": candidate_dir,
        "combined_png": candidate_dir / f"{stem}.png",
        "combined_pdf": candidate_dir / f"{stem}.pdf",
        "row_pngs": row_pngs,
        "row_pdfs": row_pdfs,
        "manifest": candidate_dir / f"manifest_{version}.json",
        "summary": candidate_dir / f"selection_summary_{version}.md",
        # Backward-compatible aliases for old tests/scripts.
        "png": candidate_dir / f"{stem}.png",
        "pdf": candidate_dir / f"{stem}.pdf",
    }


def build_figure_files(paths: Mapping[str, Any]) -> dict[str, Any]:
    return {
        "combined": {
            "png": relpath_or_str(paths["combined_png"]),
            "pdf": relpath_or_str(paths["combined_pdf"]),
        },
        "single_rows": {
            patch_file: {
                "png": relpath_or_str(paths["row_pngs"][patch_file]),
                "pdf": relpath_or_str(paths["row_pdfs"][patch_file]),
            }
            for patch_file in paths["row_pngs"]
        },
    }


def build_manifest(
    *,
    version: str,
    figure_set: str,
    figure_files: Mapping[str, Any],
    source_artifacts: Mapping[str, Any],
    selected_patch_files: Sequence[str],
    condition: Mapping[str, float | int],
    seed: int,
    rows: Sequence[Mapping[str, Any]],
    manifest_warnings: Sequence[str],
    row_label_style: str,
    panel_metric_style: str,
    column_label_style: str,
    colorbar_style: str,
    columns: Sequence[str],
) -> dict[str, Any]:
    return {
        "experiment_id": "ch4_common_exp04_selected_patch_visual_recovery",
        "version": version,
        "figure_set": figure_set,
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "figure_files": dict(figure_files),
        "source_artifacts": dict(source_artifacts),
        "selected_patch_files": list(selected_patch_files),
        "condition": {
            "condition_index": int(condition["condition_index"]),
            "snr_setting_db": float(condition["snr_setting_db"]),
            "missing_rate": float(condition["missing_rate"]),
        },
        "seed": int(seed),
        "selection_policy": {
            "description": "Use user-selected fixed test patches under the medium degradation condition.",
            "source": "manual selection from clean patch atlas",
            "patch_files": list(selected_patch_files),
        },
        "display_protocol": {
            "layout": "combined 3-row figure plus one single-row figure per selected patch",
            "columns": list(columns),
            "colormap": "seismic",
            "amplitude_space": "restored from normalized per-patch absmax for display",
            "color_scaling": "symmetric per row across all panels",
            "metric_space": "normalized per-patch absmax",
            "row_label_style": row_label_style,
            "panel_metric_style": panel_metric_style,
            "column_label_style": column_label_style,
            "colorbar_style": colorbar_style,
            "single_row_figsize": list(single_row_figsize(figure_set)),
            "single_row_colorbar_tick_count": len(single_row_colorbar_ticks(1.0)),
            "compact_layout": {
                "horizontal_panel_spacing": 0.0,
                "single_row_spacing": compact_grid_spacing(row_count=1),
                "combined_spacing": compact_grid_spacing(row_count=max(2, len(rows))),
            },
            "colorbar_tick_format": "fixed three-decimal labels for short decimal amplitudes",
        },
        "manifest_warnings": list(manifest_warnings),
        "rows": list(rows),
    }


def write_selection_summary(path: Path, *, manifest: Mapping[str, Any]) -> None:
    lines = [
        f"# selected patches {manifest['figure_set']} {manifest['version']}",
        "",
        "## 图件文件",
        "",
        f"- combined PNG：`{manifest['figure_files']['combined']['png']}`",
        f"- combined PDF：`{manifest['figure_files']['combined']['pdf']}`",
        "",
        "## 单行图",
        "",
    ]
    for patch_file, files in manifest["figure_files"]["single_rows"].items():
        lines.append(f"- `{patch_file}`：`{files['png']}` / `{files['pdf']}`")
    lines.extend(
        [
            "",
            "## 选中样本",
            "",
            "| row | source | patch_index | patch_file | top | left | FP32 SNR | reference SNR | pre SNR | final SNR | final - FP32 |",
            "|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|",
        ]
    )
    for row in manifest["rows"]:
        selection = row["selection"]
        reference_snr = row.get("w4a32_final_snr_db", row.get("quant_post_recon_snr_db", ""))
        pre_snr = row.get("activation_pre_snr_db", row.get("quant_pre_recon_snr_db", ""))
        final_snr = row.get("activation_final_snr_db", row.get("quant_post_recon_snr_db", ""))
        final_delta = row.get("activation_final_minus_fp32_snr_db", row.get("quant_post_minus_fp32_snr_db", ""))
        lines.append(
            "| {label} | {source} | {patch_index} | {patch_file} | {top} | {left} | {fp32:.4f} | {reference} | {pre} | {final} | {delta} |".format(
                label=selection["row_label"],
                source=row.get("source", "unknown"),
                patch_index=int(row["patch_index"]),
                patch_file=row["patch_file"],
                top=int(row.get("top", -1)),
                left=int(row.get("left", -1)),
                fp32=float(row["fp32_snr_db"]),
                reference=format_optional_float(reference_snr),
                pre=format_optional_float(pre_snr),
                final=format_optional_float(final_snr),
                delta=format_optional_float(final_delta),
            )
        )
    lines.extend(
        [
            "",
            "## 说明",
            "",
            "- 本图包使用用户从 clean patch atlas 中人工挑选的三个测试样本。",
            "- 每个 figure_set 输出 1 张三行总图和 3 张单行图。",
            "- 三行总图保留原始论文图比例；单行图使用紧凑高度，避免单个 patch 被纵向拉伸。",
            "- 子图水平间距压缩为 0，仅保留标题和色标需要的空间。",
            "- 色标按行独立设置，单行图使用更密的色标刻度；短小数按三位小数显示，避免出现 0.00599 这类尾数。",
            "- 精确样本来源以 manifest 为准。",
            "",
        ]
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")


def format_optional_float(value: Any) -> str:
    if value == "":
        return ""
    return f"{float(value):.4f}"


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
