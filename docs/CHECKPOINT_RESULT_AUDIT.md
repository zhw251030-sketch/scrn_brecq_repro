# Checkpoint 与结果资产边界

本文档回答“复现论文需要哪些模型和结果文件”。GitHub 不保存 checkpoint 和完整 JSONL；这些资产进入完整离线包。

## 主表对象

| 对象 | checkpoint 目标 | 结果目标 | 说明 |
| --- | --- | --- | --- |
| FP32 | `checkpoints/fp32/paper5/best.pth` | `results_reference/full_jsonl/fp32/` | 全精度基准 |
| W4A32 | `checkpoints/quantized/w4a32-single/` | `results_reference/full_jsonl/w4a32-single/` | 论文 W4A32 主来源 |
| W4A8 original | `checkpoints/quantized/activation_baseline/w4a8-original/` | `results_reference/full_jsonl/activation_baseline/w4a8-original/` | 原始 W4A8 主实验 |
| W4A4 original | `checkpoints/quantized/activation_baseline/w4a4-original/` | `results_reference/full_jsonl/activation_baseline/w4a4-original/` | 原始 W4A4 主实验 |
| NE006r rerun2 | `checkpoints/quantized/activation_granularity/ne006r-rerun2/` | `results_reference/full_jsonl/activation_granularity/ne006r-rerun2/` | A4-G4 低显存参考 |
| NE007a/b/c original | `checkpoints/quantized/mixed_precision/` | `results_reference/full_jsonl/mixed_precision/` | 人工 mixed precision 组合 |
| NE009 ne006r-fixed | `checkpoints/quantized/ne009/ne006r-fixed/` | `results_reference/full_jsonl/ne009/ne006r-fixed/` | 低显存 fixed 参考 |
| NE009 budget-500 | `checkpoints/quantized/ne009/budget-500/` | `results_reference/full_jsonl/ne009/budget-500/` | 500 MiB 预算方案 |
| NE009 ne007a-fixed | `checkpoints/quantized/ne009/ne007a-fixed/` | `results_reference/full_jsonl/ne009/ne007a-fixed/` | 论文 W4A4 + 选择性 A8 主方案 |
| NE009 w4a4-fixed | `checkpoints/quantized/ne009/w4a4-fixed/` | `results_reference/full_jsonl/ne009/w4a4-fixed/` | NE009 fixed 参考 |
| NE009 w4a8-fixed | `checkpoints/quantized/ne009/w4a8-fixed/` | `results_reference/full_jsonl/ne009/w4a8-fixed/` | NE009 fixed 参考 |

每个主表 full JSONL 应包含 `11950` 行，来自 `478` 个测试 patch 和 `25` 个固定退化条件。

## 原始来源路径

| 对象 | 原仓库 source run |
| --- | --- |
| FP32 | `SCRN_BRECQ_app/scrn_repro/runs/train/20260508_194718_paper5_energy_filtered_perpatch_absmax_10750_ddp3_seed20260425_nodecay_lr1e-3/` |
| W4A32 single | `SCRN_BRECQ_app/scrn_brecq/runs/quant/20260509_144941_normalized_w4a32_1024cali_w20000_single_gpu1/` |
| W4A32 dist4 旁证 | `SCRN_BRECQ_app/scrn_brecq/runs/quant/20260509_182611_normalized_w4a32_1024cali_w20000_dist4_bsz32_global128/` |
| W4A8 original | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE000_0_normalized_w4a8_activation_reconstruction/quant/20260509_213701_normalized_w4a8_tensor_a5000_1024cali_single_gpu1/` |
| W4A4 original | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE000_2_normalized_w4a4_activation_reconstruction_probe/quant/20260509_232313_normalized_w4a4_tensor_a5000_1024cali_single_gpu1/` |
| NE006r rerun2 | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE006_w4a4_activation_granularity/quant/20260512_194621_ne006r_w4a4_g4_stage145_conv2d_a5000_1024cali_gpu1_rerun2/` |
| NE007a original | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE007_w4a4_mixed_precision/quant/20260514_161909_ne007a_w4a4_stage145_conv2d_a8_group4_a5000_1024cali_gpu1/` |
| NE007b original | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE007_w4a4_mixed_precision/quant/20260514_194239_ne007b_w4a4_stage145_g4_stage23_a8_group4_a5000_1024cali_gpu2/` |
| NE007c original | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE007_w4a4_mixed_precision/quant/20260514_194135_ne007c_w4a4_all_conv2d_except_head_a8_group4_a5000_1024cali_gpu3/` |
| NE009 ne006r-fixed | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/20260518_152044_ne009_ne006r_fixed_selector_realization_g4_a5000_1024cali/` |
| NE009 budget-500 | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/20260518_152044_ne009_budget_500_selector_realization_g4_a5000_1024cali/` |
| NE009 ne007a-fixed | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/20260518_161153_ne009_ne007a_fixed_selector_realization_g4_a5000_1024cali/` |
| NE009 w4a4-fixed | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/20260518_152044_ne009_w4a4_fixed_selector_realization_g4_a5000_1024cali/` |
| NE009 w4a8-fixed | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/20260518_173854_ne009_w4a8_fixed_selector_realization_g4_a5000_1024cali/` |

## GitHub 轻量结果

GitHub 只保留：

- `results_reference/metrics/main_metrics_summary.csv`
- `results_reference/metrics/main_metrics_summary.json`
- `results_reference/metrics/ne009_selector_summary.csv`
- `results_reference/paper_tables/table_metric_mapping.csv`
- `results_reference/summaries/result_source_map.md`
- `results_reference/summaries/checkpoint_source_map.md`

这些文件用于说明论文数值和大文件来源，不替代完整包中的 JSONL 和 checkpoint。

## 排除项

- `epoch_080.pth` 等可由 `best.pth` 替代的训练中间 checkpoint。
- 名称含 `smoke`、`probe` 或半程测试的 checkpoint。
- 失败 run、重复 run、缓存。
- 未用于论文表格或最终图件的候选图件、单 patch 图和 PDF。

## 验证

主表指标由以下脚本验证：

```bash
python scripts/verify_paper_tables.py --repo-root .
```

checkpoint 结构验证由以下 CLI 支撑：

```bash
python -m scrn_brecq.cli.verify_quantized_scrn --checkpoint <checkpoint> --output-json <output.json>
```
