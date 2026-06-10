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

阶段 12B-2A 已执行策略 A：最终量化图脚本独立化。

当前状态：

- `make_selected_patch_visual_recovery.py` 不再动态导入历史 W4A32 或 activation 图件脚本。
- 该脚本默认只读取自身目录下的 `experiment_info.json`。
- W4A32、W4A8 original、W4A4 original 三类图件所需的 `source_artifacts` 已并入最终 selected-patch 实验元信息。
- 复跑 `--patch-preset paper-final --device cpu` 后，三张 combined PNG 与 `paper/figures/` 中最终论文 PNG 的 SHA256 完全一致。

SHA256 验证：

| 图件 | 新生成候选 | SHA256 |
| --- | --- | --- |
| `w4a32_visual_results.png` | `fig_ch4_selected_patches_w4a32_v004.png` | `4b6d5b354bae68199ed9ce34a1018e64307ff91b6b8b3b9d9d821dc88748abb5` |
| `w4a8_visual_results.png` | `fig_ch4_selected_patches_w4a8_v004.png` | `8f9c8a655d4a7f7a5f67c02dbd67c1b740ba5b289d414e03b04b53179f19b23e` |
| `w4a4_visual_results.png` | `fig_ch4_selected_patches_w4a4_v004.png` | `87173289a9b49f2f1077203c1926458d84a1dacf5fac44cfcd05616269bf56b7` |

因此，历史专用图件目录不再是最终 selected-patch 脚本的运行依赖。它们是否保留，应按“是否需要公开候选图生成过程或样本选择过程”来决定，而不是按最终论文图复现必需性来决定。

## 目录处置判断

| 目录 | 是否最终论文图入口 | 当前是否被最终脚本依赖 | 建议 |
| --- | --- | --- | --- |
| `ch4_common_exp04_selected_patch_visual_recovery/` | 是 | 是 | 必须保留 |
| `ch4_2_exp01_w4a32_visual_recovery/` | 否 | 否 | 删除或归档候选；删除前需同步 README、图件映射和脚本覆盖记录 |
| `ch4_3_exp01_w4a8_visual_recovery/` | 否 | 否 | 删除或归档候选；删除前需同步 README、图件映射和脚本覆盖记录 |
| `ch4_3_exp02_w4a4_visual_recovery/` | 否 | 否 | 删除或归档候选；删除前需同步 README、图件映射和脚本覆盖记录 |
| `ch4_common_exp01_testset_clean_patch_atlas/` | 否 | 否 | 可删除或归档为样本选择过程 |
| `ch4_common_exp02_shot_window_visualization/` | 否 | 否 | 可删除或归档为窗口定位过程 |
| `ch4_common_exp03_shots0001_full_shot_recovery/` | 否 | 否 | 可删除或放入完整包附录；同步删除或归档对应测试 |

## 可选瘦身策略

### 策略 A：最终图脚本独立化

将 `make_selected_patch_visual_recovery.py` 需要的 W4A32 和 activation helper 抽成新的共享模块，或直接合并到最终图脚本目录中。同时把 W4A32/W4A8/W4A4 的必要 `source_artifacts` 元信息移入最终 `experiment_info.json`。

状态：已完成。阶段 12B-2A 选择直接合并必要 helper，并用三张最终量化图 SHA256 一致完成验收。

完成后可删除或归档：

- `ch4_2_exp01_w4a32_visual_recovery/`
- `ch4_3_exp01_w4a8_visual_recovery/`
- `ch4_3_exp02_w4a4_visual_recovery/`

该策略公开仓库最简洁。后续若删除或归档历史目录，仍需单独执行文件删除清单、文档同步和全量测试。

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

最终 selected-patch 图脚本独立化已经完成。下一步可以把 `ch4_2_exp01_w4a32_visual_recovery/`、`ch4_3_exp01_w4a8_visual_recovery/` 和 `ch4_3_exp02_w4a4_visual_recovery/` 列入删除或归档候选，但不能在没有删除清单和用户确认的情况下直接移除。

推荐后续顺序：

1. 先列出历史专用图件目录的删除或归档清单：`ch4_2_exp01_w4a32_visual_recovery/`、`ch4_3_exp01_w4a8_visual_recovery/`、`ch4_3_exp02_w4a4_visual_recovery/`。
2. 同步列出 common 辅助图件目录的删除或归档清单：`ch4_common_exp01_testset_clean_patch_atlas/`、`ch4_common_exp02_shot_window_visualization/`、`ch4_common_exp03_shots0001_full_shot_recovery/`。
3. 对每个删除或归档候选，先标明需要同步修改的 README、图件映射、脚本覆盖审计和测试文件。
4. 等用户确认清单后，再小步执行删除或归档，并重新运行相关测试。

## 验收要求

任何图件脚本删除、移动或重构后，至少需要通过：

```bash
PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B -m unittest tests.test_paper_artifact_selected_patch_visual_recovery
PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B -m unittest discover -s tests -v
```

若修改 `make_selected_patch_visual_recovery.py` 的渲染或 helper 逻辑，还需要在完整包资产挂载状态下重新运行 `--patch-preset paper-final`，并确认三张最终量化 PNG 与 `paper/figures/` 对应图件 SHA256 一致。

## 结论

本轮复查确认：单炮/full-shot 图件不属于最终论文图目标，可以从公开主链路降级；阶段 12B-2A 进一步完成最终 selected-patch 图脚本独立化，并通过三张最终量化图 SHA256 一致验证。后续瘦身可以围绕历史图件目录和 common 辅助目录制定删除/归档清单，但仍必须逐项同步文档、测试和 manifest。
