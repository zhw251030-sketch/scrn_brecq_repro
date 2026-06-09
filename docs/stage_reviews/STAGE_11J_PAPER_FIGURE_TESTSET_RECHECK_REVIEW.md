# 阶段 11J 论文图件测试样本复核

日期：2026-06-10

## 阶段定位

本阶段根据用户复核意见重新查询论文最终图件来源，重点确认两件事：

- 最终论文图是否采用单炮/full-shot recovery 图。
- W4A32、W4A8 original、W4A4 original 三张量化视觉图是否使用完全相同的测试 patch 组。

本阶段只做只读查询和文档修正，不训练、不量化、不重建、不生成新的图件候选。

## 查询结论

最终论文实验图不使用单炮/full-shot recovery 图。`ch4_common_exp03_shots0001_full_shot_recovery` 只能作为候选、窗口定位或诊断辅助，不能作为论文图复现完成证据。

最终论文三张量化视觉图均来自 `ch4_common_exp04_selected_patch_visual_recovery` 的 selected-patch 候选链路，但三个 figure set 的 patch 组不完全相同：

| 论文图件 | 原仓库最终候选 manifest | patch 组 | 条件 |
| --- | --- | --- | --- |
| W4A32 | `w4a32_selected_patches/manifest_v006.json` | `test_000376.npy`、`test_000388.npy`、`test_000397.npy` | `condition_index=12`，`snr_setting_db=1.0`，`missing_rate=0.18` |
| W4A8 original | `w4a8_selected_patches/manifest_v006.json` | `test_000320.npy`、`test_000344.npy`、`test_000359.npy` | `condition_index=12`，`snr_setting_db=1.0`，`missing_rate=0.18` |
| W4A4 original | `w4a4_selected_patches/manifest_v005.json` | `test_000376.npy`、`test_000388.npy`、`test_000397.npy` | `condition_index=12`，`snr_setting_db=1.0`，`missing_rate=0.18` |

其中 W4A32 和 W4A4 的 selected patch 组相同；W4A8 使用另一组 patch。三者均来自基础测试集 `paper5_energy_filtered_perpatch_absmax_478` 中的 `Shots0001` 样本，但不能写成“三张图共用同一测试 patch 组”。

## 哈希证据

对 `paper/figures/` 中最终论文 PNG 和原仓库最终候选 PNG 做 SHA256 对照：

| 最终论文图 | SHA256 | 原仓库匹配文件 |
| --- | --- | --- |
| `w4a32_visual_results.png` | `4b6d5b354bae68199ed9ce34a1018e64307ff91b6b8b3b9d9d821dc88748abb5` | `.../w4a32_selected_patches/fig_ch4_selected_patches_w4a32_v006.png` |
| `w4a8_visual_results.png` | `8f9c8a655d4a7f7a5f67c02dbd67c1b740ba5b289d414e03b04b53179f19b23e` | `.../w4a8_selected_patches/fig_ch4_selected_patches_w4a8_v006.png` |
| `w4a4_visual_results.png` | `87173289a9b49f2f1077203c1926458d84a1dacf5fac44cfcd05616269bf56b7` | `.../w4a4_selected_patches/fig_ch4_selected_patches_w4a4_v005.png` |

对照结果说明：最终论文三张量化图采用的是 selected-patch 候选 PNG，不是 full-shot recovery PNG。

## 表格与图件边界

论文表格和论文图件使用不同层级的测试目标：

- 表格：完整 `paper5_energy_filtered_perpatch_absmax_478` 测试集，478 个 test patch 乘以 25 个固定退化条件，共 11950 条结果。
- 图件：从上述测试集中人工选定的 selected patch 子集，并固定使用 `condition_index=12`。
- 单炮/full-shot：当前不进入最终论文图清单，只作为辅助或诊断脚本。

## 本轮文档修正

- `README.md`：把最终论文量化图复现主脚本明确为 `make_selected_patch_visual_recovery.py --patch-preset paper-final`，并说明专用图件脚本是候选/历史链路。
- `paper_artifacts/FIGURE_SOURCE_MAP.md`：修正 W4A32/W4A8/W4A4 图件到脚本的映射，明确最终闭合脚本、原仓库最终 manifest 和 patch 组。
- `docs/stage_reviews/STAGE_11J_PAPER_FIGURE_TESTSET_RECHECK_REVIEW.md`：新增本阶段复核记录。

## 边界

- 未修改原仓库。
- 未运行训练、量化、重建或全量 fixed-grid eval。
- 未生成新的候选 PNG/PDF/manifest。
- 未修改完整包大文件，未重新生成 `SHA256SUMS.txt`。

## 结论

阶段 11J 确认：最终论文量化视觉图复现应以 selected-patch `paper-final` 口径为准；单炮/full-shot 图不属于最终论文图；W4A8 的 selected patch 组与 W4A32/W4A4 不同。后续整理和脚本覆盖审计必须继续按这个边界执行。
