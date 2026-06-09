# 量化实验谱系总览

## 定位

本文档是阶段 3A 的补充审计结果，用于回答“原仓库到底做过哪些量化实验，以及后续整理时哪些应该保留”。本阶段不迁移源码、数据、模型检查点、JSONL、图件或运行产物，只整理实验主线和筛选边界。

阶段三已经迁移的是 `scrn_brecq/quant/`、`scrn_brecq/model/` 和 `scrn_brecq/utils/` 中的核心代码；它不能等同于完整量化部分已经整理完成。完整量化复现至少还需要阶段 4 的 CLI/configs、阶段 5 的测试、阶段 7 的 checkpoint/results、阶段 8 的图件脚本和阶段 9 的复现说明。

## 只读依据

本总览来自以下源仓库材料的只读审计：

- `SCRN_BRECQ_app/scrn_brecq/DEVELOPMENT_LOG.md`
- `SCRN_BRECQ_app/scrn_brecq/ACTIVATION_QUANTIZATION_LOG.md`
- `SCRN_BRECQ_app/scrn_brecq/NE008_MEMORY_PROFILING_LOG.md`
- `SCRN_BRECQ_app/scrn_brecq/configs/activation_quantization/`
- `SCRN_BRECQ_app/scrn_brecq/runs/`
- `SCRN_BRECQ_app/scrn_brecq/paper_artifacts/ARTIFACTS_LOG.md`

## 实验主线概览

| 主线 | 代表实验 | 目的 | 后续整理判断 |
| --- | --- | --- | --- |
| FP32 基线 | SCRN FP32 训练与测试 | 提供量化前参考模型和论文基线 | 已在阶段二迁移源码；数据、checkpoint 和结果留到阶段 6、7 |
| 权重量化 | W4A32 / BRECQ weight reconstruction | 证明 SCRN 权重量化后仍可保持重建质量 | 后续应保留主线 CLI、默认配置、最终 checkpoint 和主表指标 |
| 早期激活量化诊断 | E001-E006 | 定位激活量化不稳定来源，探索 scale、初始化、敏感层、clipping、granularity | 只保留对论文方法和负结果解释必要的配置或摘要，不整目录迁移 |
| 规范化 W4A32 与视觉协议 | E007-E012 | 固化 normalized 数据协议、grid 评估和 W4A32 视觉恢复图 | 保留论文图件脚本和关键 reference metrics，完整图件进完整包 |
| 激活量化基线 | NE000-NE003 | 建立 W4A8、W4A4、packed equivalence、checkpoint sanity 和 fixed-grid protocol | 保留 W4A8/W4A4 必要配置、验证入口和结果摘要 |
| W4A4 激活优化 | NE004-NE006 | 分析 W4A4 sensitivity、range clipping 和 group-wise granularity | 保留最终解释所需的代表配置和结论，排除重复 probe run |
| mixed precision | NE007 | 在 W4A4 基础上选择部分 activation quantizer 升级到 A8 | 保留 `ne007a/c/g/i` 等主线候选，负结果只保留摘要 |
| 显存与部署分析 | NE008 | 区分 fake-quant memory、理论 packed memory 和 selector 搜索边界 | 保留理论 memory summary 与脚本入口；不把 fake-quant 显存当真实部署显存 |
| selector realization | NE009 | 将 NE008/NE007 候选 materialize 成最终配置、checkpoint、验证和 grid 结果 | 是论文最终量化结果的主要来源，需要重点整理 |
| 图件与论文资产 | paper_artifacts | 生成 W4A32、W4A8、W4A4 和 selected patch 视觉恢复图 | 脚本可进 GitHub，最终图件和 manifest 进完整包 |

## 权重量化主线

权重量化主线主要对应 W4A32，即权重 4 bit、activation 保持 FP32。该主线包括：

- BRECQ/AdaRound 风格的 layer/block reconstruction。
- calibration 数据采样和缓存。
- 单卡与分布式量化运行。
- normalized paper 数据协议下的 grid evaluation。
- packed weight export 和 packed evaluation 的早期部署检查。

后续整理时，权重量化应作为量化复现的基础层保留。阶段 4 需要确认 `quantize_scrn`、`evaluate_quantized_scrn_grid`、`verify_quantized_scrn`、packed export/eval 相关入口是否纳入；阶段 7 需要筛选 W4A32 最终 checkpoint 和指标。

## 早期激活量化探索

早期激活量化探索主要是 E001 到 E006。这些实验不一定全部进入论文复现主线，但它们解释了后续 NE 系列为什么这样设计。

