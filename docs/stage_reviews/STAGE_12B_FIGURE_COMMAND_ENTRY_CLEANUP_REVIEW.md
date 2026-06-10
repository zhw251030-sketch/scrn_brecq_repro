# 阶段 12B-2D 图件命令入口降级验收

日期：2026-06-10

## 阶段定位

本阶段属于仓库结构整理与瘦身阶段。目标是在实际删除非最终图件目录前，先降低公开说明中的入口复杂度：当前公开图件命令只展示最终论文图件所需入口，历史专用候选图脚本和 common 辅助图件脚本不再作为当前主要命令展示。

本阶段不删除、不移动、不重命名任何文件。

## 修改内容

- `paper_artifacts/scripts/README.md`
  - 主要命令只保留最终 selected-patch 图脚本和通用 grid 可视化辅助入口。
  - 删除历史 W4A32/W4A8/W4A4 专用脚本、clean atlas、shot window atlas、full-shot 脚本的当前命令展示。
- `paper_artifacts/FIGURE_SOURCE_MAP.md`
  - 将 common 图件实验表改为目录状态表。
  - 标明 `ch4_common_exp04_selected_patch_visual_recovery/` 是当前唯一量化图复现入口。
  - 标明 common atlas/full-shot 目录是非最终辅助目录、删除候选。
- `docs/PAPER_REPRO_MAPPING.md`
  - 将 W4A32/W4A8/W4A4 三张典型恢复图的复现资产统一指向最终 selected-patch 脚本。
- `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md`
  - 区分历史 `--help` 通过记录和当前公开图件主入口。
  - 将历史图件脚本标注为“不作为当前公开入口”。
- `docs/repro_audit/REPRO_COMMAND_RESULTS.md`
  - 保留历史命令结果，但补充说明阶段 12B-2D 后当前公开图件入口只有最终 selected-patch 脚本。

## 复现边界

本阶段继续保持以下口径：

- 最终论文量化图由 `ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py --patch-preset paper-final` 复现。
- W4A32/W4A4 使用 `test_000376.npy`、`test_000388.npy`、`test_000397.npy`。
- W4A8 使用 `test_000320.npy`、`test_000344.npy`、`test_000359.npy`。
- clean atlas、shot window atlas 和 full-shot 只保留为历史辅助/诊断记录，不作为最终论文图复现完成证据。

## 验收

静态检查：

```bash
git diff --check
```

结果：通过。

本阶段只修改文档，不修改运行代码或测试代码，因此未运行完整单元测试。实际删除目录时仍必须运行定向测试和完整测试。

## 结论

阶段 12B-2D 已完成公开图件命令入口降级。当前公开说明不再把历史专用图件脚本和 common 辅助脚本列为主要图件命令；这些目录后续仍需用户确认后按 12B-2C 执行计划分批删除。
