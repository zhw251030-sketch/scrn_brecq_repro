# 复现闭合后的仓库瘦身执行基线

日期：2026-06-10

## 目的

阶段 13A 已经把论文主表和四张最终实验图合并为一个可执行验证入口。本文档从这个事实出发，重新定义后续整理工作的基线：任何瘦身、删除、归档、论文源码格式化操作，都不能破坏已经闭合的论文图表复现能力。

本文档不是删除确认单。实际删除或移动文件前，仍需用户确认具体批次。

## 当前状态证据

| 项目 | 当前结果 | 命令或来源 |
| --- | ---: | --- |
| Git 工作区 | 干净 | `git status --short` |
| Git 跟踪文件总数 | 259 | `git ls-files \| wc -l` |
| `docs/` 跟踪文件数 | 81 | `git ls-files docs \| wc -l` |
| `paper_artifacts/experiments/` 跟踪文件数 | 53 | `git ls-files paper_artifacts/experiments \| wc -l` |
| `tests/` 跟踪文件数 | 20 | `git ls-files tests \| wc -l` |
| 当前完整测试集合 | 108 个测试通过 | 阶段 13A |
| 论文图表总验证 | `pass` | `scripts/verify_paper_reproduction.py` |
| `paper/` | 本地 ignored | `.gitignore:31` |
| `bundles/` | 本地 ignored | `.gitignore:41` |
| `runs/` | 本地 ignored | `.gitignore:22` |

## 后续整理必须守住的复现门槛

每个删除、归档或发布格式调整批次完成后，至少需要通过：

```bash
git diff --check
PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B -m unittest discover -s tests -p "test_*.py"
PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B scripts/verify_paper_reproduction.py \
  --repo-root . \
  --require-paper-reference \
  --require-generated-figures
```

阶段 14B 预检发现：`ch4_common_exp03_shots0001_full_shot_recovery/scripts/make_full_shot_recovery.py` 和该目录的 `experiment_info.json` 仍引用 `ch4_2_exp01_w4a32_visual_recovery/experiment_info.json`。因此不能把“删除历史专用量化候选图目录”作为完全独立的低风险批次执行；否则会留下 full-shot 辅助脚本的断引用。

如果删除 `tests/test_paper_artifact_full_shot_recovery.py`，完整测试数会从 108 降为 106；这不代表复现能力下降，因为 full-shot 不是最终论文图目标。该批次必须同时更新文档中的测试数量和 full-shot 历史说明。

## 必须保留的论文复现主链路

### 表格复现

论文质量表格以完整 test set 固定退化协议为准：

- 数据集：`paper5_energy_filtered_perpatch_absmax_478`
- test patch 数：478
- 退化条件数：25
- 样本条件组合数：11950
- 验证入口：`scripts/verify_paper_reproduction.py` 调用 `scripts/verify_paper_tables.py`

必须保留：

- `results_reference/metrics/main_metrics_summary.*`
- `results_reference/metrics/ne009_selector_summary.csv`
- `results_reference/paper_tables/table_metric_mapping.csv`
- `results_reference/summaries/result_source_map.md`
- `results_reference/summaries/checkpoint_source_map.md`
- `results_reference/full_jsonl/.gitkeep`
- `results_reference/verification/.gitkeep`

### 图件复现

最终论文实验图只有四张：

| 图件 | 复现入口 | 必须保留 |
| --- | --- | --- |
| `fp32_example.png` | `scrn_repro.cli.test_scrn --save-figure` | `scrn_repro/cli/test_scrn.py`、FP32 checkpoint 挂载说明、默认样本完整包资产 |
| `w4a32_visual_results.png` | `make_selected_patch_visual_recovery.py --patch-preset paper-final --figure-set w4a32` | 最终 selected-patch 图件目录 |
| `w4a8_visual_results.png` | 同上，`--figure-set w4a8` | 最终 selected-patch 图件目录；W4A8 patch 组为 `test_000320/344/359` |
| `w4a4_visual_results.png` | 同上，`--figure-set w4a4` | 最终 selected-patch 图件目录 |

必须保留：

