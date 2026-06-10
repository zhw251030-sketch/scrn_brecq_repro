# 论文表格复现对照

本文档由 `scripts/export_paper_table_comparison.py` 从论文复现 JSON 导出。

## 总览

- 表格状态：`pass`
- 数据集：`paper5_energy_filtered_perpatch_absmax_478`
- 样本条件组合数：`11950`
- 固定退化条件数：`25`
- 验证行数：`39`
- 失败行数：`0`

## 生成证据

- 输入复现报告：`runs/repro_audit/test_repro/paper_reproduction/paper_reproduction_report.json`
- 复现报告生成入口：`scripts/verify_paper_reproduction.py`
- 表格验证入口：`scripts/verify_paper_tables.py`
- 论文表格来源映射：`results_reference/paper_tables/table_metric_mapping.csv`
- 论文表格覆盖清单：`results_reference/paper_tables/paper_table_coverage.csv`
- GitHub 轻量指标摘要：`results_reference/metrics/main_metrics_summary.csv` 和 `results_reference/metrics/main_metrics_summary.json`
- 完整包指标证据：`results_reference/full_jsonl/*/metrics.json`
- 完整包逐样本证据：`results_reference/full_jsonl/*/per_sample_metrics.jsonl`

## 数值对照


### `tab:fp32_baseline_results`

| 论文行 | 对象 | 类型 | 论文 SNR | 复现 SNR | 差值 | 论文 SSIM | 复现 SSIM | 差值 | 状态 | 备注 |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| FP32 | `fp32` | `final` | 17.83 | 17.83 | +0.00 | 0.9643 | 0.9644 | +0.0001 | `pass_paper_reported_note` | 论文值匹配轻量摘要中的 paper_reported 字段；raw 指标显示四舍五入口径不同 |

### `tab:w4a32_overall_results`

| 论文行 | 对象 | 类型 | 论文 SNR | 复现 SNR | 差值 | 论文 SSIM | 复现 SSIM | 差值 | 状态 | 备注 |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| FP32 | `fp32` | `final` | 17.83 | 17.83 | +0.00 | 0.9643 | 0.9644 | +0.0001 | `pass_paper_reported_note` | 论文值匹配轻量摘要中的 paper_reported 字段；raw 指标显示四舍五入口径不同 |
| W4A32 重建前 | `w4a32` | `pre` | 16.61 | 16.61 | +0.00 | 0.9355 | 0.9355 | +0.0000 | `pass` |  |
| W4A32 重建后 | `w4a32` | `final` | 17.79 | 17.79 | +0.00 | 0.9641 | 0.9641 | +0.0000 | `pass` |  |
| 重建提升 | `w4a32` | `delta` | +1.17 | +1.17 | +0.00 | +0.0287 | +0.0287 | +0.0000 | `pass` |  |

### `tab:w4a8_overall_results`

| 论文行 | 对象 | 类型 | 论文 SNR | 复现 SNR | 差值 | 论文 SSIM | 复现 SSIM | 差值 | 状态 | 备注 |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| FP32 | `fp32` | `final` | 17.83 | 17.83 | +0.00 | 0.9643 | 0.9644 | +0.0001 | `pass_paper_reported_note` | 论文值匹配轻量摘要中的 paper_reported 字段；raw 指标显示四舍五入口径不同 |
| W4A32 重建后 | `w4a32` | `final` | 17.79 | 17.79 | +0.00 | 0.9641 | 0.9641 | +0.0000 | `pass` |  |
| W4A8 重建前 | `w4a8-original` | `pre` | 17.37 | 17.37 | +0.00 | 0.9627 | 0.9627 | +0.0000 | `pass` |  |
| W4A8 重建后 | `w4a8-original` | `final` | 17.45 | 17.45 | +0.00 | 0.9629 | 0.9629 | +0.0000 | `pass` |  |
| W4A8 重建提升 | `w4a8-original` | `delta` | +0.08 | +0.08 | +0.00 | +0.0002 | +0.0002 | +0.0000 | `pass` |  |

### `tab:w4a4_overall_results`

| 论文行 | 对象 | 类型 | 论文 SNR | 复现 SNR | 差值 | 论文 SSIM | 复现 SSIM | 差值 | 状态 | 备注 |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| FP32 | `fp32` | `final` | 17.83 | 17.83 | +0.00 | 0.9643 | 0.9644 | +0.0001 | `pass_paper_reported_note` | 论文值匹配轻量摘要中的 paper_reported 字段；raw 指标显示四舍五入口径不同 |
| W4A32 重建后 | `w4a32` | `final` | 17.79 | 17.79 | +0.00 | 0.9641 | 0.9641 | +0.0000 | `pass` |  |
| W4A8 重建后 | `w4a8-original` | `final` | 17.45 | 17.45 | +0.00 | 0.9629 | 0.9629 | +0.0000 | `pass` |  |
| W4A4 重建前 | `w4a4-original` | `pre` | 11.17 | 11.17 | +0.00 | 0.9415 | 0.9415 | +0.0000 | `pass` |  |
| W4A4 重建后 | `w4a4-original` | `final` | 12.92 | 12.91 | -0.01 | 0.9396 | 0.9396 | +0.0000 | `pass_paper_reported_note` | 论文值匹配轻量摘要中的 paper_reported 字段；raw 指标显示四舍五入口径不同 |
| W4A4 重建变化 | `w4a4-original` | `delta` | +1.75 | +1.74 | -0.01 | -0.0019 | -0.0019 | +0.0000 | `pass_rounded_note` | 论文变化量等于论文表格显示的重建前/后差值 |

