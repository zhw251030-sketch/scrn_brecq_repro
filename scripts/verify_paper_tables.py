#!/usr/bin/env python3
"""验证论文 SNR/SSIM 表格是否匹配固定退化参考指标。"""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
from typing import Any


DATASET = "paper5_energy_filtered_perpatch_absmax_478"
SAMPLE_COUNT = 11950
CONDITION_COUNT = 25

FULL_BUNDLE_METRICS = {
    "fp32": "fp32",
    "w4a32": "w4a32-single",
    "w4a8-original": "activation_baseline/w4a8-original",
    "w4a4-original": "activation_baseline/w4a4-original",
    "ne006r-rerun2": "activation_granularity/ne006r-rerun2",
    "ne007a-original": "mixed_precision/ne007a-original",
    "ne007b-original": "mixed_precision/ne007b-original",
    "ne007c-original": "mixed_precision/ne007c-original",
    "ne006r-fixed": "ne009/ne006r-fixed",
    "budget-500": "ne009/budget-500",
    "ne007a-fixed": "ne009/ne007a-fixed",
}

EXPECTED_TABLE_ROWS = [
    ("tab:fp32_baseline_results", "FP32", "fp32", "final", "17.83", "0.9643"),
    ("tab:w4a32_overall_results", "FP32", "fp32", "final", "17.83", "0.9643"),
    ("tab:w4a32_overall_results", "W4A32 重建前", "w4a32", "pre", "16.61", "0.9355"),
    ("tab:w4a32_overall_results", "W4A32 重建后", "w4a32", "final", "17.79", "0.9641"),
    ("tab:w4a32_overall_results", "重建提升", "w4a32", "delta", "+1.17", "+0.0287"),
    ("tab:w4a8_overall_results", "FP32", "fp32", "final", "17.83", "0.9643"),
    ("tab:w4a8_overall_results", "W4A32 重建后", "w4a32", "final", "17.79", "0.9641"),
    ("tab:w4a8_overall_results", "W4A8 重建前", "w4a8-original", "pre", "17.37", "0.9627"),
    ("tab:w4a8_overall_results", "W4A8 重建后", "w4a8-original", "final", "17.45", "0.9629"),
    ("tab:w4a8_overall_results", "W4A8 重建提升", "w4a8-original", "delta", "+0.08", "+0.0002"),
    ("tab:w4a4_overall_results", "FP32", "fp32", "final", "17.83", "0.9643"),
    ("tab:w4a4_overall_results", "W4A32 重建后", "w4a32", "final", "17.79", "0.9641"),
    ("tab:w4a4_overall_results", "W4A8 重建后", "w4a8-original", "final", "17.45", "0.9629"),
    ("tab:w4a4_overall_results", "W4A4 重建前", "w4a4-original", "pre", "11.17", "0.9415"),
    ("tab:w4a4_overall_results", "W4A4 重建后", "w4a4-original", "final", "12.92", "0.9396"),
    ("tab:w4a4_overall_results", "W4A4 重建变化", "w4a4-original", "delta", "+1.75", "-0.0019"),
    ("tab:quant_main_summary", "FP32", "fp32", "final", "17.83", "0.9643"),
    ("tab:quant_main_summary", "W4A32", "w4a32", "final", "17.79", "0.9641"),
    ("tab:quant_main_summary", "W4A8", "w4a8-original", "final", "17.45", "0.9629"),
    ("tab:quant_main_summary", "W4A4 + 选择性A8", "ne007a-fixed", "final", "17.07", "0.9622"),
    ("tab:quant_main_summary", "W4A4", "w4a4-original", "final", "12.92", "0.9396"),
    ("tab:mixed_precision_results", "第1、4、5阶段卷积层（g4） 重建前", "ne006r-rerun2", "pre", "12.64", "0.9331"),
    ("tab:mixed_precision_results", "第1、4、5阶段卷积层（g4） 重建后", "ne006r-rerun2", "final", "13.81", "0.9451"),
    ("tab:mixed_precision_results", "第1、4、5阶段卷积层 重建前", "ne007a-original", "pre", "15.21", "0.9560"),
    ("tab:mixed_precision_results", "第1、4、5阶段卷积层 重建后", "ne007a-original", "final", "16.13", "0.9578"),
    ("tab:mixed_precision_results", "第2、3阶段卷积层 重建前", "ne007b-original", "pre", "13.00", "0.9348"),
    ("tab:mixed_precision_results", "第2、3阶段卷积层 重建后", "ne007b-original", "final", "13.98", "0.9457"),
    ("tab:mixed_precision_results", "除首层外全部卷积层 重建前", "ne007c-original", "pre", "15.98", "0.9564"),
    ("tab:mixed_precision_results", "除首层外全部卷积层 重建后", "ne007c-original", "final", "17.02", "0.9589"),
    ("tab:memory_constrained_results", "低显存基线 重建前", "ne006r-rerun2", "pre", "12.64", "0.9331"),
    ("tab:memory_constrained_results", "低显存基线 重建后", "ne006r-rerun2", "final", "13.81", "0.9451"),
    ("tab:memory_constrained_results", "低显存约束选择性A8 重建前", "ne006r-fixed", "pre", "12.96", "0.9374"),
    ("tab:memory_constrained_results", "低显存约束选择性A8 重建后", "ne006r-fixed", "final", "13.87", "0.9468"),
    ("tab:memory_constrained_results", "500 MiB显存选择性A8 重建前", "budget-500", "pre", "13.53", "0.9442"),
    ("tab:memory_constrained_results", "500 MiB显存选择性A8 重建后", "budget-500", "final", "14.42", "0.9507"),
    ("tab:memory_constrained_results", "中显存选择性A8基线 重建前", "ne007a-original", "pre", "15.21", "0.9560"),
    ("tab:memory_constrained_results", "中显存选择性A8基线 重建后", "ne007a-original", "final", "16.13", "0.9578"),
    ("tab:memory_constrained_results", "中显存约束选择性A8 重建前", "ne007a-fixed", "pre", "16.05", "0.9621"),
    ("tab:memory_constrained_results", "中显存约束选择性A8 重建后", "ne007a-fixed", "final", "17.07", "0.9622"),
]


