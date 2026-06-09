# 论文模型资产补齐审计

日期：2026-06-09

## 本轮目标

本轮目标是根据论文正文、图件来源和用户确认的最终模型路径，重新检查完整包是否保留了论文复现真正需要的模型、结果和 packed 部署资产。

本轮只做只读核对和文档记录，不复制、不删除、不移动大文件。原仓库仍保持只读；新仓库只修改文档、日志和清单。

## 审计结论

阶段 11C 审计时，当前完整包还不能视为最终论文模型资产闭包。阶段 11B 已修正 W4A8/W4A4 主实验来源，但根据用户提供的最终模型路径，还需要在后续补齐或调整以下内容：

1. W4A32 应优先切换为论文图件和源日志反复引用的单卡 run `20260509_144941_normalized_w4a32_1024cali_w20000_single_gpu1`。
2. W4A32 完整包当前只保留 `pre_recon.pth` 和 `final.pth`，缺少 `quantized_scrn_brecq_weight_recon.pth`。
3. 原始 NE006r rerun2 是 A4-G4 低显存参考模型，不等同于 NE009 `ne006r-fixed`，当前完整包未独立保留。
4. 原始 NE007a、NE007b、NE007c 是人工 mixed precision 结构组合实验，当前完整包未独立保留。
5. NE009 主线对象应为 `ne006r-fixed`、`budget-500`、`ne007a-fixed`；`w4a4-fixed`、`w4a8-fixed`、`ne007c-fixed` 应降级为可选或诊断 anchor。
6. corrected `w4a8-fixed` 必须使用 `20260518_173854` run；第一次 `20260518_171000` run 只应作为无效 run 记录，不应进入最终完整包。
7. W4A32/W4A8/W4A4 packed 部署格式目录在源仓库存在，但当前完整包未复制。若论文保留模型大小、packed 导出或恢复一致性表，应补入完整包。
8. 诊断表和附加图件除 checkpoint 外，还依赖 diagnostics/eval JSON、summary 和开发日志，需要在后续文档一致性审计中继续核对。

## 用户确认后的补齐执行状态

用户已确认按推荐清单补齐完整包模型资产，且暂不删除已有 NE009 fixed 资产。阶段 11C 后续已完成以下补齐：

- 新增 W4A32 单卡主来源：`checkpoints/quantized/w4a32-single/`、`results_reference/full_jsonl/w4a32-single/`、`results_reference/verification/w4a32-single/`。
- 保留原 W4A32 分布式 run 资产为旁证：`checkpoints/quantized/w4a32/`、`results_reference/full_jsonl/w4a32/`。
- 新增原始 NE006r rerun2：`checkpoints/quantized/activation_granularity/ne006r-rerun2/`、`results_reference/full_jsonl/activation_granularity/ne006r-rerun2/`、`results_reference/verification/activation_granularity/ne006r-rerun2/`。
- 新增原始 NE007a/b/c：`checkpoints/quantized/mixed_precision/ne007a-original/`、`ne007b-original/`、`ne007c-original/` 及对应 full JSONL 和 verification。
- 新增 W4A32/W4A8/W4A4 packed 部署格式：`checkpoints/packed/w4a32/`、`w4a8/`、`w4a4/`。

补齐后的完整包数量基准：

- checkpoint `.pth`：30 个。
- packed `.bin`：6 个。
- 完整 `per_sample_metrics.jsonl`：14 个。
- 完整 `metrics.json`：14 个。
- verification JSON：15 个。

`SHA256SUMS.txt` 已重新生成并校验通过，阶段 11C 后续完成时条目数为 12392。阶段 11D 补齐默认评估样本后，当前条目数为 12394。

## 源仓库只读核对结果

以下路径均以原仓库 `SCRN_BRECQ_app/` 为根记录。

