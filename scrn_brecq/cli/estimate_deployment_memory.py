"""Estimate packed activation deployment memory from NE008 profiling rows."""

from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from datetime import datetime
import json
from pathlib import Path
import re
from typing import Any, Iterable, Mapping, Sequence

from scrn_repro.training import collect_environment, create_run_dir, write_json


BYTES_PER_MIB = 1024.0 * 1024.0
DEFAULT_PROFILE_RUN_DIR = (
    "runs/scrn_brecq/activation_quantization/NE008_memory_profiling/profiles/"
    "20260517_000019_ne008c_fake_quant_memory_sweep_gpu1"
)
DEFAULT_RUN_ROOT = (
    "runs/scrn_brecq/activation_quantization/NE008_memory_profiling/deployment_estimates"
)
DEFAULT_RUN_NAME = "ne008d_batch64_deployment_memory_estimate"
DEFAULT_MODEL_LABELS = "fp32,w4a32,w4a8,w4a4,ne007a,ne007b,ne007c"
DEFAULT_BATCH_SIZE = 64
DEFAULT_REPEAT_INDEX = 0
DEFAULT_FLOAT_BASELINE_LABEL = "w4a32"
DEFAULT_MODES = "ideal_packed,dequant_fp16,dequant_fp32"
STAGE_ORDER = ("head", "stage1", "stage2", "stage3", "stage4", "stage5", "tail")
CONV2D_PROFILE_ROLES = {"split_proj", "merge_proj", "conv_branch.0", "conv_branch.3", "conv_branch.6", "stage_output_conv"}
LINEAR_PROFILE_ROLES = {"attention_qkv", "attention_proj", "mlp_fc1", "mlp_fc2"}
ESTIMATE_MODES = {"ideal_packed", "dequant_fp16", "dequant_fp32"}
NE007_STAGE_OUTPUT_A8_STAGES = {
    "ne007a": {"stage1", "stage4", "stage5"},
    "ne007b": {"stage2", "stage3"},
    "ne007c": {"stage1", "stage2", "stage3", "stage4", "stage5"},
}
NE007_FULL_CONV_STAGE_A8_STAGES = {
    "ne007a": {"stage1", "stage4", "stage5"},
    "ne007b": {"stage2", "stage3"},
    "ne007c": {"stage1", "stage2", "stage3", "stage4", "stage5"},
}
REQUIRED_MODEL_LABELS = (
    "fp32",
    "w4a32",
    "w4a8",
    "w4a4",
    "ne007a",
    "ne007b",
    "ne007c",
)


@dataclass(frozen=True)
class ModelProfileSpec:
    """One model path and final quantization state for deployment estimates."""

    label: str
    checkpoint_path: str
    weight_quant: bool
    act_quant: bool
    description: str


def default_model_inventory() -> dict[str, ModelProfileSpec]:
    """Return the fixed paper resource-estimate model inventory."""
    w4a32 = (
        "checkpoints/quantized/w4a32-single/"
        "quantized_scrn_brecq.pth"
    )
    return {
        "fp32": ModelProfileSpec("fp32", w4a32, False, False, "FP32 path from the W4A32 QuantModel with quantization disabled."),
        "w4a32": ModelProfileSpec("w4a32", w4a32, True, False, "W4 weights with activation quantization disabled."),
        "w4a8": ModelProfileSpec(
            "w4a8",
            "checkpoints/quantized/activation_baseline/w4a8-original/quantized_scrn_brecq.pth",
            True,
            True,
            "W4 weights with original A8 activation quantization.",
        ),
        "w4a4": ModelProfileSpec(
            "w4a4",
            "checkpoints/quantized/activation_baseline/w4a4-original/quantized_scrn_brecq.pth",
            True,
            True,
            "W4 weights with original A4 activation quantization.",
        ),
        "ne007a": ModelProfileSpec(
            "ne007a",
            "checkpoints/quantized/mixed_precision/ne007a-original/quantized_scrn_brecq.pth",
            True,
            True,
            "NE007a W4A4 mixed precision stage1/4/5 Conv2d A8 anchor.",
        ),
        "ne007b": ModelProfileSpec(
            "ne007b",
            "checkpoints/quantized/mixed_precision/ne007b-original/quantized_scrn_brecq.pth",
            True,
            True,
            "NE007b W4A4 mixed precision stage2/3 Conv2d A8 diagnostic.",
        ),
        "ne007c": ModelProfileSpec(
            "ne007c",
            "checkpoints/quantized/mixed_precision/ne007c-original/quantized_scrn_brecq.pth",
            True,
            True,
            "NE007c W4A4 mixed precision quality anchor.",
        ),
    }


