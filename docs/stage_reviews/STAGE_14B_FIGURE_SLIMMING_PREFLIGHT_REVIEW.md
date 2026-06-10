# 阶段 14B 图件瘦身预检验收

日期：2026-06-10

## 阶段定位

本阶段继续整理目标，但仍不删除文件。目的是真正执行图件目录删除前，检查阶段 14A 推荐的第一批候选是否存在跨目录依赖。

## 预检对象

原计划第一批候选为：

```text
paper_artifacts/experiments/ch4_2_exp01_w4a32_visual_recovery/
paper_artifacts/experiments/ch4_3_exp01_w4a8_visual_recovery/
paper_artifacts/experiments/ch4_3_exp02_w4a4_visual_recovery/
```

这三个目录共 23 个 Git 跟踪文件。

## 预检发现

最终 selected-patch 图件脚本：

```text
paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py
```

不再引用上述三个历史专用目录。

但是 full-shot 辅助图件脚本仍引用 W4A32 历史目录：

```text
paper_artifacts/experiments/ch4_common_exp03_shots0001_full_shot_recovery/scripts/make_full_shot_recovery.py
paper_artifacts/experiments/ch4_common_exp03_shots0001_full_shot_recovery/experiment_info.json
```

引用目标：

```text
paper_artifacts/experiments/ch4_2_exp01_w4a32_visual_recovery/experiment_info.json
```

因此，不能单独执行“删除三个历史专用量化候选图目录”这一批次，否则会留下 full-shot 辅助脚本的断引用。

## 用户复核后的再次查询

用户指出：论文图中并未使用单炮测试，并且量化实验三张视觉图使用的测试 patch 组不完全相同。重新只读查询后确认：

- `paper/main.tex` 的最终实验图引用只有 `fp32_example.png`、`w4a32_visual_results.png`、`w4a8_visual_results.png`、`w4a4_visual_results.png`；未引用 single-shot/full-shot recovery 图。
- `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/experiment_info.json` 和脚本中的 `PAPER_FINAL_PATCH_FILES_BY_FIGURE_SET` 均记录了按 figure set 区分的最终 patch 组。
- 原仓库最终候选 manifest 对照结果：

| 图件 | 最终 manifest | patch 组 | 来源 | 条件 |
| --- | --- | --- | --- | --- |
| W4A32 | `w4a32_selected_patches/manifest_v006.json` | `test_000376.npy`、`test_000388.npy`、`test_000397.npy` | `Shots0001` | condition 12，SNR=1.0，missing=0.18 |
| W4A8 | `w4a8_selected_patches/manifest_v006.json` | `test_000320.npy`、`test_000344.npy`、`test_000359.npy` | `Shots0001` | condition 12，SNR=1.0，missing=0.18 |
| W4A4 | `w4a4_selected_patches/manifest_v005.json` | `test_000376.npy`、`test_000388.npy`、`test_000397.npy` | `Shots0001` | condition 12，SNR=1.0，missing=0.18 |

因此，后续文档和删除计划必须区分两件事：

- 论文图件：三张量化视觉图都是 selected-patch 图，不是 single-shot/full-shot 图；W4A8 的最终 patch 组不同于 W4A32/W4A4。
- 论文表格：仍以完整测试集 `paper5_energy_filtered_perpatch_absmax_478` 的 478 个 patch 乘以 25 个固定退化条件为准，即 11950 条评估结果。

## 修正后的推荐

由于 full-shot 图件不是最终论文图目标，推荐不为保留它继续改代码。后续推荐改为合并图件瘦身批次：

```text
paper_artifacts/experiments/ch4_2_exp01_w4a32_visual_recovery/
paper_artifacts/experiments/ch4_3_exp01_w4a8_visual_recovery/
paper_artifacts/experiments/ch4_3_exp02_w4a4_visual_recovery/
paper_artifacts/experiments/ch4_common_exp01_testset_clean_patch_atlas/
paper_artifacts/experiments/ch4_common_exp02_shot_window_visualization/
paper_artifacts/experiments/ch4_common_exp03_shots0001_full_shot_recovery/
tests/test_paper_artifact_full_shot_recovery.py
```

执行后：

- 预计测试数从 108 降为 106。
- `scripts/verify_paper_reproduction.py` 必须继续通过。
- full-shot 的 CPU 参数修复记录保留在历史审计文档中，不再作为当前公开入口。

## 边界

- 本轮未修改原仓库。
- 本轮未删除、移动或重命名任何文件。
- 本轮未修改运行代码、测试代码、checkpoint、数据、完整 JSONL 或最终图件。
- 实际删除仍需用户确认。
