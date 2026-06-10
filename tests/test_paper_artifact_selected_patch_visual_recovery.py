import importlib.util
import json
from pathlib import Path
import unittest


SCRIPT_PATH = (
    Path(__file__).resolve().parents[1]
    / "paper_artifacts"
    / "experiments"
    / "ch4_common_exp04_selected_patch_visual_recovery"
    / "scripts"
    / "make_selected_patch_visual_recovery.py"
)


def load_script_module():
    spec = importlib.util.spec_from_file_location("make_selected_patch_visual_recovery", SCRIPT_PATH)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


class SelectedPatchVisualRecoveryScriptTest(unittest.TestCase):
    def test_script_defaults_do_not_depend_on_legacy_figure_experiments(self) -> None:
        module = load_script_module()
        args = module.build_parser().parse_args([])
        experiment_info_path = getattr(module, "EXPERIMENT_INFO_PATH", None)

        self.assertIsNotNone(experiment_info_path)
        self.assertEqual(Path(getattr(args, "experiment_info", "")), experiment_info_path)
        self.assertEqual(Path(getattr(args, "output_dir", "")), getattr(module, "FINAL_FIGURE_DIR"))
        self.assertFalse(hasattr(args, "patch_preset"))
        self.assertFalse(hasattr(args, "patch_files"))
        source = SCRIPT_PATH.read_text(encoding="utf-8")
        for legacy_dir in (
            "ch4_2_exp01_w4a32_visual_recovery",
            "ch4_3_exp01_w4a8_visual_recovery",
            "ch4_3_exp02_w4a4_visual_recovery",
            "candidate_paths",
            "selection_summary",
        ):
            self.assertNotIn(legacy_dir, source)

    def test_paper_final_patch_preset_uses_final_paper_samples_per_figure_set(self) -> None:
        module = load_script_module()

        self.assertEqual(
            module.patch_files_for_figure_set("w4a32"),
            ("test_000376.npy", "test_000388.npy", "test_000397.npy"),
        )
        self.assertEqual(
            module.patch_files_for_figure_set("w4a8"),
            ("test_000320.npy", "test_000344.npy", "test_000359.npy"),
        )
        self.assertEqual(
            module.patch_files_for_figure_set("w4a4"),
            ("test_000376.npy", "test_000388.npy", "test_000397.npy"),
        )

    def test_final_figure_paths_use_paper_filenames(self) -> None:
        module = load_script_module()
        output_dir = Path("paper_artifacts/final_figures")

        self.assertEqual(module.final_figure_path(output_dir, figure_set="w4a32"), output_dir / "w4a32_visual_results.png")
        self.assertEqual(module.final_figure_path(output_dir, figure_set="w4a8"), output_dir / "w4a8_visual_results.png")
        self.assertEqual(module.final_figure_path(output_dir, figure_set="w4a4"), output_dir / "w4a4_visual_results.png")

    def test_experiment_info_declares_final_png_only_policy(self) -> None:
        module = load_script_module()
        info = json.loads(Path(module.EXPERIMENT_INFO_PATH).read_text(encoding="utf-8"))
        policy = info["generated_result_policy"]
        output_policy = info["output_policy"]

        self.assertEqual(policy["output_dir"], "paper_artifacts/final_figures")
        self.assertEqual(policy["output_format"], "png")
        self.assertFalse(policy["generate_pdf"])
        self.assertFalse(policy["generate_manifest"])
        self.assertFalse(policy["generate_selection_summary"])
        self.assertEqual(output_policy["figures_per_figure_set"], 1)
        self.assertEqual(output_policy["single_row_figures"], 0)


if __name__ == "__main__":
    unittest.main()
