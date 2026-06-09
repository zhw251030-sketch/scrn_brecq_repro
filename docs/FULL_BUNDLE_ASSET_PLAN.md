# 完整包资产确认计划

阶段：10A
日期：2026-06-09

## 目标

本文件用于在复制任何大文件之前确认完整离线复现包的最终资产范围。阶段 10A 只生成清单，不复制原始 SEG-Y、NumPy 数据集、模型检查点、完整 JSONL、verification 输出或最终图件。

阶段 11C 后续补齐状态：

- 本文件的阶段 10C 表格保留当时的完整包复制决策，用于追踪历史。
- 阶段 11C 后续已按用户确认补入 W4A32 单卡 run、原始 NE006r rerun2、原始 NE007a/b/c 和 packed 三类目录。
- 当前 W4A32 主来源为单卡 run；原分布式 run 保留为旁证。
- 已复制后数量基准：checkpoint `.pth` 为 30 个，packed `.bin` 为 6 个，完整 `per_sample_metrics.jsonl` 为 14 个，完整 `metrics.json` 为 14 个，verification JSON 为 15 个。
- 若后续继续复制或删除大文件，必须同步重写本文件相关表格并重新生成 `SHA256SUMS.txt`。

完整包建议根目录：

```text
bundles/scrn_brecq_repro_full/
```

该目录受 `.gitignore` 保护，不进入 GitHub。后续阶段复制资产时，应保持完整包内目录结构与仓库根目录一致。

## 分类规则

| 分类 | 含义 | 后续动作 |
| --- | --- | --- |
| 必选 | 复现论文主表、主图或主要命令必须依赖 | 阶段 10B/10C/10D 复制并生成 SHA256 |
| 可选 | 支撑补充分析、过程说明或加速复现，但不是主线最小集 | 复制前再次由用户确认 |
| 排除 | 不支撑论文复现，或属于重复/失败/临时/缓存产物 | 不复制 |

## 数据资产

阶段 10B 状态：五个原始 SEG-Y/SGY 和三份最终主线数据集已复制到 `bundles/scrn_brecq_repro_full/`；阶段 11D 已补入默认量化评估样本 `data/intermediate/scrn_main_test/`；阶段 11D 已重新生成 SHA256。

### 必选原始 SEG-Y/SGY

| source | target | 字节数 | 分类 | 用途 |
| --- | --- | ---: | --- | --- |
| `Project/SCRN_quant/data/train/1997_2.5D_shots.segy` | `data/raw_segy/1997_2.5D_shots.segy` | 175046160 | 必选 | train、calibration |
| `Project/SCRN_quant/data/train/7m_shots_0201_0329.segy` | `data/raw_segy/7m_shots_0201_0329.segy` | 947884560 | 必选 | train、calibration |
| `Project/SCRN_quant/data/train/Anisotropic_FD_Model_Shots_part1.sgy` | `data/raw_segy/Anisotropic_FD_Model_Shots_part1.sgy` | 1937603600 | 必选 | train、calibration、test |
| `Project/SCRN_quant/data/train/Kerry3D.segy` | `data/raw_segy/Kerry3D.segy` | 1107042960 | 必选 | train、calibration、test |
| `Project/SCRN_quant/data/train/shots0001_0200.segy` | `data/raw_segy/shots0001_0200.segy` | 1980212400 | 必选 | train、calibration、test、图件 |

### 必选最终数据集

| source | target | 样本数 | 分类 | 用途 |
| --- | --- | ---: | --- | --- |
| `SCRN_BRECQ_app/scrn_repro/datasets/scrn_paper5_energy_filtered_perpatch_absmax_train_10750/` | `data/full/scrn_paper5_energy_filtered_perpatch_absmax_train_10750/` | 10750 | 必选 | SCRN FP32 训练 |
| `SCRN_BRECQ_app/scrn_repro/datasets/scrn_paper5_energy_filtered_perpatch_absmax_cali_1024_stratified/` | `data/full/scrn_paper5_energy_filtered_perpatch_absmax_cali_1024_stratified/` | 1024 | 必选 | BRECQ 校准 |
| `SCRN_BRECQ_app/scrn_repro/datasets/scrn_paper5_energy_filtered_perpatch_absmax_test_478/` | `data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478/` | 478 | 必选 | 固定网格评估与图件 |

### 必选默认评估样本