def build_parser() -> argparse.ArgumentParser:
    """Build the NE008D deployment memory estimate parser."""
    parser = argparse.ArgumentParser(description="Estimate packed deployment memory from NE008 profiling artifacts.")
    parser.add_argument("--profile-run-dir", default=DEFAULT_PROFILE_RUN_DIR)
    parser.add_argument("--run-root", default=DEFAULT_RUN_ROOT)
    parser.add_argument("--run-name", default=DEFAULT_RUN_NAME)
    parser.add_argument("--model-labels", default=DEFAULT_MODEL_LABELS)
    parser.add_argument("--batch-size", type=int, default=DEFAULT_BATCH_SIZE)
    parser.add_argument("--repeat-index", type=int, default=DEFAULT_REPEAT_INDEX)
    parser.add_argument("--float-baseline-label", default=DEFAULT_FLOAT_BASELINE_LABEL)
    parser.add_argument("--modes", default=DEFAULT_MODES)
    return parser


def main() -> None:
    """Generate NE008D deployment memory estimates and structured artifacts."""
    args = build_parser().parse_args()
    model_labels = parse_model_labels(args.model_labels)
    modes = parse_modes(args.modes)
    if int(args.batch_size) <= 0:
        raise ValueError("--batch-size must be positive")
    if int(args.repeat_index) < 0:
        raise ValueError("--repeat-index must be non-negative")
    if args.float_baseline_label not in REQUIRED_MODEL_LABELS:
        raise ValueError(f"Unsupported --float-baseline-label: {args.float_baseline_label}")

    profile_run_dir = require_directory(args.profile_run_dir, "profile run directory")
    stage_rows = read_jsonl(profile_run_dir / "per_stage_memory.jsonl")
    module_rows = read_jsonl(profile_run_dir / "per_module_memory.jsonl")
    model_summary = read_json(profile_run_dir / "per_model_summary.json")
    profile_config = read_json(profile_run_dir / "config.json")

    baseline_stage_rows = sort_stage_rows(
        select_profile_rows(
            stage_rows,
            batch_size=int(args.batch_size),
            repeat_index=int(args.repeat_index),
            model_label=str(args.float_baseline_label),
        )
    )
    baseline_module_rows = sort_module_rows(
        select_profile_rows(
            module_rows,
            batch_size=int(args.batch_size),
            repeat_index=int(args.repeat_index),
            model_label=str(args.float_baseline_label),
        )
    )
    if len(baseline_stage_rows) != len(STAGE_ORDER):
        raise ValueError(
            f"Expected {len(STAGE_ORDER)} baseline stage rows, got {len(baseline_stage_rows)} "
            f"for {args.float_baseline_label} batch {args.batch_size} repeat {args.repeat_index}."
        )
    if not baseline_module_rows:
        raise ValueError("No baseline module rows found for deployment estimate.")

    run_dir = create_run_dir(args.run_root, run_name=args.run_name)
    base_allocated_mib = float(baseline_stage_rows[0]["entering_allocated_mib"])
    fake_quant_peaks = fake_quant_peak_by_label(model_summary.get("rows", []), batch_size=int(args.batch_size))

    stage_estimates = build_stage_estimates(
        baseline_stage_rows,
        model_labels=model_labels,
        modes=modes,
        base_allocated_mib=base_allocated_mib,
        batch_size=int(args.batch_size),
        repeat_index=int(args.repeat_index),
        source_model_label=str(args.float_baseline_label),
    )
    module_estimates = build_module_estimates(
        baseline_module_rows,
        model_labels=model_labels,
        modes=modes,
        base_allocated_mib=base_allocated_mib,
        batch_size=int(args.batch_size),
        repeat_index=int(args.repeat_index),
        source_model_label=str(args.float_baseline_label),
    )
    model_estimates = build_model_estimates(
        stage_estimates,
        fake_quant_peaks=fake_quant_peaks,
        model_labels=model_labels,
        modes=modes,
        source_model_label=str(args.float_baseline_label),
    )
    bitwidth_inventory = build_bitwidth_inventory(model_labels, baseline_module_rows)

    config = {
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "args": vars(args),
        "run_dir": str(run_dir),
        "profile_run_dir": str(profile_run_dir),
        "profile_created_at": profile_config.get("created_at"),
        "model_labels": model_labels,
        "batch_size": int(args.batch_size),
        "repeat_index": int(args.repeat_index),
        "float_baseline_label": str(args.float_baseline_label),
        "modes": modes,
        "environment": collect_environment(),
        "estimator_boundary": (
            "NE008D is an offline estimator. It uses the NE008C W4A32 no-activation-fake-quant "
            "trajectory as the floating compute baseline and substitutes candidate activation "
            "storage/compute bitwidths. It is not a measured packed INT4/INT8 backend run."
        ),
    }
    write_json(run_dir / "config.json", config)
    write_json(run_dir / "bitwidth_inventory.json", bitwidth_inventory)
    write_json(run_dir / "stage_deployment_estimates.json", {"rows": stage_estimates})
    write_json(run_dir / "module_deployment_estimates.json", {"rows": module_estimates})
    write_json(run_dir / "model_deployment_estimates.json", {"rows": model_estimates})
    write_summary(
        run_dir / "summary.md",
        run_dir=run_dir,
        model_estimates=model_estimates,
        stage_estimates=stage_estimates,
        module_estimates=module_estimates,
        bitwidth_inventory=bitwidth_inventory,
    )

    print(
        f"model_rows={len(model_estimates)} stage_rows={len(stage_estimates)} "
        f"module_rows={len(module_estimates)} run_dir={run_dir}",
        flush=True,
    )


