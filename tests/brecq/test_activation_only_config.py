import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from scrn_brecq.cli.activation_only_quantize_scrn import (
    build_activation_only_checkpoint_config,
    build_parser,
    load_and_resolve_config,
    normalize_config,
)


class ActivationOnlyConfigTest(unittest.TestCase):
    def test_normalize_config_uses_new_relative_defaults(self) -> None:
        with TemporaryDirectory() as tmpdir:
            checkpoint, clean, degraded, calibration_dir = _placeholder_assets(Path(tmpdir))

            config = normalize_config(
                {
                    "weight_recon_checkpoint": str(checkpoint),
                    "eval_clean_path": str(clean),
                    "eval_input_path": str(degraded),
                    "calibration_dataset_dir": str(calibration_dir),
                }
            )

        self.assertEqual(config["run_root"], "runs/scrn_brecq/activation_quantization/NE009_selector_realization_quality_eval/quant")
        self.assertEqual(config["calibration_dataset_dir"], str(calibration_dir))
        self.assertEqual(config["num_samples"], 1024)
        self.assertEqual(config["batch_size"], 16)
        self.assertEqual(config["init_batch_size"], 64)
        self.assertTrue(config["skip_act_recon"])
        self.assertEqual(config["activation_range_method"], "none")

    def test_parser_accepts_activation_range_and_selector_arguments(self) -> None:
        args = build_parser().parse_args(
            [
                "--activation-range-method",
                "mse_grid",
                "--activation-granularity",
                "group_wise",
                "--activation-group-size",
                "4",
                "--range-selector-groups-json",
                '[{"role":"merge_proj","module_type":"Conv2d"}]',
                "--activation-bitwidth-overrides-json",
                '[{"n_bits":8,"selector_groups":[{"stage":"stage1"}]}]',
                "--cuda-device-index",
                "2",
            ]
        )

        self.assertEqual(args.activation_range_method, "mse_grid")
        self.assertEqual(args.activation_granularity, "group_wise")
        self.assertEqual(args.activation_group_size, 4)
        self.assertEqual(args.cuda_device_index, 2)

    def test_build_checkpoint_config_preserves_activation_bitwidth_overrides(self) -> None:
        checkpoint = {"quant_config": {"n_bits_w": 4, "n_bits_a": 4, "act_quant": False, "scale_method": "mse"}}
        overrides = [{"n_bits": 8, "selector_groups": [{"stage": "stage1", "module_type": "Conv2d"}]}]
        with TemporaryDirectory() as tmpdir:
            checkpoint_path, clean, degraded, calibration_dir = _placeholder_assets(Path(tmpdir))
            config = normalize_config(
                {
                    "weight_recon_checkpoint": str(checkpoint_path),
                    "eval_clean_path": str(clean),
                    "eval_input_path": str(degraded),
                    "calibration_dataset_dir": str(calibration_dir),
                    "act_quant": True,
                    "n_bits_a": 4,
                    "activation_bitwidth_overrides": overrides,
                }
            )

        activation_checkpoint = build_activation_only_checkpoint_config(checkpoint, config)

        self.assertTrue(activation_checkpoint["quant_config"]["act_quant"])
        self.assertEqual(activation_checkpoint["quant_config"]["n_bits_a"], 4)
        self.assertEqual(activation_checkpoint["quant_config"]["activation_bitwidth_overrides"], overrides)

    def test_ne009_configs_resolve_with_local_placeholder_assets(self) -> None:
        config_paths = sorted(Path("configs/activation_quantization/ne009").glob("*.json"))
        config_paths = [path for path in config_paths if path.name != "selector_manifest.json"]
        self.assertGreater(len(config_paths), 0)

        with TemporaryDirectory() as tmpdir:
            checkpoint, clean, degraded, calibration_dir = _placeholder_assets(Path(tmpdir))
            for config_path in config_paths:
                with self.subTest(config_path=config_path.name):
                    args = build_parser().parse_args(
                        [
                            "--config",
                            str(config_path),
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
                    self.assertEqual(config["weight_recon_checkpoint"], str(checkpoint))
                    self.assertEqual(config["calibration_dataset_dir"], str(calibration_dir))
                    self.assertEqual(config["activation_range_method"], "mse_grid")
                    self.assertEqual(config["activation_granularity"], "group_wise")
                    self.assertEqual(config["activation_group_size"], 4)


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