| source | target | 分类 | 用途 |
| --- | --- | --- | --- |
| `SCRN-main/test_data/clear.npy` | `data/intermediate/scrn_main_test/clear.npy` | 必选 | W4A32/激活量化默认单样本评估 clean 输入 |
| `SCRN-main/test_data/noise_and_miss.npy` | `data/intermediate/scrn_main_test/noise_and_miss.npy` | 必选 | W4A32/激活量化默认单样本评估 degraded 输入 |

### 可选中间数据

| target | 分类 | 判断 |
| --- | --- | --- |
| `data/intermediate/scrn_paper5_energy_filtered_train_10750/` | 可选 | 如需从中间数据快速重建最终 per-patch absmax 数据集，可复制 |
| `data/intermediate/scrn_paper5_energy_filtered_cali_1024_stratified/` | 可选 | 同上 |
| `data/intermediate/scrn_paper5_energy_filtered_test_478/` | 可选 | 同上 |

建议：完整包默认保留原始 SEG-Y、最终主线数据集和 `scrn_main_test` 默认评估样本即可；其它中间数据不默认复制，以减少体积和重复。

## 模型检查点资产

阶段 10C 状态：必选 FP32、W4A32 和 NE009 主线 checkpoint 已复制到 `bundles/scrn_brecq_repro_full/`；可选 checkpoint 未复制；阶段 10E 已生成 SHA256。阶段 11B 已追加论文原始 W4A8/W4A4 激活量化 checkpoint 并重新生成 SHA256。阶段 11C 后续已补入 W4A32 单卡主 run、原始 NE006r、原始 NE007a/b/c 和 packed 三类目录。

### 必选 checkpoint

