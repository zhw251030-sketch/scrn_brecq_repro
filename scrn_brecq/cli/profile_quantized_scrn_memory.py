"""Profile SCRN-BRECQ fake-quant inference memory for NE008."""

from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
from datetime import datetime
import hashlib
import json
from pathlib import Path
import re
import statistics
import subprocess
import time
from typing import Any, Iterable, Mapping, Sequence

import numpy as np
import torch

from scrn_brecq.cli.evaluate_quantized_scrn import require_file
from scrn_brecq.cli.evaluate_quantized_scrn_multi import load_eval_model, select_eval_device
from scrn_repro.data import degrade_patch, discover_patch_files
from scrn_repro.training import collect_environment, create_run_dir, write_json


DEFAULT_RUN_ROOT = "runs/scrn_brecq/activation_quantization/NE008_memory_profiling/profiles"
DEFAULT_RUN_NAME = "ne008b_fake_quant_memory_dryrun_gpu1"
DEFAULT_EVAL_DATASET_DIR = "data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478"
DEFAULT_TESTSET_ID = "paper5_energy_filtered_perpatch_absmax_478"
DEFAULT_MODEL_LABELS = "fp32,w4a32,w4a8,w4a4,ne007c,ne007i,ne007g"
DEFAULT_BATCH_SIZES = "1,8,16,32,64"
DEFAULT_SEED = 20260507
DEFAULT_SNR_SETTING_DB = 1.0
DEFAULT_MISSING_RATE = 0.18
DEFAULT_WARMUP_COUNT = 1
DEFAULT_REPEAT_COUNT = 3
REQUIRED_MODEL_LABELS = (
    "fp32",
    "w4a32",
    "w4a8",
    "w4a4",
    "ne007a",
    "ne007b",
    "ne007c",
    "ne007d",
    "ne007e",
    "ne007f",
    "ne007g",
    "ne007h",
    "ne007i",
)
BYTES_PER_MIB = 1024.0 * 1024.0


@dataclass(frozen=True)
class ModelProfileSpec:
    """One model path and final quantization state for memory profiling."""

    label: str
    checkpoint_path: str
    weight_quant: bool
    act_quant: bool
    description: str


def build_parser() -> argparse.ArgumentParser:
    """Build the NE008 memory profiling parser."""
    parser = argparse.ArgumentParser(description="Profile SCRN-BRECQ fake-quant inference memory.")
    parser.add_argument("--run-root", default=DEFAULT_RUN_ROOT)
    parser.add_argument("--run-name", default=DEFAULT_RUN_NAME)
    parser.add_argument("--eval-dataset-dir", default=DEFAULT_EVAL_DATASET_DIR)
    parser.add_argument("--testset-id", default=DEFAULT_TESTSET_ID)
    parser.add_argument("--model-labels", default=DEFAULT_MODEL_LABELS)
    parser.add_argument("--batch-sizes", default=DEFAULT_BATCH_SIZES)
    parser.add_argument("--warmup-count", type=int, default=DEFAULT_WARMUP_COUNT)
    parser.add_argument("--repeat-count", type=int, default=DEFAULT_REPEAT_COUNT)
    parser.add_argument("--device", choices=["auto", "cpu", "cuda"], default="cuda")
    parser.add_argument("--cuda-device-index", type=int, default=1)
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED)
    parser.add_argument("--snr-setting-db", type=float, default=DEFAULT_SNR_SETTING_DB)
    parser.add_argument("--missing-rate", type=float, default=DEFAULT_MISSING_RATE)
    return parser


