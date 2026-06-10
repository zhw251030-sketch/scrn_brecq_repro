# 阶段 12B-2B 图件目录删除/归档候选清单验收

日期：2026-06-10

## 阶段定位

本阶段属于仓库结构整理与瘦身阶段。阶段 12B-2A 已经完成最终 selected-patch 图脚本独立化，本阶段继续推进下一步：列出不再属于最终论文图表复现主链路的图件目录，并明确删除或归档前需要同步处理的文件。

本阶段不删除、不移动、不重命名任何图件目录。

## 输入依据

- 最终论文图件复现边界：`fp32_example.png`、`w4a32_visual_results.png`、`w4a8_visual_results.png`、`w4a4_visual_results.png`。
- 最终论文表格复现边界：完整测试集固定退化协议，478 个 test patch 乘以 25 个退化条件，共 11950 条结果。
- 阶段 11J 结论：最终论文量化图不是单炮/full-shot 图，且 W4A8 patch 组不同于 W4A32/W4A4。
- 阶段 12B-2A 结论：最终 selected-patch 图脚本不再依赖历史 W4A32/W4A8/W4A4 图件目录。

## 新增文档

- `docs/repro_audit/FIGURE_DIRECTORY_CLEANUP_CANDIDATES.md`

该文档记录：

- 当前必须保留的最终图件入口。
- 6 个删除/归档候选目录。
- 每个目录的 Git 跟踪文件、当前职责、处置建议和同步修改范围。
- 建议分批执行顺序。
- 删除或归档后的最小验收命令。

## 候选范围

第一批候选：历史专用量化候选图目录。

```text
paper_artifacts/experiments/ch4_2_exp01_w4a32_visual_recovery/
paper_artifacts/experiments/ch4_3_exp01_w4a8_visual_recovery/
paper_artifacts/experiments/ch4_3_exp02_w4a4_visual_recovery/
```

第二批候选：common 辅助图件目录。

```text
paper_artifacts/experiments/ch4_common_exp01_testset_clean_patch_atlas/
paper_artifacts/experiments/ch4_common_exp02_shot_window_visualization/
paper_artifacts/experiments/ch4_common_exp03_shots0001_full_shot_recovery/
```

## 审计结果

- 6 个候选目录当前共有 44 个 Git 跟踪文件。
- 本地存在 ignored PNG/PDF/manifest/CSV/summary 候选输出，但它们不进入 GitHub。
- `ch4_common_exp03_shots0001_full_shot_recovery/` 关联 `tests/test_paper_artifact_full_shot_recovery.py`，后续删除或归档时必须同步处理测试。
- 当前最终图件入口 `ch4_common_exp04_selected_patch_visual_recovery/` 不在删除候选范围内，必须保留。

## 风险边界

本阶段只是清单阶段，不改变运行行为。

后续真正删除或归档时，需要重新同步：

- `MANIFEST_GITHUB.md`
- `MANIFEST_FULL_BUNDLE.md`
- `paper_artifacts/FIGURE_SOURCE_MAP.md`
- `paper_artifacts/scripts/README.md`
- `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md`
- `docs/repro_audit/REPRO_COMMAND_RESULTS.md`
- `docs/repro_audit/TEST_REPRO_COMMAND_PLAN.md`
- 相关阶段验收记录的后续更正说明

## 验收

静态检查：

```bash
git diff --check
```

结果：通过。

本阶段没有修改运行代码，不需要重新生成图件。后续实际删除或归档时必须运行完整测试。

## 结论

阶段 12B-2B 已将非最终图件目录整理成可执行的删除/归档候选清单。下一步应先由用户确认采用删除还是归档策略，再按批次执行实际文件变更。
