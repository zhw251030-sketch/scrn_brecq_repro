# 阶段 11G 第三批 FP32 单样本测试复现验收

日期：2026-06-10

## 阶段定位

本阶段使用完整包已有 FP32 `paper5` checkpoint 和默认单样本输入，验证 FP32 单模型测试入口是否可在新仓库中独立运行。

本阶段不训练 SCRN，不运行 FP32 全量 fixed-grid eval，不生成论文主表，也不生成论文图件。

## 运行命令

```bash
MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 \
conda run -n test python -B -m scrn_repro.cli.test_scrn \
  --checkpoint bundles/scrn_brecq_repro_full/checkpoints/fp32/paper5/best.pth \
  --clean-path bundles/scrn_brecq_repro_full/data/intermediate/scrn_main_test/clear.npy \
  --input-path bundles/scrn_brecq_repro_full/data/intermediate/scrn_main_test/noise_and_miss.npy \
  --run-root runs/repro_audit/test_repro/fp32_single \
  --run-name fp32_paper5_default_sample_cpu \
  --device cpu
```

## 运行结果

输出目录：

```text
runs/repro_audit/test_repro/fp32_single/20260610_024936_fp32_paper5_default_sample_cpu/
```

输出文件：

- `config.json`
- `metrics.json`
- `prediction.npy`
- `summary.md`

指标：

| 指标 | 数值 |
| --- | --- |
| `before_snr_db` | 3.969324 |
| `after_snr_db` | 13.880677 |
| `before_ssim` | 0.605276 |
| `after_ssim` | 0.932394 |
| `inference_seconds` | 0.107889 |

命令输出摘要：

```text
before_snr=3.9693 after_snr=13.8807 before_ssim=0.6053 after_ssim=0.9324 seconds=0.1079
```

## 边界

- 本阶段只验证 FP32 单 checkpoint 默认样本测试链路，不替代论文主表的 478 样本、25 条退化条件 fixed-grid eval。
- 本阶段输出位于 `runs/` 下，受 `.gitignore` 保护，不进入 GitHub，也未纳入完整包 `SHA256SUMS.txt`。
- `prediction.npy` 是本地审计产物，不属于公开仓库或当前完整包资产。
- `scrn_repro.cli.evaluate_scrn_multi` 仍未实跑；其 preset 路径与当前完整包主线路径不完全一致，后续如需 fixed-grid FP32 小样本 eval，应先补显式参数或建立正式完整包根目录模式。

## 结论

阶段 11G 第三批 FP32 单样本测试复现已完成。新仓库可直接使用完整包 FP32 checkpoint、默认 clean/degraded 输入和 `scrn_repro.cli.test_scrn` 生成单样本指标与预测结果。

下一步可进入图件脚本最小复现验证，重点检查图件脚本在完整包根目录模式或 ignored 资产挂载模式下是否能生成候选图。
