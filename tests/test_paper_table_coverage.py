import csv
from pathlib import Path
import unittest


REPO_ROOT = Path(__file__).resolve().parents[1]
COVERAGE_PATH = REPO_ROOT / "results_reference" / "paper_tables" / "paper_table_coverage.csv"
METRIC_MAPPING_PATH = REPO_ROOT / "results_reference" / "paper_tables" / "table_metric_mapping.csv"


EXPECTED_PAPER_TABLE_LABELS = {
    "tab:symbols",
    "tab:scrn_quant_modules",
    "tab:dataset_split",
    "tab:train_dataset_source_energy",
    "tab:test_dataset_source_energy",
    "tab:scrn_model_config",
    "tab:fp32_train_config",
    "tab:quant_model_config",
    "tab:weight_recon_config",
    "tab:act_recon_config",
    "tab:fp32_baseline_results",
    "tab:w4a32_overall_results",
    "tab:w4a32_storage_stats",
    "tab:w4a32_storage_components",
    "tab:w4a8_overall_results",
    "tab:w4a8_resource_results",
    "tab:w4a4_overall_results",
    "tab:w4a4_resource_results",
    "tab:w4a4_w4a8_effective_levels",
    "tab:w4a4_outlier_layers",
    "tab:w4a4_sensitivity",
    "tab:w4a4_granularity_results",
    "tab:mixed_precision_results",
    "tab:memory_constrained_results",
    "tab:quant_main_summary",
}


class PaperTableCoverageTest(unittest.TestCase):
    def test_coverage_lists_every_paper_table_once(self) -> None:
        rows = read_csv(COVERAGE_PATH)
        labels = [row["paper_table_label"] for row in rows]

        self.assertEqual(set(labels), EXPECTED_PAPER_TABLE_LABELS)
        self.assertEqual(len(labels), len(set(labels)))

    def test_metric_mapping_is_subset_of_table_coverage(self) -> None:
        coverage_labels = {row["paper_table_label"] for row in read_csv(COVERAGE_PATH)}
        metric_labels = {row["paper_table_label"] for row in read_csv(METRIC_MAPPING_PATH)}

        self.assertTrue(metric_labels)
        self.assertTrue(metric_labels.issubset(coverage_labels))


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


if __name__ == "__main__":
    unittest.main()