### `tab:quant_main_summary`

| 论文行 | 对象 | 类型 | 论文 SNR | 复现 SNR | 差值 | 论文 SSIM | 复现 SSIM | 差值 | 状态 | 备注 |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| FP32 | `fp32` | `final` | 17.83 | 17.83 | +0.00 | 0.9643 | 0.9644 | +0.0001 | `pass_paper_reported_note` | 论文值匹配轻量摘要中的 paper_reported 字段；raw 指标显示四舍五入口径不同 |
| W4A32 | `w4a32` | `final` | 17.79 | 17.79 | +0.00 | 0.9641 | 0.9641 | +0.0000 | `pass` |  |
| W4A8 | `w4a8-original` | `final` | 17.45 | 17.45 | +0.00 | 0.9629 | 0.9629 | +0.0000 | `pass` |  |
| W4A4 + 选择性A8 | `ne007a-fixed` | `final` | 17.07 | 17.07 | +0.00 | 0.9622 | 0.9622 | +0.0000 | `pass` |  |
| W4A4 | `w4a4-original` | `final` | 12.92 | 12.91 | -0.01 | 0.9396 | 0.9396 | +0.0000 | `pass_paper_reported_note` | 论文值匹配轻量摘要中的 paper_reported 字段；raw 指标显示四舍五入口径不同 |

### `tab:mixed_precision_results`

| 论文行 | 对象 | 类型 | 论文 SNR | 复现 SNR | 差值 | 论文 SSIM | 复现 SSIM | 差值 | 状态 | 备注 |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 第1、4、5阶段卷积层（g4） 重建前 | `ne006r-rerun2` | `pre` | 12.64 | 12.64 | +0.00 | 0.9331 | 0.9331 | +0.0000 | `pass` |  |
| 第1、4、5阶段卷积层（g4） 重建后 | `ne006r-rerun2` | `final` | 13.81 | 13.81 | +0.00 | 0.9451 | 0.9451 | +0.0000 | `pass` |  |
| 第1、4、5阶段卷积层 重建前 | `ne007a-original` | `pre` | 15.21 | 15.21 | +0.00 | 0.9560 | 0.9560 | +0.0000 | `pass` |  |
| 第1、4、5阶段卷积层 重建后 | `ne007a-original` | `final` | 16.13 | 16.13 | +0.00 | 0.9578 | 0.9578 | +0.0000 | `pass` |  |
| 第2、3阶段卷积层 重建前 | `ne007b-original` | `pre` | 13.00 | 13.00 | +0.00 | 0.9348 | 0.9348 | +0.0000 | `pass` |  |
| 第2、3阶段卷积层 重建后 | `ne007b-original` | `final` | 13.98 | 13.98 | +0.00 | 0.9457 | 0.9457 | +0.0000 | `pass` |  |
| 除首层外全部卷积层 重建前 | `ne007c-original` | `pre` | 15.98 | 15.98 | +0.00 | 0.9564 | 0.9564 | +0.0000 | `pass` |  |
| 除首层外全部卷积层 重建后 | `ne007c-original` | `final` | 17.02 | 17.02 | +0.00 | 0.9589 | 0.9589 | +0.0000 | `pass` |  |

### `tab:memory_constrained_results`

| 论文行 | 对象 | 类型 | 论文 SNR | 复现 SNR | 差值 | 论文 SSIM | 复现 SSIM | 差值 | 状态 | 备注 |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 低显存基线 重建前 | `ne006r-rerun2` | `pre` | 12.64 | 12.64 | +0.00 | 0.9331 | 0.9331 | +0.0000 | `pass` |  |
| 低显存基线 重建后 | `ne006r-rerun2` | `final` | 13.81 | 13.81 | +0.00 | 0.9451 | 0.9451 | +0.0000 | `pass` |  |
| 低显存约束选择性A8 重建前 | `ne006r-fixed` | `pre` | 12.96 | 12.96 | +0.00 | 0.9374 | 0.9374 | +0.0000 | `pass` |  |
| 低显存约束选择性A8 重建后 | `ne006r-fixed` | `final` | 13.87 | 13.87 | +0.00 | 0.9468 | 0.9468 | +0.0000 | `pass` |  |
| 500 MiB显存选择性A8 重建前 | `budget-500` | `pre` | 13.53 | 13.53 | +0.00 | 0.9442 | 0.9442 | +0.0000 | `pass` |  |
| 500 MiB显存选择性A8 重建后 | `budget-500` | `final` | 14.42 | 14.42 | +0.00 | 0.9507 | 0.9507 | +0.0000 | `pass` |  |
| 中显存选择性A8基线 重建前 | `ne007a-original` | `pre` | 15.21 | 15.21 | +0.00 | 0.9560 | 0.9560 | +0.0000 | `pass` |  |
| 中显存选择性A8基线 重建后 | `ne007a-original` | `final` | 16.13 | 16.13 | +0.00 | 0.9578 | 0.9578 | +0.0000 | `pass` |  |
| 中显存约束选择性A8 重建前 | `ne007a-fixed` | `pre` | 16.05 | 16.05 | +0.00 | 0.9621 | 0.9621 | +0.0000 | `pass` |  |
| 中显存约束选择性A8 重建后 | `ne007a-fixed` | `final` | 17.07 | 17.07 | +0.00 | 0.9622 | 0.9622 | +0.0000 | `pass` |  |
