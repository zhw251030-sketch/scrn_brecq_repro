# 论文复现目标矩阵

日期：2026-06-10

## 目标

本文档固定当前复现工作的判定标准：仓库是否足够，不以“脚本能跑通”为准，而以能否复现论文实际采用的表格和图件为准。

复现目标分为两类：

- 表格：使用完整测试集和固定退化协议得到论文主表指标。
- 图件：使用最终论文图对应的指定样本和候选 manifest 口径生成对应视觉结果。

## 表格目标

论文主表使用完整 `paper5_energy_filtered_perpatch_absmax_478` 测试集：

- test patch 数：478
- 退化条件数：25
- 样本条件组合数：11950
- seed：`20260507`
- 结果来源：完整包 full JSONL/metrics 与 GitHub 轻量摘要对照

| 对象 | 论文角色 | GitHub 轻量摘要 | 完整包结果来源 | 当前状态 |
| --- | --- | --- | --- | --- |
| FP32 SCRN | 全精度基线 | `results_reference/metrics/main_metrics_summary.*` | `results_reference/full_jsonl/fp32/` | 阶段 11K 程序化表格验证通过 |
| W4A32 | 权重量化基线 | 同上 | `results_reference/full_jsonl/w4a32-single/` | 阶段 11K 程序化表格验证通过 |
| W4A8 original | 原始全激活 A8 主实验 | 同上 | `results_reference/full_jsonl/activation_baseline/w4a8-original/` | 阶段 11K 程序化表格验证通过 |
| W4A4 + 选择性 A8 | mixed precision 主方案 | 同上 | `results_reference/full_jsonl/ne009/ne007a-fixed/` | 阶段 11K 程序化表格验证通过 |
| W4A4 original | 原始全激活 A4 主实验 | 同上 | `results_reference/full_jsonl/activation_baseline/w4a4-original/` | 阶段 11K 程序化表格验证通过 |

说明：

- `w4a8-fixed` 和 `w4a4-fixed` 是 NE009 selector/search realization 结果，不是论文原始 W4A8/W4A4 主实验。
- 小样本 fixed-grid eval 只验证脚本链路，不能替代论文主表结果。
- `scripts/verify_paper_tables.py` 已验证 21 行论文质量指标表格、5 个完整包 metrics 和 5 个 `per_sample_metrics.jsonl` 行数。少数论文表格行使用 `paper_reported` 或显示值差分口径，脚本会标记为带说明通过。
- `scripts/verify_paper_reproduction.py` 在表格验证基础上继续验证四张最终实验图的 SHA256；本地完整审计模式会同时要求完整包最终图、`paper/figures/` 参考图和已生成复现输出一致。

## 图件目标

最终论文实验图件当前为四张：

| 论文图件 | 最终图文件 | 复现对象 | 样本/输入 | 当前状态 |
| --- | --- | --- | --- | --- |
| `fig:fp32_example` | `fp32_example.png` | FP32 单样本恢复示例 | `data/intermediate/scrn_main_test/clear.npy` 与 `noise_and_miss.npy` | 已用 `scrn_repro.cli.test_scrn --save-figure` 复跑，生成 PNG 与最终论文 PNG 的 SHA256 一致 |
| `fig:w4a32_visual_results` | `w4a32_visual_results.png` | W4A32 selected-patch 视觉恢复 | `test_000376.npy`、`test_000388.npy`、`test_000397.npy` | 已按 `paper-final` 复跑，生成 PNG 与最终论文 PNG 的 SHA256 一致 |
| `fig:w4a8_visual_results` | `w4a8_visual_results.png` | W4A8 original selected-patch 视觉恢复 | `test_000320.npy`、`test_000344.npy`、`test_000359.npy` | 已按 `paper-final` 复跑，生成 PNG 与最终论文 PNG 的 SHA256 一致 |
| `fig:w4a4_visual_results` | `w4a4_visual_results.png` | W4A4 original selected-patch 视觉恢复 | `test_000376.npy`、`test_000388.npy`、`test_000397.npy` | 已按 `paper-final` 复跑，生成 PNG 与最终论文 PNG 的 SHA256 一致 |

最终论文量化图对应的原仓库候选 manifest：

| 图件 | 原仓库候选 manifest | patch 组 |
| --- | --- | --- |
| W4A32 | `.../w4a32_selected_patches/manifest_v006.json` | `test_000376.npy`、`test_000388.npy`、`test_000397.npy` |
| W4A8 | `.../w4a8_selected_patches/manifest_v006.json` | `test_000320.npy`、`test_000344.npy`、`test_000359.npy` |
| W4A4 | `.../w4a4_selected_patches/manifest_v005.json` | `test_000376.npy`、`test_000388.npy`、`test_000397.npy` |

## 不作为最终论文图目标的内容

以下内容可以保留为候选选择、诊断或开发辅助，但不应作为“论文图复现已完成”的依据：

- `ch4_common_exp01_testset_clean_patch_atlas`：用于挑选展示 patch 的 clean atlas。
- `ch4_common_exp02_shot_window_visualization`：用于理解 Shots0001 窗口位置的辅助图册。
- `ch4_common_exp03_shots0001_full_shot_recovery`：整炮恢复候选/诊断图，当前未进入最终论文图清单。
- 旧的 selected-patch shared 三样本复现实跑：W4A8 使用 `test_000376.npy`、`test_000388.npy`、`test_000397.npy` 的候选输出不等同于最终论文 W4A8 图。

## 对后续整理的影响

后续瘦身整理时，必须优先保留：

- 生成/验证上述主表结果的测试脚本、配置和结果摘要。
- 生成上述四张最终图所需的图件脚本、模型、数据、JSONL 和元信息。
- 完整包中支持复现的必要数据、checkpoint、full JSONL、最终图和 SHA256。

可以候选删除或降级为完整包附录的内容：

- 不进入论文图表的 atlas/full-shot 候选图脚本与输出。
- 失败 run、重复 run、smoke run、缓存和旧候选图。
- 不能连接到上述表格或图件目标的探索性配置。
