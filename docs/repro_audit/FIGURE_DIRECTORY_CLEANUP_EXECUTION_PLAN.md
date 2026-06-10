# 图件目录实际瘦身执行计划

日期：2026-06-10

## 目标

本文档是阶段 12B-2C 的执行方案。它把阶段 12B-2B 的候选清单转化为下一步可以执行的删除计划，但本阶段仍不删除、不移动、不重命名任何文件。

推荐策略：GitHub 发布版删除 6 个非最终图件目录，不在公开仓库内归档这些目录。

阶段 14B 预检更正：本文档原先把删除拆成“先删除历史专用量化候选图目录，再删除 common 辅助图件目录和 full-shot 测试”两批。后续只读预检发现 `ch4_common_exp03_shots0001_full_shot_recovery` 仍引用 `ch4_2_exp01_w4a32_visual_recovery/experiment_info.json`。因此不应单独执行原批次 1；当前推荐改为一次性执行合并图件瘦身批次，删除全部 6 个非最终图件目录和 `tests/test_paper_artifact_full_shot_recovery.py`。

理由：

- 论文源码复现仓库应面向最终图表复现，而不是保留所有图件探索过程。
- 历史过程已经由迁移日志、阶段验收记录和完整包保留可追溯性。
- 在公开仓库内继续归档这些目录，会保留大量非最终入口和历史 help 命令，削弱“只保留论文复现相关内容”的目标。

## 执行前提

执行实际删除前必须满足：

- 用户明确确认采用“删除”策略。
- 原仓库 `/home/data1/hanwen/project/Project/SCRN_Quant` 继续只读。
- 新仓库当前 `git status --short` 干净。
- 最终 selected-patch 脚本仍不依赖历史图件目录。
- 不修改完整包大文件，不重新生成 `SHA256SUMS.txt`，除非后续明确涉及完整包资产。

## 原批次 1：历史专用量化候选图目录

阶段 14B 预检后，本批次不再建议单独执行。以下范围仍作为合并图件瘦身批次的一部分。

### 删除范围

```text
paper_artifacts/experiments/ch4_2_exp01_w4a32_visual_recovery/
paper_artifacts/experiments/ch4_3_exp01_w4a8_visual_recovery/
paper_artifacts/experiments/ch4_3_exp02_w4a4_visual_recovery/
```

这些目录对应 23 个 Git 跟踪文件：

```text
paper_artifacts/experiments/ch4_2_exp01_w4a32_visual_recovery/README.md
paper_artifacts/experiments/ch4_2_exp01_w4a32_visual_recovery/candidates/set_a_three_degradation_levels/README.md
paper_artifacts/experiments/ch4_2_exp01_w4a32_visual_recovery/candidates/set_b_three_medium_samples/README.md
paper_artifacts/experiments/ch4_2_exp01_w4a32_visual_recovery/experiment_info.json
paper_artifacts/experiments/ch4_2_exp01_w4a32_visual_recovery/final/README.md
paper_artifacts/experiments/ch4_2_exp01_w4a32_visual_recovery/scripts/README.md
paper_artifacts/experiments/ch4_2_exp01_w4a32_visual_recovery/scripts/make_w4a32_visual_recovery.py
paper_artifacts/experiments/ch4_2_exp01_w4a32_visual_recovery/shortlisted/README.md
paper_artifacts/experiments/ch4_3_exp01_w4a8_visual_recovery/README.md
paper_artifacts/experiments/ch4_3_exp01_w4a8_visual_recovery/candidates/set_a_three_degradation_levels/README.md
paper_artifacts/experiments/ch4_3_exp01_w4a8_visual_recovery/candidates/set_b_three_medium_samples/README.md
paper_artifacts/experiments/ch4_3_exp01_w4a8_visual_recovery/experiment_info.json
paper_artifacts/experiments/ch4_3_exp01_w4a8_visual_recovery/final/README.md
paper_artifacts/experiments/ch4_3_exp01_w4a8_visual_recovery/scripts/README.md
paper_artifacts/experiments/ch4_3_exp01_w4a8_visual_recovery/scripts/make_activation_visual_recovery.py
paper_artifacts/experiments/ch4_3_exp01_w4a8_visual_recovery/shortlisted/README.md
paper_artifacts/experiments/ch4_3_exp02_w4a4_visual_recovery/README.md
paper_artifacts/experiments/ch4_3_exp02_w4a4_visual_recovery/candidates/set_a_three_degradation_levels/README.md
paper_artifacts/experiments/ch4_3_exp02_w4a4_visual_recovery/candidates/set_b_three_medium_samples/README.md
paper_artifacts/experiments/ch4_3_exp02_w4a4_visual_recovery/experiment_info.json
paper_artifacts/experiments/ch4_3_exp02_w4a4_visual_recovery/final/README.md
paper_artifacts/experiments/ch4_3_exp02_w4a4_visual_recovery/scripts/README.md
paper_artifacts/experiments/ch4_3_exp02_w4a4_visual_recovery/shortlisted/README.md
```

