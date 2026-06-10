# 图件目录删除/归档候选清单

日期：2026-06-10

## 目标

本文档是阶段 12B-2B 的执行前清单。它只列出 `paper_artifacts/experiments/` 中非最终论文图件目录的处置建议，不删除、不移动、不重命名任何文件。

后续状态：本清单中的 6 个非最终图件目录已在图件瘦身批次中删除；本文档保留为删除依据记录。

判断标准：

- 最终论文图件只保留能复现 `fp32_example.png`、`w4a32_visual_results.png`、`w4a8_visual_results.png`、`w4a4_visual_results.png` 的主链路。
- 论文表格只保留完整测试集固定退化协议的 metrics/JSONL 复现链路。
- 单炮/full-shot、clean patch atlas、shot window atlas 和历史专用候选图脚本不作为最终论文图表复现完成证据。
- 删除或归档前必须先获得用户确认，并同步修改测试、README、图件映射和脚本覆盖记录。

## 当前保留入口

必须保留的最终图件目录：

```text
paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/
```

原因：

- 这是 W4A32、W4A8 original、W4A4 original 三张最终量化视觉图的统一复现入口。
- 阶段 12B-2A 后该脚本已独立，不再动态导入历史 W4A32/W4A8/W4A4 helper。
- 使用 `--patch-preset paper-final --device cpu` 可复现三张最终量化 PNG 到与 `paper/figures/` 中论文图 SHA256 完全一致。

## 候选目录概览

本轮候选共 6 个目录，当前 Git 跟踪文件共 44 个。本地还存在 ignored 候选输出，主要是 PNG/PDF/manifest/CSV/summary，不进入 GitHub。

| 目录 | Git 跟踪文件数 | 本地目录体量 | 与最终图关系 | 与表格关系 | 建议 |
| --- | ---: | ---: | --- | --- | --- |
| `ch4_2_exp01_w4a32_visual_recovery/` | 8 | 116K | 历史 W4A32 专用候选图脚本；12B-2A 后不再被最终图脚本依赖 | 无 | 删除或归档候选 |
| `ch4_3_exp01_w4a8_visual_recovery/` | 8 | 80K | 历史 W4A8/W4A4 激活图 helper；12B-2A 后不再被最终图脚本依赖 | 无 | 删除或归档候选 |
| `ch4_3_exp02_w4a4_visual_recovery/` | 7 | 56K | 历史 W4A4 元信息目录；12B-2A 后不再被最终图脚本依赖 | 无 | 删除或归档候选 |
| `ch4_common_exp01_testset_clean_patch_atlas/` | 7 | 27M | 样本选择辅助图册，不是最终论文图 | 无 | 优先归档或删除 |
| `ch4_common_exp02_shot_window_visualization/` | 7 | 14M | shot/window 辅助定位图册，不是最终论文图 | 无 | 优先归档或删除 |
| `ch4_common_exp03_shots0001_full_shot_recovery/` | 7 | 4.6M | full-shot 候选/诊断图，不是最终论文图 | 无 | 优先归档或删除，并同步测试 |

说明：体量包含 ignored 本地候选输出，不代表 GitHub 将上传这些文件。

## 目录级清单

### 1. `ch4_2_exp01_w4a32_visual_recovery/`

当前职责：历史 W4A32 专用视觉恢复候选图脚本和元信息。

Git 跟踪文件：

```text
README.md
experiment_info.json
scripts/README.md
scripts/make_w4a32_visual_recovery.py
final/README.md
shortlisted/README.md
candidates/set_a_three_degradation_levels/README.md
candidates/set_b_three_medium_samples/README.md
```

处置建议：删除或归档。

理由：

- 最终论文 W4A32 图已由 `ch4_common_exp04_selected_patch_visual_recovery/` 复现闭合。
- 阶段 12B-2A 后最终脚本不再动态导入该目录脚本，也不再读取该目录 `experiment_info.json`。
- 该目录保留的是历史候选图生成链路，不是最终论文复现必需入口。

删除/归档时需要同步：

- `MANIFEST_GITHUB.md`
- `MANIFEST_FULL_BUNDLE.md`
- `paper_artifacts/FIGURE_SOURCE_MAP.md`
- `paper_artifacts/scripts/README.md`
- `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md`
- `docs/repro_audit/REPRO_COMMAND_RESULTS.md`
- `docs/repro_audit/SCRIPT_COVERAGE_AUDIT_PLAN.md`
- `docs/repro_audit/FULL_BUNDLE_AUDIT.md`
- `docs/REPRODUCTION_FULL_REPORT.md`
- `docs/PAPER_REPRO_MAPPING.md`

### 2. `ch4_3_exp01_w4a8_visual_recovery/`

当前职责：历史 W4A8/W4A4 激活量化视觉恢复 helper 和 W4A8 元信息。

