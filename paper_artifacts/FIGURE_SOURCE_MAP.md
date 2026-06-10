# 论文图件来源映射

本文档记录论文视觉图件与当前仓库脚本、完整包数据、checkpoint 和结果文件之间的关系。GitHub 只保留脚本和轻量元信息；最终 PNG/PDF 图件进入完整包。

## 图件映射

| 论文图件 | 复现脚本 | 必要完整包资产 | 当前结论 |
| --- | --- | --- | --- |
| `fp32_example.png` | `python -m scrn_repro.cli.test_scrn --save-figure` | `checkpoints/fp32/paper5/best.pth`、`data/intermediate/scrn_main_test/{clear.npy,noise_and_miss.npy}` | 可复现到与论文 PNG SHA256 一致 |
| `w4a32_visual_results.png` | `ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py --figure-set w4a32 --patch-preset paper-final` | FP32 checkpoint、W4A32 single pre/final checkpoint、test 478 数据集、W4A32 full JSONL | 可复现到与论文 PNG SHA256 一致 |
| `w4a8_visual_results.png` | `ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py --figure-set w4a8 --patch-preset paper-final` | W4A8 original pre/final checkpoint、test 478 数据集、W4A8 original full JSONL | 可复现到与论文 PNG SHA256 一致 |
| `w4a4_visual_results.png` | `ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py --figure-set w4a4 --patch-preset paper-final` | W4A4 original pre/final checkpoint、test 478 数据集、W4A4 original full JSONL | 可复现到与论文 PNG SHA256 一致 |

SCRN 网络结构图由用户单独提供，不属于本仓库实验复现链路。`empty-resolution.pdf` 未作为最终实验图件保留。

## Selected-Patch 样本

最终三张量化视觉图均来自 `paper5_energy_filtered_perpatch_absmax_test_478` 测试集的 selected patch 子集，而不是 single-shot/full-shot 图。

| 图件 | patch |
| --- | --- |
| W4A32 | `test_000376.npy`、`test_000388.npy`、`test_000397.npy` |
| W4A8 original | `test_000320.npy`、`test_000344.npy`、`test_000359.npy` |
| W4A4 original | `test_000376.npy`、`test_000388.npy`、`test_000397.npy` |

默认退化条件为 `condition_index=12`、`snr_setting_db=1.0`、`missing_rate=0.18`。

## 当前图件入口

当前唯一量化图复现入口：

```bash
python paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py \
  --patch-preset paper-final \
  --device cpu
```

该脚本不依赖已删除的历史 W4A32/W4A8/W4A4 专用图件目录。输出目录由脚本运行时自动创建，并由 `.gitignore` 排除。

## 不进入 GitHub 的内容

- `paper_artifacts/experiments/**/candidates/**`
- `paper_artifacts/experiments/**/final/**`
- `paper_artifacts/experiments/**/shortlisted/**`
- `paper_artifacts/final_figures/*.png`
- `paper_artifacts/final_figures/*.pdf`
