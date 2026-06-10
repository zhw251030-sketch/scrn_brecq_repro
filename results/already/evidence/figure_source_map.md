# 论文图件来源映射

本文档记录论文视觉图件与当前仓库脚本、完整包数据、checkpoint 和结果文件之间的关系。GitHub 保留脚本、轻量元信息以及 `results/already/figures/` 中已经生成的必要 PNG；完整包保留原论文目标图。

## 图件映射

| 论文图件 | 复现脚本 | 必要完整包资产 | 当前结论 |
| --- | --- | --- | --- |
| `fp32_example.png` | `python -m scrn_repro.cli.test_scrn --save-figure --figure-output results/new/figures/fp32_example.png` | `checkpoints/fp32/best.pth`、`data/intermediate/{clear.npy,noise_and_miss.npy}` | 可复现到与论文 PNG SHA256 一致 |
| `w4a32_visual_results.png` | `scripts/figure_reproduction/make_selected_patch_visual_recovery.py --figure-set w4a32` | FP32 checkpoint、W4A32 pre/final checkpoint、test 478 数据集、W4A32 full JSONL | 可复现 |
| `w4a8_visual_results.png` | `scripts/figure_reproduction/make_selected_patch_visual_recovery.py --figure-set w4a8` | W4A8 original pre/final checkpoint、test 478 数据集、W4A8 original full JSONL | 可复现 |
| `w4a4_visual_results.png` | `scripts/figure_reproduction/make_selected_patch_visual_recovery.py --figure-set w4a4` | W4A4 original pre/final checkpoint、test 478 数据集、W4A4 original full JSONL | 可复现 |

SCRN 网络结构图由用户单独提供，不属于本仓库实验复现链路。`empty-resolution.pdf` 和其它 PDF 图件未作为最终实验图件保留。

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
python scripts/figure_reproduction/make_selected_patch_visual_recovery.py \
  --device cpu
```

该脚本不依赖已删除的历史 W4A32/W4A8/W4A4 专用图件目录。输出固定为 `results/new/figures/` 下的三张论文 PNG。

## 输出目录

- `results/already/figures/`：整理阶段已经得到的四张复现 PNG。
- `results/new/figures/`：读者重新运行图件复现命令后的默认输出位置。