| object_id | source | target | 分类 | 用途 |
| --- | --- | --- | --- | --- |
| `fp32` | `SCRN_BRECQ_app/scrn_repro/runs/train/20260508_194718_paper5_energy_filtered_perpatch_absmax_10750_ddp3_seed20260425_nodecay_lr1e-3/checkpoints/best.pth` | `checkpoints/fp32/paper5/best.pth` | 必选 | FP32 主线模型 |
| `w4a32-single-pre` | `SCRN_BRECQ_app/scrn_brecq/runs/quant/20260509_144941_normalized_w4a32_1024cali_w20000_single_gpu1/checkpoints/quantized_scrn_brecq_pre_recon.pth` | `checkpoints/quantized/w4a32-single/pre_recon.pth` | 必选 | W4A32 单卡主来源 pre/final 对比 |
| `w4a32-single-weight` | `SCRN_BRECQ_app/scrn_brecq/runs/quant/20260509_144941_normalized_w4a32_1024cali_w20000_single_gpu1/checkpoints/quantized_scrn_brecq_weight_recon.pth` | `checkpoints/quantized/w4a32-single/weight_recon.pth` | 必选 | W4A32 权重重建过程 checkpoint |
| `w4a32-single-final` | `SCRN_BRECQ_app/scrn_brecq/runs/quant/20260509_144941_normalized_w4a32_1024cali_w20000_single_gpu1/checkpoints/quantized_scrn_brecq.pth` | `checkpoints/quantized/w4a32-single/final.pth` | 必选 | W4A32 单卡 final |
| `w4a32-dist4` | `SCRN_BRECQ_app/scrn_brecq/runs/quant/20260509_182611_normalized_w4a32_1024cali_w20000_dist4_bsz32_global128/checkpoints/` | `checkpoints/quantized/w4a32/` | 必选 | 分布式重跑旁证，保留 pre/final |
| `w4a8-original` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE000_0_normalized_w4a8_activation_reconstruction/quant/20260509_213701_normalized_w4a8_tensor_a5000_1024cali_single_gpu1/checkpoints/` | `checkpoints/quantized/activation_baseline/w4a8-original/` | 必选 | 论文原始 W4A8 主实验 |
| `w4a4-original` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE000_2_normalized_w4a4_activation_reconstruction_probe/quant/20260509_232313_normalized_w4a4_tensor_a5000_1024cali_single_gpu1/checkpoints/` | `checkpoints/quantized/activation_baseline/w4a4-original/` | 必选 | 论文原始 W4A4 主实验 |
| `ne006r-rerun2` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE006_w4a4_activation_granularity/quant/20260512_194621_ne006r_w4a4_g4_stage145_conv2d_a5000_1024cali_gpu1_rerun2/checkpoints/` | `checkpoints/quantized/activation_granularity/ne006r-rerun2/` | 必选 | 原始 A4-G4 低显存参考 |
| `ne007a-original` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE007_w4a4_mixed_precision/quant/20260514_161909_ne007a_w4a4_stage145_conv2d_a8_group4_a5000_1024cali_gpu1/checkpoints/` | `checkpoints/quantized/mixed_precision/ne007a-original/` | 必选 | 人工 mixed precision 结构组合实验 |
| `ne007b-original` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE007_w4a4_mixed_precision/quant/20260514_194239_ne007b_w4a4_stage145_g4_stage23_a8_group4_a5000_1024cali_gpu2/checkpoints/` | `checkpoints/quantized/mixed_precision/ne007b-original/` | 必选 | 人工 mixed precision 结构组合实验 |
| `ne007c-original` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE007_w4a4_mixed_precision/quant/20260514_194135_ne007c_w4a4_all_conv2d_except_head_a8_group4_a5000_1024cali_gpu3/checkpoints/` | `checkpoints/quantized/mixed_precision/ne007c-original/` | 必选 | 人工 mixed precision 结构组合实验 |
| `w4a4-fixed` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/20260518_152044_ne009_w4a4_fixed_selector_realization_g4_a5000_1024cali/checkpoints/` | `checkpoints/quantized/ne009/w4a4-fixed/` | 必选 | NE009 selector realization 参考 |
| `w4a8-fixed` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/20260518_173854_ne009_w4a8_fixed_selector_realization_g4_a5000_1024cali/checkpoints/` | `checkpoints/quantized/ne009/w4a8-fixed/` | 必选 | NE009 selector realization 参考 |
| `ne007a-fixed` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/20260518_161153_ne009_ne007a_fixed_selector_realization_g4_a5000_1024cali/checkpoints/` | `checkpoints/quantized/ne009/ne007a-fixed/` | 必选 | 论文选择性 A8 主方案 |
| `ne006r-fixed` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/20260518_152044_ne009_ne006r_fixed_selector_realization_g4_a5000_1024cali/checkpoints/` | `checkpoints/quantized/ne009/ne006r-fixed/` | 必选 | 低显存全 A4/g4 参考点 |
| `budget-500` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/20260518_152044_ne009_budget_500_selector_realization_g4_a5000_1024cali/checkpoints/` | `checkpoints/quantized/ne009/budget-500/` | 必选 | 500 MiB 预算 mixed 结果 |

NE000 原始激活量化目录应复制：

```text
input_weight_recon.pth
pre_act_recon.pth
final.pth
quant_config.json
quant_metrics.json
quant_summary.md
```

NE009 目录应只复制以下两个文件：

```text
quantized_scrn_brecq_pre_act_recon.pth
quantized_scrn_brecq.pth
```

不复制同一 run 下的其它历史产物。

### 可选 checkpoint

| object_id | target | 分类 | 复制条件 |
| --- | --- | --- | --- |
| `budget-640` | `checkpoints/quantized/ne009/budget-640/` | 可选 | 若保留预算填充表或补充曲线，则复制 |
| `budget-680` | `checkpoints/quantized/ne009/budget-680/` | 可选 | 同上 |
| `ne007g-fixed` | `checkpoints/quantized/ne009/ne007g-fixed/` | 可选 | 若需要 677 MiB 高质量折中点，则复制 |
| `ne007i-fixed` | `checkpoints/quantized/ne009/ne007i-fixed/` | 可选 | 与 `ne007g-fixed` 等价时建议二选一 |
| `ne007c-fixed` | `checkpoints/quantized/ne009/ne007c-fixed/` | 可选 | 若需要高质量 mixed anchor，则复制 |

### 排除 checkpoint

| 类型 | 判断 |
| --- | --- |
| `epoch_*.pth` | 排除，主线以 `best.pth` 或 final checkpoint 支撑 |
| `latest.pth` | 排除，除非后续验证证明必须保留 |
| 名称含临时检查标识的 run checkpoint | 排除 |
| `ne007b-fixed` checkpoint | 排除，当前只保留负结果摘要 |
| 整个 `runs/` 目录 | 排除 |

## 结果与 JSONL 资产

阶段 10C 状态：FP32、W4A32 和 NE009 五个主线对象的完整 `metrics.json` 与 `per_sample_metrics.jsonl` 已复制到 `bundles/scrn_brecq_repro_full/`；可选 selector 完整结果未复制；阶段 10E 已生成 SHA256。阶段 11B 已追加论文原始 W4A8/W4A4 完整结果。阶段 11C 后续已追加 W4A32 单卡、原始 NE006r 和原始 NE007a/b/c 完整结果。

### 必选完整结果

| object_id | source | target | 分类 |
| --- | --- | --- | --- |
| `fp32` | `SCRN_BRECQ_app/scrn_repro/runs/test_multi/20260508_212429_fp32_nodecay_matching_normalized_grid478_seed20260507/metrics.json` 与 `per_sample_metrics.jsonl` | `results_reference/full_jsonl/fp32/` | 必选 |
| `w4a32-single` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/E007_normalized_w4a32_baseline/eval/20260509_153415_normalized_w4a32_single_gpu1_grid478_seed20260507/metrics.json` 与 `per_sample_metrics.jsonl` | `results_reference/full_jsonl/w4a32-single/` | 必选 |
| `w4a32-dist4` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/E009_normalized_w4a32_dist4_global128_probe/eval/20260509_202444_normalized_w4a32_dist4_bsz32_global128_grid478_seed20260507/metrics.json` 与 `per_sample_metrics.jsonl` | `results_reference/full_jsonl/w4a32/` | 必选，分布式重跑旁证 |
| `w4a8-original` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE000_0_normalized_w4a8_activation_reconstruction/eval/20260509_221644_normalized_w4a8_tensor_a5000_grid478_seed20260507/metrics.json` 与 `per_sample_metrics.jsonl` | `results_reference/full_jsonl/activation_baseline/w4a8-original/` | 必选 |
| `w4a4-original` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE000_2_normalized_w4a4_activation_reconstruction_probe/eval/20260509_234948_normalized_w4a4_tensor_a5000_grid478_seed20260507/metrics.json` 与 `per_sample_metrics.jsonl` | `results_reference/full_jsonl/activation_baseline/w4a4-original/` | 必选 |
| `ne006r-rerun2` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE006_w4a4_activation_granularity/eval/20260512_202217_ne006r_w4a4_g4_stage145_conv2d_grid478_seed20260507/metrics.json` 与 `per_sample_metrics.jsonl` | `results_reference/full_jsonl/activation_granularity/ne006r-rerun2/` | 必选 |
| `ne007a-original` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE007_w4a4_mixed_precision/eval/20260514_165845_ne007a_w4a4_stage145_conv2d_a8_grid478_seed20260507/metrics.json` 与 `per_sample_metrics.jsonl` | `results_reference/full_jsonl/mixed_precision/ne007a-original/` | 必选 |
| `ne007b-original` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE007_w4a4_mixed_precision/eval/20260514_204456_ne007b_w4a4_stage145_g4_stage23_a8_grid478_seed20260507/metrics.json` 与 `per_sample_metrics.jsonl` | `results_reference/full_jsonl/mixed_precision/ne007b-original/` | 必选 |
| `ne007c-original` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE007_w4a4_mixed_precision/eval/20260514_204456_ne007c_w4a4_all_conv2d_except_head_a8_grid478_seed20260507/metrics.json` 与 `per_sample_metrics.jsonl` | `results_reference/full_jsonl/mixed_precision/ne007c-original/` | 必选 |
| `w4a4-fixed` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/eval/20260518_155150_ne009_w4a4_fixed_grid478_seed20260507/metrics.json` 与 `per_sample_metrics.jsonl` | `results_reference/full_jsonl/ne009/w4a4-fixed/` | 必选 |
| `w4a8-fixed` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/eval/20260518_180215_ne009_w4a8_fixed_grid478_seed20260507/metrics.json` 与 `per_sample_metrics.jsonl` | `results_reference/full_jsonl/ne009/w4a8-fixed/` | 必选 |
| `ne007a-fixed` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/eval/20260518_163711_ne009_ne007a_fixed_grid478_seed20260507/metrics.json` 与 `per_sample_metrics.jsonl` | `results_reference/full_jsonl/ne009/ne007a-fixed/` | 必选 |
| `ne006r-fixed` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/eval/20260518_155150_ne009_ne006r_fixed_grid478_seed20260507/metrics.json` 与 `per_sample_metrics.jsonl` | `results_reference/full_jsonl/ne009/ne006r-fixed/` | 必选 |
| `budget-500` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/eval/20260518_155150_ne009_budget_500_grid478_seed20260507/metrics.json` 与 `per_sample_metrics.jsonl` | `results_reference/full_jsonl/ne009/budget-500/` | 必选 |

