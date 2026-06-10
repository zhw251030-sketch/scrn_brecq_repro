# 论文图件来源映射

## 定位

本文档记录论文第 4 章视觉图件与新仓库图件脚本、数据、checkpoint、结果文件和完整包目标之间的关系。GitHub 只保留脚本、轻量元信息和映射；最终图件、候选图、完整 JSONL、数据和 checkpoint 只进入完整包。

阶段 8 的只读审计结论：

- 原仓库 `paper_artifacts/experiments/*/final/` 目前只有 `README.md`，没有最终 PNG/PDF 图件本体。
- 原仓库候选 PNG/PDF 共 250 个，位于各实验的 `candidates/` 目录。
- 新仓库本阶段不复制候选 PNG/PDF，不复制候选 manifest，不复制完整 JSONL 或模型检查点。
- 用户复制到本地 `paper/figures/` 的论文图件仅作为整理参考，`paper/` 默认被 `.gitignore` 忽略。

## 图件到脚本映射

| 论文图件 | 目标用途 | GitHub 脚本或元信息 | 需要的完整包资产 | 当前边界 |
| --- | --- | --- | --- | --- |
| `fig:fp32_example` | FP32 典型恢复示例 | `scrn_repro.cli.test_scrn --save-figure` | `checkpoints/fp32/paper5/best.pth`、`data/intermediate/scrn_main_test/{clear.npy,noise_and_miss.npy}` | 阶段 11I 已复现到与最终论文 PNG 的 SHA256 一致 |
| `fig:w4a32_visual_results` | W4A32 权重量化视觉恢复 | 最终闭合脚本：`ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py --patch-preset paper-final` | `checkpoints/fp32/paper5/best.pth`、`checkpoints/quantized/w4a32-single/*`、`data/full/...test_478/`、`results_reference/full_jsonl/w4a32-single/per_sample_metrics.jsonl` | 阶段 12B-2A 后最终脚本已独立；最终论文 PNG 对应原仓库 `w4a32_selected_patches/manifest_v006.json`，patch 为 `test_000376/388/397` |
| `fig:w4a8_visual_results` | W4A8 激活量化视觉恢复 | 最终闭合脚本：`ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py --patch-preset paper-final` | `checkpoints/quantized/activation_baseline/w4a8-original/*`、测试集、`results_reference/full_jsonl/activation_baseline/w4a8-original/per_sample_metrics.jsonl` | 阶段 12B-2A 后最终脚本已独立；最终论文 PNG 对应原仓库 `w4a8_selected_patches/manifest_v006.json`，patch 为 `test_000320/344/359` |
| `fig:w4a4_visual_results` | W4A4 激活量化视觉恢复 | 最终闭合脚本：`ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py --patch-preset paper-final` | `checkpoints/quantized/activation_baseline/w4a4-original/*`、测试集、`results_reference/full_jsonl/activation_baseline/w4a4-original/per_sample_metrics.jsonl` | 阶段 12B-2A 后最终脚本已独立；最终论文 PNG 对应原仓库 `w4a4_selected_patches/manifest_v005.json`，patch 为 `test_000376/388/397` |
| SCRN 网络结构图 | 模型结构说明 | 不处理 | 用户已说明模型结构图不用管 | 不作为阶段 8 复现资产 |
| `empty-resolution.pdf` | 本地论文参考中存在 | 未在 `paper/main.tex` 中发现明确引用 | 无 | 阶段 8 排除 |

## 图件实验目录状态

