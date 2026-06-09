# 阶段 11G 第二批结果资产对照验收

日期：2026-06-10

## 阶段定位

本阶段不重新推理、不训练、不量化、不生成图件，只读取 GitHub 轻量摘要和完整包 full JSONL/metrics，确认论文主表对象的结果来源是否闭合。

## 检查对象

本轮检查 `results_reference/metrics/main_metrics_summary.json` 中的 5 个主表对象：

- `fp32`
- `w4a32`
- `w4a8-original`
- `ne007a-fixed`
- `w4a4-original`

## 检查内容

- GitHub 轻量 JSON 摘要与完整包 `metrics.json` 的 final SNR/SSIM 是否一致。
- 量化对象的 pre SNR/SSIM 是否一致。
- `sample_count` 是否为 11950。
- `condition_count` 是否为 25。
- 完整包 `per_sample_metrics.jsonl` 行数是否为 11950。
- GitHub 轻量 CSV 摘要与 JSON 摘要是否一致。

## 对照结果

| object_id | full metrics | JSONL 行数 | sample_count | condition_count | final_snr_db_mean | final_ssim_mean | 结论 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `fp32` | `results_reference/full_jsonl/fp32/metrics.json` | 11950 | 11950 | 25 | 17.834603923155 | 0.964373455953 | 通过 |
| `w4a32` | `results_reference/full_jsonl/w4a32-single/metrics.json` | 11950 | 11950 | 25 | 17.785581718901 | 0.964137083526 | 通过 |
| `w4a8-original` | `results_reference/full_jsonl/activation_baseline/w4a8-original/metrics.json` | 11950 | 11950 | 25 | 17.449507172027 | 0.962868417905 | 通过 |
| `ne007a-fixed` | `results_reference/full_jsonl/ne009/ne007a-fixed/metrics.json` | 11950 | 11950 | 25 | 17.069269460288 | 0.962187948814 | 通过 |
| `w4a4-original` | `results_reference/full_jsonl/activation_baseline/w4a4-original/metrics.json` | 11950 | 11950 | 25 | 12.914963390392 | 0.939563063795 | 通过 |

CSV/JSON 轻量摘要对照结果：

- `main_metrics_summary.json`：5 行。
- `main_metrics_summary.csv`：5 行。
- pre/final SNR、pre/final SSIM、sample_count、condition_count 一致。

## 边界

- 本轮不生成新的 `.jsonl`、PNG/PDF、checkpoint 或数据文件。
- 本轮不修改完整包大文件，不重新生成 `SHA256SUMS.txt`。
- 本轮不替代后续 FP32 fixed-grid eval 或图件脚本实跑；FP32 单样本测试复现已在第三批完成。

## 结论

阶段 11G 第二批结果资产对照已完成。GitHub 轻量摘要、完整包 full metrics 和完整 JSONL 行数之间闭合；论文主表 5 个对象的测试结果来源可追踪。

下一步应进入图件脚本 staging/根目录模式验证，或继续处理 FP32 fixed-grid eval 入口。
