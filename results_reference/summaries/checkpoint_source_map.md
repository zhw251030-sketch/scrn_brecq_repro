# Checkpoint 来源映射

## 定位

本文档记录论文复现 checkpoint 的源路径与完整包目标路径。所有 checkpoint 都不进入 GitHub；本文件只作为轻量来源映射公开。

## 主线 checkpoint

| object_id | source checkpoint | 完整包目标 | GitHub | 处理判断 |
| --- | --- | --- | --- | --- |
| `fp32` | `SCRN_BRECQ_app/scrn_repro/runs/train/20260508_194718_paper5_energy_filtered_perpatch_absmax_10750_ddp3_seed20260425_nodecay_lr1e-3/checkpoints/best.pth` | `checkpoints/fp32/paper5/best.pth` | 否 | 保留 |
| `w4a32-pre` | `SCRN_BRECQ_app/scrn_brecq/runs/quant/20260509_182611_normalized_w4a32_1024cali_w20000_dist4_bsz32_global128/checkpoints/quantized_scrn_brecq_pre_recon.pth` | `checkpoints/quantized/w4a32/pre_recon.pth` | 否 | 保留 |
| `w4a32-weight` | 同 run 的 `checkpoints/quantized_scrn_brecq_weight_recon.pth` | `checkpoints/quantized/w4a32/weight_recon.pth` | 否 | 可选 |
| `w4a32-final` | 同 run 的 `checkpoints/quantized_scrn_brecq.pth` | `checkpoints/quantized/w4a32/final.pth` | 否 | 保留 |

## 原始激活量化 checkpoint

| object_id | source run directory | checkpoint 文件 | 完整包目标 | 处理判断 |
| --- | --- | --- | --- | --- |
| `w4a8-original` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE000_0_normalized_w4a8_activation_reconstruction/quant/20260509_213701_normalized_w4a8_tensor_a5000_1024cali_single_gpu1` | `quantized_scrn_brecq_pre_act_recon.pth`、`quantized_scrn_brecq.pth`，另保留输入 `input_weight_recon.pth` | `checkpoints/quantized/activation_baseline/w4a8-original/` | 保留，论文 W4A8 主表和图件口径 |
| `w4a4-original` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE000_2_normalized_w4a4_activation_reconstruction_probe/quant/20260509_232313_normalized_w4a4_tensor_a5000_1024cali_single_gpu1` | `quantized_scrn_brecq_pre_act_recon.pth`、`quantized_scrn_brecq.pth`，另保留输入 `input_weight_recon.pth` | `checkpoints/quantized/activation_baseline/w4a4-original/` | 保留，论文 W4A4 主表和图件口径 |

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
