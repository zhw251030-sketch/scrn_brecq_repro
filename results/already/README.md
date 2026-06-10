# results/already 目录说明

本目录保存整理过程中已经得到的复现结果。

## 子目录作用

| 路径 | 作用 |
| --- | --- |
| `figures/` | 保存当前已经生成的四张论文复现图。 |
| `tables/` | 保存当前已经导出的论文表格复现 Markdown 对照。 |
| `evidence/` | 保存当前表格复现的验证报告和评估 manifest；本地可包含完整 `full_jsonl/` 证据。 |

## 文件作用

| 文件 | 作用 |
| --- | --- |
| `README.md` | 说明本目录结构。 |
| `figures/fp32_example.png` | FP32 单样本重建复现图。 |
| `figures/w4a32_visual_results.png` | W4A32 selected-patch 视觉复现图。 |
| `figures/w4a8_visual_results.png` | W4A8 original selected-patch 视觉复现图。 |
| `figures/w4a4_visual_results.png` | W4A4 original selected-patch 视觉复现图。 |
| `tables/paper_table_reproduction_comparison.md` | 论文表格值与当前复现值的可读对照。 |
| `evidence/paper_table_reproduction_report.json` | 表格复现验证报告。 |
| `evidence/table_reproduction_manifest.json` | 本次表格指标重新评估的 manifest。 |