def main() -> None:
    """Run fake-quant memory profiling and write structured NE008 artifacts."""
    args = build_parser().parse_args()
    model_labels = parse_model_labels(args.model_labels)
    batch_sizes = parse_positive_int_sequence(args.batch_sizes, option_name="--batch-sizes")
    validate_args(args)

    device = select_eval_device(args.device, args.cuda_device_index)
    if device.type == "cuda":
        torch.cuda.set_device(device)
    if device.type != "cuda":
        raise ValueError("NE008 memory profiling requires --device cuda for CUDA memory metrics.")

    eval_dataset_dir = require_directory(args.eval_dataset_dir, "eval dataset directory")
    inventory = default_model_inventory()
    selected_inventory = {label: inventory[label] for label in model_labels}
    selected_files = select_input_files(eval_dataset_dir, max(batch_sizes))

    run_dir = create_run_dir(args.run_root, run_name=args.run_name)
    (run_dir / "gpu_status_start.txt").write_text(capture_nvidia_smi(), encoding="utf-8")

    config = {
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "args": vars(args),
        "run_dir": str(run_dir),
        "device": str(device),
        "model_labels": model_labels,
        "batch_sizes": batch_sizes,
        "eval_dataset_dir": str(eval_dataset_dir),
        "selected_files": [str(path) for path in selected_files],
        "environment": collect_environment(),
        "fake_quant_boundary": (
            "UniformAffineQuantizer returns dequantized floating tensors; these measurements profile "
            "the current PyTorch implementation, not packed INT4/INT8 activation deployment."
        ),
    }
    write_json(run_dir / "config.json", config)
    write_json(run_dir / "model_inventory.json", {label: asdict(spec) for label, spec in selected_inventory.items()})

    stage_rows: list[dict[str, Any]] = []
    module_rows: list[dict[str, Any]] = []
    summary_rows: list[dict[str, Any]] = []

    for label in model_labels:
        spec = selected_inventory[label]
        summary_rows.extend(
            profile_model(
                spec,
                selected_files=selected_files,
                batch_sizes=batch_sizes,
                testset_id=str(args.testset_id),
                seed=int(args.seed),
                snr_setting_db=float(args.snr_setting_db),
                missing_rate=float(args.missing_rate),
                device=device,
                warmup_count=int(args.warmup_count),
                repeat_count=int(args.repeat_count),
                stage_rows=stage_rows,
                module_rows=module_rows,
            )
        )

    write_json(run_dir / "per_model_summary.json", {"rows": summary_rows})
    write_jsonl_rows(run_dir / "per_stage_memory.jsonl", stage_rows)
    write_jsonl_rows(run_dir / "per_module_memory.jsonl", module_rows)
    (run_dir / "gpu_status_end.txt").write_text(capture_nvidia_smi(), encoding="utf-8")
    write_summary(run_dir / "summary.md", run_dir=run_dir, summary_rows=summary_rows, stage_rows=stage_rows, module_rows=module_rows)

    ok_rows = [row for row in summary_rows if row["status"] == "ok"]
    print(
        f"models={len(model_labels)} batches={len(batch_sizes)} ok_rows={len(ok_rows)} "
        f"stage_rows={len(stage_rows)} module_rows={len(module_rows)} run_dir={run_dir}",
        flush=True,
    )


