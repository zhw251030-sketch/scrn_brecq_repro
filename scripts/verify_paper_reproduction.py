#!/usr/bin/env python3
"""验证论文表格和最终图件复现结果是否闭合。"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys
from typing import Any, Iterable

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from verify_paper_tables import verify_paper_tables


FIGURE_ITEMS = [
    {
        "figure_id": "fig:fp32_example",
        "filename": "fp32_example.png",
        "expected_sha256": "7d58f8377b0abf43d7d0a51212f24daf44326f1b020ae5713c10703fa864d4f9",
        "generated_path": "results/new/figures/fp32_example.png",
    },
    {
        "figure_id": "fig:w4a32_visual_results",
        "filename": "w4a32_visual_results.png",
        "expected_sha256": "4b6d5b354bae68199ed9ce34a1018e64307ff91b6b8b3b9d9d821dc88748abb5",
        "generated_path": "results/new/figures/w4a32_visual_results.png",
    },
    {
        "figure_id": "fig:w4a8_visual_results",
        "filename": "w4a8_visual_results.png",
        "expected_sha256": "8f9c8a655d4a7f7a5f67c02dbd67c1b740ba5b289d414e03b04b53179f19b23e",
        "generated_path": "results/new/figures/w4a8_visual_results.png",
    },
    {
        "figure_id": "fig:w4a4_visual_results",
        "filename": "w4a4_visual_results.png",
        "expected_sha256": "87173289a9b49f2f1077203c1926458d84a1dacf5fac44cfcd05616269bf56b7",
        "generated_path": "results/new/figures/w4a4_visual_results.png",
    },
]


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def file_check(path: Path, expected_sha256: str, *, required: bool) -> dict[str, Any]:
    if not path.exists():
        return {
            "path": str(path),
            "exists": False,
            "required": required,
            "sha256": None,
            "matches_expected": False,
            "status": "fail" if required else "skipped_missing",
        }

    actual_sha256 = sha256_file(path)
    matches = actual_sha256 == expected_sha256
    return {
        "path": str(path),
        "exists": True,
        "required": required,
        "sha256": actual_sha256,
        "matches_expected": matches,
        "status": "pass" if matches else "fail",
    }


def generated_file_check(path: Path, expected_sha256: str, *, required: bool) -> dict[str, Any]:
    if not path.exists():
        return {
            "path": str(path),
            "exists": False,
            "required": required,
            "sha256": None,
            "matches_expected": False,
            "status": "fail" if required else "skipped_missing",
        }

    actual_sha256 = sha256_file(path)
    return {
        "path": str(path),
        "exists": True,
        "required": required,
        "sha256": actual_sha256,
        "matches_expected": actual_sha256 == expected_sha256,
        "status": "pass",
    }


def verify_figures(
    repo_root: Path,
    *,
    require_generated_figures: bool,
    generated_figures_dir: Path | None = None,
    figure_items: Iterable[dict[str, str]] = FIGURE_ITEMS,
) -> dict[str, Any]:
    rows: list[dict[str, Any]] = []
    for item in figure_items:
        filename = item["filename"]
        expected_sha256 = item["expected_sha256"]
        generated_path = (
            generated_figures_dir / filename
            if generated_figures_dir is not None
            else Path(item["generated_path"])
        )
        checks = {
            "full_bundle_final": file_check(
                repo_root / "bundles" / "figures" / filename,
                expected_sha256,
                required=True,
            ),
            "generated_output": generated_file_check(
                repo_root / generated_path,
                expected_sha256,
                required=require_generated_figures,
            ),
        }
        row_status = "pass"
        for check in checks.values():
            if check["status"] == "fail":
                row_status = "fail"
        rows.append(
            {
                "figure_id": item["figure_id"],
                "filename": filename,
                "expected_sha256": expected_sha256,
                "status": row_status,
                "checks": checks,
            }
        )

    return {
        "status": "fail" if any(row["status"] == "fail" for row in rows) else "pass",
        "rows": rows,
    }


def verify_paper_reproduction(
    repo_root: Path,
    *,
    metrics_root: Path | None = None,
    generated_figures_dir: Path = Path("results/new/figures"),
    require_generated_figures: bool = False,
) -> dict[str, Any]:
    table_report = verify_paper_tables(repo_root, metrics_root=metrics_root)
    figure_report = verify_figures(
        repo_root,
        require_generated_figures=require_generated_figures,
        generated_figures_dir=generated_figures_dir,
    )
    status = "pass" if table_report["status"] == "pass" and figure_report["status"] == "pass" else "fail"
    return {
        "status": status,
        "tables": table_report,
        "figures": figure_report,
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument(
        "--metrics-root",
        type=Path,
        default=None,
        help="相对仓库根目录的表格 metrics 根目录；默认使用完整包参考结果。",
    )
    parser.add_argument(
        "--generated-figures-dir",
        type=Path,
        default=Path("results/new/figures"),
        help="相对仓库根目录的本次生成图件目录。",
    )
    parser.add_argument("--output-json", type=Path)
    parser.add_argument(
        "--require-generated-figures",
        action="store_true",
        help="要求本地已生成的图件复现输出存在，并在报告中记录 SHA256。",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    report = verify_paper_reproduction(
        args.repo_root.resolve(),
        metrics_root=args.metrics_root,
        generated_figures_dir=args.generated_figures_dir,
        require_generated_figures=bool(args.require_generated_figures),
    )
    payload = json.dumps(report, ensure_ascii=False, indent=2)
    if args.output_json:
        args.output_json.parent.mkdir(parents=True, exist_ok=True)
        args.output_json.write_text(payload + "\n", encoding="utf-8")
    else:
        print(payload)
    return 0 if report["status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
