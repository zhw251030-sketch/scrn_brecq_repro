import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from scrn_brecq.cli.activation_only_quantize_scrn import build_parser, load_and_resolve_config
from scrn_brecq.cli.materialize_ne008h_activation_selectors import audit_materialized_selector


MANIFEST_PATH = Path("configs/activation_quantization/ne009/selector_manifest.json")


class Ne009SelectorManifestTest(unittest.TestCase):
    def test_manifest_references_existing_configs(self) -> None:
        manifest = _read_manifest()

        self.assertEqual(manifest["experiment"], "NE009_selector_realization_quality_eval")
        for entry in manifest["objects"]:
            with self.subTest(object_id=entry["object_id"]):
                config_path = Path(entry["config_path"])
                self.assertTrue(config_path.is_file(), config_path)
                self.assertTrue(str(config_path).startswith("configs/activation_quantization/ne009/"))

    def test_manifest_selector_audit_matches_migrated_configs(self) -> None:
        manifest = _read_manifest()
        candidate_universe = manifest["candidate_universe"]

        for entry in manifest["objects"]:
            with self.subTest(object_id=entry["object_id"]):
                config = json.loads(Path(entry["config_path"]).read_text(encoding="utf-8"))
                audit = audit_materialized_selector(entry, config, candidate_universe)

                self.assertEqual(audit["expected_a8_quantizer_names"], audit["actual_a8_quantizer_names"])
                self.assertEqual(audit["missing_a8_quantizer_names"], [])
                self.assertEqual(audit["unexpected_a8_quantizer_names"], [])

    def test_w4a8_upper_anchor_has_no_upgrade_candidates(self) -> None:
        manifest = _read_manifest()
        entry = _object_by_id(manifest, "w4a8-fixed")
        config = json.loads(Path(entry["config_path"]).read_text(encoding="utf-8"))

        self.assertTrue(entry["is_upper_anchor"])
        self.assertEqual(entry["source"], "synthetic_all_a8_upper_anchor")
        self.assertEqual(entry["expected_a8_candidate_labels"], [])
        self.assertEqual(config["n_bits_a"], 8)
        self.assertEqual(config["activation_bitwidth_overrides"], [])

    def test_migrated_configs_are_accepted_by_activation_only_loader(self) -> None:
        manifest = _read_manifest()

        with TemporaryDirectory() as tmpdir:
            checkpoint, clean, degraded, calibration_dir = _placeholder_assets(Path(tmpdir))
            for entry in manifest["objects"]:
                with self.subTest(object_id=entry["object_id"]):
                    args = build_parser().parse_args(
                        [
                            "--config",
                            entry["config_path"],
                            "--weight-recon-checkpoint",
                            str(checkpoint),
                            "--eval-clean-path",
                            str(clean),
                            "--eval-input-path",
                            str(degraded),
                            "--calibration-dataset-dir",
                            str(calibration_dir),
                        ]
                    )
                    config = load_and_resolve_config(args, {"quant_config": {}})

                    self.assertTrue(config["run_root"].startswith("runs/scrn_brecq/"))
                    self.assertEqual(config["activation_range_method"], "mse_grid")
                    self.assertEqual(config["activation_granularity"], "group_wise")
                    self.assertEqual(config["activation_group_size"], 4)
                    self.assertFalse(config["include_output_quantizer"])


def _read_manifest() -> dict:
    return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))


def _object_by_id(manifest: dict, object_id: str) -> dict:
    for entry in manifest["objects"]:
        if entry["object_id"] == object_id:
            return entry
    raise AssertionError(f"object_id not found: {object_id}")


def _placeholder_assets(root: Path) -> tuple[Path, Path, Path, Path]:
    checkpoint = root / "weight_recon.pth"
    clean = root / "clear.npy"
    degraded = root / "noise_and_miss.npy"
    calibration_dir = root / "calibration"
    calibration_dir.mkdir()
    checkpoint.write_bytes(b"checkpoint")
    clean.write_bytes(b"clean")
    degraded.write_bytes(b"degraded")
    return checkpoint, clean, degraded, calibration_dir


if __name__ == "__main__":
    unittest.main()
