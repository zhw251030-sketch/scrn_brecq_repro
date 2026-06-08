# 阶段 7A 验收报告：模型检查点与结果候选审计

## 阶段定位

阶段 7A 是模型检查点与结果整理前的只读审计阶段。本阶段不复制模型检查点、完整 JSONL、预测 `.npy`、历史 run 或图件，只确认哪些文件是阶段 7B 与阶段 10 的候选。

## 完成内容

- 新增 `docs/CHECKPOINT_RESULT_AUDIT.md`。
- 审计 FP32、W4A32、W4A8、W4A4、NE006R、NE007、budget selector 与 NE008 memory 相关结果。
- 建立主表结果、source metrics、JSONL、checkpoint、verification 和 resource summary 候选。
- 明确 GitHub、完整包和排除项边界。
- 明确论文表格数值与源 run 结果之间的口径差异。

## 足够性判断

本阶段对“下一步该搬哪些结果和 checkpoint”已经足够：

- GitHub 层面：后续只需要生成轻量主表摘要和 source map，不应复制 checkpoint 或 JSONL。
- 完整包层面：已明确 FP32、W4A32、W4A8、W4A4、NE006R、budget-500、NE007A 等必要 checkpoint 候选。
- 资源表层面：已明确 NE008 理论 packed memory 与 fake-quant profiling 的口径边界。

本阶段还不等于阶段 7 全部完成，因为尚未生成 `results_reference/metrics/` 下的公开摘要，也未复制完整包大文件。

## 当前不能做的事

- 不能直接把 `.pth`、`.jsonl`、`.npy` 或完整 `runs/` 目录放入 GitHub。
- 不能把 `smoke` run、失败 run、临时 probe run 当作论文复现资产。
- 不能直接用 NE009 最高结果替换论文表格报告值。
- 不能宣称 NE008 理论 packed memory 是真实 packed backend 实测显存。

## 后续进入条件

可以进入阶段 7B。阶段 7B 应只生成或迁移轻量结果文件：

- `results_reference/metrics/main_metrics_summary.csv`
- `results_reference/metrics/main_metrics_summary.json`
- `results_reference/metrics/ne009_selector_summary.csv`
- `results_reference/summaries/result_source_map.md`
- `results_reference/summaries/checkpoint_source_map.md`
- `results_reference/paper_tables/table_metric_mapping.csv`

完整包大文件复制仍留到阶段 10。

## 验证记录

- 本阶段只修改新仓库文档和清单。
- 未复制 `.pth`、`.jsonl`、`.npy`、SEG-Y 或 NumPy 数据集。
- 源仓库状态检查无输出，源仓库未被修改。

