# scripts 目录说明

本目录保存论文复现所需的独立脚本和图件脚本配置。脚本运行结果应写入 `results/`，本目录不保存模型、数据或输出结果。

## 子目录作用

| 路径 | 作用 |
| --- | --- |
| `figure_reproduction/` | 保存三张量化 selected-patch 图件的生成脚本和元数据。 |

## 文件作用

| 文件 | 作用 |
| --- | --- |
| `README.md` | 说明脚本目录结构和各脚本作用。 |
| `reproduce_paper_table_metrics.py` | 使用完整包中的模型和测试集重新生成论文表格固定退化评估数据。 |
| `verify_paper_tables.py` | 验证表格评估数据是否覆盖论文表格行，并检查 SNR/SSIM 数值。 |
| `export_paper_table_comparison.py` | 将表格验证 JSON 导出为 Markdown 对照表。 |
| `verify_paper_reproduction.py` | 汇总检查论文表格和四张最终图件。 |
| `figure_reproduction/experiment_info.json` | 记录量化图件使用的 patch、模型、输入数据和输出文件名。 |
| `figure_reproduction/make_selected_patch_visual_recovery.py` | 生成 W4A32、W4A8 original、W4A4 original 三张 selected-patch 视觉复现图。 |