def parse_model_labels(text: str) -> list[str]:
    """Parse and validate comma-separated model labels."""
    labels = [part.strip() for part in str(text).split(",") if part.strip()]
    if not labels:
        raise ValueError("--model-labels must contain at least one label")
    unsupported = sorted(set(labels) - set(REQUIRED_MODEL_LABELS))
    if unsupported:
        raise ValueError(f"Unsupported model label: {unsupported[0]}")
    return labels


def parse_modes(text: str) -> list[str]:
    """Parse and validate comma-separated estimate modes."""
    modes = [part.strip() for part in str(text).split(",") if part.strip()]
    if not modes:
        raise ValueError("--modes must contain at least one mode")
    unsupported = sorted(set(modes) - ESTIMATE_MODES)
    if unsupported:
        raise ValueError(f"Unsupported estimate mode: {unsupported[0]}")
    return modes


def packed_activation_bytes(numel: int, bits: int) -> int:
    """Return packed activation storage bytes for ``numel`` elements and ``bits`` bits."""
    value_count = int(numel)
    bitwidth = int(bits)
    if value_count < 0:
        raise ValueError("numel must be non-negative")
    if bitwidth <= 0:
        raise ValueError("bits must be positive")
    return (value_count * bitwidth + 7) // 8


def mib_from_bytes(num_bytes: int | float) -> float:
    """Convert bytes to MiB."""
    return float(num_bytes) / BYTES_PER_MIB


def select_profile_rows(
    rows: Iterable[Mapping[str, Any]],
    *,
    batch_size: int,
    repeat_index: int,
    model_label: str | None = None,
) -> list[dict[str, Any]]:
    """Select rows for one batch/repeat and optional profile model label."""
    selected: list[dict[str, Any]] = []
    for row in rows:
        if int(row.get("batch_size", -1)) != int(batch_size):
            continue
        if int(row.get("repeat_index", -1)) != int(repeat_index):
            continue
        if model_label is not None and str(row.get("model_label")) != str(model_label):
            continue
        selected.append(dict(row))
    return selected