| 对象 | 源路径 | 关键文件核对 | 结论 |
| --- | --- | --- | --- |
| FP32 基准 | `scrn_repro/runs/train/20260508_194718_paper5_energy_filtered_perpatch_absmax_10750_ddp3_seed20260425_nodecay_lr1e-3/checkpoints/best.pth` | `best.pth` 存在 | 已可作为 FP32 基准来源 |
| W4A32 单卡主 run | `scrn_brecq/runs/quant/20260509_144941_normalized_w4a32_1024cali_w20000_single_gpu1/` | `quantized_scrn_brecq_pre_recon.pth`、`quantized_scrn_brecq_weight_recon.pth`、`quantized_scrn_brecq.pth`、`verification.json` 存在 | 建议作为论文 W4A32 主来源 |
| W4A32 当前完整包来源 | `scrn_brecq/runs/quant/20260509_182611_normalized_w4a32_1024cali_w20000_dist4_bsz32_global128/` | 三个 checkpoint 与 `verification.json` 存在 | 可保留为分布式重跑旁证，但不应替代论文图件主来源 |
| 原始 W4A8 | `scrn_brecq/runs/activation_quantization/NE000_0_normalized_w4a8_activation_reconstruction/quant/20260509_213701_normalized_w4a8_tensor_a5000_1024cali_single_gpu1/` | `pre_act_recon`、`final`、`verification_pre_act_recon.json`、`verification_final.json` 存在 | 已是论文 W4A8 主实验来源 |
| 原始 W4A4 | `scrn_brecq/runs/activation_quantization/NE000_2_normalized_w4a4_activation_reconstruction_probe/quant/20260509_232313_normalized_w4a4_tensor_a5000_1024cali_single_gpu1/` | `pre_act_recon`、`final`、`verification_pre_act_recon.json`、`verification_final.json` 存在 | 已是论文 W4A4 主实验来源 |
| 原始 NE006r rerun2 | `scrn_brecq/runs/activation_quantization/NE006_w4a4_activation_granularity/quant/20260512_194621_ne006r_w4a4_g4_stage145_conv2d_a5000_1024cali_gpu1_rerun2/` | `pre_act_recon`、`final`、`verification_final.json` 存在 | 应补充为 A4-G4 低显存参考 |
| 原始 NE007a | `scrn_brecq/runs/activation_quantization/NE007_w4a4_mixed_precision/quant/20260514_161909_ne007a_w4a4_stage145_conv2d_a8_group4_a5000_1024cali_gpu1/` | `pre_act_recon`、`final`、`verification_final.json` 存在 | 应补充为人工 mixed precision 方案 |
| 原始 NE007b | `scrn_brecq/runs/activation_quantization/NE007_w4a4_mixed_precision/quant/20260514_194239_ne007b_w4a4_stage145_g4_stage23_a8_group4_a5000_1024cali_gpu2/` | `pre_act_recon`、`final`、`verification_final.json` 存在 | 应补充为人工 mixed precision 方案 |
| 原始 NE007c | `scrn_brecq/runs/activation_quantization/NE007_w4a4_mixed_precision/quant/20260514_194135_ne007c_w4a4_all_conv2d_except_head_a8_group4_a5000_1024cali_gpu3/` | `pre_act_recon`、`final`、`verification_final.json` 存在 | 应补充为人工 mixed precision 方案 |
| NE009 `ne006r-fixed` | `scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/20260518_152044_ne009_ne006r_fixed_selector_realization_g4_a5000_1024cali/` | `pre_act_recon`、`final`、`verification_final.json` 存在 | 已属于 NE009 主线对象 |
| NE009 `budget-500` | `scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/20260518_152044_ne009_budget_500_selector_realization_g4_a5000_1024cali/` | `pre_act_recon`、`final`、`verification_final.json` 存在 | 已属于 NE009 主线对象 |
| NE009 `ne007a-fixed` | `scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/20260518_161153_ne009_ne007a_fixed_selector_realization_g4_a5000_1024cali/` | `pre_act_recon`、`final`、`verification_final.json` 存在 | 已属于 NE009 主线对象 |
| NE009 `ne007c-fixed` | `scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/20260518_165343_ne009_ne007c_fixed_selector_realization_g4_a5000_1024cali/` | `pre_act_recon`、`final`、`verification_final.json` 存在 | 可选高质量 anchor |
| NE009 `w4a4-fixed` | `scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/20260518_152044_ne009_w4a4_fixed_selector_realization_g4_a5000_1024cali/` | `pre_act_recon`、`final`、`verification_final.json` 存在 | 可选或诊断对象，不是原始 W4A4 |
| NE009 corrected `w4a8-fixed` | `scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/20260518_173854_ne009_w4a8_fixed_selector_realization_g4_a5000_1024cali/` | `pre_act_recon`、`final`、`verification_final.json` 存在 | 可选或诊断对象，不是原始 W4A8 |
| NE009 invalid `w4a8-fixed` | `scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/20260518_171000_ne009_w4a8_fixed_selector_realization_g4_a5000_1024cali/` | 文件存在 | 不应迁移为最终资产 |

## Eval 与结果旁证

只读扫描确认以下对象均有对应 grid478 eval 旁证，通常包括 `metrics.json`、`per_sample_metrics.jsonl` 和 `summary.md`：

