# 阶段 11K 论文表格质量指标验证验收

日期：2026-06-10

## 阶段定位

本阶段补齐论文表格复现的程序化验证入口。目标不是重新运行全量 fixed-grid eval，而是检查当前 GitHub 轻量摘要、完整包 `metrics.json` 和完整包 `per_sample_metrics.jsonl` 是否足以证明论文固定退化质量指标表与主汇总表可以复现。

本阶段不训练、不量化、不重建，不生成新的模型或图件。

## 新增脚本

- `scripts/verify_paper_tables.py`

该脚本读取：

- `results_reference/metrics/main_metrics_summary.csv`
- `bundles/scrn_brecq_repro_full/results_reference/full_jsonl/*/metrics.json`
- 对应 `per_sample_metrics.jsonl`

验证内容：

- 5 个主对象均为 `sample_count=11950`、`condition_count=25`。
- 5 个 `per_sample_metrics.jsonl` 行数均为 11950。
- 轻量摘要的 pre/final 指标与完整包 `metrics.json` 的 `groups.overall[0]` 一致。
- 论文固定退化质量表和主汇总表中的 21 行 SNR/SSIM 指标与当前结果对齐。

## 运行命令

```bash
PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B \
  scripts/verify_paper_tables.py \
  --repo-root . \
  --output-json runs/repro_audit/test_repro/table_metrics/paper_table_metrics_report.json
```

输出报告位于 `runs/`，受 `.gitignore` 保护，不进入 GitHub。

## 结果摘要

```text
status pass
dataset paper5_energy_filtered_perpatch_absmax_478
sample_count 11950
condition_count 25
metric_objects fp32,w4a32,w4a8-original,w4a4-original,ne007a-fixed
rows 21
statuses {'pass_paper_reported_note': 7, 'pass': 13, 'pass_rounded_note': 1}
```

带说明通过的行：

| 行 | 状态 | 说明 |
| --- | --- | --- |
| FP32 相关行 | `pass_paper_reported_note` | 论文使用 `paper_reported=0.9643`；raw fixed-grid SSIM 普通四舍五入为 `0.9644` |
| W4A4 重建后 | `pass_paper_reported_note` | 论文使用 `paper_reported=12.92`；raw SNR 普通四舍五入为 `12.91` |
| W4A4 重建变化 | `pass_rounded_note` | 论文变化量等于论文显示的重建前/后数值差分 |

这些行不是失败；脚本会显式标记显示口径，避免把人工报告值和 raw metric 四舍五入混为同一类。

## 测试

先写失败测试，再实现脚本：

```bash
PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B -m unittest tests.test_verify_paper_tables -v
```

结果：

```text
Ran 2 tests in 0.072s
OK
```

完整测试集合：

```bash
PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B -m unittest discover -s tests -v
```

阶段 11K 新增 2 个测试后，完整测试集合为 104 个测试通过。

## 边界

- 本阶段未修改原仓库。
- 本阶段未运行训练、量化、重建或全量 fixed-grid eval。
- 本阶段未修改完整包大文件，未重新生成 `SHA256SUMS.txt`。
- `runs/repro_audit/test_repro/table_metrics/paper_table_metrics_report.json` 是本地审计输出，不进入 GitHub，也未纳入完整包 SHA256。

## 结论

阶段 11K 已完成论文固定退化质量指标表格的程序化验证。当前仓库加完整包资产能够证明论文主质量表和主汇总表的 SNR/SSIM 结果来自 478 个 test patch 乘以 25 个退化条件的完整固定协议。
