# 阶段 12A 仓库结构瘦身审计验收

日期：2026-06-10

## 阶段定位

本阶段进入第二部分“整理”。目标是在不删除文件的前提下，先根据论文复现目标审计当前仓库结构，明确每个目录的职责、哪些文件服务复现、哪些文件属于历史迁移记录或候选辅助内容。

本阶段不运行训练、量化、重建或全量 fixed-grid eval。

## 新增文档

- `docs/repro_audit/REPO_STRUCTURE_SLIMMING_AUDIT.md`

## 审计依据

- 当前 Git 跟踪文件：249 个。
- 当前 Git 跟踪文件总体量：约 2.6 MiB。
- 当前本地工作区总体量：约 7.0 GiB，其中 `bundles/` 约 6.9 GiB，属于 ignored 完整包资产。
- 当前论文复现目标矩阵：`docs/repro_audit/PAPER_REPRO_TARGET_MATRIX.md`。
- 当前论文正文标签：`paper/main.tex` 中第 4 章图件和表格 label。
- 当前图件来源映射：`paper_artifacts/FIGURE_SOURCE_MAP.md`。
- 当前表格来源映射：`results_reference/paper_tables/table_metric_mapping.csv` 和 `results_reference/summaries/result_source_map.md`。

## 主要结论

1. 当前公开 Git 仓库没有大文件误跟踪，Git 跟踪内容体量不大。
2. 本地目录显得臃肿，主要来自 ignored `bundles/`、`paper/`、`runs/` 和图件候选输出。
3. 公开仓库结构显得复杂，主要来自：
   - `docs/` 中大量迁移历史和阶段验收文档。
   - `paper_artifacts/experiments/` 中保留了多个不作为最终论文图证据的候选/辅助图件脚本。
4. 最终论文图件脚本只必须保留 `ch4_common_exp04_selected_patch_visual_recovery`；其它图件脚本应作为删除或归档候选。
5. 表格复现不仅包括阶段 11K 已程序化验证的质量主表，还包括资源、诊断、敏感性、粒度优化、mixed precision 和显存约束表，因此相关轻量结果摘要和来源映射不能简单删除。
6. `paper/` 当前被 `.gitignore` 忽略。若最终目标是包含论文正文的源码仓库，第三阶段需要单独决定是否纳入 `paper/main.tex`、必要图件和参考文献文件。

## 当前不删除的原因

既有迁移协议规定：即使新仓库里发现放错文件，也先说明并列出删除候选，再由用户确认。当前阶段只形成候选清单，不直接删除。

## 删除或归档候选

优先候选：

- 多余 `.gitkeep` 文件。
- 非最终图件脚本目录：
  - `ch4_2_exp01_w4a32_visual_recovery`
  - `ch4_3_exp01_w4a8_visual_recovery`
  - `ch4_3_exp02_w4a4_visual_recovery`
  - `ch4_common_exp01_testset_clean_patch_atlas`
  - `ch4_common_exp02_shot_window_visualization`
  - `ch4_common_exp03_shots0001_full_shot_recovery`
- 历史迁移文档和阶段验收文档，后续可移入 `docs/archive/` 或从公开发布版排除。

## 仍需保留的关键内容

- `scrn_repro/`
- `scrn_brecq/`
- 论文主线和 NE009 相关 `configs/`
- `scripts/verify_paper_tables.py`
- `results_reference/metrics/`
- `results_reference/paper_tables/`
- `results_reference/summaries/`
- `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/`
- `tests/` 中覆盖核心源码、表格验证和最终 selected-patch 图件脚本的测试。

## 验证

本阶段为文档审计，未修改源码。后续真正删除或移动文件时必须重新运行：

```bash
PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B -m unittest discover -s tests -v
```

并重新检查：

```bash
git status --short
git diff --check
git ls-files | xargs -r du -ch
```

## 结论

阶段 12A 已完成仓库结构瘦身审计。下一步可以从低风险 `.gitkeep` 清理开始，然后再处理非最终图件脚本和历史文档归档。