- `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/`
- `paper_artifacts/FIGURE_SOURCE_MAP.md`
- `paper_artifacts/final_figures/FIGURE_MANIFEST.md`
- `paper_artifacts/scripts/README.md`
- `tests/test_paper_artifact_selected_patch_visual_recovery.py`
- `scripts/verify_paper_reproduction.py`
- `tests/test_verify_paper_reproduction.py`

不作为最终论文图目标：

- single-shot/full-shot recovery。
- clean patch atlas。
- shot/window atlas。
- 旧的 W4A32/W4A8/W4A4 专用候选图脚本。

图件样本口径补充：三张量化视觉图都不是 single-shot/full-shot 图，均由 selected-patch 脚本生成；但三者不是完全相同的 patch 组。W4A32/W4A4 使用 `test_000376.npy`、`test_000388.npy`、`test_000397.npy`，W4A8 使用 `test_000320.npy`、`test_000344.npy`、`test_000359.npy`。表格指标不要使用这些 3-patch 图件样本推断，仍以完整 `478 x 25 = 11950` 固定退化结果为准。

## 推荐执行批次

### 批次 14B-1：历史专用量化候选图目录

候选：

```text
paper_artifacts/experiments/ch4_2_exp01_w4a32_visual_recovery/
paper_artifacts/experiments/ch4_3_exp01_w4a8_visual_recovery/
paper_artifacts/experiments/ch4_3_exp02_w4a4_visual_recovery/
```

当前 Git 跟踪文件数：

| 目录 | 跟踪文件数 | 处置理由 |
| --- | ---: | --- |
| `ch4_2_exp01_w4a32_visual_recovery/` | 8 | W4A32 历史专用候选图脚本；最终 selected-patch 脚本已独立 |
| `ch4_3_exp01_w4a8_visual_recovery/` | 8 | W4A8/W4A4 历史 helper；最终 selected-patch 脚本已独立 |
| `ch4_3_exp02_w4a4_visual_recovery/` | 7 | W4A4 历史元信息；最终 selected-patch 脚本已独立 |

预期影响：

- 不能单独执行删除，因为 full-shot 辅助脚本仍引用 `ch4_2_exp01_w4a32_visual_recovery/experiment_info.json`。
- 如果一定要保留 full-shot 辅助脚本，则必须先把 W4A32 source artifacts 信息复制进 full-shot 自身元信息或脚本默认配置。
- 由于 full-shot 不是最终论文图目标，推荐不要为保留它继续改代码。
- 三张量化图仍由 `ch4_common_exp04_selected_patch_visual_recovery/` 生成。

需要同步修改：

- `paper_artifacts/README.md`
- `paper_artifacts/FIGURE_SOURCE_MAP.md`
- `paper_artifacts/scripts/README.md`
- `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md`
- `docs/repro_audit/REPO_FILE_RESPONSIBILITY_MAP.md`
- `docs/repro_audit/FIGURE_DIRECTORY_CLEANUP_CANDIDATES.md`
- `docs/repro_audit/FIGURE_DIRECTORY_CLEANUP_EXECUTION_PLAN.md`
- `README.md` 中涉及历史专用图件脚本的段落。

### 批次 14B-2：删除 common 辅助图件目录和 full-shot 测试

候选：

```text
paper_artifacts/experiments/ch4_common_exp01_testset_clean_patch_atlas/
paper_artifacts/experiments/ch4_common_exp02_shot_window_visualization/
paper_artifacts/experiments/ch4_common_exp03_shots0001_full_shot_recovery/
tests/test_paper_artifact_full_shot_recovery.py
```

当前 Git 跟踪文件数：

| 路径 | 跟踪文件数 | 处置理由 |
| --- | ---: | --- |
| `ch4_common_exp01_testset_clean_patch_atlas/` | 7 | 样本选择辅助，不是最终论文图 |
| `ch4_common_exp02_shot_window_visualization/` | 7 | shot/window 辅助，不是最终论文图 |
| `ch4_common_exp03_shots0001_full_shot_recovery/` | 7 | full-shot 候选/诊断，不是最终论文图 |
| `tests/test_paper_artifact_full_shot_recovery.py` | 1 | 只服务 full-shot 辅助脚本 |

预期影响：

