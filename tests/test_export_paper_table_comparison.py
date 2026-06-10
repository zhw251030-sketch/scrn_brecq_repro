import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from scripts.export_paper_table_comparison import main


class ExportPaperTableComparisonTest(unittest.TestCase):
    def test_exports_markdown_and_csv_comparison(self) -> None:
        report = {
            "tables": {
                "status": "pass",
                "dataset": "demo",
                "sample_count": 2,
                "condition_count": 1,
                "rows": [
                    {
                        "table_id": "tab:demo",
                        "label": "FP32",
                        "object_id": "fp32",
                        "metric_kind": "final",
                        "paper_snr_db": "17.83",
                        "paper_ssim": "0.9643",
                        "computed_snr_db": "17.83",
                        "computed_ssim": "0.9644",
                        "status": "pass_paper_reported_note",
                        "note": "四舍五入口径不同",
                    }
                ],
            }
        }
        with TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            input_json = root / "report.json"
            output_md = root / "comparison.md"
            output_csv = root / "comparison.csv"
            input_json.write_text(json.dumps(report, ensure_ascii=False), encoding="utf-8")

            code = main(
                [
                    "--repo-root",
                    str(root),
                    "--input-json",
                    str(input_json),
                    "--output-md",
                    str(output_md),
                    "--output-csv",
                    str(output_csv),
                ]
            )

            self.assertEqual(code, 0)
            markdown = output_md.read_text(encoding="utf-8")
            csv_text = output_csv.read_text(encoding="utf-8")

        self.assertIn("论文表格复现对照", markdown)
        self.assertIn("| FP32 | `fp32` | `final` | 17.83 | 17.83 | +0.00 |", markdown)
        self.assertIn("paper_snr_db,reproduced_snr_db,snr_diff", csv_text)
        self.assertIn("17.83,17.83,+0.00", csv_text)


if __name__ == "__main__":
    unittest.main()
