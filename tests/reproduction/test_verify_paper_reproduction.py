import importlib.util
from pathlib import Path
import tempfile
import unittest


SCRIPT_PATH = Path(__file__).resolve().parents[2] / "scripts" / "verify_paper_reproduction.py"


def load_script_module():
    spec = importlib.util.spec_from_file_location("verify_paper_reproduction", SCRIPT_PATH)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


class VerifyPaperReproductionScriptTest(unittest.TestCase):
    def test_figure_verification_requires_full_bundle_final_figure(self) -> None:
        module = load_script_module()

        with tempfile.TemporaryDirectory() as tmpdir:
            repo_root = Path(tmpdir)
            figure_items = [
                {
                    "figure_id": "fig:test",
                    "filename": "test.png",
                    "expected_sha256": module.hashlib.sha256(b"paper").hexdigest(),
                    "generated_path": "generated/test.png",
                }
            ]

            report = module.verify_figures(
                repo_root,
                require_generated_figures=False,
                figure_items=figure_items,
            )

            self.assertEqual(report["status"], "fail")
            self.assertEqual(report["rows"][0]["checks"]["full_bundle_final"]["status"], "fail")

    def test_figure_verification_can_require_generated_outputs(self) -> None:
        module = load_script_module()

        with tempfile.TemporaryDirectory() as tmpdir:
            repo_root = Path(tmpdir)
            payload = b"paper"
            expected_sha256 = module.hashlib.sha256(payload).hexdigest()
            figure_items = [
                {
                    "figure_id": "fig:test",
                    "filename": "test.png",
                    "expected_sha256": expected_sha256,
                    "generated_path": "generated/test.png",
                }
            ]
            paths = [
                repo_root / "bundles" / "figures" / "test.png",
                repo_root / "generated" / "test.png",
            ]
            for path in paths:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(payload)

            report = module.verify_figures(
                repo_root,
                require_generated_figures=True,
                figure_items=figure_items,
            )

            self.assertEqual(report["status"], "pass")
            checks = report["rows"][0]["checks"]
            self.assertEqual(checks["full_bundle_final"]["status"], "pass")
            self.assertEqual(checks["generated_output"]["status"], "pass")

    def test_figure_verification_detects_hash_mismatch(self) -> None:
        module = load_script_module()

        with tempfile.TemporaryDirectory() as tmpdir:
            repo_root = Path(tmpdir)
            expected_sha256 = module.hashlib.sha256(b"paper").hexdigest()
            figure_items = [
                {
                    "figure_id": "fig:test",
                    "filename": "test.png",
                    "expected_sha256": expected_sha256,
                    "generated_path": "generated/test.png",
                }
            ]
            path = repo_root / "bundles" / "figures" / "test.png"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(b"different")

            report = module.verify_figures(
                repo_root,
                require_generated_figures=False,
                figure_items=figure_items,
            )

            self.assertEqual(report["status"], "fail")
            self.assertEqual(report["rows"][0]["checks"]["full_bundle_final"]["status"], "fail")

    def test_generated_output_hash_mismatch_is_recorded_without_failure(self) -> None:
        module = load_script_module()

        with tempfile.TemporaryDirectory() as tmpdir:
            repo_root = Path(tmpdir)
            expected_sha256 = module.hashlib.sha256(b"paper").hexdigest()
            figure_items = [
                {
                    "figure_id": "fig:test",
                    "filename": "test.png",
                    "expected_sha256": expected_sha256,
                    "generated_path": "generated/test.png",
                }
            ]
            bundle_path = repo_root / "bundles" / "figures" / "test.png"
            generated_path = repo_root / "generated" / "test.png"
            bundle_path.parent.mkdir(parents=True, exist_ok=True)
            generated_path.parent.mkdir(parents=True, exist_ok=True)
            bundle_path.write_bytes(b"paper")
            generated_path.write_bytes(b"different-render")

            report = module.verify_figures(
                repo_root,
                require_generated_figures=True,
                figure_items=figure_items,
            )

            self.assertEqual(report["status"], "pass")
            checks = report["rows"][0]["checks"]
            self.assertEqual(checks["full_bundle_final"]["status"], "pass")
            self.assertEqual(checks["generated_output"]["status"], "pass")
            self.assertFalse(checks["generated_output"]["matches_expected"])


if __name__ == "__main__":
    unittest.main()