### 原删除命令

```bash
git rm -r \
  paper_artifacts/experiments/ch4_2_exp01_w4a32_visual_recovery \
  paper_artifacts/experiments/ch4_3_exp01_w4a8_visual_recovery \
  paper_artifacts/experiments/ch4_3_exp02_w4a4_visual_recovery
```

说明：阶段 14B 后不建议单独运行该命令，因为 full-shot 辅助图件脚本仍依赖其中的 W4A32 `experiment_info.json`。如果要删除，应与原批次 2 合并执行。

### 同步修改

执行批次 1 时同步修改：

- `paper_artifacts/scripts/README.md`
  - 删除 W4A32 专用脚本、W4A8/W4A4 activation 专用脚本的当前 help 命令。
  - 保留最终 selected-patch 图脚本命令。
- `paper_artifacts/FIGURE_SOURCE_MAP.md`
  - 保留最终图件到 `ch4_common_exp04_selected_patch_visual_recovery` 的映射。
  - 将历史专用图件目录改为“已从 GitHub 发布版移除，历史见阶段记录”。
- `docs/PAPER_REPRO_MAPPING.md`
  - 将 W4A32/W4A8/W4A4 典型恢复结果全部指向最终 selected-patch 脚本。
- `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md`
  - 将历史专用图件脚本从当前 L1 覆盖入口移除。
  - 保留为历史审计记录时必须明确“已移出当前公开入口”。
- `docs/repro_audit/REPRO_COMMAND_RESULTS.md`
  - 将对应 help 命令从当前命令清单移到历史记录说明，或标注已归档。
- `docs/repro_audit/SCRIPT_COVERAGE_AUDIT_PLAN.md`
  - 移除后续计划中对历史专用图件脚本的当前入口要求。
- `docs/repro_audit/FULL_BUNDLE_AUDIT.md`
  - 移除当前公开脚本清单中的历史专用图件脚本。
- `docs/REPRODUCTION_FULL_REPORT.md`
  - 移除历史专用图件脚本 help 命令。
- `MANIFEST_GITHUB.md`
- `MANIFEST_FULL_BUNDLE.md`
- `docs/STAGE_REVIEW_INDEX.md`
- `docs/MIGRATION_LOG.md`
- `docs/MIGRATION_MANIFEST.md`
- 新增阶段验收记录：`docs/stage_reviews/STAGE_12B_HISTORICAL_FIGURE_DIRS_REMOVAL_REVIEW.md`

### 批次 1 验收

```bash
git diff --check
PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B -m unittest tests.test_paper_artifact_selected_patch_visual_recovery
PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B -m unittest discover -s tests -v
```

阶段 14B 后不再采用该验收口径。若合并执行全部非最终图件目录删除，完整测试数应从 108 降为 106。

还需运行：

```bash
rg -n 'ch4_2_exp01_w4a32_visual_recovery|ch4_3_exp01_w4a8_visual_recovery|ch4_3_exp02_w4a4_visual_recovery' \
  README.md MANIFEST_GITHUB.md MANIFEST_FULL_BUNDLE.md paper_artifacts docs/repro_audit docs/PAPER_REPRO_MAPPING.md
```

允许命中历史迁移日志和阶段验收记录；不允许命中当前命令入口、最终图件映射或 README 当前操作步骤。

### 原批次 1 提交

```bash
git add -A
git commit -m "删除历史量化候选图目录"
```

阶段 14B 后不建议使用该独立提交信息；合并批次应使用新的中文提交信息，例如 `删除非最终图件目录`。

## 原批次 2：common 辅助图件目录和 full-shot 测试

### 删除范围

```text
paper_artifacts/experiments/ch4_common_exp01_testset_clean_patch_atlas/
paper_artifacts/experiments/ch4_common_exp02_shot_window_visualization/
paper_artifacts/experiments/ch4_common_exp03_shots0001_full_shot_recovery/
tests/test_paper_artifact_full_shot_recovery.py
```

三个 common 辅助目录对应 21 个 Git 跟踪文件；`test_paper_artifact_full_shot_recovery.py` 有 2 个测试，删除后完整测试数预计从 108 降为 106。

### 删除命令

```bash
git rm -r \
  paper_artifacts/experiments/ch4_common_exp01_testset_clean_patch_atlas \
  paper_artifacts/experiments/ch4_common_exp02_shot_window_visualization \
  paper_artifacts/experiments/ch4_common_exp03_shots0001_full_shot_recovery \
  tests/test_paper_artifact_full_shot_recovery.py
```

