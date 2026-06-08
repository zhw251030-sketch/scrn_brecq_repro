import unittest

from scrn_brecq.cli.estimate_deployment_memory import (
    BYTES_PER_MIB,
    build_stage_estimate_row,
    compute_bits_for_mode,
    deployment_module_bits,
    deployment_stage_bits,
    mib_from_bytes,
    packed_activation_bytes,
    parse_model_labels,
    select_profile_rows,
)


class EstimateDeploymentMemoryTest(unittest.TestCase):
    def test_parse_model_labels_accepts_commas_and_rejects_unknown(self) -> None:
        self.assertEqual(parse_model_labels("fp32,w4a32,ne007g"), ["fp32", "w4a32", "ne007g"])
        self.assertEqual(
            parse_model_labels("ne007a,ne007b,ne007d,ne007e,ne007f,ne007h"),
            ["ne007a", "ne007b", "ne007d", "ne007e", "ne007f", "ne007h"],
        )
        self.assertEqual(parse_model_labels(" fp32, w4a4 "), ["fp32", "w4a4"])

        with self.assertRaisesRegex(ValueError, "--model-labels must contain at least one label"):
            parse_model_labels("")
        with self.assertRaisesRegex(ValueError, "Unsupported model label"):
            parse_model_labels("w4a2")

    def test_packed_activation_bytes_reports_fp32_a8_a4_sizes(self) -> None:
        self.assertEqual(packed_activation_bytes(9, 32), 36)
        self.assertEqual(packed_activation_bytes(9, 8), 9)
        self.assertEqual(packed_activation_bytes(9, 4), 5)
        self.assertEqual(mib_from_bytes(int(BYTES_PER_MIB)), 1.0)

        with self.assertRaisesRegex(ValueError, "bits must be positive"):
            packed_activation_bytes(9, 0)

    def test_deployment_stage_bits_follow_ne007_policies(self) -> None:
        self.assertEqual(deployment_stage_bits("fp32", "stage5"), 32)
        self.assertEqual(deployment_stage_bits("w4a8", "stage5"), 8)
        self.assertEqual(deployment_stage_bits("w4a4", "stage5"), 4)
        self.assertEqual(deployment_stage_bits("ne007c", "stage3"), 8)
        self.assertEqual(deployment_stage_bits("ne007a", "stage1"), 8)
        self.assertEqual(deployment_stage_bits("ne007a", "stage2"), 4)
        self.assertEqual(deployment_stage_bits("ne007b", "stage2"), 8)
        self.assertEqual(deployment_stage_bits("ne007b", "stage4"), 4)
        self.assertEqual(deployment_stage_bits("ne007d", "stage2"), 8)
        self.assertEqual(deployment_stage_bits("ne007d", "stage3"), 4)
        self.assertEqual(deployment_stage_bits("ne007e", "stage2"), 4)
        self.assertEqual(deployment_stage_bits("ne007e", "stage3"), 8)
        self.assertEqual(deployment_stage_bits("ne007f", "stage3"), 4)
        self.assertEqual(deployment_stage_bits("ne007h", "stage3"), 8)
        self.assertEqual(deployment_stage_bits("ne007i", "stage3"), 4)
        self.assertEqual(deployment_stage_bits("ne007i", "stage4"), 8)
        self.assertEqual(deployment_stage_bits("ne007g", "stage3"), 4)
        self.assertEqual(deployment_stage_bits("ne007g", "tail"), 32)

    def test_compute_bits_keep_fp32_storage_as_fp32_compute(self) -> None:
        self.assertEqual(compute_bits_for_mode("dequant_fp16", 32), 32)
        self.assertEqual(compute_bits_for_mode("dequant_fp16", 8), 16)
        self.assertEqual(compute_bits_for_mode("ideal_packed", 4), 4)

    def test_deployment_module_bits_follow_ne007_role_policies(self) -> None:
        self.assertEqual(
            deployment_module_bits(
                "ne007g",
                {"name": "model.stage3.0.block.split_proj", "role": "split_proj"},
            ),
            8,
        )
        self.assertEqual(
            deployment_module_bits(
                "ne007g",
                {"name": "model.stage3.0.block.conv_branch.3", "role": "conv_branch.3"},
            ),
            4,
        )
        self.assertEqual(
            deployment_module_bits(
                "ne007i",
                {"name": "model.stage3.0.block.conv_branch.3", "role": "conv_branch.3"},
            ),
            8,
        )
        self.assertEqual(
            deployment_module_bits(
                "ne007a",
                {"name": "model.stage2.0.block.conv_branch.3", "role": "conv_branch.3"},
            ),
            4,
        )
        self.assertEqual(
            deployment_module_bits(
                "ne007a",
                {"name": "model.stage4.0.block.merge_proj", "role": "merge_proj"},
            ),
            8,
        )
        self.assertEqual(
            deployment_module_bits(
                "ne007b",
                {"name": "model.stage3.0.block.conv_branch.0", "role": "conv_branch.0"},
            ),
            8,
        )
        self.assertEqual(
            deployment_module_bits(
                "ne007d",
                {"name": "model.stage2.1", "role": "stage_output_conv"},
            ),
            8,
        )
        self.assertEqual(
            deployment_module_bits(
                "ne007e",
                {"name": "model.stage2.1", "role": "stage_output_conv"},
            ),
            4,
        )
        self.assertEqual(
            deployment_module_bits(
                "ne007f",
                {"name": "model.stage3.0.block.conv_branch.6", "role": "conv_branch.6"},
            ),
            8,
        )
        self.assertEqual(
            deployment_module_bits(
                "ne007f",
                {"name": "model.stage3.0.block.merge_proj", "role": "merge_proj"},
            ),
            4,
        )
        self.assertEqual(
            deployment_module_bits(
                "ne007h",
                {"name": "model.stage3.1", "role": "stage_output_conv"},
            ),
            8,
        )
        self.assertEqual(
            deployment_module_bits(
                "ne007c",
                {"name": "model.stage5.0.block.trans_branch.attn.qkv", "role": "attention_qkv"},
            ),
            4,
        )
        self.assertEqual(
            deployment_module_bits(
                "ne007c",
                {"name": "model.stage5.1", "role": "stage_output_conv"},
            ),
            8,
        )

    def test_select_profile_rows_filters_batch_repeat_and_optional_label(self) -> None:
        rows = [
            {"model_label": "w4a32", "batch_size": 64, "repeat_index": 0, "role": "head"},
            {"model_label": "w4a32", "batch_size": 64, "repeat_index": 1, "role": "head"},
            {"model_label": "fp32", "batch_size": 64, "repeat_index": 0, "role": "head"},
            {"model_label": "w4a32", "batch_size": 32, "repeat_index": 0, "role": "head"},
        ]

        selected = select_profile_rows(rows, batch_size=64, repeat_index=0, model_label="w4a32")

        self.assertEqual(selected, [rows[0]])

    def test_build_stage_estimate_row_scales_live_and_transient_regions(self) -> None:
        row = {
            "model_label": "w4a32",
            "batch_size": 64,
            "repeat_index": 0,
            "role": "stage1",
            "name": "model.stage1",
            "numel": 1024 * 1024,
            "fp32_bytes": 4 * 1024 * 1024,
            "entering_allocated_mib": 100.0,
            "exiting_allocated_mib": 120.0,
            "current_peak_allocated_mib": 180.0,
        }

        estimate = build_stage_estimate_row(
            row,
            model_label="w4a8",
            base_allocated_mib=20.0,
            live_bits_before=8.0,
            live_bits_after=8.0,
            stage_bits=8,
            mode="ideal_packed",
            compute_bits=8,
        )

        self.assertEqual(estimate["model_label"], "w4a8")
        self.assertEqual(estimate["stage"], "stage1")
        self.assertEqual(estimate["stage_bits"], 8)
        self.assertAlmostEqual(estimate["estimated_entering_allocated_mib"], 40.0)
        self.assertAlmostEqual(estimate["estimated_stage_transient_mib"], 20.0)
        self.assertAlmostEqual(estimate["estimated_peak_allocated_mib"], 60.0)
        self.assertAlmostEqual(estimate["estimated_exiting_allocated_mib"], 45.0)
        self.assertAlmostEqual(estimate["stage_output_storage_mib"], 1.0)
        self.assertAlmostEqual(estimate["stage_output_saving_vs_fp32_mib"], 3.0)

    def test_build_stage_estimate_row_ignores_inherited_cumulative_peak(self) -> None:
        row = {
            "model_label": "w4a32",
            "batch_size": 64,
            "repeat_index": 0,
            "role": "tail",
            "name": "model.tail",
            "numel": 1024,
            "fp32_bytes": 4096,
            "entering_allocated_mib": 120.0,
            "exiting_allocated_mib": 121.0,
            "current_peak_allocated_mib": 180.0,
        }

        estimate = build_stage_estimate_row(
            row,
            model_label="w4a8",
            base_allocated_mib=20.0,
            live_bits_before=8.0,
            live_bits_after=8.0,
            stage_bits=32,
            mode="dequant_fp32",
            compute_bits=32,
            previous_source_peak_allocated_mib=180.0,
        )

        self.assertAlmostEqual(estimate["source_stage_transient_mib"], 0.0)
        self.assertAlmostEqual(estimate["estimated_stage_transient_mib"], 0.0)
        self.assertAlmostEqual(estimate["estimated_peak_allocated_mib"], 45.0)


if __name__ == "__main__":
    unittest.main()
