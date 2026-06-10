import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import torch

from scrn_brecq.cli.profile_quantized_scrn_memory import (
    REQUIRED_MODEL_LABELS,
    build_model_summary_row,
    classify_profile_module,
    default_model_inventory,
    estimate_tensor_storage_bytes,
    parse_positive_int_sequence,
    write_summary,
)


class ProfileQuantizedScrnMemoryTest(unittest.TestCase):
    def test_parse_positive_int_sequence_accepts_comma_separated_values(self) -> None:
        self.assertEqual(parse_positive_int_sequence("1,8,16", option_name="--batch-sizes"), [1, 8, 16])
        self.assertEqual(parse_positive_int_sequence(" 1, 32 ", option_name="--batch-sizes"), [1, 32])

    def test_parse_positive_int_sequence_rejects_empty_and_non_positive_values(self) -> None:
        with self.assertRaisesRegex(ValueError, "--batch-sizes must contain at least one value"):
            parse_positive_int_sequence("", option_name="--batch-sizes")
        with self.assertRaisesRegex(ValueError, "--batch-sizes values must be positive"):
            parse_positive_int_sequence("1,0", option_name="--batch-sizes")
        with self.assertRaisesRegex(ValueError, "--batch-sizes values must be integers"):
            parse_positive_int_sequence("1,bad", option_name="--batch-sizes")

    def test_default_model_inventory_contains_required_labels_and_paths(self) -> None:
        inventory = default_model_inventory()

        self.assertEqual(set(inventory), set(REQUIRED_MODEL_LABELS))
        self.assertEqual(inventory["fp32"].checkpoint_path, inventory["w4a32"].checkpoint_path)
        self.assertEqual(inventory["fp32"].weight_quant, False)
        self.assertEqual(inventory["fp32"].act_quant, False)
        self.assertIn("20260509_144941_normalized_w4a32", inventory["w4a32"].checkpoint_path)
        self.assertIn("NE000_0_normalized_w4a8_activation_reconstruction", inventory["w4a8"].checkpoint_path)
        self.assertIn("NE000_2_normalized_w4a4_activation_reconstruction_probe", inventory["w4a4"].checkpoint_path)
        self.assertIn("20260514_161909_ne007a", inventory["ne007a"].checkpoint_path)
        self.assertIn("20260514_194239_ne007b", inventory["ne007b"].checkpoint_path)
        self.assertIn("20260514_194135_ne007c", inventory["ne007c"].checkpoint_path)

    def test_estimate_tensor_storage_bytes_reports_fp32_a8_a4_sizes(self) -> None:
        tensor = torch.zeros((2, 3, 4), dtype=torch.float32)

        estimate = estimate_tensor_storage_bytes(tensor)

        self.assertEqual(estimate["numel"], 24)
        self.assertEqual(estimate["fp32_bytes"], 96)
        self.assertEqual(estimate["a8_bytes"], 24)
        self.assertEqual(estimate["a4_bytes"], 12)

    def test_classify_profile_module_marks_stage_and_key_modules(self) -> None:
        self.assertEqual(classify_profile_module("model.stage3")[0], "stage")
        self.assertEqual(classify_profile_module("model.stage3.0.block.split_proj")[0], "module")
        self.assertEqual(classify_profile_module("model.stage3.0.block.conv_branch.3")[0], "module")
        self.assertEqual(classify_profile_module("model.stage3.1")[0], "module")
        self.assertEqual(classify_profile_module("model.stage3.0.block.trans_branch.attn.qkv")[0], "module")
        self.assertEqual(classify_profile_module("model.stage3.0.block.trans_branch.mlp.2")[0], "module")
        self.assertIsNone(classify_profile_module("model.stage3.0.block.trans_branch.norm1"))

    def test_build_model_summary_row_contains_required_fields(self) -> None:
        row = build_model_summary_row(
            model_label="w4a32",
            batch_size=1,
            status="ok",
            after_model_load={"allocated_mib": 10.0, "reserved_mib": 12.0},
            after_input={"allocated_mib": 11.0, "reserved_mib": 12.5},
            after_warmup={"allocated_mib": 13.0, "reserved_mib": 14.0},
            forward_peak_allocated_mib=20.0,
            forward_peak_reserved_mib=22.0,
            inference_seconds=[0.10, 0.20],
            warmup_count=1,
            repeat_count=2,
            error=None,
        )

        self.assertEqual(row["model_label"], "w4a32")
        self.assertEqual(row["batch_size"], 1)
        self.assertEqual(row["status"], "ok")
        self.assertEqual(row["forward_peak_allocated_mib"], 20.0)
        self.assertEqual(row["forward_peak_reserved_mib"], 22.0)
        self.assertEqual(row["forward_peak_allocated_delta_mib"], 9.0)
        self.assertAlmostEqual(row["inference_seconds_mean"], 0.15)
        self.assertEqual(row["warmup_count"], 1)
        self.assertEqual(row["repeat_count"], 2)
        self.assertIsNone(row["error"])

    def test_write_summary_includes_readable_stage_and_module_tables(self) -> None:
        summary_rows = [
            {
                "model_label": "fp32",
                "batch_size": 1,
                "status": "ok",
                "forward_peak_allocated_mib": 20.0,
                "forward_peak_reserved_mib": 24.0,
                "inference_seconds_mean": 0.1,
            }
        ]
        stage_rows = [
            {
                "model_label": "fp32",
                "batch_size": 1,
                "repeat_index": 0,
                "role": "head",
                "entering_allocated_mib": 10.0,
                "exiting_allocated_mib": 12.0,
                "current_peak_allocated_mib": 14.0,
                "fp32_bytes": 4 * 1024 * 1024,
                "a8_bytes": 1024 * 1024,
                "a4_bytes": 512 * 1024,
            }
        ]
        module_rows = [
            {
                "model_label": "fp32",
                "batch_size": 1,
                "repeat_index": 0,
                "name": "model.stage3.0.block.split_proj",
                "role": "split_proj",
                "current_peak_allocated_mib": 30.0,
                "fp32_bytes": 8 * 1024 * 1024,
                "a8_bytes": 2 * 1024 * 1024,
                "a4_bytes": 1024 * 1024,
            }
        ]

        with TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "summary.md"
            write_summary(
                path,
                run_dir=Path("run"),
                summary_rows=summary_rows,
                stage_rows=stage_rows,
                module_rows=module_rows,
            )
            text = path.read_text(encoding="utf-8")

        self.assertIn("## Stage Summary", text)
        self.assertIn("| fp32 | 1 | head | 10.0000 | 12.0000 | 14.0000 | 4.0000 | 1.0000 | 0.5000 |", text)
        self.assertIn("## Key Module Peak Summary", text)
        self.assertIn("| fp32 | 1 | stage3 | split_proj | 30.0000 | 8.0000 | 2.0000 | 1.0000 |", text)

    def test_write_summary_uses_first_repeat_for_stage_and_module_tables(self) -> None:
        summary_rows = [
            {
                "model_label": "fp32",
                "batch_size": 1,
                "status": "ok",
                "forward_peak_allocated_mib": 99.0,
                "forward_peak_reserved_mib": 120.0,
                "inference_seconds_mean": 0.1,
            }
        ]
        stage_rows = [
            {
                "model_label": "fp32",
                "batch_size": 1,
                "repeat_index": 0,
                "role": "head",
                "entering_allocated_mib": 10.0,
                "exiting_allocated_mib": 12.0,
                "current_peak_allocated_mib": 14.0,
                "fp32_bytes": 4 * 1024 * 1024,
                "a8_bytes": 1024 * 1024,
                "a4_bytes": 512 * 1024,
            },
            {
                "model_label": "fp32",
                "batch_size": 1,
                "repeat_index": 1,
                "role": "head",
                "entering_allocated_mib": 10.0,
                "exiting_allocated_mib": 12.0,
                "current_peak_allocated_mib": 99.0,
                "fp32_bytes": 4 * 1024 * 1024,
                "a8_bytes": 1024 * 1024,
                "a4_bytes": 512 * 1024,
            },
        ]
        module_rows = [
            {
                "model_label": "fp32",
                "batch_size": 1,
                "repeat_index": 0,
                "name": "model.stage3.0.block.split_proj",
                "role": "split_proj",
                "current_peak_allocated_mib": 30.0,
                "fp32_bytes": 8 * 1024 * 1024,
                "a8_bytes": 2 * 1024 * 1024,
                "a4_bytes": 1024 * 1024,
            },
            {
                "model_label": "fp32",
                "batch_size": 1,
                "repeat_index": 1,
                "name": "model.stage3.0.block.split_proj",
                "role": "split_proj",
                "current_peak_allocated_mib": 99.0,
                "fp32_bytes": 8 * 1024 * 1024,
                "a8_bytes": 2 * 1024 * 1024,
                "a4_bytes": 1024 * 1024,
            },
        ]

        with TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "summary.md"
            write_summary(
                path,
                run_dir=Path("run"),
                summary_rows=summary_rows,
                stage_rows=stage_rows,
                module_rows=module_rows,
            )
            text = path.read_text(encoding="utf-8")

        self.assertIn("| fp32 | 1 | head | 10.0000 | 12.0000 | 14.0000 |", text)
        self.assertIn("| fp32 | 1 | stage3 | split_proj | 30.0000 |", text)
        self.assertNotIn("| fp32 | 1 | head | 10.0000 | 12.0000 | 99.0000 |", text)
        self.assertNotIn("| fp32 | 1 | stage3 | split_proj | 99.0000 |", text)


if __name__ == "__main__":
    unittest.main()