def deployment_stage_bits(model_label: str, stage: str) -> int:
    """Return the estimated deployed storage bitwidth for one stage output."""
    label = str(model_label)
    role = str(stage)
    if label in {"fp32", "w4a32"}:
        return 32
    if label == "w4a8":
        return 8 if role != "tail" else 32
    if label == "w4a4":
        return 4 if role != "tail" else 32
    if label in NE007_STAGE_OUTPUT_A8_STAGES:
        if role == "tail":
            return 32
        return 8 if role in NE007_STAGE_OUTPUT_A8_STAGES[label] else 4
    raise ValueError(f"Unsupported model label: {model_label}")


def deployment_module_bits(model_label: str, row: Mapping[str, Any]) -> int:
    """Return the estimated deployed storage bitwidth for one key module output."""
    label = str(model_label)
    if label in {"fp32", "w4a32"}:
        return 32
    if label == "w4a8":
        return 8
    if label == "w4a4":
        return 4

    role = str(row.get("role", ""))
    stage = infer_stage(str(row.get("name", "")))
    if role in LINEAR_PROFILE_ROLES:
        return 4
    if role not in CONV2D_PROFILE_ROLES:
        return 4
    if label in NE007_FULL_CONV_STAGE_A8_STAGES:
        return 8 if stage in NE007_FULL_CONV_STAGE_A8_STAGES[label] else 4
    raise ValueError(f"Unsupported model label: {model_label}")


def build_stage_estimates(
    baseline_rows: Sequence[Mapping[str, Any]],
    *,
    model_labels: Sequence[str],
    modes: Sequence[str],
    base_allocated_mib: float,
    batch_size: int,
    repeat_index: int,
    source_model_label: str,
) -> list[dict[str, Any]]:
    """Build stage-level deployment estimate rows."""
    estimates: list[dict[str, Any]] = []
    for label in model_labels:
        stage_bits = [deployment_stage_bits(label, row["role"]) for row in baseline_rows]
        for index, row in enumerate(baseline_rows):
            live_bits_before = average_bits(stage_bits[:index], default=32.0)
            live_bits_after = average_bits(stage_bits[: index + 1], default=32.0)
            previous_source_peak = max(
                (float(previous["current_peak_allocated_mib"]) for previous in baseline_rows[:index]),
                default=None,
            )
            for mode in modes:
                estimates.append(
                    build_stage_estimate_row(
                        row,
                        model_label=label,
                        base_allocated_mib=base_allocated_mib,
                        live_bits_before=live_bits_before,
                        live_bits_after=live_bits_after,
                        stage_bits=stage_bits[index],
                        mode=mode,
                        compute_bits=compute_bits_for_mode(mode, stage_bits[index]),
                        previous_source_peak_allocated_mib=previous_source_peak,
                        batch_size=batch_size,
                        repeat_index=repeat_index,
                        source_model_label=source_model_label,
                    )
                )
    return estimates


