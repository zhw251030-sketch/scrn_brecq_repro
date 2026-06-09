# 参考结果

本目录用于区分 GitHub 轻量结果参考与完整包结果产物。GitHub 只保留小型 CSV、JSON 和来源映射，不保留模型检查点、完整 JSONL、预测 `.npy` 或完整 run 目录。

## 当前 GitHub 内容

- `metrics/main_metrics_summary.csv`：论文主汇总的轻量指标摘要。
- `metrics/main_metrics_summary.json`：同一主汇总的结构化 JSON。
- `metrics/ne009_selector_summary.csv`：NE009 selector realization 与理论 peak memory 摘要。
- `summaries/result_source_map.md`：结果 metrics、JSONL 和完整包目标路径映射。
- `summaries/checkpoint_source_map.md`：checkpoint 源路径与完整包目标路径映射。
- `paper_tables/table_metric_mapping.csv`：论文表格到结果来源的映射。

## 完整包专属区域

- `full_jsonl/`：必要的完整 JSONL 日志。
- `verification/`：模型检查点验证输出。
- 完整包还应在 `checkpoints/` 中保留必要 FP32 与量化 checkpoint。

论文 W4A8/W4A4 主表和图件使用 `full_jsonl/activation_baseline/w4a8-original/` 与 `full_jsonl/activation_baseline/w4a4-original/`。NE009 `w4a8-fixed` 与 `w4a4-fixed` 只作为 selector/search realization 参考结果保留。

## 排除内容

- 重复运行记录。
- 失败运行记录。
- 冒烟测试运行记录。
- 单样本预测 `.npy`。
- 缓存和整段历史 `runs/` 目录。