| 实验 | 作用 | 后续处理 |
| --- | --- | --- |
| E001 diagnostics | 检查 activation quantizer 行为和 pre-activation reconstruction 问题 | 保留摘要，不迁移运行产物 |
| E002 positive scale | 检查 activation scale 约束与正 scale 设计 | 保留与最终实现相关的说明 |
| E002c init sensitivity | 分析初始化样本数量、初始化策略对 W4A8/W4A4 的影响 | 只保留必要结论 |
| E003 multi-sample eval | 避免单样本结论偏差，扩展评估样本 | 排除临时和冒烟运行 |
| E004 sensitivity | 分析 Conv2d/Linear、stage、branch、role、split/merge 等 activation 量化敏感性 | 为后续 NE004/NE007 选择提供背景 |
| E005 range clipping | 比较 max、percentile、MSE 和结构化 clipping | 只保留代表配置和结论 |
| E006 granularity | 比较 per-channel、group-wise 和结构化 granularity | 与 NE006/W4A4 g4 结果相关的配置优先 |

这些内容后续不应整目录迁移。GitHub 可以放一份精简实验说明和少量关键配置；完整包只在必要时放支撑论文结论的 reference JSON 或报告。

## NE000 到 NE003

NE000 到 NE003 是激活量化从探索走向正式协议的过渡：

- `NE000_0_normalized_w4a8_activation_reconstruction`：W4A8 activation reconstruction 基线。
- `NE000_1_packed_deployment_equivalence`：检查 W4A32/W4A8/W4A4 packed deployment 等价性。
- `NE000_2_normalized_w4a4_activation_reconstruction_probe`：W4A4 activation reconstruction probe。
- `NE001_w4a4_centered_activation_diagnostics`：W4A4 centered activation diagnostics。
- `NE002_checkpoint_deployment_sanity`：checkpoint state toggle、verification 和部署语义检查。
- `NE003_fixed_grid_visual_protocol`：固定 grid 和视觉协议。

后续整理时，这一组应作为“激活量化协议建立”记录。checkpoint 和完整 JSONL 不直接进 GitHub；GitHub 只保留摘要、必要配置和轻量指标。

## NE004 到 NE006

NE004 到 NE006 是 W4A4 激活量化优化主线：

- `NE004_w4a4_activation_sensitivity`：系统评估 W4A4 activation quantizer 打开位置对质量的影响。
- `NE005_w4a4_range_clipping_sanity`：检查 range clipping 是否能稳定 W4A4。
- `NE006_w4a4_activation_granularity`：比较 group-wise、per-channel、模块组 granularity。

其中 `ne006r-fixed` 在最终总结中被记录为低显存全 A4/g4 参考点：理论 peak memory 为 `386.2681 MiB`，重建后 `SNR/SSIM = 13.8718 / 0.9468`。后续阶段 7 应优先保留它作为低显存参考对象。

## NE007 mixed precision

NE007 的目标是在 W4A4 基础上选择部分 activation quantizer 升级为 A8，形成质量和内存之间的折中。

代表配置包括：

- `ne007a_stage145_conv2d_a8.json`
- `ne007b_stage145_g4_stage23_conv2d_a8.json`
- `ne007c_all_conv2d_except_head_a8.json`
- `ne007d_stage1245_conv2d_a8.json`
- `ne007e_stage1345_conv2d_a8.json`
- `ne007f_ne007d_stage3_conv_branch_a8.json`
- `ne007g_ne007d_stage3_split_merge_a8.json`
- `ne007h_ne007d_stage3_stage_output_a8.json`
- `ne007i_ne007d_stage3_conv_branch_split_merge_a8.json`

后续整理重点不是保留所有 NE007 历史候选，而是保留最终解释需要的代表点：

- `ne007a-fixed`：中预算主方案。
- `ne007g-fixed` 和 `ne007i-fixed`：677 MiB 档折中方案，NE009 realization 后等价。
- `ne007c-fixed`：高质量 mixed precision anchor。
- `ne007b-fixed`：负收益 self-constrained 搜索结果，只保留摘要即可。

## NE008 显存与部署分析

NE008 不是继续增加质量实验，而是解释 activation quantization 的显存语义和部署边界。它包含：

- fake-quant 推理显存 profiling。
- stage/module 级 memory hook。
- 理论 packed deployment memory 估计。
- marginal sensitivity 和 memory composition。
- 在内存预算下搜索 A8 selector。
- 复用 NE007 中间候选筛选后续 NE009 基线。

必须保留的边界：

- 当前 PyTorch fake-quant activation 输出仍是反量化后的浮点 tensor。
- NE008 的 fake-quant memory 不能用来宣称真实 INT4/INT8 packed activation 部署显存。
- NE008H 的 `ideal_packed protocol-v1` memory 是理论估计，不是 packed backend 实测。

后续 GitHub 可保留 NE008 的轻量 summary 和必要 profiling/search CLI；完整 JSONL、profiling 输出和大表只进入完整包，且仅选择论文需要的部分。

## NE009 最终 selector realization

NE009 是最终量化结果的关键来源。它将 NE008H/NE007 候选 materialize 成真实配置和 checkpoint，并执行：