### 可选完整结果

| object_id | target | 分类 | 复制条件 |
| --- | --- | --- | --- |
| `budget-640` | `results_reference/full_jsonl/ne009/budget-640/` | 可选 | 与可选 checkpoint 同步 |
| `budget-680` | `results_reference/full_jsonl/ne009/budget-680/` | 可选 | 与可选 checkpoint 同步 |
| `ne007g-fixed` | `results_reference/full_jsonl/ne009/ne007g-fixed/` | 可选 | 与可选 checkpoint 同步 |
| `ne007i-fixed` | `results_reference/full_jsonl/ne009/ne007i-fixed/` | 可选 | 与可选 checkpoint 同步 |
| `ne007c-fixed` | `results_reference/full_jsonl/ne009/ne007c-fixed/` | 可选 | 与可选 checkpoint 同步 |

`ne007b-fixed` 不默认复制完整 JSONL，只保留 GitHub 轻量摘要。

## Verification 资产

阶段 10C 状态：W4A32 `verification.json` 与 NE009 五个主线对象的 `verification_final.json` 已复制到 `bundles/scrn_brecq_repro_full/`。阶段 11B 已追加论文原始 W4A8/W4A4 的 `verification_pre_act_recon.json` 与 `verification_final.json`。阶段 11C 后续已追加 W4A32 单卡、原始 NE006r 和原始 NE007a/b/c verification。

