# already

本目录保存整理过程中已经得到的复现结果，作为当前仓库审查阶段的可读对照。

| 子目录 | 内容 |
| --- | --- |
| `figures/` | 已生成的四张论文复现图。 |
| `tables/` | 已导出的论文表格复现 Markdown 对照。 |
| `evidence/` | 本次重新生成的完整表格评估 JSONL、表格验证报告和评估 manifest。 |

当前表格数据不是从原始完整包直接复制，而是由 `scripts/reproduce_paper_table_metrics.py` 使用 `bundles/checkpoints/` 和 `bundles/data/full/...test_478/` 重新评估生成。
