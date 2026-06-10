# 论文复现映射

## 定位

本文档基于本地参考目录 `paper/` 中的论文正文和图件，整理论文内容与新仓库复现资产之间的对应关系。它的作用是指导后续阶段筛选 CLI、配置、数据、模型检查点、结果文件和图件脚本。

`paper/` 目录仅作为整理阶段参考材料，默认被 `.gitignore` 忽略，不进入 GitHub。公开仓库应保留本文档这样的复现映射，而不是直接保留论文正文和论文图件。

## 本地参考材料

当前用户已复制的本地参考材料：

```text
paper/
  main.tex
  figures/
    empty-resolution.pdf
    fp32_example.png
    w4a8_visual_results.png
    w4a32_visual_results.png
    w4a4_visual_results.png
    scrn_network_structure.png
```

说明：

- `scrn_network_structure.png` 是模型结构图，用户已说明本轮不用处理。
- `empty-resolution.pdf` 未在 `paper/main.tex` 中发现引用，阶段 8 需要确认是否排除。
- 其余 FP32/W4A32/W4A8/W4A4 图件与论文第 4 章图件对应，但最终图件应从原仓库 `paper_artifacts` 筛选，不直接把 `paper/figures/` 加入 GitHub。

## 章节到复现资产映射

| 论文位置 | 内容 | 当前已迁移基础 | 后续需要补齐 |
| --- | --- | --- | --- |
| 第 2 章 SCRN 网络结构 | SCRN 整体结构、FFB、卷积分支、Transformer 分支 | `scrn_repro/model/scrn.py` | README 中补模型结构说明；结构图不作为复现资产处理 |
| 第 2 章 评价指标 | SNR、SSIM、参数存储、理论峰值显存 | `scrn_repro/utils/metrics.py`、`scrn_brecq/utils/model_size.py` | 阶段 7 整理主表 metrics；阶段 9 写清理论显存口径 |
| 第 3 章 量化模型构建 | Conv/Linear 替换、Conv-BN 折叠、量化模块 | `scrn_brecq/quant/quant_layer.py`、`quant_model.py`、`quant_block.py`、`fold_bn.py` | 阶段 4 迁移量化入口；阶段 5 迁移单元测试 |
| 第 3 章 块重建算法 | block/layer reconstruction、AdaRound、校准输入输出缓存 | `block_recon.py`、`layer_recon.py`、`adaptive_rounding.py`、`data_utils.py` | 阶段 4 迁移 `quantize_scrn.py` 和默认配置 |
| 第 3 章 激活重建 | 激活量化参数初始化、激活尺度优化、STE | `activation_range.py`、`activation_precision.py`、`activation_sensitivity.py` | 阶段 4 迁移 `activation_only_quantize_scrn.py` 和 activation configs |
| 第 4 章 数据集构建 | 10750 训练、1024 校准、478 测试、固定 25 条退化网格 | `scrn_repro/data/`、`scrn_repro/cli/prepare_patches.py` | 阶段 6 需要数据 manifest、原始 SEG-Y 到数据集流程、完整包数据清单 |
| 第 4 章 FP32 训练 | 80 epoch、Adam、MSE、batch size 32、输入 128x128 | `scrn_repro/cli/train_scrn.py` | 阶段 6/7 补数据和 FP32 checkpoint；阶段 9 补 README 命令 |
| 第 4 章 W4A32 | 4bit 权重量化、权重重建、存储统计 | BRECQ 核心源码已迁移 | 阶段 4 迁移 CLI/config；阶段 7 整理 W4A32 checkpoint、metrics、model-size summary |
| 第 4 章 W4A8/W4A4 | 原始激活量化与激活重建 | 激活量化核心源码已迁移 | 阶段 4 迁移 activation CLI/config；阶段 7/11B 核对 checkpoint 与结果口径 |
| 第 4 章 W4A4 优化 | 敏感性、range、granularity、mixed precision、显存约束搜索 | `activation_*` 与 NE008/NE009 相关核心逻辑已迁移 | 阶段 4 迁移分析和 materialize CLI；阶段 7 整理 NE006/NE007/NE009 结果 |
| 第 4 章 图件 | FP32、W4A32、W4A8、W4A4 visual results | 尚未迁移图件脚本 | 阶段 8 从 `paper_artifacts` 迁移脚本和最终图件清单 |

## 表格到复现资产映射

