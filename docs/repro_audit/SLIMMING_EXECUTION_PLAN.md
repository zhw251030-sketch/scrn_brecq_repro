# 仓库瘦身执行计划

日期：2026-06-10

## 目标

把当前复现仓库从“迁移整理过程仓库”整理成“论文复现源码仓库”。执行顺序必须保护已经闭合的论文图表复现能力：

当前状态：图件瘦身批次已执行，6 个非最终图件辅助目录和 `tests/test_paper_artifact_full_shot_recovery.py` 已删除；公开图件入口收敛到最终 selected-patch 脚本。

- 不破坏四张最终图件复现。
- 不破坏论文质量主表和主汇总表验证。
- 不混淆 W4A8/W4A4 original 与 NE009 fixed realization。
- 不让数据、checkpoint、JSONL、runs 或候选图误入 GitHub。

## 执行约束

- 原仓库 `/home/data1/hanwen/project/Project/SCRN_Quant` 继续只读。
- 新仓库文件删除或移动前，先有候选清单和确认。
- 每批操作单独提交，提交信息使用中文。
- 每批操作后至少运行：

```bash
git status --short
git diff --check
PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B -m unittest discover -s tests -v
```

若删除或移动图件脚本，还必须运行对应图件脚本测试或删除对应测试。

## 批次 12B-1：低风险 `.gitkeep` 清理

状态：已完成。阶段 12B-1 已删除 8 个冗余 `.gitkeep`，并保留 8 个完整包挂载目录所需 `.gitkeep`。

目的：删除已有实际文件的目录锚点，降低无意义文件数量。

已删除文件：

- `configs/.gitkeep`
- `data/manifests/.gitkeep`
- `results_reference/metrics/.gitkeep`
- `results_reference/paper_tables/.gitkeep`
- `results_reference/summaries/.gitkeep`
- `paper_artifacts/scripts/.gitkeep`
- `paper_artifacts/final_figures/.gitkeep`
- `scripts/.gitkeep`

保留不删：

- `checkpoints/fp32/.gitkeep`
- `checkpoints/quantized/.gitkeep`
- `checkpoints/packed/.gitkeep`
- `data/raw_segy/.gitkeep`
- `data/full/.gitkeep`
- `data/intermediate/.gitkeep`
- `results_reference/full_jsonl/.gitkeep`
- `results_reference/verification/.gitkeep`

原因：这些目录当前没有其它 Git 跟踪文件，仍需要作为完整包挂载位置。

需要同步：

- `docs/repro_audit/REPO_STRUCTURE_SLIMMING_AUDIT.md`
- `docs/repro_audit/REPO_FILE_RESPONSIBILITY_MAP.md`
- `docs/MIGRATION_LOG.md`
- `docs/MIGRATION_MANIFEST.md`
- `docs/stage_reviews/STAGE_12B_GITKEEP_CLEANUP_REVIEW.md`

风险：低。该批次不影响源码、测试或复现命令。

## 批次 12B-2：非最终图件脚本删除或归档

目的：只保留最终论文图件所需图件脚本，降低 `paper_artifacts/experiments/` 复杂度。

必须保留：

- `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/`

阶段 12B-2A 后续更新：已执行策略 A，`ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py` 不再动态导入历史 W4A32/activation helper，也不再默认读取三个历史 `experiment_info.json`。三类图件所需 `source_artifacts` 已并入最终 selected-patch 实验元信息，并已复跑 `--patch-preset paper-final --device cpu` 验证三张最终量化图 SHA256 一致。

删除或归档候选：

- `paper_artifacts/experiments/ch4_common_exp01_testset_clean_patch_atlas/`
- `paper_artifacts/experiments/ch4_common_exp02_shot_window_visualization/`
- `paper_artifacts/experiments/ch4_common_exp03_shots0001_full_shot_recovery/`
- `paper_artifacts/experiments/ch4_2_exp01_w4a32_visual_recovery/`
- `paper_artifacts/experiments/ch4_3_exp01_w4a8_visual_recovery/`
- `paper_artifacts/experiments/ch4_3_exp02_w4a4_visual_recovery/`