Git 跟踪文件：

```text
README.md
experiment_info.json
scripts/README.md
scripts/make_activation_visual_recovery.py
final/README.md
shortlisted/README.md
candidates/set_a_three_degradation_levels/README.md
candidates/set_b_three_medium_samples/README.md
```

处置建议：删除或归档。

理由：

- 最终论文 W4A8 图已由 `ch4_common_exp04_selected_patch_visual_recovery/` 复现闭合。
- W4A8 final patch 组为 `test_000320.npy`、`test_000344.npy`、`test_000359.npy`，该口径已写入最终 selected-patch 元信息。
- 阶段 12B-2A 后最终脚本不再依赖该目录 helper。

删除/归档时需要同步：

- `MANIFEST_GITHUB.md`
- `MANIFEST_FULL_BUNDLE.md`
- `paper_artifacts/FIGURE_SOURCE_MAP.md`
- `paper_artifacts/scripts/README.md`
- `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md`
- `docs/repro_audit/REPRO_COMMAND_RESULTS.md`
- `docs/repro_audit/SCRIPT_COVERAGE_AUDIT_PLAN.md`
- `docs/repro_audit/FULL_BUNDLE_AUDIT.md`
- `docs/REPRODUCTION_FULL_REPORT.md`
- `docs/PAPER_REPRO_MAPPING.md`

### 3. `ch4_3_exp02_w4a4_visual_recovery/`

当前职责：历史 W4A4 激活量化视觉恢复元信息目录，无独立最终图脚本。

Git 跟踪文件：

```text
README.md
experiment_info.json
scripts/README.md
final/README.md
shortlisted/README.md
candidates/set_a_three_degradation_levels/README.md
candidates/set_b_three_medium_samples/README.md
```

处置建议：删除或归档。

理由：

- 最终论文 W4A4 图已由 `ch4_common_exp04_selected_patch_visual_recovery/` 复现闭合。
- W4A4 final patch 组为 `test_000376.npy`、`test_000388.npy`、`test_000397.npy`，该口径已写入最终 selected-patch 元信息。
- 阶段 12B-2A 后最终脚本不再读取该目录 `experiment_info.json`。

删除/归档时需要同步：

- `MANIFEST_GITHUB.md`
- `MANIFEST_FULL_BUNDLE.md`
- `paper_artifacts/FIGURE_SOURCE_MAP.md`
- `paper_artifacts/scripts/README.md`
- `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md`
- `docs/repro_audit/REPRO_COMMAND_RESULTS.md`
- `docs/repro_audit/SCRIPT_COVERAGE_AUDIT_PLAN.md`
- `docs/PAPER_REPRO_MAPPING.md`

### 4. `ch4_common_exp01_testset_clean_patch_atlas/`

当前职责：测试集 clean patch 浏览图册，用于人工挑选展示样本。

Git 跟踪文件：

```text
README.md
experiment_info.json
scripts/README.md
scripts/make_testset_clean_atlas.py
final/README.md
shortlisted/README.md
candidates/clean_patch_atlas/README.md
```

处置建议：优先归档；若公开仓库只保留最终复现入口，也可删除。

理由：

- 该目录解释了 selected patch 的人工选择过程，但不是最终论文图的生成入口。
- 最终 selected-patch 图已经显式固化 patch 文件列表，不需要重新运行 clean atlas 才能复现论文图。
- ignored 本地输出较大，继续保留容易让公开仓库结构显得像“候选图浏览仓库”。

删除/归档时需要同步：

- `paper_artifacts/FIGURE_SOURCE_MAP.md`
- `paper_artifacts/scripts/README.md`
- `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md`
- `docs/repro_audit/REPRO_COMMAND_RESULTS.md`
- `docs/repro_audit/TEST_REPRO_COMMAND_PLAN.md`
- `docs/stage_reviews/STAGE_11G_COMMON_ATLAS_FULL_SHOT_REVIEW.md` 的后续更正说明
- `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/experiment_info.json` 中 `selection_source` 的说明

### 5. `ch4_common_exp02_shot_window_visualization/`

当前职责：基于原始 SEG-Y 的 shot/window 浏览图册，用于理解窗口位置。

Git 跟踪文件：

```text
README.md
experiment_info.json
scripts/README.md
scripts/make_shot_window_atlas.py
final/README.md
shortlisted/README.md
candidates/shot_window_atlas/README.md
```

处置建议：优先归档；若公开仓库只保留最终复现入口，也可删除。

理由：

- 最终论文图不使用 shot/window atlas。
- 表格复现使用 patch 级完整测试集 metrics/JSONL，不依赖该目录。
- 该目录需要原始 SEG-Y 才能完整运行，更适合完整包附录而非 GitHub 主入口。

删除/归档时需要同步：

