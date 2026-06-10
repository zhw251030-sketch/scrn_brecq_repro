# 参考结果

本目录区分 GitHub 轻量结果参考与完整包结果资产。

## GitHub 内容

- `metrics/main_metrics_summary.csv`：论文主汇总轻量指标。
- `metrics/main_metrics_summary.json`：同一主汇总的结构化 JSON。
- `metrics/ne009_selector_summary.csv`：NE009 selector realization 与理论 peak memory 摘要。
- `summaries/result_source_map.md`：结果 metrics、JSONL 和完整包目标路径映射。
- `summaries/checkpoint_source_map.md`：checkpoint 源路径与完整包目标路径映射。
- `paper_tables/table_metric_mapping.csv`：论文表格到结果来源的映射。
- `paper_tables/paper_table_coverage.csv`：论文所有表格的覆盖类型、证据和验证策略。
- `paper_tables/paper_table_reproduction_comparison.md`：论文表格值与当前复现值的逐行 Markdown 对照。
- `paper_tables/paper_table_reproduction_comparison.csv`：同一对照的 CSV 版本，便于筛选和二次检查。

## 完整包内容

- `full_jsonl/`：论文表格需要的完整固定退化协议 `metrics.json` 和 `per_sample_metrics.jsonl`。
- `verification/`：checkpoint verification 输出。

论文 W4A8/W4A4 主表和图件使用 `activation_baseline/w4a8-original/` 与 `activation_baseline/w4a4-original/`。NE009 `w4a8-fixed` 与 `w4a4-fixed` 只作为 selector/search realization 参考结果保留。

被 `scripts/verify_paper_tables.py` 验证的 fixed-grid 表格对象，其 full JSONL 行数应为 `11950`，对应 `478` 个测试 patch 与 `25` 个固定退化条件。当前验证范围为 39 行 SNR/SSIM；逐行数值差异见 `paper_tables/paper_table_reproduction_comparison.md`。

## 验证

```bash
python scripts/verify_paper_tables.py --repo-root .
```

## 排除内容

- checkpoint。
- 完整 run 目录。
- 单样本预测 `.npy`、单 patch 结果、非论文最终图件结果。
- 重复 run、失败 run、临时 smoke/probe run。
