# 阶段 12B-2A selected-patch 最终图脚本独立化验收

日期：2026-06-10

## 阶段定位

本阶段属于仓库结构整理与瘦身阶段。目标是在不破坏论文最终图件复现能力的前提下，使最终量化图脚本不再依赖历史图件实验目录，为后续删除或归档非最终图件脚本做准备。

本阶段不删除、移动或重命名历史图件目录。

## 修改内容

- `make_selected_patch_visual_recovery.py` 不再使用动态导入历史 helper 的方式运行。
- 脚本默认参数改为单一 `--experiment-info`，默认读取自身目录下的 `experiment_info.json`。
- W4A32、W4A8 original、W4A4 original 三类图件需要的 `source_artifacts` 已并入最终 selected-patch 实验元信息。
- 新增回归测试，确认最终脚本源码中不再包含三个历史图件目录名。

## 复现边界

本阶段继续沿用阶段 11J/11K 后确认的复现口径：

- 最终论文量化图使用 selected-patch `paper-final` 口径。
- W4A32/W4A4 使用 `test_000376.npy`、`test_000388.npy`、`test_000397.npy`。
- W4A8 original 使用 `test_000320.npy`、`test_000344.npy`、`test_000359.npy`。
- 单炮/full-shot 图不属于最终论文图件复现目标。
- 表格复现仍以完整 478 个 test patch 乘以 25 个退化条件的 11950 条 full JSONL/metrics 为准。

## 验证命令

定向测试：

```bash
PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B \
  -m unittest tests.test_paper_artifact_selected_patch_visual_recovery
```

结果：4 个测试通过。

完整测试：

```bash
PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B -m unittest discover -s tests -v
```

结果：105 个测试通过。

最终图件复跑：

```bash
MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 \
conda run -n test python -B \
  paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py \
  --patch-preset paper-final \
  --device cpu
```

输出摘要：

```text
generated_sets=3 elapsed=33.05s
figure_set=w4a32 version=v004 patches=test_000376.npy,test_000388.npy,test_000397.npy
figure_set=w4a8 version=v004 patches=test_000320.npy,test_000344.npy,test_000359.npy
figure_set=w4a4 version=v004 patches=test_000376.npy,test_000388.npy,test_000397.npy
```

## SHA256 对照

| 图件 | 新生成候选 | SHA256 | 结论 |
| --- | --- | --- | --- |
| `paper/figures/w4a32_visual_results.png` | `fig_ch4_selected_patches_w4a32_v004.png` | `4b6d5b354bae68199ed9ce34a1018e64307ff91b6b8b3b9d9d821dc88748abb5` | 一致 |
| `paper/figures/w4a8_visual_results.png` | `fig_ch4_selected_patches_w4a8_v004.png` | `8f9c8a655d4a7f7a5f67c02dbd67c1b740ba5b289d414e03b04b53179f19b23e` | 一致 |
| `paper/figures/w4a4_visual_results.png` | `fig_ch4_selected_patches_w4a4_v004.png` | `87173289a9b49f2f1077203c1926458d84a1dacf5fac44cfcd05616269bf56b7` | 一致 |

## ignored 输出边界

本轮生成的 `v004` PNG/PDF、single-row PNG/PDF、`manifest_v004.json` 和 `selection_summary_v004.md` 均位于：

```text
paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/candidates/
```

该目录由 `.gitignore` 忽略，不进入 GitHub。完整包大文件未修改，`SHA256SUMS.txt` 未重新生成。

## 后续影响

阶段 12B-2A 后，以下目录不再是最终 selected-patch 图脚本的运行依赖：

- `paper_artifacts/experiments/ch4_2_exp01_w4a32_visual_recovery/`
- `paper_artifacts/experiments/ch4_3_exp01_w4a8_visual_recovery/`
- `paper_artifacts/experiments/ch4_3_exp02_w4a4_visual_recovery/`

它们可进入下一批删除或归档候选清单，但删除前必须单独列出文件清单、同步 README/图件映射/脚本覆盖审计/测试清单，并等待用户确认。

## 结论

最终 selected-patch 图脚本独立化已完成，并且三张最终论文量化图可由独立化后的脚本复现到 SHA256 完全一致。仓库瘦身可以进入下一步：为历史图件目录和 common 辅助图件目录制定删除或归档清单。
