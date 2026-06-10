# 阶段 12B-2C 图件目录实际瘦身执行计划验收

日期：2026-06-10

## 阶段定位

本阶段属于仓库结构整理与瘦身阶段。阶段 12B-2B 已列出非最终图件目录候选，本阶段进一步把候选清单转化为可执行删除计划。

本阶段不删除、不移动、不重命名任何文件。

## 新增文档

- `docs/repro_audit/FIGURE_DIRECTORY_CLEANUP_EXECUTION_PLAN.md`

## 推荐策略

GitHub 发布版采用删除策略，不在公开仓库内归档 6 个非最终图件目录。

理由：

- 当前目标是论文源码复现仓库，只需要最终图表复现相关入口。
- 历史追溯已由迁移日志、阶段验收记录和完整包承担。
- 在公开仓库中归档历史图件脚本仍会保留非最终入口和复杂目录结构。

## 批次划分

批次 1：历史专用量化候选图目录。

```text
paper_artifacts/experiments/ch4_2_exp01_w4a32_visual_recovery/
paper_artifacts/experiments/ch4_3_exp01_w4a8_visual_recovery/
paper_artifacts/experiments/ch4_3_exp02_w4a4_visual_recovery/
```

批次 2：common 辅助图件目录和 full-shot 测试。

```text
paper_artifacts/experiments/ch4_common_exp01_testset_clean_patch_atlas/
paper_artifacts/experiments/ch4_common_exp02_shot_window_visualization/
paper_artifacts/experiments/ch4_common_exp03_shots0001_full_shot_recovery/
tests/test_paper_artifact_full_shot_recovery.py
```

## 风险说明

- 批次 1 不删除测试文件；阶段 12B-2C 当时预计完整测试数仍为 105，阶段 13A 后实际执行应按 108 个测试作为基准。
- 批次 2 删除 full-shot 测试文件；阶段 12B-2C 当时预计完整测试数从 105 降为 103，阶段 13A 后实际执行应按 108 降为 106 作为基准。
- `git rm -r` 只移除 Git 跟踪文件，不清理 ignored 本地候选 PNG/PDF/manifest/CSV/summary。
- 本地 ignored 输出如需清理，必须另行确认后执行文件系统删除命令。

## 验收

静态检查：

```bash
git diff --check
```

结果：通过。

本阶段只新增执行计划和同步记录，没有修改运行代码或测试代码，因此未运行完整单元测试。实际删除批次执行时必须按计划运行定向测试和完整测试。

## 结论

阶段 12B-2C 当时给出了下一步实际瘦身的推荐方案和可执行命令。阶段 14B 预检后该执行顺序已更正：不再建议单独执行批次 1，而应合并删除全部 6 个非最终图件目录和 full-shot 辅助测试。