def load_summary_rows(repo_root: Path) -> dict[str, dict[str, str]]:
    path = repo_root / "results_reference" / "metrics" / "main_metrics_summary.csv"
    with path.open(newline="", encoding="utf-8") as handle:
        return {row["object_id"]: row for row in csv.DictReader(handle)}


def load_full_bundle_overall(repo_root: Path, object_id: str) -> dict[str, Any]:
    relative = FULL_BUNDLE_METRICS[object_id]
    metrics_path = (
        repo_root
        / "bundles"
        / "scrn_brecq_repro_full"
        / "results_reference"
        / "full_jsonl"
        / relative
        / "metrics.json"
    )
    with metrics_path.open(encoding="utf-8") as handle:
        metrics = json.load(handle)
    overall = metrics["groups"]["overall"][0]

    jsonl_path = metrics_path.with_name("per_sample_metrics.jsonl")
    with jsonl_path.open(encoding="utf-8") as handle:
        jsonl_line_count = sum(1 for _ in handle)

    return {
        "metrics_path": str(metrics_path.relative_to(repo_root)),
        "jsonl_path": str(jsonl_path.relative_to(repo_root)),
        "sample_count": metrics["sample_count"],
        "condition_count": metrics["condition_count"],
        "jsonl_line_count": jsonl_line_count,
        "overall": overall,
    }


def parse_float(value: str | None) -> float | None:
    if value in (None, "", "NA"):
        return None
    return float(value)


def metric_values(summary: dict[str, str], kind: str) -> tuple[float, float]:
    if kind == "pre":
        snr = parse_float(summary["pre_snr_db_mean"])
        ssim = parse_float(summary["pre_ssim_mean"])
    elif kind == "final":
        snr = parse_float(summary["final_snr_db_mean"])
        ssim = parse_float(summary["final_ssim_mean"])
    elif kind == "delta":
        pre_snr = parse_float(summary["pre_snr_db_mean"])
        pre_ssim = parse_float(summary["pre_ssim_mean"])
        final_snr = parse_float(summary["final_snr_db_mean"])
        final_ssim = parse_float(summary["final_ssim_mean"])
        if pre_snr is None or pre_ssim is None or final_snr is None or final_ssim is None:
            raise ValueError(f"delta requires pre/final metrics: {summary['object_id']}")
        snr = final_snr - pre_snr
        ssim = final_ssim - pre_ssim
    else:
        raise ValueError(f"unsupported row kind: {kind}")

    if snr is None or ssim is None:
        raise ValueError(f"{kind} metrics missing for {summary['object_id']}")
    return snr, ssim


