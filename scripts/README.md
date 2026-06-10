# 辅助脚本

本目录放置仓库级复现验证脚本。

## `verify_paper_tables.py`

用途：

- 读取 `results/already/evidence/main_metrics_summary.csv`。
- 读取完整包中的 `bundles/results_reference/full_jsonl/*/metrics.json`。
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
  --output-json results/new/evidence/paper_table_metrics_report.json
```

输出到 `results/new/evidence/` 的报告属于读者本次复现证据。

## `export_paper_table_comparison.py`

用途：

- 读取 `verify_paper_reproduction.py` 或 `verify_paper_tables.py` 生成的 JSON 报告。
- 导出 Markdown 对照表，逐行列出论文 SNR/SSIM、复现 SNR/SSIM、差值、状态和备注。
- 在 Markdown 中记录生成证据，包括输入复现报告、验证脚本、表格映射、轻量摘要和完整包 JSONL。
- 用于人工检查论文表格是否真正复现，而不是只看 `pass/fail`。

命令：

```bash
python scripts/export_paper_table_comparison.py \
  --input-json results/new/evidence/paper_reproduction_report.json \
  --output-md results/new/tables/paper_table_reproduction_comparison.md
```

输出到 `results/new/tables/` 的对照表属于读者本次复现结果；仓库同时保留一份轻量公开参考：

- `results/already/tables/paper_table_reproduction_comparison.md`

## `verify_paper_reproduction.py`

用途：

- 调用 `verify_paper_tables.py` 验证论文表格指标。
- 检查完整包 `bundles/figures/` 中四张最终实验图件的 SHA256。
- 可选检查本地 `paper/figures/` 论文参考图和已生成图件输出。
- 用于确认当前仓库与完整包是否能复现论文图表结果。

完整闭合验证命令：

```bash
python scripts/verify_paper_reproduction.py \
  --repo-root . \
  --require-paper-reference \
  --require-generated-figures \
  --output-json results/new/evidence/paper_reproduction_report.json
```

输出到 `results/new/evidence/` 的报告属于读者本次复现证据。