| 类型 | target | 分类 | 后续动作 |
| --- | --- | --- | --- |
| W4A32 checkpoint verification | `results_reference/verification/w4a32/` | 必选 | 若源 verification 不完整，则阶段 10C 重新运行并记录 |
| W4A32 单卡 checkpoint verification | `results_reference/verification/w4a32-single/` | 必选 | 论文 W4A32 主来源 verification |
| 原始 W4A8/W4A4 checkpoint verification | `results_reference/verification/activation_baseline/<object_id>/` | 必选 | 覆盖 `w4a8-original` 与 `w4a4-original` 的 pre/final verification |
| 原始 NE006r checkpoint verification | `results_reference/verification/activation_granularity/ne006r-rerun2/` | 必选 | 原始 A4-G4 低显存参考 verification |
| 原始 NE007a/b/c checkpoint verification | `results_reference/verification/mixed_precision/<object_id>/` | 必选 | 人工 mixed precision 结构组合实验 verification |
| NE009 必选 checkpoint verification | `results_reference/verification/ne009/<object_id>/` | 必选 | 覆盖 `w4a4-fixed`、`w4a8-fixed`、`ne007a-fixed`、`ne006r-fixed`、`budget-500` |
| NE009 可选 checkpoint verification | `results_reference/verification/ne009/<object_id>/` | 可选 | 与可选 checkpoint 同步 |

## 资源与显存分析资产

阶段 10C 状态：W4A32 `summary.md`、W4A32 量化 `metrics.json`、NE008 `model_deployment_estimates.json`、`bitwidth_inventory.json` 和 `combined_policy_summary.json` 已复制到完整包目录；memory composition 相关 JSON 仍为可选，未复制。阶段 11C 后续已补入 W4A32/W4A8/W4A4 packed 部署格式文件。

| source | target | 分类 | 用途 |
| --- | --- | --- | --- |
| `SCRN_BRECQ_app/scrn_brecq/runs/quant/20260509_144941_normalized_w4a32_1024cali_w20000_single_gpu1/summary.md` | `checkpoints/quantized/w4a32-single/quant_summary.md` | 必选 | W4A32 单卡存储/模型大小说明 |
| 同 run 的 `metrics.json` | `checkpoints/quantized/w4a32-single/quant_metrics.json` | 必选 | W4A32 单卡资源统计 |
| W4A32/W4A8/W4A4 packed 目录 | `checkpoints/packed/<object_id>/` | 必选 | packed 导出、恢复一致性和存储组成 |
| W4A32 分布式重跑 summary/metrics | `results_reference/full_jsonl/w4a32/` | 必选，旁证 | 保留阶段 10C 已复制内容 |
| `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE008_memory_profiling/deployment_estimates/20260518_004624_ne008h_existing_ne007_all_candidate_deployment_estimate/model_deployment_estimates.json` | `results_reference/resource_analysis/ne008/model_deployment_estimates.json` | 必选 | 理论 packed memory 来源 |
| 同目录 `bitwidth_inventory.json` | `results_reference/resource_analysis/ne008/bitwidth_inventory.json` | 必选 | bitwidth inventory 来源 |
| `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE008_memory_profiling/multi_baseline_a8_search/20260518_132947_ne008h_2_budget_sweep_protocol_v1_budget_fill_final/combined_policy_summary.json` | `results_reference/resource_analysis/ne008/combined_policy_summary.json` | 必选 | budget search 来源 |
| memory composition 相关 JSON | `results_reference/resource_analysis/ne008/` | 可选 | 若论文保留资源组成图或补充表，则复制 |