阶段 12B-2B 后续更新：已新增 `docs/repro_audit/FIGURE_DIRECTORY_CLEANUP_CANDIDATES.md`，把上述 6 个目录整理为删除/归档候选清单，并明确每个目录的 Git 跟踪文件、复现关系、同步修改范围和验收命令。本批次尚未删除或移动文件。

阶段 12B-2C 后续更新：已新增 `docs/repro_audit/FIGURE_DIRECTORY_CLEANUP_EXECUTION_PLAN.md`，当时推荐 GitHub 发布版采用删除策略而不是仓库内归档，并将实际删除拆成两批：先删除历史专用量化候选图目录，再删除 common 辅助图件目录和 full-shot 测试。本批次仍未删除或移动文件。阶段 14B 预检后，该两批执行方案已更正为合并图件瘦身批次，不再建议先单独删除历史专用量化候选图目录。

可选策略：

- 策略 A：将最终 selected-patch 脚本独立化，把所需 helper 和 W4A32/W4A8/W4A4 source artifacts 元信息移入最终图脚本目录；重新验证三张量化图 SHA256 一致后再删除历史 helper 目录。状态：已完成。
- 策略 B：保留历史目录中的最小 helper 脚本和 `experiment_info.json`，删除或归档候选说明和旧 README。
- 策略 C：先清理不被最终图脚本依赖的 `ch4_common_exp01/02/03`，暂不处理历史 helper 目录。

需要同步：

- 删除或改写 `tests/test_paper_artifact_full_shot_recovery.py`。
- 更新 `paper_artifacts/FIGURE_SOURCE_MAP.md`，只保留最终图件脚本和辅助历史说明。
- 更新 `paper_artifacts/README.md`。
- 更新 `paper_artifacts/scripts/README.md`。
- 更新 `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md`，不再把辅助图件脚本作为当前公开仓库覆盖项。
- 更新 `docs/repro_audit/TEST_REPRO_COMMAND_PLAN.md` 和 `docs/repro_audit/REPRO_COMMAND_RESULTS.md`，保留历史命令记录但标明已归档。
- 更新 README 中图件复现章节。

风险：中。必须确认这些脚本不再作为论文源码仓库公开内容。如果希望保留“如何选择 patch”的完整过程，可将它们移入完整包附录或 `docs/archive/figure_selection/`，但不作为主仓库入口。策略 A 的重构风险已通过 `tests/test_paper_artifact_selected_patch_visual_recovery.py` 和三张最终量化图 SHA256 一致复核关闭；真正删除或归档历史目录时仍需要单独同步 README、图件映射、脚本覆盖审计和测试清单。

## 批次 12B-3：历史迁移文档归档

目的：把公开仓库从迁移过程说明转为复现用户入口。

保留为公开核心文档：

- `docs/REPRODUCTION_REPORT.md`
- `docs/DEPENDENCY_AUDIT.md`
- `docs/PAPER_REPRO_MAPPING.md` 或压缩后的替代文档
- `docs/repro_audit/PAPER_REPRO_TARGET_MATRIX.md`
- `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md`
- `docs/repro_audit/REPO_FILE_RESPONSIBILITY_MAP.md` 的最终压缩版

归档候选：

- `docs/MIGRATION_LOG.md`
- `docs/MIGRATION_MANIFEST.md`
- `docs/MIGRATION_PLAN.md`
- `docs/MIGRATION_PROTOCOL.md`
- `docs/SOURCE_AUDIT.md`
- `docs/STAGE_REVIEW_INDEX.md`
- `docs/STAGE_REVIEW_TEMPLATE.md`
- `docs/stage_reviews/*.md`
- `docs/repro_audit/*_PLAN.md`
- `docs/repro_audit/DOCUMENTATION_AUDIT.md`
- `docs/repro_audit/REPO_BOUNDARY_AUDIT.md`
- `docs/repro_audit/FULL_BUNDLE_AUDIT.md`
- `docs/repro_audit/ENVIRONMENT_AUDIT.md`

可选策略：