def build_stage_estimate_row(
    row: Mapping[str, Any],
    *,
    model_label: str,
    base_allocated_mib: float,
    live_bits_before: float,
    live_bits_after: float,
    stage_bits: int,
    mode: str,
    compute_bits: int,
    previous_source_peak_allocated_mib: float | None = None,
    batch_size: int | None = None,
    repeat_index: int | None = None,
    source_model_label: str | None = None,
) -> dict[str, Any]:
    """Build one stage deployment estimate row from a W4A32 profile row."""
    entering = float(row["entering_allocated_mib"])
    exiting = float(row["exiting_allocated_mib"])
    source_peak = float(row["current_peak_allocated_mib"])
    previous_source_peak = (
        None if previous_source_peak_allocated_mib is None else float(previous_source_peak_allocated_mib)
    )
    stage_creates_new_peak = previous_source_peak is None or source_peak > previous_source_peak
    source_transient = max(0.0, source_peak - entering) if stage_creates_new_peak else 0.0
    estimated_entering = estimate_live_mib(entering, base_allocated_mib, live_bits_before)
    estimated_exiting = estimate_live_mib(exiting, base_allocated_mib, live_bits_after)
    estimated_transient = source_transient * (float(compute_bits) / 32.0)
    estimated_peak = estimated_entering + estimated_transient
    numel = int(row.get("numel", 0))
    fp32_output_mib = mib_from_bytes(int(row.get("fp32_bytes", numel * 4)))
    output_storage_mib = mib_from_bytes(packed_activation_bytes(numel, stage_bits))
    saving = fp32_output_mib - output_storage_mib
    return {
        "model_label": str(model_label),
        "mode": str(mode),
        "batch_size": int(batch_size if batch_size is not None else row["batch_size"]),
        "repeat_index": int(repeat_index if repeat_index is not None else row.get("repeat_index", 0)),
        "source_model_label": source_model_label or row.get("model_label"),
        "stage": str(row["role"]),
        "name": str(row.get("name", "")),
        "stage_bits": int(stage_bits),
        "live_bits_before": float(live_bits_before),
        "live_bits_after": float(live_bits_after),
        "compute_bits": int(compute_bits),
        "numel": numel,
        "source_entering_allocated_mib": entering,
        "source_exiting_allocated_mib": exiting,
        "source_peak_allocated_mib": source_peak,
        "source_stage_transient_mib": source_transient,
        "estimated_entering_allocated_mib": estimated_entering,
        "estimated_exiting_allocated_mib": estimated_exiting,
        "estimated_stage_transient_mib": estimated_transient,
        "estimated_peak_allocated_mib": estimated_peak,
        "estimated_peak_saving_vs_source_mib": source_peak - estimated_peak,
        "estimated_peak_ratio_vs_source": safe_ratio(estimated_peak, source_peak),
        "stage_output_fp32_mib": fp32_output_mib,
        "stage_output_storage_mib": output_storage_mib,
        "stage_output_saving_vs_fp32_mib": saving,
    }


def build_module_estimates(
    baseline_rows: Sequence[Mapping[str, Any]],
    *,
    model_labels: Sequence[str],
    modes: Sequence[str],
    base_allocated_mib: float,
    batch_size: int,
    repeat_index: int,
    source_model_label: str,
) -> list[dict[str, Any]]:
    """Build key-module deployment estimate rows."""
    estimates: list[dict[str, Any]] = []
    for label in model_labels:
        for row in baseline_rows:
            module_bits = deployment_module_bits(label, row)
            stage = infer_stage(str(row.get("name", "")))
            live_bits_before = average_previous_stage_bits(label, stage)
            for mode in modes:
                estimates.append(
                    build_module_estimate_row(
                        row,
                        model_label=label,
                        base_allocated_mib=base_allocated_mib,
                        live_bits_before=live_bits_before,
                        module_bits=module_bits,
                        mode=mode,
                        compute_bits=compute_bits_for_mode(mode, module_bits),
                        batch_size=batch_size,
                        repeat_index=repeat_index,
                        source_model_label=source_model_label,
                    )
                )
    return estimates


def build_module_estimate_row(
    row: Mapping[str, Any],
    *,
    model_label: str,
    base_allocated_mib: float,
    live_bits_before: float,
    module_bits: int,
    mode: str,
    compute_bits: int,
    batch_size: int,
    repeat_index: int,
    source_model_label: str,
) -> dict[str, Any]:
    """Build one key-module deployment estimate row."""
    entering = float(row["entering_allocated_mib"])
    source_peak = float(row["current_peak_allocated_mib"])
    source_transient = max(0.0, source_peak - entering)
    estimated_entering = estimate_live_mib(entering, base_allocated_mib, live_bits_before)
    estimated_transient = source_transient * (float(compute_bits) / 32.0)
    estimated_peak = estimated_entering + estimated_transient
    numel = int(row.get("numel", 0))
    fp32_output_mib = mib_from_bytes(int(row.get("fp32_bytes", numel * 4)))
    output_storage_mib = mib_from_bytes(packed_activation_bytes(numel, module_bits))
    return {
        "model_label": str(model_label),
        "mode": str(mode),
        "batch_size": int(batch_size),
        "repeat_index": int(repeat_index),
        "source_model_label": str(source_model_label),
        "stage": infer_stage(str(row.get("name", ""))),
        "role": str(row.get("role", "")),
        "name": str(row.get("name", "")),
        "module_bits": int(module_bits),
        "live_bits_before": float(live_bits_before),
        "compute_bits": int(compute_bits),
        "numel": numel,
        "source_entering_allocated_mib": entering,
        "source_peak_allocated_mib": source_peak,
        "source_module_transient_mib": source_transient,
        "estimated_entering_allocated_mib": estimated_entering,
        "estimated_module_transient_mib": estimated_transient,
        "estimated_peak_allocated_mib": estimated_peak,
        "estimated_peak_saving_vs_source_mib": source_peak - estimated_peak,
        "module_output_fp32_mib": fp32_output_mib,
        "module_output_storage_mib": output_storage_mib,
        "module_output_saving_vs_fp32_mib": fp32_output_mib - output_storage_mib,
    }