| 实验目录 | 脚本 | 作用 | GitHub 发布版状态 | 完整包 |
| --- | --- | --- | --- | --- |
| `ch4_common_exp04_selected_patch_visual_recovery` | `scripts/make_selected_patch_visual_recovery.py` | 对指定测试 patch 生成 W4A32/W4A8/W4A4 对比图 | 当前唯一量化图复现入口，必须保留 | 三类量化 checkpoint、测试集、完整 JSONL、候选图 |
| `ch4_common_exp01_testset_clean_patch_atlas` | `scripts/make_testset_clean_atlas.py` | 生成测试集 clean patch atlas，用于挑选展示样本 | 非最终辅助目录，删除候选，不作为当前入口 | 历史候选图和候选 manifest 可作为诊断痕迹 |
| `ch4_common_exp02_shot_window_visualization` | `scripts/make_shot_window_atlas.py` | 从 `shots0001_0200.segy` 生成 shot/window 可视化 | 非最终辅助目录，删除候选，不作为当前入口 | 原始 SEG-Y、历史候选图和候选 manifest 可作为诊断痕迹 |
| `ch4_common_exp03_shots0001_full_shot_recovery` | `scripts/make_full_shot_recovery.py` | 用 patch 滑窗方式生成整 shot 恢复图 | 非最终 full-shot 诊断目录，删除候选，不作为当前入口 | 原始 SEG-Y、W4A32 checkpoint、历史候选图和候选 manifest 可作为诊断痕迹 |

阶段 11G 后续更正：最终论文图清单没有采用 `ch4_common_exp03_shots0001_full_shot_recovery` 的单炮/全炮候选图。`ch4_common_exp01`、`ch4_common_exp02` 和 `ch4_common_exp03` 可作为样本选择、窗口定位或诊断辅助，不作为最终论文图件复现完成证据。最终论文量化图应以 `ch4_common_exp04_selected_patch_visual_recovery` 的 `paper-final` patch preset 为准，其中 W4A8 使用 `test_000320.npy`、`test_000344.npy`、`test_000359.npy`，W4A32/W4A4 使用 `test_000376.npy`、`test_000388.npy`、`test_000397.npy`。

阶段 11J 进一步复核：三张最终量化视觉图均不是单炮/full-shot 图。它们来自同一个基础测试集 `paper5_energy_filtered_perpatch_absmax_478` 的 selected patch 子集，但三个 figure set 的 selected patch 组不完全相同；表格结果仍使用完整 478 个 test patch 乘以 25 个固定退化条件的 11950 条评估结果。

阶段 12B-2A 进一步整理：`make_selected_patch_visual_recovery.py` 已不再依赖 W4A32/W4A8/W4A4 历史专用图件脚本或历史 `experiment_info.json`。三类最终图的 source artifacts 已并入 `ch4_common_exp04_selected_patch_visual_recovery/experiment_info.json`，并复跑 `paper-final` 到三张 PNG 与论文最终图 SHA256 完全一致。历史专用脚本后续只作为删除或归档候选，不再是最终图复现入口。

阶段 12B-2D 进一步整理：`paper_artifacts/scripts/README.md` 已将历史专用图件脚本和 common 辅助图件脚本从当前主要命令中移除。公开复现入口只展示最终 selected-patch 图脚本和通用 grid 可视化辅助入口。

## 路径适配

阶段 8 已将可运行脚本中的旧路径适配为新仓库相对路径：

- 包导入从 `SCRN_BRECQ_app.scrn_brecq...` 改为 `scrn_brecq...`。
- 包导入从 `SCRN_BRECQ_app.scrn_repro...` 改为 `scrn_repro...`。
- 图件脚本的仓库根目录推断从旧仓库层级改为新仓库层级。
- 默认数据目录改为 `data/full/...`。
- 默认原始 SEG-Y 改为 `data/raw_segy/shots0001_0200.segy`。
- 默认 checkpoint 改为 `checkpoints/...`。
- 默认完整 JSONL 改为 `results_reference/full_jsonl/...`。
- Matplotlib cache 改为 `runs/paper_artifacts/matplotlib_cache`，该目录不进入 Git。

## 不进入 GitHub 的图件内容

以下内容不进入 GitHub：

- `paper_artifacts/experiments/**/candidates/**/*.png`
- `paper_artifacts/experiments/**/candidates/**/*.pdf`
- `paper_artifacts/experiments/**/candidates/**/manifest_v*.json`
- `paper_artifacts/experiments/**/shortlisted/` 中的候选图件。
- `paper_artifacts/final_figures/` 中的最终图件本体。

阶段 10D 已将四张最终实验图件从 `paper/figures/` 复制到 `bundles/scrn_brecq_repro_full/paper_artifacts/final_figures/`。模型结构图和 `empty-resolution.pdf` 未复制。阶段 10E 已生成并验证 `SHA256SUMS.txt`。