- 策略 A：移入 `docs/archive/`，仍在 GitHub 保留历史透明度。
- 策略 B：从 GitHub 发布版移除，只放完整包。

风险：中。若归档过度，可能降低整理过程可追溯性；若不归档，公开仓库入口会过重。

## 批次 12B-4：结果与配置压缩

目的：避免保留无法连接论文表格的探索性配置或摘要。

保留：

- `main_metrics_summary.*`
- `ne009_selector_summary.csv`
- `table_metric_mapping.csv`
- `result_source_map.md`
- `checkpoint_source_map.md`
- 论文主线 baseline 和 NE009 主线配置。

需复核后处理：

- `budget-640.json`
- `budget-680.json`
- `ne007b-fixed.json`
- `ne007c-fixed.json`
- `ne007g-fixed.json`
- `ne007i-fixed.json`

当前不建议删除原因：

- 论文正文中 mixed precision 和显存约束表不仅包含主质量表对象。
- 部分补充对象用于解释预算搜索轨迹和 selector 结果。

风险：中。删除前需要逐项对照 `paper/main.tex` 表格内容。

## 批次 12C：论文源码格式整理

目的：决定是否将 `paper/` 纳入 GitHub，并形成论文源码仓库结构。

当前状态：

- `paper/` 被 `.gitignore` 忽略。
- 本地存在 `paper/main.tex` 和若干图件。
- 缺少是否完整编译所需的 `.bib`、模板、样式文件的公开决策。

可选策略：

- 策略 A：GitHub 只作为复现源码仓库，`paper/` 不进入 GitHub，最终图件只在完整包。
- 策略 B：GitHub 同时作为论文源码仓库，纳入 `paper/main.tex`、必要图件、参考文献和模板文件。

执行前需要确认：

- 是否公开论文正文。
- 是否公开模型结构图 `scrn_network_structure.png`。
- 是否需要可编译 LaTeX 工程，还是仅保留论文正文参考。

## 当前推荐顺序

阶段 14A 后续更新：阶段 12B-2A 已完成最终 selected-patch 图脚本独立化，阶段 13A 已完成论文图表总验证。后续不再需要讨论是否先独立化图件脚本，推荐按 `docs/repro_audit/REPO_SLIMMING_BASELINE_AFTER_REPRO.md` 执行：

1. 执行合并图件瘦身批次：删除 6 个非最终图件目录和 full-shot 辅助测试，并同步 README、figure map、脚本覆盖和职责文档。阶段 14B 预检发现 full-shot 辅助脚本仍引用 `ch4_2_exp01_w4a32_visual_recovery/experiment_info.json`，因此不建议先单独删除 3 个历史专用量化候选图目录。
2. 合并批次后，完整测试数预期从 108 降为 106，`scripts/verify_paper_reproduction.py` 必须继续通过。
3. 执行 14C：压缩公开文档结构，决定历史迁移文档是移入 `docs/archive/` 还是只放完整包。
4. 执行 14D：复核补充配置和结果摘要，逐项对照 `paper/main.tex` 后再删。
5. 执行 14E：决定并执行 `paper/` 是否纳入 GitHub 的论文源码格式。

阶段 14B 再次查询补充：最终论文图不包含 single-shot/full-shot recovery。三张量化图虽然共用 selected-patch 最终脚本，但 W4A8 的最终 patch 组不同于 W4A32/W4A4；表格仍按完整 test set 的 478 个 patch 与 25 个固定退化条件验证。后续瘦身时不能把 full-shot 辅助链路当作论文图目标，也不能把三张量化图误写为同一组三个测试样本。

## 当前待确认项

执行删除前需要用户确认：

- 非最终图件脚本采用“删除”还是“归档”。
- 历史迁移文档采用“移入 `docs/archive/`”还是“完整包保留、GitHub 删除”。
- `paper/` 是否最终纳入 GitHub。

阶段 14B 预检后推荐的第一个确认项是：

```text
确认执行合并图件瘦身批次：删除 6 个非最终图件目录和 full-shot 辅助测试，并同步更新 README、figure map、脚本覆盖、职责文档和测试数量。
```
