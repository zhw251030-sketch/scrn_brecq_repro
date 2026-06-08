# 阶段 7B 验收报告：轻量结果摘要与来源映射

## 阶段定位

阶段 7B 负责生成 GitHub 可公开的轻量结果摘要和来源映射。本阶段不复制 checkpoint、完整 JSONL、预测 `.npy`、verification 原始文件或完整 run 目录。

## 完成内容

- 新增 `results_reference/metrics/main_metrics_summary.csv`。
- 新增 `results_reference/metrics/main_metrics_summary.json`。
- 新增 `results_reference/metrics/ne009_selector_summary.csv`。
- 新增 `results_reference/summaries/result_source_map.md`。
- 新增 `results_reference/summaries/checkpoint_source_map.md`。
- 新增 `results_reference/paper_tables/table_metric_mapping.csv`。
- 更新 `results_reference/README.md`，说明 GitHub 与完整包边界。

## 足够性判断

本阶段对 GitHub 公开参考结果已经足够：

- 主表 FP32、W4A32、W4A8、W4A4 + 选择性 A8、W4A4 均有轻量摘要。
- NE009 selector realization 的主要和补充对象均有 SNR、SSIM、理论 peak memory 和处理策略。
- 论文表格可以追踪到具体 source metrics 或资源分析 JSON。
- checkpoint 来源和完整包目标路径已有公开 source map。

本阶段仍不等于完整实验资产完成，因为完整包还没有复制真实 checkpoint、完整 JSONL、verification 和 SHA256 校验和。

## 当前不能做的事

- 不能用本阶段的 CSV/JSON 替代完整 `per_sample_metrics.jsonl`。
- 不能把 checkpoint source map 当作 checkpoint 文件本身。
- 不能把 NE008 theoretical `ideal_packed` peak memory 解释为真实 packed backend 实测显存。
- 不能直接用 `source_run_measured` 覆盖论文正文中的 `paper_reported` 口径差异。

## 后续进入条件

可以进入阶段 8。阶段 8 应整理论文图件脚本与最终图件边界。完整包大文件复制仍留到阶段 10。

## 验证记录

- `main_metrics_summary.json` 通过 `jq empty` 校验。
- 三个 CSV 分别通过列数一致性检查。
- 未发现超过 5 MB 的待发布文件。
- 未发现实际 `.pth`、`.jsonl`、`.npy`、SEG-Y 或 NumPy 数据集进入新仓库。
- 源仓库状态检查无输出，源仓库未被修改。

