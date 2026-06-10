#!/usr/bin/env python3
"""重新评估论文表格所需的固定退化测试指标。"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import datetime
import json
from pathlib import Path
import shutil
import sys
import time
from typing import Any, Mapping, Sequence

import torch

REPO_ROOT_FOR_IMPORTS = Path(__file__).resolve().parents[1]
if str(REPO_ROOT_FOR_IMPORTS) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT_FOR_IMPORTS))

from scrn_brecq.cli.evaluate_quantized_scrn_grid import (
    aggregate_rows as aggregate_quant_rows,
    build_degradation_conditions as build_quant_conditions,
    evaluate_files as evaluate_quant_files,
    load_manifest_source_map as load_quant_manifest_source_map,
    select_eval_files,
    write_jsonl_rows as write_quant_jsonl_rows,
)
from scrn_brecq.utils.eval_helpers import load_eval_model
from scrn_repro.cli.evaluate_scrn_multi import (
    aggregate_rows as aggregate_fp32_rows,
    build_degradation_conditions as build_fp32_conditions,
    evaluate_model_on_testset,
    load_manifest_source_map as load_fp32_manifest_source_map,
    load_scrn_model,
    write_jsonl_rows as write_fp32_jsonl_rows,
)
from scrn_repro.data import discover_patch_files
from scrn_repro.training import collect_environment, write_json


DATASET_ID = "paper5_energy_filtered_perpatch_absmax_478"
DEFAULT_TESTSET_DIR = Path("bundles/data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478")
DEFAULT_OUTPUT_ROOT = Path("results/already/evidence/full_jsonl")
DEFAULT_RUN_MANIFEST = Path("results/already/evidence/table_reproduction_manifest.json")
DEFAULT_SEED = 20260507
DEFAULT_BATCH_SIZE = 64
DEFAULT_SNR_SETTINGS = (-2.0, -1.0, 1.0, 5.0, 10.0)
DEFAULT_MISSING_RATES = (0.02, 0.08, 0.18, 0.28, 0.38)
EXPECTED_PATCH_COUNT = 478


@dataclass(frozen=True)
class EvalSpec:
    object_id: str
    relative_dir: Path
    kind: str
    checkpoint: Path
    pre_checkpoint: Path | None = None


EVAL_SPECS: tuple[EvalSpec, ...] = (
    EvalSpec("fp32", Path("fp32"), "fp32", Path("bundles/checkpoints/fp32/best.pth")),
    EvalSpec("w4a32", Path("w4a32"), "quant", Path("bundles/checkpoints/quantized/w4a32/final.pth"), Path("bundles/checkpoints/quantized/w4a32/pre_recon.pth")),
    EvalSpec("w4a8-original", Path("activation_baseline/w4a8-original"), "quant", Path("bundles/checkpoints/quantized/activation_baseline/w4a8-original/final.pth"), Path("bundles/checkpoints/quantized/activation_baseline/w4a8-original/pre_act_recon.pth")),
    EvalSpec("w4a4-original", Path("activation_baseline/w4a4-original"), "quant", Path("bundles/checkpoints/quantized/activation_baseline/w4a4-original/final.pth"), Path("bundles/checkpoints/quantized/activation_baseline/w4a4-original/pre_act_recon.pth")),
    EvalSpec("ne006r-rerun2", Path("activation_granularity/ne006r-rerun2"), "quant", Path("bundles/checkpoints/quantized/activation_granularity/ne006r-rerun2/final.pth"), Path("bundles/checkpoints/quantized/activation_granularity/ne006r-rerun2/pre_act_recon.pth")),
    EvalSpec("ne007a-original", Path("mixed_precision/ne007a-original"), "quant", Path("bundles/checkpoints/quantized/mixed_precision/ne007a-original/final.pth"), Path("bundles/checkpoints/quantized/mixed_precision/ne007a-original/pre_act_recon.pth")),
    EvalSpec("ne007b-original", Path("mixed_precision/ne007b-original"), "quant", Path("bundles/checkpoints/quantized/mixed_precision/ne007b-original/final.pth"), Path("bundles/checkpoints/quantized/mixed_precision/ne007b-original/pre_act_recon.pth")),
    EvalSpec("ne007c-original", Path("mixed_precision/ne007c-original"), "quant", Path("bundles/checkpoints/quantized/mixed_precision/ne007c-original/final.pth"), Path("bundles/checkpoints/quantized/mixed_precision/ne007c-original/pre_act_recon.pth")),
    EvalSpec("ne006r-fixed", Path("ne009/ne006r-fixed"), "quant", Path("bundles/checkpoints/quantized/ne009/ne006r-fixed/quantized_scrn_brecq.pth"), Path("bundles/checkpoints/quantized/ne009/ne006r-fixed/quantized_scrn_brecq_pre_act_recon.pth")),
    EvalSpec("budget-500", Path("ne009/budget-500"), "quant", Path("bundles/checkpoints/quantized/ne009/budget-500/quantized_scrn_brecq.pth"), Path("bundles/checkpoints/quantized/ne009/budget-500/quantized_scrn_brecq_pre_act_recon.pth")),
    EvalSpec("ne007a-fixed", Path("ne009/ne007a-fixed"), "quant", Path("bundles/checkpoints/quantized/ne009/ne007a-fixed/quantized_scrn_brecq.pth"), Path("bundles/checkpoints/quantized/ne009/ne007a-fixed/quantized_scrn_brecq_pre_act_recon.pth")),
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--testset-dir", type=Path, default=DEFAULT_TESTSET_DIR)
    parser.add_argument("--output-root", type=Path, default=DEFAULT_OUTPUT_ROOT)
    parser.add_argument("--manifest-json", type=Path, default=DEFAULT_RUN_MANIFEST)
    parser.add_argument("--objects", nargs="+", default=["all"], help="要评估的对象 ID；默认 all。")
    parser.add_argument("--device", choices=["cpu", "cuda"], default="cuda")
    parser.add_argument("--cuda-device-index", type=int, default=0)
    parser.add_argument("--batch-size", type=int, default=DEFAULT_BATCH_SIZE)
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED)
    parser.add_argument("--overwrite", action="store_true", help="覆盖已有对象输出目录。")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    repo_root = args.repo_root.resolve()
    testset_dir = resolve_repo_path(repo_root, args.testset_dir)
    output_root = resolve_repo_path(repo_root, args.output_root)
    manifest_json = resolve_repo_path(repo_root, args.manifest_json)
    specs = select_specs(args.objects)
    validate_inputs(repo_root, testset_dir, specs)
    device = select_device(args.device, args.cuda_device_index)
    conditions = build_fp32_conditions(DEFAULT_SNR_SETTINGS, DEFAULT_MISSING_RATES)
    quant_conditions = build_quant_conditions(DEFAULT_SNR_SETTINGS, DEFAULT_MISSING_RATES)

    output_root.mkdir(parents=True, exist_ok=True)
    manifest_rows = []
    started_at = datetime.now().isoformat(timespec="seconds")
    start_time = time.time()
    for spec in specs:
        object_start = time.time()
        target_dir = output_root / spec.relative_dir
        if target_dir.exists():
            if not args.overwrite:
                raise FileExistsError(f"输出目录已存在，请使用 --overwrite 覆盖: {target_dir}")
            shutil.rmtree(target_dir)
        target_dir.mkdir(parents=True, exist_ok=False)

        if spec.kind == "fp32":
            metrics = evaluate_fp32_object(
                spec,
                repo_root=repo_root,
                testset_dir=testset_dir,
                target_dir=target_dir,
                conditions=conditions,
                seed=int(args.seed),
                batch_size=int(args.batch_size),
                device=device,
            )
        else:
            metrics = evaluate_quant_object(
                spec,
                repo_root=repo_root,
                testset_dir=testset_dir,
                target_dir=target_dir,
                conditions=quant_conditions,
                seed=int(args.seed),
                batch_size=int(args.batch_size),
                device=device,
            )
        elapsed = time.time() - object_start
        manifest_rows.append(
            {
                "object_id": spec.object_id,
                "relative_dir": str(spec.relative_dir),
                "kind": spec.kind,
                "checkpoint": str(spec.checkpoint),
                "pre_checkpoint": str(spec.pre_checkpoint) if spec.pre_checkpoint else None,
                "metrics": str((target_dir / "metrics.json").relative_to(repo_root)),
                "per_sample_metrics": str((target_dir / "per_sample_metrics.jsonl").relative_to(repo_root)),
                "sample_count": metrics["sample_count"],
                "condition_count": metrics["condition_count"],
                "elapsed_seconds": elapsed,
            }
        )
        print(
            f"object={spec.object_id} rows={metrics['sample_count']} "
            f"conditions={metrics['condition_count']} output={target_dir.relative_to(repo_root)} "
            f"seconds={elapsed:.2f}",
            flush=True,
        )
        if device.type == "cuda":
            torch.cuda.empty_cache()

    write_json(
        manifest_json,
        {
            "created_at": started_at,
            "elapsed_seconds": time.time() - start_time,
            "dataset": DATASET_ID,
            "testset_dir": str(testset_dir.relative_to(repo_root)),
            "output_root": str(output_root.relative_to(repo_root)),
            "seed": int(args.seed),
            "batch_size": int(args.batch_size),
            "snr_settings": list(DEFAULT_SNR_SETTINGS),
            "missing_rates": list(DEFAULT_MISSING_RATES),
            "environment": collect_environment(),
            "objects": manifest_rows,
        },
    )
    return 0


def evaluate_fp32_object(
    spec: EvalSpec,
    *,
    repo_root: Path,
    testset_dir: Path,
    target_dir: Path,
    conditions: Sequence[Any],
    seed: int,
    batch_size: int,
    device: torch.device,
) -> dict[str, Any]:
    source_map, manifest_warnings = load_fp32_manifest_source_map(testset_dir)
    model = load_scrn_model(repo_root / spec.checkpoint, device)
    rows = evaluate_model_on_testset(
        model,
        model_id=spec.object_id,
        testset_id=DATASET_ID,
        dataset_dir=testset_dir,
        source_map=source_map,
        conditions=conditions,
        seed=seed,
        batch_size=batch_size,
        device=device,
        input_metric_cache={},
    )
    write_fp32_jsonl_rows(target_dir / "per_sample_metrics.jsonl", rows)
    metrics = {
        "sample_count": len(rows),
        "condition_count": len(conditions),
        "groups": aggregate_fp32_rows(rows),
    }
    write_json(target_dir / "metrics.json", metrics)
    write_object_config(target_dir, spec, repo_root=repo_root, testset_dir=testset_dir, manifest_warnings=manifest_warnings)
    write_object_summary(target_dir / "summary.md", spec, metrics)
    del model
    return metrics


def evaluate_quant_object(
    spec: EvalSpec,
    *,
    repo_root: Path,
    testset_dir: Path,
    target_dir: Path,
    conditions: Sequence[Any],
    seed: int,
    batch_size: int,
    device: torch.device,
) -> dict[str, Any]:
    source_map, manifest_warnings = load_quant_manifest_source_map(testset_dir)
    all_files = discover_patch_files(testset_dir)
    selected_files = select_eval_files(all_files, num_samples=None, seed=seed)
    post_bundle = load_eval_model(repo_root / spec.checkpoint, device)
    pre_bundle = load_eval_model(repo_root / spec.pre_checkpoint, device) if spec.pre_checkpoint else None
    rows, timing = evaluate_quant_files(
        post_bundle["model"],
        selected_files,
        testset_id=DATASET_ID,
        source_map=source_map,
        conditions=conditions,
        seed=seed,
        batch_size=batch_size,
        device=device,
        weight_quant=bool(post_bundle["weight_quant"]),
        act_quant=bool(post_bundle["act_quant"]),
        pre_recon_model=pre_bundle["model"] if pre_bundle else None,
        pre_recon_weight_quant=bool(pre_bundle["weight_quant"]) if pre_bundle else False,
        pre_recon_act_quant=bool(pre_bundle["act_quant"]) if pre_bundle else False,
    )
    write_quant_jsonl_rows(target_dir / "per_sample_metrics.jsonl", rows)
    metrics = {
        "sample_count": len(rows),
        "patch_count": len(selected_files),
        "dataset_file_count": len(all_files),
        "condition_count": len(conditions),
        "batch_size": batch_size,
        "seed": seed,
        "groups": aggregate_quant_rows(rows),
        "timing": timing,
    }
    write_json(target_dir / "metrics.json", metrics)
    write_object_config(target_dir, spec, repo_root=repo_root, testset_dir=testset_dir, manifest_warnings=manifest_warnings)
    write_object_summary(target_dir / "summary.md", spec, metrics)
    del post_bundle
    del pre_bundle
    return metrics


def write_object_config(
    target_dir: Path,
    spec: EvalSpec,
    *,
    repo_root: Path,
    testset_dir: Path,
    manifest_warnings: Sequence[str],
) -> None:
    write_json(
        target_dir / "config.json",
        {
            "object_id": spec.object_id,
            "kind": spec.kind,
            "checkpoint": str(spec.checkpoint),
            "pre_checkpoint": str(spec.pre_checkpoint) if spec.pre_checkpoint else None,
            "testset_id": DATASET_ID,
            "testset_dir": str(testset_dir.relative_to(repo_root)),
            "snr_settings": list(DEFAULT_SNR_SETTINGS),
            "missing_rates": list(DEFAULT_MISSING_RATES),
            "manifest_warnings": list(manifest_warnings),
        },
    )


def write_object_summary(path: Path, spec: EvalSpec, metrics: Mapping[str, Any]) -> None:
    overall = metrics["groups"]["overall"][0]
    lines = [
        f"# {spec.object_id} 固定退化表格重评估",
        "",
        f"- object_id: `{spec.object_id}`",
        f"- sample_count: `{metrics['sample_count']}`",
        f"- condition_count: `{metrics['condition_count']}`",
        "",
        "## Overall",
        "",
    ]
    for key, value in sorted(overall.items()):
        if key.endswith("_mean") or key in {"model_id", "testset_id", "sample_count"}:
            lines.append(f"- {key}: `{value}`")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def select_specs(object_ids: Sequence[str]) -> list[EvalSpec]:
    requested = list(object_ids)
    if requested == ["all"]:
        return list(EVAL_SPECS)
    by_id = {spec.object_id: spec for spec in EVAL_SPECS}
    unknown = [item for item in requested if item not in by_id]
    if unknown:
        raise ValueError(f"未知对象 ID: {', '.join(unknown)}")
    return [by_id[item] for item in requested]


def validate_inputs(repo_root: Path, testset_dir: Path, specs: Sequence[EvalSpec]) -> None:
    if not testset_dir.is_dir():
        raise FileNotFoundError(f"测试集目录不存在: {testset_dir}")
    patch_count = len(discover_patch_files(testset_dir))
    if patch_count != EXPECTED_PATCH_COUNT:
        raise ValueError(f"论文测试集应包含 {EXPECTED_PATCH_COUNT} 个 patch，当前为 {patch_count}: {testset_dir}")
    for spec in specs:
        checkpoint = repo_root / spec.checkpoint
        if not checkpoint.is_file():
            raise FileNotFoundError(f"{spec.object_id} checkpoint 不存在: {checkpoint}")
        if spec.pre_checkpoint and not (repo_root / spec.pre_checkpoint).is_file():
            raise FileNotFoundError(f"{spec.object_id} pre checkpoint 不存在: {repo_root / spec.pre_checkpoint}")


def resolve_repo_path(repo_root: Path, path: Path) -> Path:
    return path if path.is_absolute() else repo_root / path


def select_device(device_name: str, cuda_device_index: int) -> torch.device:
    if device_name == "cpu":
        return torch.device("cpu")
    if not torch.cuda.is_available():
        raise RuntimeError("CUDA was requested but torch.cuda.is_available() is False")
    if cuda_device_index < 0 or cuda_device_index >= torch.cuda.device_count():
        raise ValueError(f"CUDA device index {cuda_device_index} is outside available range 0..{torch.cuda.device_count() - 1}")
    torch.cuda.set_device(cuda_device_index)
    return torch.device("cuda", cuda_device_index)


if __name__ == "__main__":
    raise SystemExit(main())