def default_model_inventory() -> dict[str, ModelProfileSpec]:
    """Return the fixed NE008 model inventory."""
    w4a32 = (
        "runs/scrn_brecq/quant/"
        "20260509_144941_normalized_w4a32_1024cali_w20000_single_gpu1/"
        "checkpoints/quantized_scrn_brecq.pth"
    )
    return {
        "fp32": ModelProfileSpec("fp32", w4a32, False, False, "FP32 path from the W4A32 QuantModel with quantization disabled."),
        "w4a32": ModelProfileSpec("w4a32", w4a32, True, False, "W4 weights with activation quantization disabled."),
        "w4a8": ModelProfileSpec(
            "w4a8",
            "runs/scrn_brecq/activation_quantization/"
            "NE000_0_normalized_w4a8_activation_reconstruction/quant/"
            "20260509_213701_normalized_w4a8_tensor_a5000_1024cali_single_gpu1/"
            "checkpoints/quantized_scrn_brecq.pth",
            True,
            True,
            "W4 weights with tensor-wise A8 activation fake quantization.",
        ),
        "w4a4": ModelProfileSpec(
            "w4a4",
            "runs/scrn_brecq/activation_quantization/"
            "NE000_2_normalized_w4a4_activation_reconstruction_probe/quant/"
            "20260509_232313_normalized_w4a4_tensor_a5000_1024cali_single_gpu1/"
            "checkpoints/quantized_scrn_brecq.pth",
            True,
            True,
            "W4 weights with tensor-wise A4 activation fake quantization.",
        ),
        "ne007a": ModelProfileSpec(
            "ne007a",
            "runs/scrn_brecq/activation_quantization/NE007_w4a4_mixed_precision/quant/"
            "20260514_161909_ne007a_w4a4_stage145_conv2d_a8_group4_a5000_1024cali_gpu1/"
            "checkpoints/quantized_scrn_brecq.pth",
            True,
            True,
            "NE007a W4A4 mixed precision stage1/4/5 Conv2d A8 anchor.",
        ),
        "ne007b": ModelProfileSpec(
            "ne007b",
            "runs/scrn_brecq/activation_quantization/NE007_w4a4_mixed_precision/quant/"
            "20260514_194239_ne007b_w4a4_stage145_g4_stage23_a8_group4_a5000_1024cali_gpu2/"
            "checkpoints/quantized_scrn_brecq.pth",
            True,
            True,
            "NE007b W4A4 mixed precision stage2/3 Conv2d A8 diagnostic.",
        ),
        "ne007c": ModelProfileSpec(
            "ne007c",
            "runs/scrn_brecq/activation_quantization/NE007_w4a4_mixed_precision/quant/"
            "20260514_194135_ne007c_w4a4_all_conv2d_except_head_a8_group4_a5000_1024cali_gpu3/"
            "checkpoints/quantized_scrn_brecq.pth",
            True,
            True,
            "NE007c W4A4 mixed precision quality anchor.",
        ),
        "ne007d": ModelProfileSpec(
            "ne007d",
            "runs/scrn_brecq/activation_quantization/NE007_w4a4_mixed_precision/quant/"
            "20260514_225859_ne007d_w4a4_stage1245_conv2d_a8_group4_a5000_1024cali_gpu1/"
            "checkpoints/quantized_scrn_brecq.pth",
            True,
            True,
            "NE007d W4A4 mixed precision stage1/2/4/5 Conv2d A8 candidate.",
        ),
        "ne007e": ModelProfileSpec(
            "ne007e",
            "runs/scrn_brecq/activation_quantization/NE007_w4a4_mixed_precision/quant/"
            "20260514_225901_ne007e_w4a4_stage1345_conv2d_a8_group4_a5000_1024cali_gpu2/"
            "checkpoints/quantized_scrn_brecq.pth",
            True,
            True,
            "NE007e W4A4 mixed precision stage1/3/4/5 Conv2d A8 diagnostic.",
        ),
        "ne007f": ModelProfileSpec(
            "ne007f",
            "runs/scrn_brecq/activation_quantization/NE007_w4a4_mixed_precision/quant/"
            "20260515_153457_ne007f_w4a4_ne007d_stage3_conv_branch_a8_group4_a5000_1024cali_rerun1_gpu1/"
            "checkpoints/quantized_scrn_brecq.pth",
            True,
            True,
            "NE007f W4A4 mixed precision NE007d plus stage3 conv branch A8.",
        ),
        "ne007i": ModelProfileSpec(
            "ne007i",
            "runs/scrn_brecq/activation_quantization/NE007_w4a4_mixed_precision/quant/"
            "20260515_182300_ne007i_w4a4_ne007d_stage3_conv_branch_split_merge_a8_group4_a5000_1024cali_gpu1/"
            "checkpoints/quantized_scrn_brecq.pth",
            True,
            True,
            "NE007i W4A4 mixed precision quality-complexity candidate.",
        ),
        "ne007g": ModelProfileSpec(
            "ne007g",
            "runs/scrn_brecq/activation_quantization/NE007_w4a4_mixed_precision/quant/"
            "20260515_153457_ne007g_w4a4_ne007d_stage3_split_merge_a8_group4_a5000_1024cali_rerun1_gpu3/"
            "checkpoints/quantized_scrn_brecq.pth",
            True,
            True,
            "NE007g W4A4 mixed precision compact-efficiency candidate.",
        ),
        "ne007h": ModelProfileSpec(
            "ne007h",
            "runs/scrn_brecq/activation_quantization/NE007_w4a4_mixed_precision/quant/"
            "20260515_153457_ne007h_w4a4_ne007d_stage3_stage_output_a8_group4_a5000_1024cali_rerun1_gpu0/"
            "checkpoints/quantized_scrn_brecq.pth",
            True,
            True,
            "NE007h W4A4 mixed precision NE007d plus stage3 stage-output A8.",
        ),
    }


def parse_positive_int_sequence(text: str, *, option_name: str) -> list[int]:
    """Parse a comma-separated positive integer sequence."""
    parts = [part.strip() for part in str(text).split(",") if part.strip()]
    if not parts:
        raise ValueError(f"{option_name} must contain at least one value")
    values: list[int] = []
    for part in parts:
        try:
            value = int(part)
        except ValueError as exc:
            raise ValueError(f"{option_name} values must be integers: {text}") from exc
        if value <= 0:
            raise ValueError(f"{option_name} values must be positive: {text}")
        values.append(value)
    return values