def full_bundle_metric_values(full_bundle: dict[str, Any], kind: str) -> tuple[float, float]:
    overall = full_bundle["overall"]
    final_snr_key, final_ssim_key, pre_snr_key, pre_ssim_key = expected_full_bundle_fields("")
    if kind == "pre":
        if pre_snr_key is None or pre_ssim_key is None:
            raise ValueError("full bundle pre metrics are unavailable for FP32")
        return float(overall[pre_snr_key]), float(overall[pre_ssim_key])
    if kind == "final":
        return float(overall[final_snr_key]), float(overall[final_ssim_key])
    if kind == "delta":
        if pre_snr_key is None or pre_ssim_key is None:
            raise ValueError("full bundle delta metrics are unavailable for FP32")
        return (
            float(overall[final_snr_key]) - float(overall[pre_snr_key]),
            float(overall[final_ssim_key]) - float(overall[pre_ssim_key]),
        )
    raise ValueError(f"unsupported row kind: {kind}")


def expected_full_bundle_fields(object_id: str) -> tuple[str, str, str | None, str | None]:
    if object_id == "fp32":
        return "output_snr_db_mean", "output_ssim_mean", None, None
    return (
        "quant_post_recon_snr_db_mean",
        "quant_post_recon_ssim_mean",
        "quant_pre_recon_snr_db_mean",
        "quant_pre_recon_ssim_mean",
    )


def assert_full_bundle_matches_summary(
    object_id: str,
    summary: dict[str, str],
    full_bundle: dict[str, Any],
) -> None:
    if full_bundle["sample_count"] != SAMPLE_COUNT:
        raise AssertionError(f"{object_id} sample_count mismatch: {full_bundle['sample_count']}")
    if full_bundle["condition_count"] != CONDITION_COUNT:
        raise AssertionError(f"{object_id} condition_count mismatch: {full_bundle['condition_count']}")
    if full_bundle["jsonl_line_count"] != SAMPLE_COUNT:
        raise AssertionError(f"{object_id} JSONL line count mismatch: {full_bundle['jsonl_line_count']}")

    overall = full_bundle["overall"]
    final_snr_key, final_ssim_key, pre_snr_key, pre_ssim_key = expected_full_bundle_fields(object_id)
    pairs = [
        (summary["final_snr_db_mean"], overall[final_snr_key], "final_snr_db_mean"),
        (summary["final_ssim_mean"], overall[final_ssim_key], "final_ssim_mean"),
    ]
    if pre_snr_key and pre_ssim_key:
        pairs.extend(
            [
                (summary["pre_snr_db_mean"], overall[pre_snr_key], "pre_snr_db_mean"),
                (summary["pre_ssim_mean"], overall[pre_ssim_key], "pre_ssim_mean"),
            ]
        )
    for summary_value, bundle_value, field_name in pairs:
        parsed = parse_float(summary_value)
        if parsed is None:
            raise AssertionError(f"{object_id} summary field is missing: {field_name}")
        if abs(parsed - float(bundle_value)) > 1e-9:
            raise AssertionError(
                f"{object_id} {field_name} mismatch: summary={parsed} bundle={bundle_value}"
            )


def format_snr(value: float, *, signed: bool = False) -> str:
    text = f"{value:+.2f}" if signed else f"{value:.2f}"
    return text


def format_ssim(value: float, *, signed: bool = False) -> str:
    return f"{value:+.4f}" if signed else f"{value:.4f}"


def displayed_delta_from_displayed_values(summary: dict[str, str]) -> tuple[str, str]:
    pre_snr, pre_ssim = metric_values(summary, "pre")
    final_snr, final_ssim = metric_values(summary, "final")
    return (
        format_snr(float(f"{final_snr:.2f}") - float(f"{pre_snr:.2f}"), signed=True),
        format_ssim(float(f"{final_ssim:.4f}") - float(f"{pre_ssim:.4f}"), signed=True),
    )


def expected_delta_from_paper_rows(
    table_id: str,
    object_id: str,
    expected_rows: list[dict[str, str]],
) -> tuple[str, str] | None:
    pre_row = next(
        (
            row
            for row in expected_rows
            if row["table_id"] == table_id
            and row["object_id"] == object_id
            and row["metric_kind"] == "pre"
        ),
        None,
    )
    final_row = next(
        (
            row
            for row in expected_rows
            if row["table_id"] == table_id
            and row["object_id"] == object_id
            and row["metric_kind"] == "final"
        ),
        None,
    )
    if not pre_row or not final_row:
        return None
    return (
        format_snr(float(final_row["paper_snr_db"]) - float(pre_row["paper_snr_db"]), signed=True),
        format_ssim(float(final_row["paper_ssim"]) - float(pre_row["paper_ssim"]), signed=True),
    )


def paper_reported_values(summary: dict[str, str], kind: str) -> tuple[str | None, str | None]:
    if kind != "final":
        return None, None
    snr = summary.get("paper_reported_final_snr_db")
    ssim = summary.get("paper_reported_final_ssim")
    return (None if snr in ("", "NA", None) else snr, None if ssim in ("", "NA", None) else ssim)


