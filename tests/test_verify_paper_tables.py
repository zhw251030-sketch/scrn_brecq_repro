import importlib.util
from pathlib import Path
import tempfile
import unittest


SCRIPT_PATH = Path(__file__).resolve().parents[1] / "scripts" / "verify_paper_tables.py"
REPO_ROOT = Path(__file__).resolve().parents[1]


def load_script_module():
    spec = importlib.util.spec_from_file_location("verify_paper_tables", SCRIPT_PATH)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


class VerifyPaperTablesScriptTest(unittest.TestCase):
    def test_expected_table_metrics_match_github_summary_and_full_bundle(self) -> None:
        module = load_script_module()

        report = module.verify_paper_tables(REPO_ROOT)

        self.assertEqual(report["dataset"], "paper5_energy_filtered_perpatch_absmax_478")
        self.assertEqual(report["sample_count"], 11950)
        self.assertEqual(report["condition_count"], 25)
        self.assertEqual(report["status"], "pass")
        self.assertEqual(len(report["rows"]), 39)

        rows = {row["key"]: row for row in report["rows"]}
        self.assertEqual(rows["tab:w4a8_overall_results:W4A8 重建后"]["paper_snr_db"], "17.45")
        self.assertEqual(rows["tab:w4a8_overall_results:W4A8 重建后"]["paper_ssim"], "0.9629")
        self.assertEqual(rows["tab:w4a8_overall_results:W4A8 重建后"]["computed_snr_db"], "17.45")
        self.assertEqual(rows["tab:w4a8_overall_results:W4A8 重建后"]["computed_ssim"], "0.9629")

        self.assertEqual(rows["tab:w4a4_overall_results:W4A4 重建变化"]["paper_snr_db"], "+1.75")
        self.assertEqual(rows["tab:w4a4_overall_results:W4A4 重建变化"]["computed_snr_db"], "+1.74")
        self.assertEqual(rows["tab:w4a4_overall_results:W4A4 重建变化"]["status"], "pass_rounded_note")
        self.assertEqual(rows["tab:fp32_baseline_results:FP32"]["status"], "pass_paper_reported_note")
        self.assertEqual(rows["tab:w4a4_overall_results:W4A4 重建后"]["status"], "pass_paper_reported_note")
        self.assertEqual(
            rows["tab:mixed_precision_results:第2、3阶段卷积层 重建后"]["object_id"],
            "ne007b-original",
        )
        self.assertEqual(
            rows["tab:mixed_precision_results:第2、3阶段卷积层 重建后"]["computed_snr_db"],
            "13.98",
        )
        self.assertEqual(
            rows["tab:memory_constrained_results:500 MiB显存选择性A8 重建后"]["object_id"],
            "budget-500",
        )
        self.assertEqual(
            rows["tab:memory_constrained_results:中显存约束选择性A8 重建后"]["computed_ssim"],
            "0.9622",
        )

        for row in report["rows"]:
            self.assertIn(row["status"], {"pass", "pass_rounded_note", "pass_paper_reported_note"})

    def test_cli_writes_json_report(self) -> None:
        module = load_script_module()

        with tempfile.TemporaryDirectory() as tmpdir:
            output_path = Path(tmpdir) / "table_report.json"
            exit_code = module.main(["--repo-root", str(REPO_ROOT), "--output-json", str(output_path)])

            self.assertEqual(exit_code, 0)
            self.assertTrue(output_path.exists())
            self.assertIn('"status": "pass"', output_path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
