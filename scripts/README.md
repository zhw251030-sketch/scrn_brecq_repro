# 辅助脚本

本目录放置仓库级复现验证脚本。

## `verify_paper_tables.py`

用途：

- 读取 `results_reference/metrics/main_metrics_summary.csv`。
- 读取完整包中的 `results_reference/full_jsonl/*/metrics.json`。
- 检查对应 `per_sample_metrics.jsonl` 行数是否为 `11950`。
- 验证论文固定退化质量指标表、人工 mixed precision 表、显存约束搜索表和主汇总表中的 SNR/SSIM 是否与当前复现结果一致。

命令：

```bash
python scripts/verify_paper_tables.py --repo-root .
```

可选输出 JSON：

```bash
python scripts/verify_paper_tables.py \
  --repo-root . \
  --output-json runs/repro_audit/test_repro/table_metrics/paper_table_metrics_report.json
```

输出到 `runs/` 的报告属于本地验证产物，不进入 GitHub。

## `verify_paper_reproduction.py`

用途：

- 调用 `verify_paper_tables.py` 验证论文表格指标。
- 检查完整包 `paper_artifacts/final_figures/` 中四张最终实验图件的 SHA256。
- 可选检查本地 `paper/figures/` 论文参考图和已生成图件输出。
- 用于确认当前仓库与完整包是否能复现论文图表结果。

完整闭合验证命令：

```bash
python scripts/verify_paper_reproduction.py \
  --repo-root . \
  --require-paper-reference \
  --require-generated-figures \
  --output-json runs/repro_audit/test_repro/paper_reproduction/paper_reproduction_report.json
```

输出到 `runs/` 的报告属于本地验证产物，不进入 GitHub。