def parse_model_labels(text: str) -> list[str]:
    """Parse and validate requested model labels."""
    labels = [part.strip() for part in str(text).split(",") if part.strip()]
    if not labels:
        raise ValueError("--model-labels must contain at least one label")
    unsupported = sorted(set(labels) - set(REQUIRED_MODEL_LABELS))
    if unsupported:
        raise ValueError(f"Unsupported model label: {unsupported[0]}")
    return labels


def validate_args(args: argparse.Namespace) -> None:
    """Validate scalar CLI arguments."""
    if int(args.warmup_count) < 0:
        raise ValueError("--warmup-count must be non-negative")
    if int(args.repeat_count) <= 0:
        raise ValueError("--repeat-count must be positive")
    if not 0.0 <= float(args.missing_rate) < 1.0:
        raise ValueError("--missing-rate must be in [0, 1)")


def profile_model(
    spec: ModelProfileSpec,
    *,
    selected_files: Sequence[Path],
    batch_sizes: Sequence[int],
    testset_id: str,
    seed: int,
    snr_setting_db: float,
    missing_rate: float,
    device: torch.device,
    warmup_count: int,
    repeat_count: int,
    stage_rows: list[dict[str, Any]],
    module_rows: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    """Profile one model over all requested batch sizes."""
    checkpoint_path = require_file(spec.checkpoint_path, f"{spec.label} checkpoint")
    clear_cuda_memory(device)
    bundle = load_eval_model(checkpoint_path, device)
    model = bundle["model"]
    model.eval()
    if spec.act_quant:
        model.disable_network_output_quantization()
    model.set_quant_state(spec.weight_quant, spec.act_quant)
    after_model_load = cuda_memory_snapshot(device)

    rows: list[dict[str, Any]] = []
    try:
        for batch_size in batch_sizes:
            try:
                input_tensor = build_degraded_input_batch(
                    selected_files[: int(batch_size)],
                    testset_id=testset_id,
                    seed=seed,
                    snr_setting_db=snr_setting_db,
                    missing_rate=missing_rate,
                    device=device,
                )
                after_input = cuda_memory_snapshot(device)

                hook_state = {
                    "record": False,
                    "model_label": spec.label,
                    "batch_size": int(batch_size),
                    "repeat_index": -1,
                    "device": device,
                }
                handles = register_profile_hooks(model, hook_state, stage_rows, module_rows)
                try:
                    with torch.no_grad():
                        for _ in range(int(warmup_count)):
                            model(input_tensor)
                            synchronize_if_needed(device)
                    after_warmup = cuda_memory_snapshot(device)
                    reset_peak_memory(device)
                    inference_seconds: list[float] = []
                    hook_state["record"] = True
                    with torch.no_grad():
                        for repeat_index in range(int(repeat_count)):
                            hook_state["repeat_index"] = repeat_index
                            synchronize_if_needed(device)
                            start = time.time()
                            model(input_tensor)
                            synchronize_if_needed(device)
                            inference_seconds.append(time.time() - start)
                    peak = cuda_memory_snapshot(device)
                    rows.append(
                        build_model_summary_row(
                            model_label=spec.label,
                            batch_size=int(batch_size),
                            status="ok",
                            after_model_load=after_model_load,
                            after_input=after_input,
                            after_warmup=after_warmup,
                            forward_peak_allocated_mib=peak["max_allocated_mib"],
                            forward_peak_reserved_mib=peak["max_reserved_mib"],
                            inference_seconds=inference_seconds,
                            warmup_count=int(warmup_count),
                            repeat_count=int(repeat_count),
                            error=None,
                        )
                    )
                finally:
                    for handle in handles:
                        handle.remove()
                    del input_tensor
                    clear_cuda_memory(device)
            except RuntimeError as exc:
                rows.append(
                    build_model_summary_row(
                        model_label=spec.label,
                        batch_size=int(batch_size),
                        status="error",
                        after_model_load=after_model_load,
                        after_input={"allocated_mib": None, "reserved_mib": None},
                        after_warmup={"allocated_mib": None, "reserved_mib": None},
                        forward_peak_allocated_mib=None,
                        forward_peak_reserved_mib=None,
                        inference_seconds=[],
                        warmup_count=int(warmup_count),
                        repeat_count=int(repeat_count),
                        error=str(exc),
                    )
                )
                clear_cuda_memory(device)
    finally:
        del model
        del bundle
        clear_cuda_memory(device)
    return rows


def build_degraded_input_batch(
    files: Sequence[Path],
    *,
    testset_id: str,
    seed: int,
    snr_setting_db: float,
    missing_rate: float,
    device: torch.device,
) -> torch.Tensor:
    """Build one deterministic degraded input batch."""
    degraded_items: list[np.ndarray] = []
    for local_index, path in enumerate(files):
        clean = np.load(path).astype(np.float32, copy=False)
        rng = np.random.default_rng(stable_profile_seed(seed, testset_id, path.name, local_index))
        degraded, _, _ = degrade_patch(clean, missing_rate=missing_rate, snr_db=snr_setting_db, rng=rng)
        degraded_items.append(degraded)
    batch = np.stack(degraded_items, axis=0)
    return torch.from_numpy(batch[:, None, :, :]).float().to(device)


def stable_profile_seed(seed: int, testset_id: str, patch_file: str, index: int) -> int:
    """Return a deterministic seed for one profiling patch."""
    payload = f"{seed}:{testset_id}:{patch_file}:{index}".encode("utf-8")
    digest = hashlib.sha256(payload).digest()
    return int.from_bytes(digest[:8], byteorder="little", signed=False)


def select_input_files(dataset_dir: Path, max_batch_size: int) -> list[Path]:
    """Select the deterministic clean patches needed for the largest batch."""
    files = sorted(discover_patch_files(dataset_dir))
    if int(max_batch_size) > len(files):
        raise ValueError(f"Requested batch size {max_batch_size}, but only {len(files)} patches are available.")
    return files[: int(max_batch_size)]


def classify_profile_module(name: str) -> tuple[str, str] | None:
    """Classify model module names into stage or key-module profiling groups."""
    stage_names = {
        "model.head": "head",
        "model.stage1": "stage1",
        "model.stage2": "stage2",
        "model.stage3": "stage3",
        "model.stage4": "stage4",
        "model.stage5": "stage5",
        "model.tail": "tail",
    }
    if name in stage_names:
        return "stage", stage_names[name]
    if name.endswith(".split_proj"):
        return "module", "split_proj"
    if name.endswith(".merge_proj"):
        return "module", "merge_proj"
    match = re.search(r"\.conv_branch\.(0|3|6)$", name)
    if match:
        return "module", f"conv_branch.{match.group(1)}"
    if re.fullmatch(r"model\.stage[1-5]\.1", name):
        return "module", "stage_output_conv"
    if name.endswith(".attn.qkv"):
        return "module", "attention_qkv"
    if name.endswith(".attn.proj"):
        return "module", "attention_proj"
    if name.endswith(".mlp.0"):
        return "module", "mlp_fc1"
    if name.endswith(".mlp.2"):
        return "module", "mlp_fc2"
    return None


def register_profile_hooks(
    model: torch.nn.Module,
    hook_state: dict[str, Any],
    stage_rows: list[dict[str, Any]],
    module_rows: list[dict[str, Any]],
) -> list[torch.utils.hooks.RemovableHandle]:
    """Register pre/post forward hooks for stage and key-module memory rows."""
    handles: list[torch.utils.hooks.RemovableHandle] = []
    pre_snapshots: dict[str, dict[str, Any]] = {}
    for name, module in model.named_modules():
        classification = classify_profile_module(name)
        if classification is None:
            continue
        kind, role = classification
        target_rows = stage_rows if kind == "stage" else module_rows
        handles.append(module.register_forward_pre_hook(make_pre_hook(name, pre_snapshots, hook_state)))
        handles.append(module.register_forward_hook(make_post_hook(name, role, kind, pre_snapshots, hook_state, target_rows)))
    return handles


def make_pre_hook(name: str, pre_snapshots: dict[str, dict[str, Any]], hook_state: Mapping[str, Any]):
    """Build a forward pre-hook that records entering memory."""
    def hook(_module: torch.nn.Module, inputs: tuple[Any, ...]) -> None:
        if not bool(hook_state["record"]):
            return
        pre_snapshots[name] = {
            "memory": cuda_memory_snapshot(hook_state["device"]),
            "input_shape": shape_of_first_tensor(inputs),
        }

    return hook


def make_post_hook(
    name: str,
    role: str,
    kind: str,
    pre_snapshots: dict[str, dict[str, Any]],
    hook_state: Mapping[str, Any],
    rows: list[dict[str, Any]],
):
    """Build a forward hook that records exiting memory and output shape."""
    def hook(_module: torch.nn.Module, _inputs: tuple[Any, ...], output: Any) -> None:
        if not bool(hook_state["record"]):
            return
        tensor = first_tensor(output)
        estimate = estimate_tensor_storage_bytes(tensor) if tensor is not None else {}
        pre = pre_snapshots.pop(name, {"memory": {}, "input_shape": None})
        post = cuda_memory_snapshot(hook_state["device"])
        rows.append(
            {
                "model_label": hook_state["model_label"],
                "batch_size": int(hook_state["batch_size"]),
                "repeat_index": int(hook_state["repeat_index"]),
                "kind": kind,
                "name": name,
                "role": role,
                "input_shape": pre.get("input_shape"),
                "output_shape": list(tensor.shape) if tensor is not None else None,
                "output_dtype": str(tensor.dtype) if tensor is not None else None,
                **prefixed_memory("entering", pre.get("memory", {})),
                **prefixed_memory("exiting", post),
                "current_peak_allocated_mib": post["max_allocated_mib"],
                "current_peak_reserved_mib": post["max_reserved_mib"],
                **estimate,
            }
        )

    return hook


def estimate_tensor_storage_bytes(tensor: torch.Tensor) -> dict[str, int]:
    """Estimate theoretical FP32, A8, and A4 storage bytes for a tensor."""
    numel = int(tensor.numel())
    return {
        "numel": numel,
        "fp32_bytes": numel * 4,
        "a8_bytes": numel,
        "a4_bytes": (numel + 1) // 2,
    }


def first_tensor(value: Any) -> torch.Tensor | None:
    """Return the first tensor from a nested hook value."""
    if isinstance(value, torch.Tensor):
        return value
    if isinstance(value, (tuple, list)):
        for item in value:
            tensor = first_tensor(item)
            if tensor is not None:
                return tensor
    if isinstance(value, Mapping):
        for item in value.values():
            tensor = first_tensor(item)
            if tensor is not None:
                return tensor
    return None


def shape_of_first_tensor(value: Any) -> list[int] | None:
    """Return the first tensor shape from a nested hook value."""
    tensor = first_tensor(value)
    return list(tensor.shape) if tensor is not None else None


def build_model_summary_row(
    *,
    model_label: str,
    batch_size: int,
    status: str,
    after_model_load: Mapping[str, float | None],
    after_input: Mapping[str, float | None],
    after_warmup: Mapping[str, float | None],
    forward_peak_allocated_mib: float | None,
    forward_peak_reserved_mib: float | None,
    inference_seconds: Sequence[float],
    warmup_count: int,
    repeat_count: int,
    error: str | None,
) -> dict[str, Any]:
    """Build one per-model memory summary row."""
    after_input_allocated = after_input.get("allocated_mib")
    mean_seconds = statistics.mean(inference_seconds) if inference_seconds else None
    std_seconds = statistics.pstdev(inference_seconds) if len(inference_seconds) > 1 else 0.0 if inference_seconds else None
    return {
        "model_label": model_label,
        "batch_size": int(batch_size),
        "status": status,
        "after_model_load_allocated_mib": after_model_load.get("allocated_mib"),
        "after_model_load_reserved_mib": after_model_load.get("reserved_mib"),
        "after_input_allocated_mib": after_input_allocated,
        "after_input_reserved_mib": after_input.get("reserved_mib"),
        "after_warmup_allocated_mib": after_warmup.get("allocated_mib"),
        "after_warmup_reserved_mib": after_warmup.get("reserved_mib"),
        "forward_peak_allocated_mib": forward_peak_allocated_mib,
        "forward_peak_reserved_mib": forward_peak_reserved_mib,
        "forward_peak_allocated_delta_mib": None
        if forward_peak_allocated_mib is None or after_input_allocated is None
        else float(forward_peak_allocated_mib) - float(after_input_allocated),
        "forward_peak_reserved_delta_mib": None
        if forward_peak_reserved_mib is None or after_input.get("reserved_mib") is None
        else float(forward_peak_reserved_mib) - float(after_input["reserved_mib"]),
        "inference_seconds_mean": mean_seconds,
        "inference_seconds_std": std_seconds,
        "inference_seconds": [float(value) for value in inference_seconds],
        "warmup_count": int(warmup_count),
        "repeat_count": int(repeat_count),
        "error": error,
    }


def cuda_memory_snapshot(device: torch.device) -> dict[str, float]:
    """Return CUDA memory stats in MiB."""
    synchronize_if_needed(device)
    return {
        "allocated_mib": torch.cuda.memory_allocated(device) / BYTES_PER_MIB,
        "reserved_mib": torch.cuda.memory_reserved(device) / BYTES_PER_MIB,
        "max_allocated_mib": torch.cuda.max_memory_allocated(device) / BYTES_PER_MIB,
        "max_reserved_mib": torch.cuda.max_memory_reserved(device) / BYTES_PER_MIB,
    }


def prefixed_memory(prefix: str, snapshot: Mapping[str, Any]) -> dict[str, Any]:
    """Prefix memory snapshot keys for JSON rows."""
    return {f"{prefix}_{key}": value for key, value in snapshot.items()}


def reset_peak_memory(device: torch.device) -> None:
    """Reset CUDA peak counters after synchronization."""
    synchronize_if_needed(device)
    torch.cuda.reset_peak_memory_stats(device)


def clear_cuda_memory(device: torch.device) -> None:
    """Synchronize and clear cached CUDA allocator memory."""
    synchronize_if_needed(device)
    torch.cuda.empty_cache()
    torch.cuda.reset_peak_memory_stats(device)


def synchronize_if_needed(device: torch.device) -> None:
    """Synchronize CUDA work for stable memory/timing measurements."""
    if device.type == "cuda":
        torch.cuda.synchronize(device)


def capture_nvidia_smi() -> str:
    """Capture nvidia-smi output for run provenance."""
    try:
        result = subprocess.run(["nvidia-smi"], check=False, capture_output=True, text=True)
    except Exception as exc:
        return f"nvidia-smi failed: {exc}\n"
    return result.stdout if result.stdout else result.stderr


def require_directory(path: str | Path, description: str) -> Path:
    """Return an existing directory path."""
    candidate = Path(path)
    if not candidate.is_dir():
        raise FileNotFoundError(f"{description} does not exist: {candidate}")
    return candidate


def write_jsonl_rows(path: str | Path, rows: Iterable[Mapping[str, Any]]) -> None:
    """Write JSONL rows."""
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")


def write_summary(
    path: str | Path,
    *,
    run_dir: Path,
    summary_rows: Sequence[Mapping[str, Any]],
    stage_rows: Sequence[Mapping[str, Any]],
    module_rows: Sequence[Mapping[str, Any]],
) -> None:
    """Write a compact Markdown profiling summary."""
    lines = [
        "# NE008 Fake-Quant Memory Profile",
        "",
        "## Run",
        "",
        f"- run_dir: `{run_dir}`",
        f"- summary_rows: `{len(summary_rows)}`",
        f"- stage_rows: `{len(stage_rows)}`",
        f"- module_rows: `{len(module_rows)}`",
        "",
        "## Model Summary",
        "",
        "| model | batch | status | peak allocated MiB | peak reserved MiB | mean seconds |",
        "|---|---:|---|---:|---:|---:|",
    ]
    for row in summary_rows:
        lines.append(
            "| {model} | {batch} | {status} | {alloc} | {reserved} | {seconds} |".format(
                model=row["model_label"],
                batch=row["batch_size"],
                status=row["status"],
                alloc=_format_optional_float(row.get("forward_peak_allocated_mib")),
                reserved=_format_optional_float(row.get("forward_peak_reserved_mib")),
                seconds=_format_optional_float(row.get("inference_seconds_mean")),
            )
        )
    append_stage_summary(lines, stage_rows)
    append_module_peak_summary(lines, module_rows)
    lines.extend(
        [
            "",
            "## Boundary",
            "",
            "- These values profile the current PyTorch fake-quant implementation.",
            "- Activation quantizer outputs remain dequantized floating tensors; do not interpret this as packed INT4/INT8 deployment memory.",
            "",
        ]
    )
    Path(path).write_text("\n".join(lines), encoding="utf-8")


def append_stage_summary(lines: list[str], stage_rows: Sequence[Mapping[str, Any]]) -> None:
    """Append one peak row per model/batch/stage to the Markdown summary."""
    selected_rows = select_peak_rows(first_repeat_rows(stage_rows), key_fields=("model_label", "batch_size", "role"))
    if not selected_rows:
        return
    lines.extend(
        [
            "",
            "## Stage Summary",
            "",
            "| model | batch | stage | entering allocated MiB | exiting allocated MiB | peak allocated MiB | output FP32 MiB | output A8 MiB | output A4 MiB |",
            "|---|---:|---|---:|---:|---:|---:|---:|---:|",
        ]
    )
    for row in sorted(selected_rows, key=stage_sort_key):
        lines.append(
            "| {model} | {batch} | {stage} | {entering} | {exiting} | {peak} | {fp32} | {a8} | {a4} |".format(
                model=row["model_label"],
                batch=row["batch_size"],
                stage=row["role"],
                entering=_format_optional_float(row.get("entering_allocated_mib")),
                exiting=_format_optional_float(row.get("exiting_allocated_mib")),
                peak=_format_optional_float(row.get("current_peak_allocated_mib")),
                fp32=_format_bytes_as_mib(row.get("fp32_bytes")),
                a8=_format_bytes_as_mib(row.get("a8_bytes")),
                a4=_format_bytes_as_mib(row.get("a4_bytes")),
            )
        )


def append_module_peak_summary(lines: list[str], module_rows: Sequence[Mapping[str, Any]], *, max_rows: int = 12) -> None:
    """Append the highest key-module peak rows to the Markdown summary."""
    selected_rows = select_peak_rows(
        first_repeat_rows(module_rows),
        key_fields=("model_label", "batch_size", "name", "role"),
    )
    if not selected_rows:
        return
    top_rows = sorted(
        selected_rows,
        key=lambda row: float(row.get("current_peak_allocated_mib") or -1.0),
        reverse=True,
    )[:max_rows]
    lines.extend(
        [
            "",
            "## Key Module Peak Summary",
            "",
            "| model | batch | stage | role | peak allocated MiB | output FP32 MiB | output A8 MiB | output A4 MiB |",
            "|---|---:|---|---|---:|---:|---:|---:|",
        ]
    )
    for row in top_rows:
        lines.append(
            "| {model} | {batch} | {stage} | {role} | {peak} | {fp32} | {a8} | {a4} |".format(
                model=row["model_label"],
                batch=row["batch_size"],
                stage=stage_from_module_name(str(row.get("name", ""))),
                role=row["role"],
                peak=_format_optional_float(row.get("current_peak_allocated_mib")),
                fp32=_format_bytes_as_mib(row.get("fp32_bytes")),
                a8=_format_bytes_as_mib(row.get("a8_bytes")),
                a4=_format_bytes_as_mib(row.get("a4_bytes")),
            )
        )


def select_peak_rows(rows: Sequence[Mapping[str, Any]], *, key_fields: Sequence[str]) -> list[Mapping[str, Any]]:
    """Select the max-allocated row per key."""
    selected: dict[tuple[Any, ...], Mapping[str, Any]] = {}
    for row in rows:
        key = tuple(row.get(field) for field in key_fields)
        current_peak = float(row.get("current_peak_allocated_mib") or -1.0)
        previous_peak = float(selected.get(key, {}).get("current_peak_allocated_mib") or -1.0)
        if key not in selected or current_peak > previous_peak:
            selected[key] = row
    return list(selected.values())


def first_repeat_rows(rows: Sequence[Mapping[str, Any]]) -> list[Mapping[str, Any]]:
    """Return rows from the first recorded repeat for readable per-forward summaries."""
    repeat_indices = [int(row["repeat_index"]) for row in rows if row.get("repeat_index") is not None]
    if not repeat_indices:
        return list(rows)
    first_repeat = min(repeat_indices)
    return [row for row in rows if int(row.get("repeat_index", first_repeat)) == first_repeat]


def stage_sort_key(row: Mapping[str, Any]) -> tuple[str, int, int]:
    """Sort stage summary rows in model/batch/network order."""
    stage_order = {"head": 0, "stage1": 1, "stage2": 2, "stage3": 3, "stage4": 4, "stage5": 5, "tail": 6}
    return str(row.get("model_label", "")), int(row.get("batch_size", 0)), stage_order.get(str(row.get("role")), 99)


def stage_from_module_name(name: str) -> str:
    """Return the SCRN stage label embedded in a module name."""
    match = re.search(r"model\.(stage[1-5])\.", name)
    return match.group(1) if match else "n/a"


def _format_optional_float(value: Any) -> str:
    if value is None:
        return "n/a"
    return f"{float(value):.4f}"


def _format_bytes_as_mib(value: Any) -> str:
    if value is None:
        return "n/a"
    return f"{float(value) / BYTES_PER_MIB:.4f}"


if __name__ == "__main__":
    main()