说明：该命令不清理 ignored 本地候选 PNG/PDF/manifest/CSV/summary。若需要清理本地 ignored 输出，必须单独确认后再使用文件系统删除命令。

### 同步修改

执行批次 2 时同步修改：

- `paper_artifacts/scripts/README.md`
  - 只保留最终 selected-patch 图脚本和 `scrn_brecq.cli.visualize_quantized_scrn_grid` 说明。
- `paper_artifacts/FIGURE_SOURCE_MAP.md`
  - 删除或改写“共同图件实验”表，使 common atlas/full-shot 只作为历史说明存在。
- `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md`
  - 将 common 图件从当前可运行脚本覆盖项移除。
  - 将“common atlas/full-shot 图件复现”改为历史诊断记录。
  - 更新当前测试数为 106。
- `docs/repro_audit/REPRO_COMMAND_RESULTS.md`
  - 将 common atlas/full-shot 命令移为历史记录或标注已移出公开入口。
- `docs/repro_audit/TEST_REPRO_COMMAND_PLAN.md`
  - 移除当前复现计划中的 common atlas/full-shot 命令。
- `docs/repro_audit/ISSUES_AND_FIXES.md`
  - 将 `TR-P1-002` 标注为历史已归档问题，不再对应当前公开脚本。
- `docs/stage_reviews/STAGE_11G_COMMON_ATLAS_FULL_SHOT_REVIEW.md`
  - 增加后续更正：脚本已从 GitHub 发布主链路移除，记录保留为历史验收。
- `README.md`
  - 确认图件复现章节只指向最终 selected-patch 脚本，不再列 common atlas/full-shot。
- `MANIFEST_GITHUB.md`
- `MANIFEST_FULL_BUNDLE.md`
- `docs/STAGE_REVIEW_INDEX.md`
- `docs/MIGRATION_LOG.md`
- `docs/MIGRATION_MANIFEST.md`
- 新增阶段验收记录：`docs/stage_reviews/STAGE_12B_COMMON_FIGURE_DIRS_REMOVAL_REVIEW.md`

### 批次 2 验收

```bash
git diff --check
PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B -m unittest tests.test_paper_artifact_selected_patch_visual_recovery
PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B -m unittest discover -s tests -v
```

预期完整测试：

```text
Ran 106 tests
OK
```

还需运行：

```bash
rg -n 'ch4_common_exp01_testset_clean_patch_atlas|ch4_common_exp02_shot_window_visualization|ch4_common_exp03_shots0001_full_shot_recovery|make_full_shot_recovery|test_paper_artifact_full_shot_recovery' \
  README.md MANIFEST_GITHUB.md MANIFEST_FULL_BUNDLE.md paper_artifacts docs/repro_audit tests
```

允许命中历史迁移日志、阶段验收记录和明确标注为历史/已移除的段落；不允许命中当前命令入口、当前测试清单或最终论文图复现步骤。

### 批次 2 提交

```bash
git add -A
git commit -m "删除辅助图件目录"
```

## 不执行的操作

本计划不建议在 GitHub 发布版中移动到 `docs/archive/`，原因是归档仍会保留非最终脚本和历史入口，不能明显降低公开仓库复杂度。

本计划不清理本地 ignored 输出。若用户需要让本地目录也干净，需要另开一轮确认后执行，例如：

```text
候选：paper_artifacts/experiments/ch4_*_*/candidates/ 下的 ignored PNG/PDF/manifest/CSV/summary
动作：文件系统删除
风险：不可由 Git 恢复，需要用户确认
```

## 最终验收标准

合并图件瘦身批次执行完成后，公开仓库应满足：

- `paper_artifacts/experiments/` 下只保留 `ch4_common_exp04_selected_patch_visual_recovery/` 作为最终量化图入口。
- 图件复现当前命令只指向最终 selected-patch 脚本。
- 论文表格复现仍由 `scripts/verify_paper_tables.py` 和完整 fixed-grid metrics/JSONL 支撑。
- `README.md`、manifest、图件映射、脚本覆盖审计和迁移记录口径一致。
- 完整测试通过，预计为 106 个测试。
- `git status --short` 干净。

## 当前阶段结论

阶段 14B 预检后，已执行合并图件瘦身批次：删除 6 个非最终图件目录和 `tests/test_paper_artifact_full_shot_recovery.py`，并同步 README、figure map、脚本覆盖、职责文档和测试数量。执行后公开图件入口只保留最终 selected-patch 脚本；完整测试数从 108 降为 106，已复跑通过。
