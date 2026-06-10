# 阶段 12B 补充验收：冗余目录锚点清理

日期：2026-06-10

## 阶段定位

本阶段执行阶段 12B-1 的低风险 `.gitkeep` 清理。目标是删除已有实际 Git 跟踪文件的目录锚点，减少无意义文件数量。

本阶段只删除冗余 `.gitkeep`，不删除源码、配置、数据说明、结果摘要、测试、图件脚本或完整包资产。

## 删除文件

本轮删除 8 个文件：

| 文件 | 删除原因 |
| --- | --- |
| `configs/.gitkeep` | `configs/` 已有 `default_quant_config.json` 和 activation 配置 |
| `data/manifests/.gitkeep` | `data/manifests/` 已有 README、数据准备说明和 CSV manifest |
| `results_reference/metrics/.gitkeep` | `results_reference/metrics/` 已有主表 metrics 摘要 |
| `results_reference/paper_tables/.gitkeep` | `results_reference/paper_tables/` 已有表格映射 CSV |
| `results_reference/summaries/.gitkeep` | `results_reference/summaries/` 已有结果和 checkpoint 来源映射 |
| `paper_artifacts/scripts/.gitkeep` | `paper_artifacts/scripts/` 已有 README |
| `paper_artifacts/final_figures/.gitkeep` | `paper_artifacts/final_figures/` 已有 `FIGURE_MANIFEST.md` |
| `scripts/.gitkeep` | `scripts/` 已有 README 和 `verify_paper_tables.py` |

## 保留文件

以下 `.gitkeep` 继续保留，因为对应目录是完整包或本地资产挂载点，GitHub 中没有其它跟踪文件：

| 文件 | 保留原因 |
| --- | --- |
| `checkpoints/fp32/.gitkeep` | FP32 checkpoint 完整包挂载目录 |
| `checkpoints/quantized/.gitkeep` | 量化 checkpoint 完整包挂载目录 |
| `checkpoints/packed/.gitkeep` | packed 文件完整包挂载目录 |
| `data/raw_segy/.gitkeep` | 原始 SEG-Y 完整包挂载目录 |
| `data/full/.gitkeep` | 完整数据集挂载目录 |
| `data/intermediate/.gitkeep` | 单样本和中间数据挂载目录 |
| `results_reference/full_jsonl/.gitkeep` | 完整 JSONL 挂载目录 |
| `results_reference/verification/.gitkeep` | checkpoint verification 挂载目录 |

## 验证

执行后只读检查确认：

- 已删除文件均为阶段 12B-1 目标文件。
- 保留的 `.gitkeep` 仍为 8 个。
- 被清理的目录均仍有其它 Git 跟踪文件。
- 本轮没有修改原仓库。

## 边界

- 未删除或移动源码文件。
- 未删除或移动图件脚本。
- 未删除或移动测试文件。
- 未修改完整包大文件，未重新生成 `SHA256SUMS.txt`。
- 本阶段不影响论文图件或表格复现能力。

## 结论

阶段 12B-1 冗余 `.gitkeep` 清理已完成。公开仓库少了 8 个无功能目录锚点，同时保留了完整包挂载目录所需的 8 个 `.gitkeep`。