| 论文表格 | 标签 | 关键内容 | GitHub 应保留 | 完整包应保留 | 后续阶段 |
| --- | --- | --- | --- | --- | --- |
| 本文使用的数据集划分 | `tab:dataset_split` | train 10750、calibration 1024、test 478 | 数据说明、manifest 摘要 | 原始 SEG-Y、最终数据集、SHA256 | 阶段 6 |
| 训练集不同数据来源 | `tab:train_dataset_source_energy` | 5 类来源和切片数量 | 数据 manifest 摘要 | 完整训练集 manifest | 阶段 6 |
| 测试集不同数据来源 | `tab:test_dataset_source_energy` | Anisotropic/Kerry3D/Shots0001 测试分布 | 测试集 manifest 摘要 | 完整测试集 | 阶段 6 |
| SCRN 基准模型结构参数 | `tab:scrn_model_config` | 1/64/(1,1,1,1,1)/32/window8/128 | README/config 摘要 | FP32 checkpoint 配置 | 阶段 7/9 |
| FP32 SCRN 训练参数设置 | `tab:fp32_train_config` | 80 epoch、Adam、MSE、lr 1e-3、batch 32 | README 命令、训练配置 | FP32 checkpoint 和训练报告 | 阶段 7/9 |
| 本文主要量化配置 | `tab:quant_model_config` | FP32、W4A32、W4A8、W4A4 | 量化配置说明 | 必要 checkpoint | 阶段 4/7 |
| 权重量化重建参数设置 | `tab:weight_recon_config` | batch 16、20000 iters、Lp p=2.4、lambda 0.01 | W4A32 config | W4A32 checkpoint | 阶段 4/7 |
| 激活量化重建参数设置 | `tab:act_recon_config` | init batch 64、recon batch 16、5000 iters、lr 4e-4 | activation config | W4A8/W4A4 checkpoint | 阶段 4/7 |
| FP32 恢复结果 | `tab:fp32_baseline_results` | SNR 17.83、SSIM 0.9643 | 主表 metrics | FP32 eval JSONL | 阶段 7 |
| W4A32 整体结果 | `tab:w4a32_overall_results` | pre/final 与 FP32 对比 | 主表 metrics | W4A32 pre/final checkpoint 与 JSONL | 阶段 7 |
| W4A32 存储统计 | `tab:w4a32_storage_stats` | 参数数量、压缩率 | model-size summary | packed/export 验证输出 | 阶段 7 |
| W4A32 存储组成 | `tab:w4a32_storage_components` | 低比特权重和辅助参数 | model-size summary | packed/export 产物 | 阶段 7 |
| W4A8 整体结果 | `tab:w4a8_overall_results` | NE000 原始 W4A8 pre/final | 主表 metrics | `activation_baseline/w4a8-original` checkpoint 与 JSONL | 阶段 7/11B |
| W4A8 资源开销 | `tab:w4a8_resource_results` | FP32/W4A32/W4A8 理论峰值显存和模型大小 | resource summary | 显存估计报告 | 阶段 7 |
| W4A4 整体结果 | `tab:w4a4_overall_results` | NE000 原始 W4A4 pre/final | 主表 metrics | `activation_baseline/w4a4-original` checkpoint 与 JSONL | 阶段 7/11B |
| W4A4 资源开销 | `tab:w4a4_resource_results` | FP32/W4A32/W4A8/W4A4 理论峰值显存 | resource summary | 显存估计报告 | 阶段 7 |
| W4A4/W4A8 有效整数级别 | `tab:w4a4_w4a8_effective_levels` | activation quantizer count 与 level | diagnostic summary | 诊断 JSON 或报告 | 阶段 7 |
| W4A4 离群值位置 | `tab:w4a4_outlier_layers` | stage4/stage5 Conv2d outlier | diagnostic summary | 诊断报告 | 阶段 7 |
| W4A4 分组敏感性 | `tab:w4a4_sensitivity` | 关闭不同 activation group 的收益 | sensitivity summary | full eval JSONL 可选 | 阶段 7 |
| W4A4 粒度优化 | `tab:w4a4_granularity_results` | g4/channel 等结构化粒度 | NE006 summary | NE006 代表结果 | 阶段 4/7 |
| mixed precision 结构选择 | `tab:mixed_precision_results` | NE007 类人工结构组合 | NE007 summary | 必要 checkpoint 和 eval | 阶段 4/7 |
| 显存约束搜索 | `tab:memory_constrained_results` | 低显存、500MiB、中显存搜索 | NE009 main summary | NE009 checkpoint、verification、JSONL | 阶段 7 |
| 主要配置汇总 | `tab:quant_main_summary` | FP32/W4A32/W4A8/W4A4+选择性A8/W4A4 | 论文主表 | 对应完整 JSONL 和 verification | 阶段 7/9 |

