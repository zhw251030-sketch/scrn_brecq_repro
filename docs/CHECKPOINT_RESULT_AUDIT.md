# 模型检查点与结果候选审计

## 定位

本文档是阶段 7A 的只读审计结果，用于回答“论文复现到底需要哪些 checkpoint 和结果文件”。本阶段只审计和记录候选，不复制 `.pth`、`.jsonl`、`.npy`、完整 run 目录或图件。

阶段 11C 后续补齐状态：

- 本文件保留阶段 7A/11B 的候选判断和结果口径，用于追踪历史。
- 阶段 11C 已根据用户确认补入 W4A32 单卡 run、原始 NE006r rerun2、原始 NE007a/b/c 和 W4A32/W4A8/W4A4 packed 部署格式。
- W4A32 主表来源已从分布式 E009 run 切换为单卡 E007 run；原分布式 W4A32 资产保留为完整包旁证。
- 新的缺口审计以 `docs/repro_audit/PAPER_MODEL_ASSET_ALIGNMENT_AUDIT.md` 为准。

阶段 7 后续拆分为：

- 阶段 7A：只读审计 checkpoint、metrics、summary、verification 和 JSONL 候选。
- 阶段 7B：在确认候选后，迁移 GitHub 可公开的轻量结果摘要和 source map。
- 阶段 10：在制作完整包时复制必要 checkpoint、完整 JSONL 和 verification，并生成 `SHA256SUMS.txt`。

## 只读依据

本轮只读审计来源包括：

- `SCRN_BRECQ_app/scrn_repro/runs/train/`
- `SCRN_BRECQ_app/scrn_repro/runs/test_multi/`
- `SCRN_BRECQ_app/scrn_brecq/runs/quant/`
- `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/E009_normalized_w4a32_dist4_global128_probe/`
- `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE008_memory_profiling/`
- `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/`
- `docs/PAPER_REPRO_MAPPING.md`
- `docs/QUANT_EXPERIMENT_OVERVIEW.md`

源仓库仍保持只读，本阶段没有修改源仓库。

## 结果口径

本阶段统一采用固定测试集 `paper5_energy_filtered_perpatch_absmax_478` 和固定退化网格。网格评估规模为 `478 x 25 = 11950`。

字段口径如下：

- FP32 单独评估：`output_snr_db_mean`、`output_ssim_mean`。
- 量化模型 pre-recon：`quant_pre_recon_snr_db_mean`、`quant_pre_recon_ssim_mean`。
- 量化模型 post/final recon：`quant_post_recon_snr_db_mean`、`quant_post_recon_ssim_mean`。
- FP32 reference in quant eval：`fp32_snr_db_mean`、`fp32_ssim_mean`。
- NE008 peak memory：理论 `ideal_packed protocol-v1` 估计，不是真实 packed backend 实测显存。

阶段 11B 口径修正：

- 论文 W4A8/W4A4 主表和图件对应 NE000 原始激活量化实验。
- NE009 `w4a8-fixed` 与 `w4a4-fixed` 是 selector/search realization 参考对象，不替代论文原始 W4A8/W4A4。
- NE009 `w4a4-fixed` 是 W4A4 峰值显存约束下加入局部 A8 的 mixed-precision 结果，不能称为纯 W4A4。

## 主表结果候选

以下结果是阶段 7B 生成公开主表摘要的候选。GitHub 应保留精简 CSV/JSON 和 source map；完整包可保留对应 `metrics.json`、`summary.md` 和必要 `per_sample_metrics.jsonl`。

