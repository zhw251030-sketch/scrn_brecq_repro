# 复现结果清理审计

日期：2026-06-10

本文档记录论文复现结果清理后的保留边界。口径是：只保留论文最终图件、表格复现 Markdown 及其必要证据链；删除不进入论文最终结果的本地过程输出。

## 保留内容

### 最终图件结果

完整包保留原论文目标图；GitHub 同时保留整理阶段已生成的四张复现 PNG，方便读者直接查看当前复现输出：

- `bundles/figures/fp32_example.png`
- `bundles/figures/w4a32_visual_results.png`
- `bundles/figures/w4a8_visual_results.png`
- `bundles/figures/w4a4_visual_results.png`
- `results/already/figures/fp32_example.png`
- `results/already/figures/w4a32_visual_results.png`
- `results/already/figures/w4a8_visual_results.png`
- `results/already/figures/w4a4_visual_results.png`

### 表格复现结果

GitHub 保留：

- `results/already/tables/paper_table_reproduction_comparison.md`

该文件逐行记录论文表格值、当前复现值、差值、状态和备注。

完整包额外保留：

- `bundles/tables/paper_table_values.md`

该文件只记录原论文表格目标值，不记录当前复现值、差值或状态，用于读者快速查看论文需要复现的结果。

### 表格复现证据链

保留生成表格复现 Markdown 所需证据：

- `results/already/evidence/paper_reproduction_report.json`
- `results/already/evidence/main_metrics_summary.csv`
- `results/already/evidence/main_metrics_summary.json`
- `results/already/evidence/table_metric_mapping.csv`
- `results/already/evidence/paper_table_coverage.csv`
- `bundles/results_reference/full_jsonl/*/metrics.json`
- `bundles/results_reference/full_jsonl/*/per_sample_metrics.jsonl`
- `scripts/verify_paper_tables.py`
- `scripts/verify_paper_reproduction.py`
- `scripts/export_paper_table_comparison.py`

其中 `results/already/evidence/paper_reproduction_report.json` 是当前已通过验证报告，也是表格对照 Markdown 的直接输入。

## 结果目录重组

旧的 `paper_artifacts/`、`results_reference/` 和 `runs/` 顶层结果入口已经收敛为：

- `scripts/figure_reproduction/`：只放图件复现脚本和元数据。
- `results/already/`：保留整理阶段已经得到的复现图、表格对照和证据。
- `results/old/`：预留给整理完成后的内部复跑结果。
- `results/new/`：读者复现命令的默认输出位置。

`old/` 和 `new/` 只跟踪 README 与 `.gitkeep`；实际复现输出由 `.gitignore` 排除，避免误提交过程产物。

## 已删除候选

本次删除以下不再服务论文最终复现闭合的本地过程输出：

- Matplotlib 缓存：`runs/paper_artifacts/`、`runs/repro_audit/test_env_mplconfig/`
- 阶段性脚本覆盖验证输出：`runs/repro_audit/script_coverage/`
- FP32 单样本临时测试输出：`runs/repro_audit/test_repro/fp32_single/`
- FP32 单样本临时图件 run：`runs/repro_audit/test_repro/fp32_single_figure/`
- 小样本 grid eval 临时输出：`runs/repro_audit/test_repro/grid_eval/`
- 冗余表格验证 JSON：`runs/repro_audit/test_repro/table_metrics/`
- 本地 SCRN 单样本测试 run：`runs/scrn_repro/test/`
- 已由公开 Markdown 替代的本地表格对照副本：`results/new/tables/paper_table_reproduction_comparison.md`
- 已废弃的本地表格对照 CSV：`runs/repro_audit/test_repro/paper_reproduction/paper_table_comparison.csv`
- 已废弃的公开表格对照 CSV：`results_reference/paper_tables/paper_table_reproduction_comparison.csv`

## 完整包结构调整

后续完整包审查中进一步收缩 `bundles/`：

- 删除 `SHA256SUMS.txt`；当前完整性由表格验证、图件验证和 checkpoint verification 结果支撑。
- 删除 `data/raw_segy/`；原始 SEG-Y/SGY 体积过大，当前仓库和完整包只保留来源清单。
- 将 `checkpoints/fp32/paper5/best.pth` 调整为 `checkpoints/fp32/best.pth`。
- 将 `data/intermediate/scrn_main_test/clear.npy` 和 `noise_and_miss.npy` 调整为 `data/intermediate/clear.npy` 和 `data/intermediate/noise_and_miss.npy`。
- 删除 `scrn_brecq_repro_full/` 额外层级，完整包直接以 `bundles/` 为根目录。
- 将完整包最终图从 `results/new/figures/` 调整为 `figures/`。
- 将 W4A32 相关目录从 `w4a32-single/` 统一调整为 `w4a32/`。

## 当前结果边界

清理后，论文复现结果由三部分组成：

1. 四张最终论文图件。
2. 一个表格复现 Markdown 文件。
3. 生成该 Markdown 的数据、报告、映射和验证脚本证据链。

不再保留 PDF、单 patch 图、候选图、single-shot/full-shot 图、本地小样本临时评估和重复过程 run。
