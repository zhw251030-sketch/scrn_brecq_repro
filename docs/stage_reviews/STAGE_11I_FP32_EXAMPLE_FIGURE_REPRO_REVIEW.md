# 阶段 11I FP32 示例图件复现验收

日期：2026-06-10

## 阶段定位

本阶段闭合最终论文 `fp32_example.png` 的来源和复现链路。

本阶段不训练、不量化、不重建，不把新生成 `comparison.png`、`prediction.npy`、metrics 或 summary 纳入 GitHub 或完整包。

## 来源确认

最终论文 `fp32_example.png` 与原仓库以下文件 SHA256 一致：

```text
SCRN_BRECQ_app/scrn_repro/runs/test/20260525_151109_paper5_energy_filtered_perpatch_absmax_10750_ddp3_seed20260425_nodecay_lr1e-3_best_eval_symmetric_axes_v4/comparison.png
```

原仓库 run 配置：

- checkpoint：`SCRN_BRECQ_app/scrn_repro/runs/train/20260508_194718_paper5_energy_filtered_perpatch_absmax_10750_ddp3_seed20260425_nodecay_lr1e-3/checkpoints/best.pth`
- clean：`SCRN-main/test_data/clear.npy`
- input：`SCRN-main/test_data/noise_and_miss.npy`
- device：CPU
- save figure：true

## 新仓库复现命令

```bash
MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 \
conda run -n test python -B -m scrn_repro.cli.test_scrn \
  --checkpoint bundles/scrn_brecq_repro_full/checkpoints/fp32/paper5/best.pth \
  --clean-path bundles/scrn_brecq_repro_full/data/intermediate/scrn_main_test/clear.npy \
  --input-path bundles/scrn_brecq_repro_full/data/intermediate/scrn_main_test/noise_and_miss.npy \
  --run-root runs/repro_audit/test_repro/fp32_single_figure \
  --run-name fp32_paper5_default_sample_figure_cpu \
  --device cpu \
  --save-figure
```

命令输出：

```text
before_snr=3.9693 after_snr=13.8807 before_ssim=0.6053 after_ssim=0.9324 seconds=0.1387
```

## 复现结果

输出目录：

```text
runs/repro_audit/test_repro/fp32_single_figure/20260610_041339_fp32_paper5_default_sample_figure_cpu/
```

输出文件：

| 文件 | 大小 |
| --- | ---: |
| `comparison.png` | 276613 |
| `metrics.json` | 195 |
| `prediction.npy` | 65664 |
| `summary.md` | 617 |

指标：

| before_snr_db | after_snr_db | before_ssim | after_ssim |
| ---: | ---: | ---: | ---: |
| 3.969324 | 13.880677 | 0.605276 | 0.932394 |

SHA256 对照：

| 对象 | 结果 |
| --- | --- |
| 新生成 `comparison.png` vs `paper/figures/fp32_example.png` | 一致 |
| 新生成 `comparison.png` vs 完整包 `paper_artifacts/final_figures/fp32_example.png` | 一致 |

## 边界

- 本阶段只覆盖 FP32 单样本示例图，不替代论文主表 FP32 full JSONL/metrics。
- `runs/repro_audit/test_repro/fp32_single_figure/` 受 `.gitignore` 保护，不进入 GitHub。
- 本阶段未修改完整包大文件，未重新生成 `SHA256SUMS.txt`。

## 结论

阶段 11I 已完成 `fp32_example.png` 的来源确认和新仓库复现验证。当前新仓库可使用完整包 FP32 checkpoint、默认 clean/degraded 输入和 `scrn_repro.cli.test_scrn --save-figure` 复现最终论文 FP32 示例图到 SHA256 一致。