| 对象 | 角色 | pre SNR | pre SSIM | final SNR | final SSIM | 样本数 | GitHub | 完整包 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| FP32 | 原始全精度基线 | 不适用 | 不适用 | 17.834604 | 0.964373 | 11950 | 是，主表摘要 | 是，metrics 与 JSONL |
| W4A32 | 权重量化基线 | 16.614250 | 0.935462 | 17.785582 | 0.964137 | 11950 | 是，主表摘要 | 是，单卡主 checkpoint、metrics、JSONL 与分布式旁证 |
| W4A8 original | 论文原始全激活 A8 主实验 | 17.372734 | 0.962674 | 17.449507 | 0.962868 | 11950 | 是，主表摘要 | 是，checkpoint、verification、metrics 与 JSONL |
| W4A4 original | 论文原始全激活 A4 主实验 | 11.172733 | 0.941492 | 12.914963 | 0.939563 | 11950 | 是，主表摘要 | 是，checkpoint、verification、metrics 与 JSONL |
| NE006R fixed | 低显存全 A4/g4 参考 | 12.958548 | 0.937353 | 13.871817 | 0.946828 | 11950 | 是，主表摘要 | 是，checkpoint、verification、metrics 与 JSONL |
| budget-500 | 500 MiB 预算 mixed 结果 | 13.526874 | 0.944163 | 14.421915 | 0.950700 | 11950 | 是，主表摘要 | 是，checkpoint、verification、metrics 与 JSONL |
| NE007A fixed | 论文选择性 A8 主方案 | 16.046810 | 0.962105 | 17.069269 | 0.962188 | 11950 | 是，主表摘要 | 是，checkpoint、verification、metrics 与 JSONL |
| budget-640 | 外部预算填充候选 | 15.160376 | 0.954300 | 15.855755 | 0.956379 | 11950 | 是，补充摘要 | 待确认是否保留 checkpoint |
| budget-680 | 外部预算填充候选 | 15.865627 | 0.959235 | 16.706197 | 0.960378 | 11950 | 是，补充摘要 | 待确认是否保留 checkpoint |
| NE007G fixed | 677 MiB 高质量折中 | 16.534532 | 0.962869 | 17.482280 | 0.962994 | 11950 | 是，补充摘要 | 待确认是否保留 checkpoint |
| NE007I fixed | 与 NE007G realization 后等价 | 16.534532 | 0.962869 | 17.482280 | 0.962994 | 11950 | 是，补充摘要 | 待确认是否保留 checkpoint |
| NE007C fixed | 高质量 mixed anchor | 16.653453 | 0.963059 | 17.600942 | 0.963345 | 11950 | 是，补充摘要 | 待确认是否保留 checkpoint |

论文正文与部分源结果存在口径差异，阶段 7B/11B 生成公开摘要时应保留 `paper_reported` 与 `source_run_measured` 两列，不能直接用最高结果覆盖论文表格：

- 论文 W4A8 重建后为 `17.45 / 0.9629`，对应 NE000 原始 W4A8 final `17.449507 / 0.962868`。
- 论文 W4A4 重建后为 `12.92 / 0.9396`，对应 NE000 原始 W4A4 final `12.914963 / 0.939563`。
- 论文 W4A4 + 选择性 A8 主汇总为 `17.07 / 0.9622`，对应 `ne007a-fixed`，不是最高的 `ne007c-fixed`。

## 结果来源候选

