# 阶段 12B 补充验收：图件脚本瘦身依赖复核

日期：2026-06-10

## 阶段定位

本阶段根据最新复现口径，对阶段 12A/12B 中“非最终图件脚本删除或归档”的判断做补充复核。

用户已确认两点：

- 单炮/full-shot 图没有进入最终论文图清单。
- 三张量化图均是 selected-patch 图，但 W4A8 的测试 patch 组不同于 W4A32/W4A4。

本阶段只做只读复查和文档修正，不删除、移动或重命名文件。

后续更新：阶段 12B-2A 已完成最终 selected-patch 图脚本独立化。该脚本现在不再依赖 W4A32/W4A8/W4A4 历史 helper 或历史 `experiment_info.json`，并已通过三张最终量化图 SHA256 一致验证。本文档下方的“当前仍依赖”描述是 12B-2A 执行前的历史状态。

## 查询结论

最终论文图件边界仍按阶段 11J/11K 执行：

- 表格：完整 478 个 test patch 乘以 25 个退化条件，共 11950 条结果。
- 图件：四张最终图，其中三张量化图由 `ch4_common_exp04_selected_patch_visual_recovery` 按 `paper-final` preset 生成。
- 单炮/full-shot：辅助或诊断脚本，不作为最终论文图完成证据。

但本轮新增确认：

- `ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py` 当前动态导入 `ch4_2_exp01_w4a32_visual_recovery/scripts/make_w4a32_visual_recovery.py`。
- 同一脚本还动态导入 `ch4_3_exp01_w4a8_visual_recovery/scripts/make_activation_visual_recovery.py`。
- 同一脚本默认读取 `ch4_2_exp01_w4a32_visual_recovery/experiment_info.json`、`ch4_3_exp01_w4a8_visual_recovery/experiment_info.json` 和 `ch4_3_exp02_w4a4_visual_recovery/experiment_info.json`。

因此，虽然 `ch4_2_exp01`、`ch4_3_exp01`、`ch4_3_exp02` 不是最终论文图的公开入口，但当前仍不能整目录直接删除。

## 新增文档

- `docs/repro_audit/FIGURE_SCRIPT_SLIMMING_IMPACT_AUDIT.md`

该文档记录：

- 最终图表边界。
- 当前 selected-patch 图脚本的 helper 和元信息依赖。
- 各图件实验目录的处置建议。
- 图件瘦身的三种策略。
- 删除、移动或重构后的验证要求。

## 对后续整理的影响

阶段 12 后续不能再把 `ch4_2_exp01`、`ch4_3_exp01`、`ch4_3_exp02` 简单列为“可直接删除”。更准确的处理是：

1. 若要最简公开仓库，先重构最终图脚本，使其不再依赖历史 helper 目录，然后再删除历史目录。
2. 若要低风险发布，保留这些目录的最小 helper 和元信息，但从 README 主入口中降级为内部依赖。
3. `ch4_common_exp01`、`ch4_common_exp02`、`ch4_common_exp03` 可继续作为删除或归档候选，其中 `ch4_common_exp03` 需要同步处理 full-shot 测试。

## 边界

- 未修改原仓库。
- 未删除、移动或重命名新仓库文件。
- 未修改源码、配置或测试。
- 未运行训练、量化、重建、全量 fixed-grid eval 或图件生成。
- 未修改完整包大文件，未重新生成 `SHA256SUMS.txt`。

## 结论

阶段 12B 图件脚本依赖复核当时已完成。后续阶段 12B-2A 已按该结论完成最终图脚本独立化；因此本报告指出的历史 helper 阻塞已经解除，历史 W4A32/W4A8/W4A4 图件目录后续可进入删除或归档候选清单。