def build_model_estimates(
    stage_estimates: Sequence[Mapping[str, Any]],
    *,
    fake_quant_peaks: Mapping[str, float],
    model_labels: Sequence[str],
    modes: Sequence[str],
    source_model_label: str,
) -> list[dict[str, Any]]:
    """Summarize max stage estimate per model/mode."""
    rows: list[dict[str, Any]] = []
    source_peak = fake_quant_peaks.get(source_model_label)
    for label in model_labels:
        for mode in modes:
            candidates = [row for row in stage_estimates if row["model_label"] == label and row["mode"] == mode]
            if not candidates:
                continue
            peak_row = max(candidates, key=lambda row: float(row["estimated_peak_allocated_mib"]))
            estimated_peak = float(peak_row["estimated_peak_allocated_mib"])
            rows.append(
                {
                    "model_label": label,
                    "mode": mode,
                    "batch_size": int(peak_row["batch_size"]),
                    "source_model_label": source_model_label,
                    "source_peak_allocated_mib": source_peak,
                    "current_fake_quant_peak_allocated_mib": fake_quant_peaks.get(label),
                    "estimated_peak_allocated_mib": estimated_peak,
                    "estimated_peak_stage": peak_row["stage"],
                    "estimated_peak_saving_vs_source_mib": None if source_peak is None else float(source_peak) - estimated_peak,
                    "estimated_peak_ratio_vs_source": None if source_peak is None else safe_ratio(estimated_peak, float(source_peak)),
                }
            )
    return rows