不复制整个 `NE008_memory_profiling/` 目录。

## 最终图件资产

阶段 10D 状态：四张最终实验图件已从 `paper/figures/` 复制到 `bundles/scrn_brecq_repro_full/paper_artifacts/final_figures/`；模型结构图和未引用 PDF 未复制；阶段 10E 已生成 SHA256。

### 已复制必选最终图件

| source | target | 分类 | 说明 |
| --- | --- | --- | --- |
| `paper/figures/fp32_example.png` | `paper_artifacts/final_figures/fp32_example.png` | 必选 | 已按用户确认复制到完整包 |
| `paper/figures/w4a32_visual_results.png` | `paper_artifacts/final_figures/w4a32_visual_results.png` | 必选 | 已按用户确认复制到完整包 |
| `paper/figures/w4a8_visual_results.png` | `paper_artifacts/final_figures/w4a8_visual_results.png` | 必选 | 已按用户确认复制到完整包，来源口径为论文原始 W4A8 |
| `paper/figures/w4a4_visual_results.png` | `paper_artifacts/final_figures/w4a4_visual_results.png` | 必选 | 已按用户确认复制到完整包，来源口径为论文原始 W4A4 |

### 图件排除与待确认

| 对象 | 判断 |
| --- | --- |
| `paper/figures/scrn_network_structure.png` | 用户已说明模型结构图不用管，排除 |
| `paper/figures/empty-resolution.pdf` | 未发现论文正文明确引用，排除 |
| 原仓库 `paper_artifacts/experiments/*/final/` | 当前只有 README，没有最终图件本体 |
| 原仓库 `paper_artifacts/experiments/**/candidates/` | 不整目录复制；若用户不认可本地论文图，才从候选图中单独选择 |

## SHA256 计划

阶段 11D 状态：补齐默认量化评估样本后，已重新生成并校验 `SHA256SUMS.txt`。当前条目数为 12394；数量基准为 checkpoint `.pth` 30 个、packed `.bin` 6 个、完整 JSONL 14 个、完整 metrics 14 个、verification JSON 15 个、默认评估 `.npy` 2 个。

阶段 10E 已在完整包根目录生成：

```text
SHA256SUMS.txt
```

实际覆盖包括：

- `data/raw_segy/*`
- `data/full/*/manifest.json`
- `data/full/*/*.npy`
- `checkpoints/**/*.pth`
- `results_reference/full_jsonl/**/*.jsonl`
- `results_reference/verification/**/*.json`
- `results_reference/resource_analysis/**/*.json`
- `paper_artifacts/final_figures/*`

## 完整包阶段执行状态

| 阶段 | 动作 | 当前状态 |
| --- | --- | --- |
| 10B | 复制原始 SEG-Y 和最终主线数据集 | 已完成 |
| 10C | 复制 checkpoint、完整 JSONL、verification 和资源分析文件 | 已完成 |
| 10D | 复制或确认最终图件 | 已完成 |
| 10E | 生成 SHA256、做完整包验证和 Git 忽略检查 | 已完成 |
| 11B | 补齐论文原始 W4A8/W4A4 资产 | 已完成 |
| 11C | 补齐 W4A32 单卡、原始 NE006r、原始 NE007a/b/c 和 packed 资产 | 已完成 |
| 11D | 补齐默认评估样本并重新校验完整包 | 已完成 |
| 10F | 生成压缩包、发布前检查和远端发布准备 | 待执行 |

已确认并执行：

1. 中间 energy-filtered 数据不默认复制，仅保留最终主线数据集和默认评估样本。
2. W4A32 单卡 `weight_recon.pth` 已作为必选 checkpoint 复制。
3. `budget-640`、`budget-680`、`ne007g-fixed`、`ne007i-fixed`、`ne007c-fixed` 不进入当前必选完整包。
4. 最终图件直接使用 `paper/figures/` 中的四张论文图，阶段 10D 已复制。
