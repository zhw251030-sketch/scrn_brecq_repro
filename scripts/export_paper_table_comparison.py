#!/usr/bin/env python3
"""从论文复现 JSON 导出可读的表格数值对照。"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Iterable


DEFAULT_REPORT_PATH = Path("runs/repro_audit/test_repro/paper_reproduction/paper_reproduction_report.json")
DEFAULT_OUTPUT_MD = Path("runs/repro_audit/test_repro/paper_reproduction/paper_table_comparison.md")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--input-json", type=Path, default=DEFAULT_REPORT_PATH)
    parser.add_argument("--output-md", type=Path, default=DEFAULT_OUTPUT_MD)
    return parser


def load_table_rows(path: Path) -> tuple[dict[str, Any], list[dict[str, str]]]:
    report = json.loads(path.read_text(encoding="utf-8"))
    tables = report.get("tables", report)
    rows = tables.get("rows")
    if not isinstance(rows, list):
        raise ValueError(f"未在报告中找到 tables.rows: {path}")
    return tables, [dict(row) for row in rows]


def normalized_rows(rows: Iterable[dict[str, str]]) -> list[dict[str, str]]:
    result: list[dict[str, str]] = []
    for row in rows:
        result.append(
            {
                "table_id": row["table_id"],
                "label": row["label"],
                "object_id": row["object_id"],
                "metric_kind": row["metric_kind"],
                "paper_snr_db": row["paper_snr_db"],
                "reproduced_snr_db": row["computed_snr_db"],
                "snr_diff": diff_text(row["computed_snr_db"], row["paper_snr_db"], precision=2),
                "paper_ssim": row["paper_ssim"],
                "reproduced_ssim": row["computed_ssim"],
                "ssim_diff": diff_text(row["computed_ssim"], row["paper_ssim"], precision=4),
                "status": row["status"],
                "note": row.get("note", ""),
            }
        )
    return result


def diff_text(reproduced: str, paper: str, *, precision: int) -> str:
    try:
        delta = float(reproduced) - float(paper)
    except ValueError:
        return ""
    if abs(delta) < 10 ** (-(precision + 1)):
        delta = 0.0
    return f"{delta:+.{precision}f}"


def write_markdown(
    path: Path, *, tables: dict[str, Any], rows: list[dict[str, str]], source_report: Path, repo_root: Path
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    failed = [row for row in rows if row["status"] == "fail"]
    source_report_text = display_path(repo_root, source_report)
    lines = [
        "# 论文表格复现对照",
        "",
        "本文档由 `scripts/export_paper_table_comparison.py` 从论文复现 JSON 导出。",
        "",
        "## 总览",
        "",
        f"- 表格状态：`{tables.get('status')}`",
        f"- 数据集：`{tables.get('dataset')}`",
        f"- 样本条件组合数：`{tables.get('sample_count')}`",
        f"- 固定退化条件数：`{tables.get('condition_count')}`",
        f"- 验证行数：`{len(rows)}`",
        f"- 失败行数：`{len(failed)}`",
        "",
        "## 生成证据",
        "",
        f"- 输入复现报告：`{source_report_text}`",
        "- 复现报告生成入口：`scripts/verify_paper_reproduction.py`",
        "- 表格验证入口：`scripts/verify_paper_tables.py`",
        "- 论文表格来源映射：`results_reference/paper_tables/table_metric_mapping.csv`",
        "- 论文表格覆盖清单：`results_reference/paper_tables/paper_table_coverage.csv`",
        "- GitHub 轻量指标摘要：`results_reference/metrics/main_metrics_summary.csv` 和 `results_reference/metrics/main_metrics_summary.json`",
        "- 完整包指标证据：`results_reference/full_jsonl/*/metrics.json`",
        "- 完整包逐样本证据：`results_reference/full_jsonl/*/per_sample_metrics.jsonl`",
        "",
        "## 数值对照",
        "",
    ]
    current_table = None
    for row in rows:
        if row["table_id"] != current_table:
            current_table = row["table_id"]
            lines.extend(
                [
                    "",
                    f"### `{current_table}`",
                    "",
                    "| 论文行 | 对象 | 类型 | 论文 SNR | 复现 SNR | 差值 | 论文 SSIM | 复现 SSIM | 差值 | 状态 | 备注 |",
                    "| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |",
                ]
            )
        lines.append(
            "| "
            f"{escape_cell(row['label'])} | "
            f"`{row['object_id']}` | "
            f"`{row['metric_kind']}` | "
            f"{row['paper_snr_db']} | "
            f"{row['reproduced_snr_db']} | "
            f"{row['snr_diff']} | "
            f"{row['paper_ssim']} | "
            f"{row['reproduced_ssim']} | "
            f"{row['ssim_diff']} | "
            f"`{row['status']}` | "
            f"{escape_cell(row['note'])} |"
        )
    path.write_text("\n".join(lines).strip() + "\n", encoding="utf-8")


def escape_cell(text: str) -> str:
    return str(text).replace("|", "\\|")


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    repo_root = args.repo_root.resolve()
    input_json = resolve_path(repo_root, args.input_json)
    output_md = resolve_path(repo_root, args.output_md)

    tables, raw_rows = load_table_rows(input_json)
    rows = normalized_rows(raw_rows)
    write_markdown(output_md, tables=tables, rows=rows, source_report=input_json, repo_root=repo_root)
    print(f"markdown={output_md}")
    print(f"rows={len(rows)} status={tables.get('status')}")
    return 0 if tables.get("status") == "pass" else 1


def resolve_path(repo_root: Path, path: Path) -> Path:
    return path if path.is_absolute() else repo_root / path


def display_path(repo_root: Path, path: Path) -> str:
    try:
        return path.resolve().relative_to(repo_root).as_posix()
    except ValueError:
        return path.as_posix()


if __name__ == "__main__":
    raise SystemExit(main())