| 对象 | source metrics | source JSONL | 后续目标建议 |
| --- | --- | --- | --- |
| FP32 | `SCRN_BRECQ_app/scrn_repro/runs/test_multi/20260508_212429_fp32_nodecay_matching_normalized_grid478_seed20260507/metrics.json` | 同目录 `per_sample_metrics.jsonl` | GitHub：`results_reference/metrics/fp32_main.json`；完整包：`results_reference/full_jsonl/fp32/` |
| W4A32 | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/E007_normalized_w4a32_baseline/eval/20260509_153415_normalized_w4a32_single_gpu1_grid478_seed20260507/metrics.json` | 同目录 `per_sample_metrics.jsonl` | GitHub：主表摘要；完整包：`results_reference/full_jsonl/w4a32-single/` |
| W4A8 original | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE000_0_normalized_w4a8_activation_reconstruction/eval/20260509_221644_normalized_w4a8_tensor_a5000_grid478_seed20260507/metrics.json` | 同目录 `per_sample_metrics.jsonl` | GitHub：主表摘要；完整包：`results_reference/full_jsonl/activation_baseline/w4a8-original/` |
| W4A4 original | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE000_2_normalized_w4a4_activation_reconstruction_probe/eval/20260509_234948_normalized_w4a4_tensor_a5000_grid478_seed20260507/metrics.json` | 同目录 `per_sample_metrics.jsonl` | GitHub：主表摘要；完整包：`results_reference/full_jsonl/activation_baseline/w4a4-original/` |
| NE006R fixed | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/eval/20260518_155150_ne009_ne006r_fixed_grid478_seed20260507/metrics.json` | 同目录 `per_sample_metrics.jsonl` | GitHub：`results_reference/metrics/ne009/ne006r-fixed.json`；完整包：`results_reference/full_jsonl/ne009/ne006r-fixed/` |
| budget-500 | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/eval/20260518_155150_ne009_budget_500_grid478_seed20260507/metrics.json` | 同目录 `per_sample_metrics.jsonl` | GitHub：`results_reference/metrics/ne009/budget-500.json`；完整包：`results_reference/full_jsonl/ne009/budget-500/` |
| NE007A fixed | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/eval/20260518_163711_ne009_ne007a_fixed_grid478_seed20260507/metrics.json` | 同目录 `per_sample_metrics.jsonl` | GitHub：`results_reference/metrics/ne009/ne007a-fixed.json`；完整包：`results_reference/full_jsonl/ne009/ne007a-fixed/` |
| NE006r rerun2 | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE006_w4a4_activation_granularity/eval/20260512_202217_ne006r_w4a4_g4_stage145_conv2d_grid478_seed20260507/metrics.json` | 同目录 `per_sample_metrics.jsonl` | GitHub：来源映射；完整包：`results_reference/full_jsonl/activation_granularity/ne006r-rerun2/` |
| NE007A original | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE007_w4a4_mixed_precision/eval/20260514_165845_ne007a_w4a4_stage145_conv2d_a8_grid478_seed20260507/metrics.json` | 同目录 `per_sample_metrics.jsonl` | GitHub：来源映射；完整包：`results_reference/full_jsonl/mixed_precision/ne007a-original/` |
| NE007B original | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE007_w4a4_mixed_precision/eval/20260514_204456_ne007b_w4a4_stage145_g4_stage23_a8_grid478_seed20260507/metrics.json` | 同目录 `per_sample_metrics.jsonl` | GitHub：来源映射；完整包：`results_reference/full_jsonl/mixed_precision/ne007b-original/` |
| NE007C original | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE007_w4a4_mixed_precision/eval/20260514_204456_ne007c_w4a4_all_conv2d_except_head_a8_grid478_seed20260507/metrics.json` | 同目录 `per_sample_metrics.jsonl` | GitHub：来源映射；完整包：`results_reference/full_jsonl/mixed_precision/ne007c-original/` |
| budget-640 | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/eval/20260518_163711_ne009_budget_640_grid478_seed20260507/metrics.json` | 同目录 `per_sample_metrics.jsonl` | GitHub：补充 metrics；完整包：待确认 |
| budget-680 | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/eval/20260518_163711_ne009_budget_680_grid478_seed20260507/metrics.json` | 同目录 `per_sample_metrics.jsonl` | GitHub：补充 metrics；完整包：待确认 |
| NE007G fixed | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/eval/20260518_173503_ne009_ne007g_fixed_grid478_seed20260507/metrics.json` | 同目录 `per_sample_metrics.jsonl` | GitHub：补充 metrics；完整包：待确认 |
| NE007I fixed | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/eval/20260518_173503_ne009_ne007i_fixed_grid478_seed20260507/metrics.json` | 同目录 `per_sample_metrics.jsonl` | GitHub：补充 metrics；完整包：待确认 |
| NE007C fixed | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/eval/20260518_173503_ne009_ne007c_fixed_grid478_seed20260507/metrics.json` | 同目录 `per_sample_metrics.jsonl` | GitHub：补充 metrics；完整包：待确认 |
| W4A4 fixed | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/eval/20260518_155150_ne009_w4a4_fixed_grid478_seed20260507/metrics.json` | 同目录 `per_sample_metrics.jsonl` | GitHub：selector 摘要；完整包：`results_reference/full_jsonl/ne009/w4a4-fixed/` |
| W4A8 fixed | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/eval/20260518_180215_ne009_w4a8_fixed_grid478_seed20260507/metrics.json` | 同目录 `per_sample_metrics.jsonl` | GitHub：selector 摘要；完整包：`results_reference/full_jsonl/ne009/w4a8-fixed/` |

## Checkpoint 候选

模型检查点一律不进入 GitHub。阶段 10 制作完整包时，建议只复制下表候选，不复制整段 run 历史。

正式 checkpoint source run 目录如下，后续复制时只允许从这些目录下选择列出的 checkpoint 文件：

| 对象 | source run directory |
| --- | --- |
| FP32 | `SCRN_BRECQ_app/scrn_repro/runs/train/20260508_194718_paper5_energy_filtered_perpatch_absmax_10750_ddp3_seed20260425_nodecay_lr1e-3` |
| W4A32 单卡主来源 | `SCRN_BRECQ_app/scrn_brecq/runs/quant/20260509_144941_normalized_w4a32_1024cali_w20000_single_gpu1` |
| W4A32 分布式旁证 | `SCRN_BRECQ_app/scrn_brecq/runs/quant/20260509_182611_normalized_w4a32_1024cali_w20000_dist4_bsz32_global128` |
| W4A8 original | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE000_0_normalized_w4a8_activation_reconstruction/quant/20260509_213701_normalized_w4a8_tensor_a5000_1024cali_single_gpu1` |
| W4A4 original | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE000_2_normalized_w4a4_activation_reconstruction_probe/quant/20260509_232313_normalized_w4a4_tensor_a5000_1024cali_single_gpu1` |
| W4A4 fixed | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/20260518_152044_ne009_w4a4_fixed_selector_realization_g4_a5000_1024cali` |
| NE006R fixed | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/20260518_152044_ne009_ne006r_fixed_selector_realization_g4_a5000_1024cali` |
| budget-500 | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/20260518_152044_ne009_budget_500_selector_realization_g4_a5000_1024cali` |
| NE007A fixed | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/20260518_161153_ne009_ne007a_fixed_selector_realization_g4_a5000_1024cali` |
| budget-640 | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/20260518_161153_ne009_budget_640_selector_realization_g4_a5000_1024cali` |
| budget-680 | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/20260518_161153_ne009_budget_680_selector_realization_g4_a5000_1024cali` |
| NE007G fixed | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/20260518_165343_ne009_ne007g_fixed_selector_realization_g4_a5000_1024cali` |
| NE007I fixed | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/20260518_165343_ne009_ne007i_fixed_selector_realization_g4_a5000_1024cali` |
| NE007C fixed | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/20260518_165343_ne009_ne007c_fixed_selector_realization_g4_a5000_1024cali` |
| W4A8 fixed | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/20260518_173854_ne009_w4a8_fixed_selector_realization_g4_a5000_1024cali` |

| 对象 | source checkpoint 候选 | 大小 | 完整包目标建议 | 处理判断 |
| --- | --- | ---: | --- | --- |
| FP32 | `SCRN_BRECQ_app/scrn_repro/runs/train/20260508_194718_paper5_energy_filtered_perpatch_absmax_10750_ddp3_seed20260425_nodecay_lr1e-3/checkpoints/best.pth` | 5.08 MiB | `checkpoints/fp32/paper5/best.pth` | 保留，主线 FP32 checkpoint |
| FP32 epoch | 同 run 的 `epoch_080.pth` | 5.11 MiB | 不默认复制 | 排除，`best.pth` 足够支撑复现 |
| W4A32 single pre | `SCRN_BRECQ_app/scrn_brecq/runs/quant/20260509_144941_normalized_w4a32_1024cali_w20000_single_gpu1/checkpoints/quantized_scrn_brecq_pre_recon.pth` | 3.40 MiB | `checkpoints/quantized/w4a32-single/pre_recon.pth` | 保留，论文 W4A32 主来源 |
| W4A32 single weight | 同 run 的 `quantized_scrn_brecq_weight_recon.pth` | 5.08 MiB | `checkpoints/quantized/w4a32-single/weight_recon.pth` | 保留，支撑权重重建过程说明 |
| W4A32 single final | 同 run 的 `quantized_scrn_brecq.pth` | 5.07 MiB | `checkpoints/quantized/w4a32-single/final.pth` | 保留，论文 W4A32 final |
| W4A32 dist4 pre/final | `SCRN_BRECQ_app/scrn_brecq/runs/quant/20260509_182611_normalized_w4a32_1024cali_w20000_dist4_bsz32_global128/checkpoints/` | 3.40 / 5.07 MiB | `checkpoints/quantized/w4a32/` | 保留为分布式重跑旁证 |
| W4A8 original | `.../20260509_213701_normalized_w4a8_tensor_a5000_1024cali_single_gpu1/checkpoints/quantized_scrn_brecq_pre_act_recon.pth` 与 `quantized_scrn_brecq.pth` | 待复核 | `checkpoints/quantized/activation_baseline/w4a8-original/` | 保留，论文 W4A8 主实验 |
| W4A4 original | `.../20260509_232313_normalized_w4a4_tensor_a5000_1024cali_single_gpu1/checkpoints/quantized_scrn_brecq_pre_act_recon.pth` 与 `quantized_scrn_brecq.pth` | 待复核 | `checkpoints/quantized/activation_baseline/w4a4-original/` | 保留，论文 W4A4 主实验 |
| NE006r rerun2 | `.../20260512_194621_ne006r_w4a4_g4_stage145_conv2d_a5000_1024cali_gpu1_rerun2/checkpoints/quantized_scrn_brecq_pre_act_recon.pth` 与 `quantized_scrn_brecq.pth` | 待复核 | `checkpoints/quantized/activation_granularity/ne006r-rerun2/` | 保留，原始 A4-G4 低显存参考 |
| NE007A original | `.../20260514_161909_ne007a_w4a4_stage145_conv2d_a8_group4_a5000_1024cali_gpu1/checkpoints/quantized_scrn_brecq_pre_act_recon.pth` 与 `quantized_scrn_brecq.pth` | 待复核 | `checkpoints/quantized/mixed_precision/ne007a-original/` | 保留，人工 mixed precision 结构组合实验 |
| NE007B original | `.../20260514_194239_ne007b_w4a4_stage145_g4_stage23_a8_group4_a5000_1024cali_gpu2/checkpoints/quantized_scrn_brecq_pre_act_recon.pth` 与 `quantized_scrn_brecq.pth` | 待复核 | `checkpoints/quantized/mixed_precision/ne007b-original/` | 保留，人工 mixed precision 结构组合实验 |
| NE007C original | `.../20260514_194135_ne007c_w4a4_all_conv2d_except_head_a8_group4_a5000_1024cali_gpu3/checkpoints/quantized_scrn_brecq_pre_act_recon.pth` 与 `quantized_scrn_brecq.pth` | 待复核 | `checkpoints/quantized/mixed_precision/ne007c-original/` | 保留，人工 mixed precision 结构组合实验 |
| W4A4 fixed | `.../20260518_152044_ne009_w4a4_fixed_selector_realization_g4_a5000_1024cali/checkpoints/quantized_scrn_brecq_pre_act_recon.pth` 与 `quantized_scrn_brecq.pth` | 5.17 / 5.16 MiB | `checkpoints/quantized/ne009/w4a4-fixed/` | 保留，NE009 selector realization 参考 |
| NE006R fixed | `.../20260518_152044_ne009_ne006r_fixed_selector_realization_g4_a5000_1024cali/checkpoints/quantized_scrn_brecq_pre_act_recon.pth` 与 `quantized_scrn_brecq.pth` | 5.18 / 5.17 MiB | `checkpoints/quantized/ne009/ne006r-fixed/` | 保留，低显存参考 |
| budget-500 | `.../20260518_152044_ne009_budget_500_selector_realization_g4_a5000_1024cali/checkpoints/quantized_scrn_brecq_pre_act_recon.pth` 与 `quantized_scrn_brecq.pth` | 5.20 / 5.19 MiB | `checkpoints/quantized/ne009/budget-500/` | 保留，预算搜索主结果 |
| NE007A fixed | `.../20260518_161153_ne009_ne007a_fixed_selector_realization_g4_a5000_1024cali/checkpoints/quantized_scrn_brecq_pre_act_recon.pth` 与 `quantized_scrn_brecq.pth` | 5.20 / 5.19 MiB | `checkpoints/quantized/ne009/ne007a-fixed/` | 保留，论文选择性 A8 主方案 |
| budget-640 | `.../20260518_161153_ne009_budget_640_selector_realization_g4_a5000_1024cali/checkpoints/quantized_scrn_brecq_pre_act_recon.pth` 与 `quantized_scrn_brecq.pth` | 5.20 / 5.19 MiB | `checkpoints/quantized/ne009/budget-640/` | 待确认，论文若保留预算表则保留 |
| budget-680 | `.../20260518_161153_ne009_budget_680_selector_realization_g4_a5000_1024cali/checkpoints/quantized_scrn_brecq_pre_act_recon.pth` 与 `quantized_scrn_brecq.pth` | 5.20 / 5.19 MiB | `checkpoints/quantized/ne009/budget-680/` | 待确认，论文若保留预算表则保留 |
| NE007G fixed | `.../20260518_165343_ne009_ne007g_fixed_selector_realization_g4_a5000_1024cali/checkpoints/quantized_scrn_brecq_pre_act_recon.pth` 与 `quantized_scrn_brecq.pth` | 5.20 / 5.19 MiB | `checkpoints/quantized/ne009/ne007g-fixed/` | 待确认，补充 mixed anchor |
| NE007I fixed | `.../20260518_165343_ne009_ne007i_fixed_selector_realization_g4_a5000_1024cali/checkpoints/quantized_scrn_brecq_pre_act_recon.pth` 与 `quantized_scrn_brecq.pth` | 5.20 / 5.19 MiB | `checkpoints/quantized/ne009/ne007i-fixed/` | 待确认，与 NE007G 等价时可只保留一组 |
| NE007C fixed | `.../20260518_165343_ne009_ne007c_fixed_selector_realization_g4_a5000_1024cali/checkpoints/quantized_scrn_brecq_pre_act_recon.pth` 与 `quantized_scrn_brecq.pth` | 5.20 / 5.19 MiB | `checkpoints/quantized/ne009/ne007c-fixed/` | 待确认，高质量 mixed anchor |
| W4A8 fixed | `.../20260518_173854_ne009_w4a8_fixed_selector_realization_g4_a5000_1024cali/checkpoints/quantized_scrn_brecq_pre_act_recon.pth` 与 `quantized_scrn_brecq.pth` | 5.19 / 5.19 MiB | `checkpoints/quantized/ne009/w4a8-fixed/` | 保留，NE009 selector realization 参考 |

说明：源目录中存在名称含 `smoke` 的 NE009 半程/探针 checkpoint。本轮明确排除这些文件，不作为完整包候选。

## Verification 候选

`verification_final.json` 文件体量小，但它们仍然属于 checkpoint 验证输出。建议：

- GitHub：保留一份精简 verification summary 或 source map。
- 完整包：保留每个最终 checkpoint 的原始 `verification_final.json`。

正式 NE009 verification 候选包括：

- `w4a4-fixed`
- `w4a8-fixed`
- `ne006r-fixed`
- `budget-500`
- `ne007a-fixed`
- `budget-640`
- `budget-680`
- `ne007g-fixed`
- `ne007i-fixed`
- `ne007c-fixed`

`ne007b-fixed` 是负收益 self-constrained 搜索结果，当前建议只保留摘要，不默认保留 checkpoint。

论文原始 W4A8/W4A4 还应在完整包保留 `verification_pre_act_recon.json` 和 `verification_final.json`：

- `results_reference/verification/activation_baseline/w4a8-original/`
- `results_reference/verification/activation_baseline/w4a4-original/`

## 资源与显存结果候选

论文资源表需要区分三类口径：

- W4A32 model-size/storage summary。
- fake-quant profiling summary。
- NE008 理论 packed deployment memory 和 selector 搜索结果。

GitHub 可保留的轻量候选：

- `SCRN_BRECQ_app/scrn_brecq/runs/quant/20260509_182611_normalized_w4a32_1024cali_w20000_dist4_bsz32_global128/summary.md`
- `SCRN_BRECQ_app/scrn_brecq/runs/quant/20260509_182611_normalized_w4a32_1024cali_w20000_dist4_bsz32_global128/metrics.json`
- `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE008_memory_profiling/deployment_estimates/20260518_004624_ne008h_existing_ne007_all_candidate_deployment_estimate/summary.md`
- 同目录 `model_deployment_estimates.json`
- 同目录 `bitwidth_inventory.json`
- `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE008_memory_profiling/multi_baseline_a8_search/20260518_132947_ne008h_2_budget_sweep_protocol_v1_budget_fill_final/summary.md`
- 同目录 `combined_policy_summary.json`
- `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE008_memory_profiling/memory_composition/20260517_201812_ne008f_memory_composition_batch64/summary.md`
- 同目录 `peak_composition.json`

完整包可追加：

- `stage_deployment_estimates.json`
- `module_deployment_estimates.json`
- `candidate_inventory.json`
- `rejected_policy_summary.json`
- `stage_composition.json`
- `module_composition.json`
- fake-quant profile `per_model_summary.json`

完整包仍不应整目录复制 `NE008_memory_profiling/`，只复制论文资源表和说明需要的文件。

## 明确排除

本阶段明确排除：

- `smoke` 命名 run，包括 NE008/NE009 中的 smoke 协议检查。
- 重复训练 checkpoint，例如同一训练 run 的 `epoch_010.pth` 到 `epoch_080.pth`。
- `latest.pth`，除非后续验证证明它与 `best.pth` 口径必须同时保留。
- 单样本 `.npy` prediction 文件。
- 整个 `runs/` 目录。
- 失败 run、临时 probe run、缓存、`__pycache__` 和 `matplotlib_cache`。
- 不支撑论文表格、图件或 README 复现命令的历史结果。

## 阶段 7B 建议输出

阶段 7B 不应复制大文件，建议只生成或迁移以下轻量公开文件：

- `results_reference/metrics/main_metrics_summary.csv`
- `results_reference/metrics/main_metrics_summary.json`
- `results_reference/metrics/ne009_selector_summary.csv`
- `results_reference/summaries/result_source_map.md`
- `results_reference/summaries/checkpoint_source_map.md`
- `results_reference/paper_tables/table_metric_mapping.csv`
- `results_reference/README.md` 更新说明。

阶段 7B 完成后，应继续保留完整包候选清单，实际大文件复制和 SHA256 校验放到阶段 10。

## 当前结论

阶段 7A 已足以判断：模型检查点和完整 JSONL 不能直接进入 GitHub；GitHub 需要的是经过筛选的主表指标、结果来源映射和 checkpoint 来源映射。完整包应保留最小必要 checkpoint、完整 JSONL、verification 和资源分析 JSON，但仍应排除重复 run、smoke/probe run 和缓存。