- 完整测试数从 108 降为 106。
- `scripts/verify_paper_reproduction.py` 仍应通过。
- 阶段 11G full-shot 实跑记录只保留为历史文档，不再作为公开入口。

需要同步修改：

- `paper_artifacts/FIGURE_SOURCE_MAP.md`
- `paper_artifacts/scripts/README.md`
- `docs/repro_audit/ISSUES_AND_FIXES.md` 中 `TR-P1-002` 的归档说明。
- 所有当前-facing 文档中 full-shot 测试数量和入口说明。

### 批次 14C：压缩公开文档结构

当前 `docs/` 有 81 个 Git 跟踪文件，公开仓库读者不需要看到全部迁移过程。推荐保留公开核心文档：

```text
docs/REPRODUCTION_REPORT.md
docs/DEPENDENCY_AUDIT.md
docs/PAPER_REPRO_MAPPING.md
docs/QUANT_EXPERIMENT_OVERVIEW.md
docs/CHECKPOINT_RESULT_AUDIT.md
docs/repro_audit/PAPER_REPRO_TARGET_MATRIX.md
docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md
docs/repro_audit/REPO_FILE_RESPONSIBILITY_MAP.md
```

归档或移出 GitHub 发布版候选：

```text
docs/MIGRATION_*.md
docs/SOURCE_AUDIT.md
docs/STAGE_REVIEW_*.md
docs/stage_reviews/*.md
docs/repro_audit/*_PLAN.md
docs/repro_audit/DOCUMENTATION_AUDIT.md
docs/repro_audit/REPO_BOUNDARY_AUDIT.md
docs/repro_audit/FULL_BUNDLE_AUDIT.md
docs/repro_audit/ENVIRONMENT_AUDIT.md
```

执行策略仍需确认：

- 策略 A：移入 `docs/archive/`，保留 GitHub 透明度但降低主入口干扰。
- 策略 B：从 GitHub 发布版移除，只放完整包。

### 批次 14D：配置和轻量结果瘦身

当前不建议立即删除配置，因为论文 mixed precision、显存约束和预算搜索表可能依赖补充对象。下一步应逐项对照 `paper/main.tex` 后再决定：

- `budget-640.json`
- `budget-680.json`
- `ne007b-fixed.json`
- `ne007c-fixed.json`
- `ne007g-fixed.json`
- `ne007i-fixed.json`
- `w4a4-fixed.json`
- `w4a8-fixed.json`

### 批次 14E：论文源码仓库格式

当前 `paper/` 被 `.gitignore` 忽略。本地存在：

```text
paper/main.tex
paper/figures/empty-resolution.pdf
paper/figures/fp32_example.png
paper/figures/scrn_network_structure.png
paper/figures/w4a32_visual_results.png
paper/figures/w4a4_visual_results.png
paper/figures/w4a8_visual_results.png
```

若第三阶段要求“论文源码仓库”，需要单独决定：

- 是否公开 `paper/main.tex`。
- 是否公开最终实验图件 PNG。
- 是否公开模型结构图。
- 是否需要补齐 `.bib`、模板、样式文件和编译说明。

## 当前建议

阶段 14B 预检后，下一步不再建议单独执行 14B-1。当前推荐改为一次性执行“合并图件瘦身批次”：

```text
paper_artifacts/experiments/ch4_2_exp01_w4a32_visual_recovery/
paper_artifacts/experiments/ch4_3_exp01_w4a8_visual_recovery/
paper_artifacts/experiments/ch4_3_exp02_w4a4_visual_recovery/
paper_artifacts/experiments/ch4_common_exp01_testset_clean_patch_atlas/
paper_artifacts/experiments/ch4_common_exp02_shot_window_visualization/
paper_artifacts/experiments/ch4_common_exp03_shots0001_full_shot_recovery/
tests/test_paper_artifact_full_shot_recovery.py
```

这样可以同时移除历史专用候选图目录、common 辅助图件目录和 full-shot 断引用源头。执行后预期完整测试数从 108 降为 106，`scripts/verify_paper_reproduction.py` 必须继续通过。

执行前需要用户确认：

```text
确认执行合并图件瘦身批次：删除 6 个非最终图件目录和 full-shot 辅助测试，并同步更新 README、figure map、脚本覆盖、职责文档和测试数量。
```
