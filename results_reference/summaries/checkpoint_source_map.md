# Checkpoint 来源映射

## 定位

本文档记录论文复现 checkpoint 的源路径与完整包目标路径。所有 checkpoint 都不进入 GitHub；本文件只作为轻量来源映射公开。

## 主线 checkpoint

| object_id | source checkpoint | 完整包目标 | GitHub | 处理判断 |
| --- | --- | --- | --- | --- |
| `fp32` | `SCRN_BRECQ_app/scrn_repro/runs/train/20260508_194718_paper5_energy_filtered_perpatch_absmax_10750_ddp3_seed20260425_nodecay_lr1e-3/checkpoints/best.pth` | `checkpoints/fp32/paper5/best.pth` | 否 | 保留 |
| `w4a32-single-pre` | `SCRN_BRECQ_app/scrn_brecq/runs/quant/20260509_144941_normalized_w4a32_1024cali_w20000_single_gpu1/checkpoints/quantized_scrn_brecq_pre_recon.pth` | `checkpoints/quantized/w4a32-single/pre_recon.pth` | 否 | 保留，论文图件和主 W4A32 run 来源 |
| `w4a32-single-weight` | 同 run 的 `checkpoints/quantized_scrn_brecq_weight_recon.pth` | `checkpoints/quantized/w4a32-single/weight_recon.pth` | 否 | 保留，权重重建过程 checkpoint |
| `w4a32-single-final` | 同 run 的 `checkpoints/quantized_scrn_brecq.pth` | `checkpoints/quantized/w4a32-single/final.pth` | 否 | 保留，论文 W4A32 主 checkpoint |
| `w4a32-dist4-pre` | `SCRN_BRECQ_app/scrn_brecq/runs/quant/20260509_182611_normalized_w4a32_1024cali_w20000_dist4_bsz32_global128/checkpoints/quantized_scrn_brecq_pre_recon.pth` | `checkpoints/quantized/w4a32/pre_recon.pth` | 否 | 保留为分布式重跑旁证 |
| `w4a32-dist4-final` | 同 run 的 `checkpoints/quantized_scrn_brecq.pth` | `checkpoints/quantized/w4a32/final.pth` | 否 | 保留为分布式重跑旁证 |

## 原始激活量化 checkpoint

| object_id | source run directory | checkpoint 文件 | 完整包目标 | 处理判断 |
| --- | --- | --- | --- | --- |
| `w4a8-original` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE000_0_normalized_w4a8_activation_reconstruction/quant/20260509_213701_normalized_w4a8_tensor_a5000_1024cali_single_gpu1` | `quantized_scrn_brecq_pre_act_recon.pth`、`quantized_scrn_brecq.pth`，另保留输入 `input_weight_recon.pth` | `checkpoints/quantized/activation_baseline/w4a8-original/` | 保留，论文 W4A8 主表和图件口径 |
| `w4a4-original` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE000_2_normalized_w4a4_activation_reconstruction_probe/quant/20260509_232313_normalized_w4a4_tensor_a5000_1024cali_single_gpu1` | `quantized_scrn_brecq_pre_act_recon.pth`、`quantized_scrn_brecq.pth`，另保留输入 `input_weight_recon.pth` | `checkpoints/quantized/activation_baseline/w4a4-original/` | 保留，论文 W4A4 主表和图件口径 |

## 原始粒度和人工 mixed precision checkpoint

| object_id | source run directory | checkpoint 文件 | 完整包目标 | 处理判断 |
| --- | --- | --- | --- | --- |
| `ne006r-rerun2` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE006_w4a4_activation_granularity/quant/20260512_194621_ne006r_w4a4_g4_stage145_conv2d_a5000_1024cali_gpu1_rerun2` | `quantized_scrn_brecq_pre_act_recon.pth`、`quantized_scrn_brecq.pth` | `checkpoints/quantized/activation_granularity/ne006r-rerun2/` | 保留，原始 A4-G4 低显存参考 |
| `ne007a-original` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE007_w4a4_mixed_precision/quant/20260514_161909_ne007a_w4a4_stage145_conv2d_a8_group4_a5000_1024cali_gpu1` | `quantized_scrn_brecq_pre_act_recon.pth`、`quantized_scrn_brecq.pth` | `checkpoints/quantized/mixed_precision/ne007a-original/` | 保留，人工 mixed precision 结构组合实验 |
| `ne007b-original` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE007_w4a4_mixed_precision/quant/20260514_194239_ne007b_w4a4_stage145_g4_stage23_a8_group4_a5000_1024cali_gpu2` | `quantized_scrn_brecq_pre_act_recon.pth`、`quantized_scrn_brecq.pth` | `checkpoints/quantized/mixed_precision/ne007b-original/` | 保留，人工 mixed precision 结构组合实验 |
| `ne007c-original` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE007_w4a4_mixed_precision/quant/20260514_194135_ne007c_w4a4_all_conv2d_except_head_a8_group4_a5000_1024cali_gpu3` | `quantized_scrn_brecq_pre_act_recon.pth`、`quantized_scrn_brecq.pth` | `checkpoints/quantized/mixed_precision/ne007c-original/` | 保留，人工 mixed precision 结构组合实验 |