- `paper_artifacts/FIGURE_SOURCE_MAP.md`
- `paper_artifacts/scripts/README.md`
- `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md`
- `docs/repro_audit/REPRO_COMMAND_RESULTS.md`
- `docs/repro_audit/TEST_REPRO_COMMAND_PLAN.md`
- `docs/stage_reviews/STAGE_11G_COMMON_ATLAS_FULL_SHOT_REVIEW.md` 的后续更正说明

### 6. `ch4_common_exp03_shots0001_full_shot_recovery/`

当前职责：W4A32 full-shot 候选/诊断图脚本。

Git 跟踪文件：

```text
README.md
experiment_info.json
scripts/README.md
scripts/make_full_shot_recovery.py
final/README.md
shortlisted/README.md
candidates/w4a32_full_shot/README.md
```

处置建议：优先归档或删除；若删除，需要同步删除或改写对应单元测试。

理由：

- 阶段 11J 已确认最终论文图不使用单炮/full-shot recovery。
- full-shot 图件不是论文图表复现完成证据。
- 该目录有专用测试 `tests/test_paper_artifact_full_shot_recovery.py`，删除目录时必须同步处理测试，否则测试会引用不存在的脚本。

删除/归档时需要同步：

- `tests/test_paper_artifact_full_shot_recovery.py`
- `paper_artifacts/FIGURE_SOURCE_MAP.md`
- `paper_artifacts/scripts/README.md`
- `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md`
- `docs/repro_audit/REPRO_COMMAND_RESULTS.md`
- `docs/repro_audit/TEST_REPRO_COMMAND_PLAN.md`
- `docs/stage_reviews/STAGE_11G_COMMON_ATLAS_FULL_SHOT_REVIEW.md` 的后续更正说明
- `docs/repro_audit/ISSUES_AND_FIXES.md` 中 `TR-P1-002` 的归档说明

## 建议执行顺序

阶段 14B 预检后更正：不再建议分两批执行。原因是 `ch4_common_exp03_shots0001_full_shot_recovery` 仍引用 `ch4_2_exp01_w4a32_visual_recovery/experiment_info.json`。如果先删除历史专用量化候选图目录，会留下 full-shot 辅助脚本断引用。

同时需要明确：最终论文图没有采用 single-shot/full-shot recovery；三张量化视觉图均来自 selected-patch 脚本，但 W4A8 的最终 patch 组不同于 W4A32/W4A4：

```text
W4A32: test_000376.npy, test_000388.npy, test_000397.npy
W4A8 : test_000320.npy, test_000344.npy, test_000359.npy
W4A4 : test_000376.npy, test_000388.npy, test_000397.npy
```

当前推荐执行合并图件瘦身批次：

```text
paper_artifacts/experiments/ch4_2_exp01_w4a32_visual_recovery/
paper_artifacts/experiments/ch4_3_exp01_w4a8_visual_recovery/
paper_artifacts/experiments/ch4_3_exp02_w4a4_visual_recovery/
paper_artifacts/experiments/ch4_common_exp01_testset_clean_patch_atlas/
paper_artifacts/experiments/ch4_common_exp02_shot_window_visualization/
paper_artifacts/experiments/ch4_common_exp03_shots0001_full_shot_recovery/
tests/test_paper_artifact_full_shot_recovery.py
```

原因：这七项均不属于最终论文图表复现主链路；final selected-patch 脚本已经独立，论文图表总验证也不依赖它们。合并删除能一次性移除历史候选图、样本选择辅助、shot/window 辅助和 full-shot 诊断链路，避免留下跨目录断引用。

## 执行后的最小验收

无论选择删除还是归档，执行后至少需要：

```bash
git diff --check
PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B -m unittest discover -s tests -v
PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B -m unittest tests.test_paper_artifact_selected_patch_visual_recovery
```

若删除 `ch4_common_exp03_shots0001_full_shot_recovery/`，还必须同步删除或改写：

```text
tests/test_paper_artifact_full_shot_recovery.py
```

若修改最终 selected-patch 脚本，则必须重新运行最终图件复现并对照 SHA256；若只删除候选目录且不改最终脚本，则可不重复生成三张大图，但仍需确认脚本源码中没有新增历史依赖。

## 本阶段结论

当前仓库已经具备“只用最终 selected-patch 入口复现三张量化图”的能力。上述 6 个目录不再是最终论文图表复现的必要入口，可以进入删除或归档确认环节。下一步不能直接删除，应先由用户确认采用“删除”还是“归档”策略。

阶段 12B-2C 后续补充：`docs/repro_audit/FIGURE_DIRECTORY_CLEANUP_EXECUTION_PLAN.md` 曾给出两批执行方案。该方案已被阶段 14B 预检更正；当前推荐合并执行，且仍需用户确认。
