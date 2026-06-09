# 图件脚本瘦身影响审计

日期：2026-06-10

## 目标

本文档在阶段 11J 和阶段 11K 的复现口径基础上，专门审计 `paper_artifacts/experiments/` 的瘦身影响。判断标准是：

- 图件复现只以最终论文实际采用的四张图为目标。
- 表格复现只以完整测试集固定退化协议的论文表格为目标。
- 删除或归档图件脚本不能破坏已闭合的最终论文图复现能力。

## 已确认的图表边界

最终论文实验图件为：

| 图件 | 复现入口 | 样本口径 |
| --- | --- | --- |
| `fp32_example.png` | `scrn_repro.cli.test_scrn --save-figure` | 默认 clean/degraded 单样本 |
| `w4a32_visual_results.png` | `ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py --patch-preset paper-final` | `test_000376.npy`、`test_000388.npy`、`test_000397.npy` |
| `w4a8_visual_results.png` | 同上 | `test_000320.npy`、`test_000344.npy`、`test_000359.npy` |
| `w4a4_visual_results.png` | 同上 | `test_000376.npy`、`test_000388.npy`、`test_000397.npy` |

最终论文图没有使用单炮/full-shot recovery 图。

论文质量表格使用完整 `paper5_energy_filtered_perpatch_absmax_478` 测试集和固定退化协议，即 478 个 test patch 乘以 25 个退化条件，共 11950 条结果。selected-patch 图件样本不能替代表格评测结果。

## 当前依赖关系

虽然最终量化图的公开复现入口是 `ch4_common_exp04_selected_patch_visual_recovery`，但该脚本当前不是完全独立的。

`make_selected_patch_visual_recovery.py` 直接依赖以下历史脚本和元信息：

| 依赖 | 当前用途 | 影响 |
| --- | --- | --- |
| `ch4_2_exp01_w4a32_visual_recovery/scripts/make_w4a32_visual_recovery.py` | 通过 `BASE_SCRIPT_PATH` 动态导入 W4A32 图件 helper | 直接删除会导致最终 selected-patch 脚本无法导入 |
| `ch4_3_exp01_w4a8_visual_recovery/scripts/make_activation_visual_recovery.py` | 通过 `ACTIVATION_SCRIPT_PATH` 动态导入 W4A8/W4A4 图件 helper | 直接删除会导致 W4A8/W4A4 最终图无法生成 |
| `ch4_2_exp01_w4a32_visual_recovery/experiment_info.json` | 默认 W4A32 图件 source artifacts | 直接删除会导致默认 `--w4a32-experiment-info` 失效 |
| `ch4_3_exp01_w4a8_visual_recovery/experiment_info.json` | 默认 W4A8 图件 source artifacts | 直接删除会导致默认 `--w4a8-experiment-info` 失效 |
| `ch4_3_exp02_w4a4_visual_recovery/experiment_info.json` | 默认 W4A4 图件 source artifacts | 直接删除会导致默认 `--w4a4-experiment-info` 失效 |

`make_selected_patch_visual_recovery.py` 当前使用的外部 helper 包括：

- `BASE.select_eval_device`
- `BASE.read_jsonl_rows`
- `BASE.next_version`
- `BASE.load_manifest_source_map`
- `BASE.load_manifest_scale_map`
- `BASE.load_w4a32_bundles`
- `BASE.render_row`
- `BASE.manifest_row_from_metrics`
- `BASE.symmetric_abs_limit`
- `BASE.column_title_text`
- `BASE.row_side_label`
- `BASE.should_draw_colorbar`
- `BASE.nearly_equal`
- `activation.load_bundles`
- `activation.render_row`
- `activation.display_columns`
- `activation.manifest_row_from_metrics`

因此，阶段 12A/12B 中“非最终图件脚本删除或归档”的原始判断需要收紧：这些目录不再是可以整目录直接删除的低风险对象。

## 目录处置判断