## Packed 部署格式

| object_id | source directory | 完整包目标 | 处理判断 |
| --- | --- | --- | --- |
| `w4a32-packed` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE000_1_packed_deployment_equivalence/w4a32_packed/e007_normalized_w4a32_single_gpu1_final/` | `checkpoints/packed/w4a32/` | 保留，W4A32 packed 导出和恢复一致性 |
| `w4a8-packed` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE000_1_packed_deployment_equivalence/w4a8_packed/ne000_normalized_w4a8_tensor_a5000_final/` | `checkpoints/packed/w4a8/` | 保留，W4A8 packed 导出和恢复一致性 |
| `w4a4-packed` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE000_1_packed_deployment_equivalence/w4a4_packed/ne000_2_normalized_w4a4_tensor_a5000_final/` | `checkpoints/packed/w4a4/` | 保留，W4A4 packed 导出和恢复一致性 |

## NE009 checkpoint

| object_id | source run directory | checkpoint 文件 | 完整包目标 | 处理判断 |
| --- | --- | --- | --- | --- |
| `w4a4-fixed` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/20260518_152044_ne009_w4a4_fixed_selector_realization_g4_a5000_1024cali` | `quantized_scrn_brecq_pre_act_recon.pth`、`quantized_scrn_brecq.pth` | `checkpoints/quantized/ne009/w4a4-fixed/` | 保留 |
| `w4a8-fixed` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/20260518_173854_ne009_w4a8_fixed_selector_realization_g4_a5000_1024cali` | `quantized_scrn_brecq_pre_act_recon.pth`、`quantized_scrn_brecq.pth` | `checkpoints/quantized/ne009/w4a8-fixed/` | 保留 |
| `ne006r-fixed` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/20260518_152044_ne009_ne006r_fixed_selector_realization_g4_a5000_1024cali` | `quantized_scrn_brecq_pre_act_recon.pth`、`quantized_scrn_brecq.pth` | `checkpoints/quantized/ne009/ne006r-fixed/` | 保留 |
| `budget-500` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/20260518_152044_ne009_budget_500_selector_realization_g4_a5000_1024cali` | `quantized_scrn_brecq_pre_act_recon.pth`、`quantized_scrn_brecq.pth` | `checkpoints/quantized/ne009/budget-500/` | 保留 |
| `ne007a-fixed` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/20260518_161153_ne009_ne007a_fixed_selector_realization_g4_a5000_1024cali` | `quantized_scrn_brecq_pre_act_recon.pth`、`quantized_scrn_brecq.pth` | `checkpoints/quantized/ne009/ne007a-fixed/` | 保留 |
| `budget-640` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/20260518_161153_ne009_budget_640_selector_realization_g4_a5000_1024cali` | `quantized_scrn_brecq_pre_act_recon.pth`、`quantized_scrn_brecq.pth` | `checkpoints/quantized/ne009/budget-640/` | 待确认 |
| `budget-680` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/20260518_161153_ne009_budget_680_selector_realization_g4_a5000_1024cali` | `quantized_scrn_brecq_pre_act_recon.pth`、`quantized_scrn_brecq.pth` | `checkpoints/quantized/ne009/budget-680/` | 待确认 |
| `ne007g-fixed` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/20260518_165343_ne009_ne007g_fixed_selector_realization_g4_a5000_1024cali` | `quantized_scrn_brecq_pre_act_recon.pth`、`quantized_scrn_brecq.pth` | `checkpoints/quantized/ne009/ne007g-fixed/` | 待确认 |
| `ne007i-fixed` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/20260518_165343_ne009_ne007i_fixed_selector_realization_g4_a5000_1024cali` | `quantized_scrn_brecq_pre_act_recon.pth`、`quantized_scrn_brecq.pth` | `checkpoints/quantized/ne009/ne007i-fixed/` | 待确认，可与 `ne007g-fixed` 二选一 |
| `ne007c-fixed` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/20260518_165343_ne009_ne007c_fixed_selector_realization_g4_a5000_1024cali` | `quantized_scrn_brecq_pre_act_recon.pth`、`quantized_scrn_brecq.pth` | `checkpoints/quantized/ne009/ne007c-fixed/` | 待确认 |

## 排除项

- `epoch_*.pth` 不默认进入完整包。
- `latest.pth` 不默认进入完整包。
- 名称含 `smoke` 的 checkpoint 不进入完整包。
- 不复制整个 `runs/` 目录。
- checkpoint 实际复制和 SHA256 校验留到阶段 10。
