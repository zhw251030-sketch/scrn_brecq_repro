# 阶段 12B-2E 剩余审计文档图件入口口径统一验收

日期：2026-06-10

## 阶段定位

本阶段不删除、移动或重命名图件目录，只针对剩余审计和报告文档做口径统一。目标是避免后续整理时把历史候选图、单炮/full-shot 辅助图件或 shared patch 试运行误认为最终论文图件复现链路。

## 复核依据

- `paper/main.tex` 中最终图件引用：
  - `figures/fp32_example.png`
  - `w4a32_visual_results.png`
  - `w4a8_visual_results.png`
  - `w4a4_visual_results.png`
- `paper/figures/` 当前最终实验图件：
  - `fp32_example.png`
  - `w4a32_visual_results.png`
  - `w4a8_visual_results.png`
  - `w4a4_visual_results.png`
- `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/experiment_info.json`
- `paper_artifacts/FIGURE_SOURCE_MAP.md`
- 已完成的阶段 11H、11J 和 12B-2A 验收记录。

## 本轮确认结论

1. 最终论文图清单没有使用单炮/full-shot 图件。
2. `ch4_common_exp03_shots0001_full_shot_recovery/` 只能作为历史辅助和诊断脚本记录，不作为论文图件复现完成证据。
3. 三张最终量化视觉图均由 `ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py` 的 `--patch-preset paper-final` 复现。
4. 三个量化 figure set 的最终样本组不完全相同：

| 图件 | 最终样本 |
| --- | --- |
| W4A32 | `test_000376.npy`、`test_000388.npy`、`test_000397.npy` |
| W4A8 original | `test_000320.npy`、`test_000344.npy`、`test_000359.npy` |
| W4A4 original | `test_000376.npy`、`test_000388.npy`、`test_000397.npy` |

5. 表格复现与图件复现继续保持边界：表格使用完整 test set 固定退化协议，即 478 个 test patch 乘以 25 个退化条件；图件使用人工选择的 selected patch 子集。

## 修改文件

| 文件 | 修改内容 |
| --- | --- |
| `docs/repro_audit/ENVIRONMENT_AUDIT.md` | 当时更新测试数量为 105，并补充最终量化图 selected patch 组差异；阶段 13A 后当前测试数量已更新为 108 |
| `docs/repro_audit/FULL_BUNDLE_AUDIT.md` | 在图件复现入口处补充 full-shot 排除和三类样本组表 |
| `docs/REPRODUCTION_FULL_REPORT.md` | 补充最终论文图不含 single-shot/full-shot，以及三类样本组 |
| `docs/repro_audit/SCRIPT_COVERAGE_AUDIT_PLAN.md` | 将 full-shot 明确标为历史辅助脚本，并补充图件与表格复现边界 |

## 边界

- 本轮未修改原仓库。
- 本轮未删除、移动或重命名任何图件目录。
- 本轮未修改运行代码、测试代码、checkpoint、数据、完整 JSONL 或最终图件。
- 本轮未运行训练、量化、重建、fixed-grid eval 或图件生成。
- 后续若执行图件目录删除，仍需用户显式确认。

## 结论

阶段 12B-2E 已将剩余审计文档中的图件入口口径统一到最终论文目标：公开图件复现主入口只保留 selected-patch 最终脚本；单炮/full-shot 和 common atlas 相关脚本只保留为历史辅助或删除候选；W4A8 的最终测试 patch 组不得再与 W4A32/W4A4 混写。