## 图件到复现资产映射

| 论文图件 | 标签 | 当前本地参考 | 后续复现资产 |
| --- | --- | --- | --- |
| SCRN 整体结构及 FFB 示意图 | `fig:scrn_network_structure` | `paper/figures/scrn_network_structure.png` | 不处理，用户已说明不用管 |
| FP32 典型恢复结果 | `fig:fp32_example` | `paper/figures/fp32_example.png` | 阶段 11I 已确认可由 `scrn_repro.cli.test_scrn --save-figure` 使用完整包 FP32 checkpoint 和默认样本复现到 SHA256 一致 |
| W4A32 典型恢复结果 | `fig:w4a32_visual_results` | `paper/figures/w4a32_visual_results.png` | 阶段 12B-2A 已确认可由 `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py --patch-preset paper-final` 复现到 SHA256 一致 |
| W4A8 典型恢复结果 | `fig:w4a8_visual_results` | `paper/figures/w4a8_visual_results.png` | 阶段 12B-2A 已确认可由 `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py --patch-preset paper-final` 复现到 SHA256 一致，patch 组为 `test_000320/344/359` |
| W4A4 典型恢复结果 | `fig:w4a4_visual_results` | `paper/figures/w4a4_visual_results.png` | 阶段 12B-2A 已确认可由 `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py --patch-preset paper-final` 复现到 SHA256 一致 |

注意：`paper/main.tex` 中部分 `includegraphics` 路径未带 `figures/` 前缀，阶段 8 迁移图件脚本时不应直接依赖本地论文路径。

## 阶段 4 CLI 候选优先级

根据论文正文和阶段 3A 总览，阶段 4 优先考虑以下 CLI：

| 优先级 | 来源 CLI | 对应论文内容 | 处理建议 |
| --- | --- | --- | --- |
| 高 | `quantize_scrn.py` | W4A32 权重量化与重建 | 必须迁移 |
| 高 | `activation_only_quantize_scrn.py` | NE000 原始 W4A8/W4A4 激活量化与 NE009 realization | 必须迁移 |
| 高 | `evaluate_quantized_scrn_grid.py` | 固定退化网格评价 | 必须迁移 |
| 高 | `verify_quantized_scrn.py` | checkpoint verification | 必须迁移 |
| 高 | `materialize_ne008h_activation_selectors.py` | 显存约束 selector realization | 必须迁移 |
| 中 | `estimate_deployment_memory.py` | 理论 packed memory | 论文资源表需要，建议迁移 |
| 中 | `analyze_memory_composition.py` | NE008 memory composition | 若保留 NE008 说明则迁移 |
| 中 | `analyze_peak_preserving_search.py` | 峰值约束搜索 | 显存约束表需要，建议迁移 |
| 中 | `analyze_multi_baseline_a8_search.py` | budget-500/640/680 搜索 | 若保留预算搜索则迁移 |
| 中 | `evaluate_activation_sensitivity_grid.py` | W4A4 敏感性 | 表格支撑需要，建议迁移 |
| 中 | `diagnose_activation_quantization.py` | 有效整数级别和 outlier 诊断 | 诊断表支撑需要，建议迁移 |
| 中 | `export_quantized_scrn.py` | packed/storage 分析 | W4A32 存储表需要，建议迁移 |
| 中 | `evaluate_packed_scrn.py`、`evaluate_packed_scrn_grid.py` | packed equivalence | 若保留 packed 验证则迁移 |
| 低 | `visualize_quantized_scrn_grid.py` | 图件辅助 | 阶段 8 与 paper artifacts 脚本一起判断 |
| 排除 | `smoke_check.py` | 冒烟测试 | 不迁移 |

阶段 4 不应迁移 `__pycache__/`，也不应仅因为某 CLI 存在就整目录复制全部历史入口。

## 阶段 4 配置候选优先级

优先候选：