- activation reconstruction。
- checkpoint verification。
- normalized full-grid eval。
- `478 x 25 = 11950` 行 per-sample evaluation。

阶段 11B 口径修正：下表是 NE009 selector/search realization 对象谱系，不等同于论文原始 W4A8/W4A4 主实验。论文 W4A8/W4A4 主表和图件应使用 NE000 `w4a8-original` 与 `w4a4-original`。

最终优先报告对象如下：

| 对象 | 角色 | 理论 peak MiB | 重建后 SNR | 重建后 SSIM | 处理建议 |
| --- | --- | ---: | ---: | ---: | --- |
| `w4a4-fixed` | 最低理论 activation memory 点 | 386.2681 | 13.0789 | 0.9424 | GitHub 放摘要；完整包视论文需要放 checkpoint |
| `ne006r-fixed` | 低显存全 A4/g4 参考 | 386.2681 | 13.8718 | 0.9468 | 优先保留 |
| `budget-500` | 500 MiB 低预算 mixed 主结果 | 498.2700 | 14.4219 | 0.9507 | 优先保留 |
| `ne007a-fixed` | 中预算主方案 | 639.0700 | 17.0693 | 0.9622 | 优先保留 |
| `budget-640` | external-budget fill | 634.2700 | 15.8558 | 0.9564 | 保留摘要，是否保留 checkpoint 待阶段 7 确认 |
| `budget-680` | external-budget fill | 677.4700 | 16.7062 | 0.9604 | 保留摘要，是否保留 checkpoint 待阶段 7 确认 |
| `ne007g-fixed` | 677 MiB 折中方案 | 677.4700 | 17.4823 | 0.9630 | 高质量候选 |
| `ne007i-fixed` | 677 MiB 折中方案 | 677.4700 | 17.4823 | 0.9630 | 与 `ne007g-fixed` realization 后等价 |
| `ne007c-fixed` | 高质量 mixed anchor | 715.8700 | 17.6009 | 0.9633 | 高质量候选 |
| `w4a8-fixed` | 诊断上界 anchor | 754.2700 | 17.6009 | 0.9633 | 作为上界/诊断参考 |

这些 peak memory 数值均来自 NE008H theoretical `ideal_packed protocol-v1`，不是 packed backend 实测。

## 图件与论文资产

图件主线来自 `paper_artifacts`，主要包括：

- `ch4_2_exp01_w4a32_visual_recovery`：W4A32 视觉恢复图。
- `ch4_3_exp01_w4a8_visual_recovery`：W4A8 视觉恢复图。
- `ch4_3_exp02_w4a4_visual_recovery`：W4A4 视觉恢复图。
- `ch4_common_exp01_testset_clean_patch_atlas`：clean patch 图册。
- `ch4_common_exp02_shot_window_visualization`：炮集窗口选择。
- `ch4_common_exp03_shots0001_full_shot_recovery`：整炮恢复图。
- `ch4_common_exp04_selected_patch_visual_recovery`：人工选样视觉恢复图。

阶段 8 应迁移脚本和图件生成说明；最终 PNG/PDF、候选图、manifest 和中间图件原则上只进入完整包。

## 后续迁移边界

### GitHub 应优先保留

- 量化 CLI 和必要轻量脚本。
- 论文主线配置，包括 W4A32、W4A8、W4A4、NE006r、NE007a/g/i/c、budget-500 等。
- 主表 metrics、summary 和少量 reference JSON。
- 精简量化实验报告。
- 非冒烟测试。
- 图件生成脚本。

### 完整包应保留

- FP32、W4A32、W4A8、W4A4 和最终 mixed precision 必要 checkpoint。
- 必要 `per_sample_metrics.jsonl`。
- checkpoint verification 输出。
- 最终图件和图件 manifest。
- 完整量化实验报告。
- SHA256 校验和。

### 明确排除

- 重复 run。
- 失败 run。
- 临时 probe run。
- 冒烟运行。
- `matplotlib_cache`、`__pycache__` 和其他缓存。
- 不支撑论文表格、图件或复现说明的历史中间产物。

## 对后续阶段的影响

- 阶段 4 迁移 CLI/configs 时，应以 NE009 最终对象和 W4A32/W4A8/W4A4 基线为优先，不整目录搬运所有历史配置。
- 阶段 5 迁移测试时，应优先保留 `activation_only_quantize_scrn`、`materialize_ne008h_activation_selectors`、`evaluate_quantized_scrn_grid`、`verify_quantized_scrn` 等非冒烟测试。
- 阶段 7 整理 checkpoint/results 时，应先列候选清单并确认，不直接复制所有 run。
- 阶段 8 整理图件时，应区分脚本和最终图件：脚本可进 GitHub，最终图件进完整包。
- 阶段 9 写 README 时，应把量化复现分成三层：从 FP32 重新量化、从 checkpoint 验证主表、从完整包复现图件。