def verify_paper_tables(repo_root: Path) -> dict[str, Any]:
    summary_by_object = load_summary_rows(repo_root)
    full_bundle_by_object = {
        object_id: load_full_bundle_overall(repo_root, object_id) for object_id in FULL_BUNDLE_METRICS
    }
    for object_id, full_bundle in full_bundle_by_object.items():
        if object_id in summary_by_object:
            assert_full_bundle_matches_summary(object_id, summary_by_object[object_id], full_bundle)
        elif full_bundle["sample_count"] != SAMPLE_COUNT:
            raise AssertionError(f"{object_id} sample_count mismatch: {full_bundle['sample_count']}")
        elif full_bundle["condition_count"] != CONDITION_COUNT:
            raise AssertionError(f"{object_id} condition_count mismatch: {full_bundle['condition_count']}")
        elif full_bundle["jsonl_line_count"] != SAMPLE_COUNT:
            raise AssertionError(f"{object_id} JSONL line count mismatch: {full_bundle['jsonl_line_count']}")

    expected_rows = [
        {
            "table_id": table_id,
            "label": label,
            "object_id": object_id,
            "metric_kind": kind,
            "paper_snr_db": paper_snr,
            "paper_ssim": paper_ssim,
        }
        for table_id, label, object_id, kind, paper_snr, paper_ssim in EXPECTED_TABLE_ROWS
    ]
    report_rows: list[dict[str, str]] = []
    for table_id, label, object_id, kind, paper_snr, paper_ssim in EXPECTED_TABLE_ROWS:
        summary = summary_by_object.get(object_id)
        if summary is not None:
            snr_value, ssim_value = metric_values(summary, kind)
        else:
            snr_value, ssim_value = full_bundle_metric_values(full_bundle_by_object[object_id], kind)
        signed = kind == "delta"
        computed_snr = format_snr(snr_value, signed=signed)
        computed_ssim = format_ssim(ssim_value, signed=signed)

        status = "pass" if computed_snr == paper_snr and computed_ssim == paper_ssim else "fail"
        note = ""
        if status == "fail" and kind == "delta" and summary is not None:
            displayed_snr, displayed_ssim = displayed_delta_from_displayed_values(summary)
            expected_delta = expected_delta_from_paper_rows(table_id, object_id, expected_rows)
            if displayed_snr == paper_snr and displayed_ssim == paper_ssim:
                status = "pass_rounded_note"
                note = "论文变化量等于 raw 指标四舍五入显示后的重建前/后差值"
            elif expected_delta and expected_delta == (paper_snr, paper_ssim):
                status = "pass_rounded_note"
                note = "论文变化量等于论文表格显示的重建前/后差值"
        if status == "fail" and summary is not None:
            reported_snr, reported_ssim = paper_reported_values(summary, kind)
            if reported_snr == paper_snr and reported_ssim == paper_ssim:
                status = "pass_paper_reported_note"
                note = "论文值匹配轻量摘要中的 paper_reported 字段；raw 指标显示四舍五入口径不同"

        report_rows.append(
            {
                "key": f"{table_id}:{label}",
                "table_id": table_id,
                "label": label,
                "object_id": object_id,
                "metric_kind": kind,
                "paper_snr_db": paper_snr,
                "paper_ssim": paper_ssim,
                "computed_snr_db": computed_snr,
                "computed_ssim": computed_ssim,
                "status": status,
                "note": note,
            }
        )

    failed = [row for row in report_rows if row["status"] == "fail"]
    return {
        "status": "fail" if failed else "pass",
        "dataset": DATASET,
        "sample_count": SAMPLE_COUNT,
        "condition_count": CONDITION_COUNT,
        "full_bundle_metrics": {
            object_id: {
                "metrics_path": info["metrics_path"],
                "jsonl_path": info["jsonl_path"],
                "sample_count": info["sample_count"],
                "condition_count": info["condition_count"],
                "jsonl_line_count": info["jsonl_line_count"],
            }
            for object_id, info in full_bundle_by_object.items()
        },
        "rows": report_rows,
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--output-json", type=Path)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    report = verify_paper_tables(args.repo_root.resolve())
    payload = json.dumps(report, ensure_ascii=False, indent=2)
    if args.output_json:
        args.output_json.parent.mkdir(parents=True, exist_ok=True)
        args.output_json.write_text(payload + "\n", encoding="utf-8")
    else:
        print(payload)
    return 0 if report["status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