- `default_quant_config.json`
- `activation_quantization/baseline/w4a8-original.json`
- `activation_quantization/baseline/w4a4-original.json`
- `activation_quantization/ne009/w4a4-fixed.json`
- `activation_quantization/ne009/w4a8-fixed.json`
- `activation_quantization/ne009/ne006r-fixed.json`
- `activation_quantization/ne009/budget-500.json`
- `activation_quantization/ne009/ne007a-fixed.json`
- `activation_quantization/ne009/ne007g-fixed.json`
- `activation_quantization/ne009/ne007i-fixed.json`
- `activation_quantization/ne009/ne007c-fixed.json`
- `activation_quantization/ne009/selector_manifest.json`

补充候选：

- `activation_quantization/ne007a_stage145_conv2d_a8.json`
- `activation_quantization/ne007b_stage145_g4_stage23_conv2d_a8.json`
- `activation_quantization/ne007c_all_conv2d_except_head_a8.json`
- `activation_quantization/ne007g_ne007d_stage3_split_merge_a8.json`
- `activation_quantization/ne007i_ne007d_stage3_conv_branch_split_merge_a8.json`
- `activation_quantization/e006b_conv2d_group_wise_g4.json`
- 与论文 sensitivity、range、granularity 表直接对应的 E005/E006 配置。

阶段 4 需要把所有配置路径改为新仓库相对路径，并记录修改原因。

## 阶段 5 测试候选优先级

优先迁移非冒烟测试：

- `test_evaluate_quantized_scrn_grid.py`
- `test_verify_quantized_scrn.py`
- `test_activation_only_quantize_scrn.py`
- `test_materialize_ne008h_activation_selectors.py`
- `test_activation_precision.py`
- `test_activation_range.py`
- `test_activation_sensitivity.py`
- `test_activation_diagnostics.py`
- `test_estimate_deployment_memory.py`
- `test_analyze_peak_preserving_search.py`
- `test_analyze_multi_baseline_a8_search.py`
- `test_analyze_memory_composition.py`
- `test_packed_export.py`
- `test_packed_deployment.py`

图件脚本测试留到阶段 8 与 `paper_artifacts` 一起筛选。

## 阶段 7 指标口径待核对

论文正文提供的部分表格数值与原仓库 NE009 最终总结并非完全同一口径，阶段 7 必须逐项确认来源，不能直接把最高或最新日志结果替换进论文主表。

阶段 11B 已完成口径修正：

- 论文 `W4A8 重建后` 为 `17.45 / 0.9629`，对应 NE000 原始 W4A8 评估 `17.4495 / 0.96287`，不是 NE009 `w4a8-fixed` 的 `17.6009 / 0.9633`。
- 论文 `W4A4 重建后` 为 `12.92 / 0.9396`，对应 NE000 原始 W4A4 评估 `12.9150 / 0.93956`，不是 NE009 `w4a4-fixed` 的 `13.0789 / 0.9424`。
- NE009 `w4a4-fixed` 是 W4A4 峰值显存约束下加入局部 A8 的 mixed-precision realization，不能再称为纯 W4A4。
- 论文 `W4A4 + 选择性A8` 主汇总为 `17.07 / 0.9622`，对应 `ne007a-fixed` 中显存约束搜索后结果，而不是所有 mixed precision 结果中最高的 `ne007c-fixed`。
- 论文 `mixed_precision_results` 表中的前三组是人工结构选择结果，`memory_constrained_results` 表才是后续搜索结果，两者不能混为同一批。
- 资源表中的峰值显存均为理论估计值，不是真实 packed backend 实测。

阶段 7 应为每个论文表格建立结果来源表，至少记录：

- paper table label。
- source run directory。
- source metrics file。
- checkpoint path。
- 是否为 pre-recon 或 final。
- 是否 rounded。
- 是否进入 GitHub。
- 是否进入完整包。

## 后续结论

本映射确认：论文主体保留的实验并不是原仓库所有实验，而是围绕以下复现链条组织：

1. 数据集构建与固定退化评价协议。
2. FP32 SCRN 训练和基准评估。
3. W4A32 权重量化、重建和存储压缩。
4. W4A8/W4A4 激活量化。
5. W4A4 敏感性、粒度优化和 mixed precision。
6. 显存约束下的选择性 A8 搜索。
7. FP32/W4A32/W4A8/W4A4/选择性 A8 的主表和图件。

因此，后续阶段应围绕这条链条筛选文件，排除不支撑论文表格、图件或复现说明的历史运行。
