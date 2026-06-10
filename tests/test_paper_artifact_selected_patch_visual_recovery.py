import importlib.util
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
        source = SCRIPT_PATH.read_text(encoding="utf-8")
        for legacy_dir in (
            "ch4_2_exp01_w4a32_visual_recovery",
            "ch4_3_exp01_w4a8_visual_recovery",
            "ch4_3_exp02_w4a4_visual_recovery",
        ):
            self.assertNotIn(legacy_dir, source)

    def test_paper_final_patch_preset_uses_final_paper_samples_per_figure_set(self) -> None:
        module = load_script_module()
        args = module.build_parser().parse_args([])

        self.assertEqual(
            module.patch_files_for_figure_set(args, "w4a32"),
            ("test_000376.npy", "test_000388.npy", "test_000397.npy"),
        )
        self.assertEqual(
            module.patch_files_for_figure_set(args, "w4a8"),
            ("test_000320.npy", "test_000344.npy", "test_000359.npy"),
        )
        self.assertEqual(
            module.patch_files_for_figure_set(args, "w4a4"),
            ("test_000376.npy", "test_000388.npy", "test_000397.npy"),
        )

    def test_shared_patch_preset_keeps_legacy_three_sample_set(self) -> None:
        module = load_script_module()
        args = module.build_parser().parse_args(["--patch-preset", "shared"])

        for figure_set in ("w4a32", "w4a8", "w4a4"):
            self.assertEqual(
                module.patch_files_for_figure_set(args, figure_set),
                ("test_000376.npy", "test_000388.npy", "test_000397.npy"),
            )

    def test_explicit_patch_files_override_patch_preset(self) -> None:
        module = load_script_module()
        args = module.build_parser().parse_args(["--patch-files", "test_000001.npy", "test_000002.npy"])

        for figure_set in ("w4a32", "w4a8", "w4a4"):
            self.assertEqual(
                module.patch_files_for_figure_set(args, figure_set),
                ("test_000001.npy", "test_000002.npy"),
            )


if __name__ == "__main__":
    unittest.main()