| 对象 | eval 旁证 |
| --- | --- |
| 原始 NE006r rerun2 | `scrn_brecq/runs/activation_quantization/NE006_w4a4_activation_granularity/eval/20260512_202217_ne006r_w4a4_g4_stage145_conv2d_grid478_seed20260507/` |
| 原始 NE007a | `scrn_brecq/runs/activation_quantization/NE007_w4a4_mixed_precision/eval/20260514_165845_ne007a_w4a4_stage145_conv2d_a8_grid478_seed20260507/` |
| 原始 NE007b | `scrn_brecq/runs/activation_quantization/NE007_w4a4_mixed_precision/eval/20260514_204456_ne007b_w4a4_stage145_g4_stage23_a8_grid478_seed20260507/` |
| 原始 NE007c | `scrn_brecq/runs/activation_quantization/NE007_w4a4_mixed_precision/eval/20260514_204456_ne007c_w4a4_all_conv2d_except_head_a8_grid478_seed20260507/` |
| NE009 `ne006r-fixed` | `scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/eval/20260518_155150_ne009_ne006r_fixed_grid478_seed20260507/` |
| NE009 `budget-500` | `scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/eval/20260518_155150_ne009_budget_500_grid478_seed20260507/` |
| NE009 `ne007a-fixed` | `scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/eval/20260518_163711_ne009_ne007a_fixed_grid478_seed20260507/` |
| NE009 `ne007c-fixed` | `scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/eval/20260518_173503_ne009_ne007c_fixed_grid478_seed20260507/` |
| NE009 `w4a4-fixed` | `scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/eval/20260518_155150_ne009_w4a4_fixed_grid478_seed20260507/` |
| NE009 corrected `w4a8-fixed` | `scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/eval/20260518_180215_ne009_w4a8_fixed_grid478_seed20260507/` |

## Packed 部署格式核对

源仓库存在三个 packed 部署格式目录，均包含 `weights.bin`、`aux_fp32.bin`、`manifest.json` 和 `summary.json`：

| 对象 | 源路径 | 当前完整包状态 | 建议 |
| --- | --- | --- | --- |
| W4A32 packed | `scrn_brecq/runs/activation_quantization/NE000_1_packed_deployment_equivalence/w4a32_packed/e007_normalized_w4a32_single_gpu1_final/` | 已复制 | `checkpoints/packed/w4a32/` |
| W4A8 packed | `scrn_brecq/runs/activation_quantization/NE000_1_packed_deployment_equivalence/w4a8_packed/ne000_normalized_w4a8_tensor_a5000_final/` | 已复制 | `checkpoints/packed/w4a8/` |
| W4A4 packed | `scrn_brecq/runs/activation_quantization/NE000_1_packed_deployment_equivalence/w4a4_packed/ne000_2_normalized_w4a4_tensor_a5000_final/` | 已复制 | `checkpoints/packed/w4a4/` |

## 当前完整包缺口

当前完整包已包含：

- FP32 `checkpoints/fp32/paper5/best.pth`
- W4A32 单卡主来源 `checkpoints/quantized/w4a32-single/pre_recon.pth`、`weight_recon.pth` 与 `final.pth`
- W4A32 分布式旁证 `checkpoints/quantized/w4a32/pre_recon.pth` 与 `final.pth`
- 原始 W4A8/W4A4 `checkpoints/quantized/activation_baseline/{w4a8-original,w4a4-original}/`
- NE009 `budget-500`、`ne006r-fixed`、`ne007a-fixed`、`w4a4-fixed`、`w4a8-fixed`
- 对应部分 full JSONL 与 verification

阶段 11C 审计时发现当前完整包未包含，用户确认后已补齐：

- W4A32 单卡 run 的 `quantized_scrn_brecq_weight_recon.pth`。
- 原始 NE006r rerun2 checkpoint、verification 和 full JSONL。
- 原始 NE007a/NE007b/NE007c checkpoint、verification 和 full JSONL。
- W4A32/W4A8/W4A4 packed 部署格式文件。

阶段 11C 后续仍未补齐：

- NE009 `ne007c-fixed` checkpoint 和 full JSONL。该对象仍按可选高质量 anchor 处理，未进入本轮推荐清单。

阶段 11C 后续已确认：

- 使用 W4A32 单卡 run 作为主来源，同时保留分布式重跑旁证。
- 暂不删除 NE009 `w4a4-fixed` 与 `w4a8-fixed` 的完整大文件，但文档口径保持为 selector/search realization 参考或诊断 anchor。
- SHA256 已在本轮大文件补复制之后重新生成并校验通过，阶段 11C 后续完成时条目数为 12392；阶段 11D 补齐默认评估样本后当前条目数为 12394。

## 后续建议

阶段 11C 后续已完成完整包论文模型资产补齐。下一步应：

1. 更新迁移日志、迁移清单和阶段验收报告。
2. 进入完整包数量和目录结构审计。