| 目录 | 是否最终论文图入口 | 当前是否被最终脚本依赖 | 建议 |
| --- | --- | --- | --- |
| `ch4_common_exp04_selected_patch_visual_recovery/` | 是 | 是 | 必须保留 |
| `ch4_2_exp01_w4a32_visual_recovery/` | 否 | 是 | 先保留最小 helper，或先重构后再删 |
| `ch4_3_exp01_w4a8_visual_recovery/` | 否 | 是 | 先保留最小 helper，或先重构后再删 |
| `ch4_3_exp02_w4a4_visual_recovery/` | 否 | 是，提供 W4A4 元信息 | 先保留最小元信息，或先把元信息并入最终图脚本目录 |
| `ch4_common_exp01_testset_clean_patch_atlas/` | 否 | 否 | 可删除或归档为样本选择过程 |
| `ch4_common_exp02_shot_window_visualization/` | 否 | 否 | 可删除或归档为窗口定位过程 |
| `ch4_common_exp03_shots0001_full_shot_recovery/` | 否 | 否 | 可删除或放入完整包附录；同步删除或归档对应测试 |

## 可选瘦身策略

### 策略 A：最终图脚本独立化

将 `make_selected_patch_visual_recovery.py` 需要的 W4A32 和 activation helper 抽成新的共享模块，或直接合并到最终图脚本目录中。同时把 W4A32/W4A8/W4A4 的必要 `source_artifacts` 元信息移入最终 `experiment_info.json`。

完成后可删除或归档：

- `ch4_2_exp01_w4a32_visual_recovery/`
- `ch4_3_exp01_w4a8_visual_recovery/`
- `ch4_3_exp02_w4a4_visual_recovery/`

该策略公开仓库最简洁，但需要修改图件脚本并重新验证三张量化图 SHA256 一致。

### 策略 B：保留最小 helper 目录

保留当前动态导入所需的 helper 脚本和 `experiment_info.json`，但删除或归档这些目录下的候选说明、旧 README 和无用子目录说明。

该策略改动小，风险较低，但 `paper_artifacts/experiments/` 中仍会保留历史实验目录，公开结构不如策略 A 简洁。

### 策略 C：辅助图件脚本先行清理

先处理不被最终图脚本依赖的三个 common 辅助目录：

- `ch4_common_exp01_testset_clean_patch_atlas/`
- `ch4_common_exp02_shot_window_visualization/`
- `ch4_common_exp03_shots0001_full_shot_recovery/`

其中删除 `ch4_common_exp03` 时必须同步处理：

- `tests/test_paper_artifact_full_shot_recovery.py`
- `paper_artifacts/scripts/README.md`
- `paper_artifacts/FIGURE_SOURCE_MAP.md`
- `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md`
- `docs/repro_audit/TEST_REPRO_COMMAND_PLAN.md`
- `docs/repro_audit/REPRO_COMMAND_RESULTS.md`
- 相关阶段验收记录中的后续更正说明

该策略可以先减少与最终论文无关的辅助脚本，但不会解决最终脚本对历史 helper 的依赖。

## 当前建议

在未重构最终图脚本前，不直接删除 `ch4_2_exp01_w4a32_visual_recovery/`、`ch4_3_exp01_w4a8_visual_recovery/` 和 `ch4_3_exp02_w4a4_visual_recovery/`。

推荐后续顺序：

1. 先执行低风险 `.gitkeep` 清理。
2. 再选择图件脚本瘦身策略。
3. 若目标是最简公开仓库，优先执行策略 A，并用三张最终量化图 SHA256 一致作为验收。
4. 若目标是低风险快速发布，采用策略 B 和策略 C，只把非最终脚本从 README 主入口中移除或归档。

## 验收要求

任何图件脚本删除、移动或重构后，至少需要通过：

```bash
PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B -m unittest tests.test_paper_artifact_selected_patch_visual_recovery
PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B -m unittest discover -s tests -v
```

若修改 `make_selected_patch_visual_recovery.py` 的渲染或 helper 逻辑，还需要在完整包资产挂载状态下重新运行 `--patch-preset paper-final`，并确认三张最终量化 PNG 与 `paper/figures/` 对应图件 SHA256 一致。

## 结论

本轮复查确认：单炮/full-shot 图件不属于最终论文图目标，可以从公开主链路降级；但 W4A32/W4A8/W4A4 历史专用图件目录当前仍是最终 selected-patch 图脚本的代码和元信息依赖。后续瘦身不能把“不是最终入口”误判为“可以直接删除”，必须先重构或保留最小 helper。