def build_bitwidth_inventory(model_labels: Sequence[str], baseline_module_rows: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    """Build a deployment bitwidth inventory for stages and profiled key modules."""
    checkpoints = {label: spec.checkpoint_path for label, spec in default_model_inventory().items()}
    inventory: dict[str, Any] = {
        "policy_boundary": (
            "Stage/module bits are deployment-estimate policies. Key-module counts only cover modules profiled by "
            "NE008 hooks, not every QuantModule in the network."
        ),
        "checkpoints": {label: checkpoints[label] for label in model_labels},
        "models": {},
    }
    for label in model_labels:
        stage_bits = {stage: deployment_stage_bits(label, stage) for stage in STAGE_ORDER}
        module_counts: Counter[int] = Counter(deployment_module_bits(label, row) for row in baseline_module_rows)
        inventory["models"][label] = {
            "stage_output_bits": stage_bits,
            "profiled_key_module_bit_counts": {str(bit): int(module_counts[bit]) for bit in sorted(module_counts)},
            "profiled_key_module_count": len(baseline_module_rows),
        }
    return inventory


def write_summary(
    path: Path,
    *,
    run_dir: Path,
    model_estimates: Sequence[Mapping[str, Any]],
    stage_estimates: Sequence[Mapping[str, Any]],
    module_estimates: Sequence[Mapping[str, Any]],
    bitwidth_inventory: Mapping[str, Any],
) -> None:
    """Write a compact human-readable NE008D summary."""
    lines = [
        "# NE008D Deployment Memory Estimate",
        "",
        "## Run",
        "",
        f"- run_dir: `{run_dir}`",
        f"- model_rows: `{len(model_estimates)}`",
        f"- stage_rows: `{len(stage_estimates)}`",
        f"- module_rows: `{len(module_estimates)}`",
        "",
        "## Boundary",
        "",
        "- This is an offline estimate, not a measured packed INT4/INT8 backend run.",
        "- The estimator uses the NE008C W4A32 no-activation-fake-quant trajectory as the floating compute baseline.",
        "- `ideal_packed` assumes packed storage and packed compute buffers; `dequant_fp16/fp32` keep packed storage but use temporary floating compute buffers.",
        "",
        "## Model Peak Estimates",
        "",
        "| model | current fake-quant peak MiB | ideal packed peak MiB | dequant fp16 peak MiB | dequant fp32 peak MiB |",
        "|---|---:|---:|---:|---:|",
    ]
    for label in sorted({str(row["model_label"]) for row in model_estimates}, key=model_sort_key):
        rows_by_mode = {row["mode"]: row for row in model_estimates if row["model_label"] == label}
        current_peak = first_non_null(row.get("current_fake_quant_peak_allocated_mib") for row in rows_by_mode.values())
        lines.append(
            "| "
            f"{label} | {fmt(current_peak)} | "
            f"{fmt(rows_by_mode.get('ideal_packed', {}).get('estimated_peak_allocated_mib'))} | "
            f"{fmt(rows_by_mode.get('dequant_fp16', {}).get('estimated_peak_allocated_mib'))} | "
            f"{fmt(rows_by_mode.get('dequant_fp32', {}).get('estimated_peak_allocated_mib'))} |"
        )

    lines.extend(
        [
            "",
            "## Stage Output Bits",
            "",
            "| model | head | stage1 | stage2 | stage3 | stage4 | stage5 | tail |",
            "|---|---:|---:|---:|---:|---:|---:|---:|",
        ]
    )
    for label in sorted(bitwidth_inventory["models"], key=model_sort_key):
        stage_bits = bitwidth_inventory["models"][label]["stage_output_bits"]
        lines.append(
            "| "
            f"{label} | {stage_bits['head']} | {stage_bits['stage1']} | {stage_bits['stage2']} | "
            f"{stage_bits['stage3']} | {stage_bits['stage4']} | {stage_bits['stage5']} | {stage_bits['tail']} |"
        )

    lines.extend(
        [
            "",
            "## Stage Estimates",
            "",
            "| model | mode | stage | stage bits | live bits before/after | source peak MiB | estimated peak MiB | output storage MiB |",
            "|---|---|---|---:|---:|---:|---:|---:|",
        ]
    )
    stage_rows = [row for row in stage_estimates if row["mode"] in {"ideal_packed", "dequant_fp16"}]
    for row in sorted(stage_rows, key=lambda item: (model_sort_key(item["model_label"]), item["mode"], stage_sort_key(item["stage"]))):
        lines.append(
            "| "
            f"{row['model_label']} | {row['mode']} | {row['stage']} | {row['stage_bits']} | "
            f"{fmt(row['live_bits_before'])}/{fmt(row['live_bits_after'])} | "
            f"{fmt(row['source_peak_allocated_mib'])} | {fmt(row['estimated_peak_allocated_mib'])} | "
            f"{fmt(row['stage_output_storage_mib'])} |"
        )

    top_modules = sorted(
        [row for row in module_estimates if row["mode"] == "dequant_fp16"],
        key=lambda row: float(row["estimated_peak_allocated_mib"]),
        reverse=True,
    )[:20]
    lines.extend(
        [
            "",
            "## Key Module Estimate Peaks",
            "",
            "| model | stage | role | bits | source peak MiB | estimated dequant-fp16 peak MiB | output storage MiB |",
            "|---|---|---|---:|---:|---:|---:|",
        ]
    )
    for row in top_modules:
        lines.append(
            "| "
            f"{row['model_label']} | {row['stage']} | {row['role']} | {row['module_bits']} | "
            f"{fmt(row['source_peak_allocated_mib'])} | {fmt(row['estimated_peak_allocated_mib'])} | "
            f"{fmt(row['module_output_storage_mib'])} |"
        )

    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def estimate_live_mib(observed_mib: float, base_allocated_mib: float, bits: float) -> float:
    """Scale the activation-live portion of an observed allocation by bitwidth."""
    base = float(base_allocated_mib)
    activation_live = max(0.0, float(observed_mib) - base)
    return base + activation_live * (float(bits) / 32.0)


def compute_bits_for_mode(mode: str, storage_bits: int) -> int:
    """Return transient compute bitwidth for an estimate mode."""
    if int(storage_bits) >= 32:
        return 32
    if mode == "ideal_packed":
        return int(storage_bits)
    if mode == "dequant_fp16":
        return 16
    if mode == "dequant_fp32":
        return 32
    raise ValueError(f"Unsupported estimate mode: {mode}")


def average_bits(values: Sequence[int], *, default: float) -> float:
    """Return average bitwidth with a default for an empty sequence."""
    if not values:
        return float(default)
    return float(sum(values)) / float(len(values))


def average_previous_stage_bits(model_label: str, stage: str) -> float:
    """Approximate live activation bitwidth before a key module by previous stage outputs."""
    if stage not in STAGE_ORDER:
        return 32.0
    stage_index = STAGE_ORDER.index(stage)
    bits = [deployment_stage_bits(model_label, role) for role in STAGE_ORDER[:stage_index]]
    return average_bits(bits, default=32.0)


def infer_stage(name: str) -> str:
    """Infer a SCRN stage from a profiled module name."""
    match = re.search(r"(?:^|\.)stage([1-5])(?:\.|$)", name)
    if match:
        return f"stage{match.group(1)}"
    if "head" in name:
        return "head"
    if "tail" in name:
        return "tail"
    return "unknown"


def fake_quant_peak_by_label(rows: Iterable[Mapping[str, Any]], *, batch_size: int) -> dict[str, float]:
    """Map model label to current PyTorch fake-quant peak for a batch size."""
    peaks: dict[str, float] = {}
    for row in rows:
        if int(row.get("batch_size", -1)) != int(batch_size):
            continue
        if row.get("status") != "ok":
            continue
        peak = row.get("forward_peak_allocated_mib")
        if peak is not None:
            peaks[str(row["model_label"])] = float(peak)
    return peaks


def sort_stage_rows(rows: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """Sort stage rows in network order."""
    return [dict(row) for row in sorted(rows, key=lambda row: stage_sort_key(str(row.get("role", ""))))]


def sort_module_rows(rows: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """Sort key-module rows by stage then name."""
    return [dict(row) for row in sorted(rows, key=lambda row: (stage_sort_key(infer_stage(str(row.get("name", "")))), str(row.get("name", ""))))]


def stage_sort_key(stage: str) -> int:
    """Return sort position for stage labels."""
    try:
        return STAGE_ORDER.index(str(stage))
    except ValueError:
        return len(STAGE_ORDER)


def model_sort_key(model_label: str) -> int:
    """Return stable sort position for model labels."""
    try:
        return list(REQUIRED_MODEL_LABELS).index(str(model_label))
    except ValueError:
        return len(REQUIRED_MODEL_LABELS)


def safe_ratio(numerator: float, denominator: float) -> float | None:
    """Return ``numerator / denominator`` unless denominator is zero."""
    if float(denominator) == 0.0:
        return None
    return float(numerator) / float(denominator)


def read_json(path: Path) -> dict[str, Any]:
    """Read a JSON object."""
    with path.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, dict):
        raise ValueError(f"Expected JSON object in {path}")
    return data


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    """Read JSONL rows."""
    rows: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            text = line.strip()
            if not text:
                continue
            value = json.loads(text)
            if not isinstance(value, dict):
                raise ValueError(f"Expected JSON object at {path}:{line_number}")
            rows.append(value)
    return rows


def require_directory(path: str | Path, description: str) -> Path:
    """Require an existing directory."""
    resolved = Path(path)
    if not resolved.is_dir():
        raise FileNotFoundError(f"Missing {description}: {resolved}")
    return resolved


def first_non_null(values: Iterable[Any]) -> Any:
    """Return the first non-None value from an iterable."""
    for value in values:
        if value is not None:
            return value
    return None


def fmt(value: Any) -> str:
    """Format optional numeric values for markdown tables."""
    if value is None:
        return "n/a"
    if isinstance(value, (int, float)):
        return f"{float(value):.4f}"
    return str(value)


if __name__ == "__main__":
    main()
