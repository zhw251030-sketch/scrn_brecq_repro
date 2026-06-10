# 论文复现映射

本文档记录论文中的表格、图件和实验对象在当前复现仓库中的对应源码、配置和资产。

## 数据与模型设置

| 论文内容 | GitHub 内容 | 完整包内容 |
| --- | --- | --- |
| 数据集划分 | `data/manifests/final_dataset_summary.csv` | train 10750、cali 1024、test 478 数据集 |
| 原始数据来源 | `data/manifests/raw_segy_sources.csv` | 当前完整包不打包原始 SEG-Y/SGY；从源重建时按清单另行准备 |
| SCRN 模型结构 | `scrn_repro/model/scrn.py` | FP32 `best.pth` |
| FP32 训练入口 | `scrn_repro/cli/train_scrn.py` | FP32 checkpoint 与训练产物 |
| 固定退化测试协议 | `scrn_repro/data/degradation.py`、`evaluate_*_grid.py` | 完整 JSONL 和 metrics |

## 论文表格映射

| 论文对象 | 仓库对象 | 指标来源 |
| --- | --- | --- |
| FP32 基准 | `fp32` | `results_reference/full_jsonl/fp32/` |
| W4A32 权重量化 | `w4a32-single` | `results_reference/full_jsonl/w4a32-single/` |
| W4A8 原始激活量化 | `activation_baseline/w4a8-original` | `results_reference/full_jsonl/activation_baseline/w4a8-original/` |
| W4A4 原始激活量化 | `activation_baseline/w4a4-original` | `results_reference/full_jsonl/activation_baseline/w4a4-original/` |
| A4-G4 低显存参考 | `activation_granularity/ne006r-rerun2`、`ne009/ne006r-fixed` | 完整包 JSONL 与 `ne009_selector_summary.csv` |
| 人工 mixed precision | `mixed_precision/ne007a-original`、`ne007b-original`、`ne007c-original` | 完整包 JSONL |
| 显存约束搜索 | `activation_granularity/ne006r-rerun2`、`ne009/ne006r-fixed`、`ne009/budget-500`、`mixed_precision/ne007a-original`、`ne009/ne007a-fixed` | `ne009_selector_summary.csv` 与完整包 JSONL |
| 论文主汇总 | FP32、W4A32、W4A8 original、W4A4 original、NE007A fixed | `results_reference/metrics/main_metrics_summary.csv` |

论文表格分为三类：

- 说明性表格：符号、SCRN 可量化模块等，由论文正文和源码结构支撑，不需要数值复现。
- 配置/数据表格：数据划分、模型参数、训练和量化参数，由 `data/manifests/`、`configs/` 和源码入口支撑。
- 实验结果表格：固定退化质量指标、资源估计、诊断和 mixed precision 结果，由 `results_reference/` 和完整包资产支撑。

所有表格的覆盖类型、证据来源和验证策略见 `results_reference/paper_tables/paper_table_coverage.csv`。需要 SNR/SSIM 数值验证的表格到指标字段的具体映射见 `results_reference/paper_tables/table_metric_mapping.csv`。当前验证脚本覆盖 39 行固定退化 SNR/SSIM。

## 论文图件映射

| 论文图件 | 复现入口 | 完整包最终图 |
| --- | --- | --- |
| `fp32_example.png` | `python -m scrn_repro.cli.test_scrn --save-figure --figure-output paper_artifacts/final_figures/fp32_example.png` | `paper_artifacts/final_figures/fp32_example.png` |
| `w4a32_visual_results.png` | `make_selected_patch_visual_recovery.py --figure-set w4a32` | `paper_artifacts/final_figures/w4a32_visual_results.png` |
| `w4a8_visual_results.png` | `make_selected_patch_visual_recovery.py --figure-set w4a8` | `paper_artifacts/final_figures/w4a8_visual_results.png` |
| `w4a4_visual_results.png` | `make_selected_patch_visual_recovery.py --figure-set w4a4` | `paper_artifacts/final_figures/w4a4_visual_results.png` |

量化图件使用 selected-patch 测试集样本：

- W4A32：`test_000376.npy`、`test_000388.npy`、`test_000397.npy`
- W4A8 original：`test_000320.npy`、`test_000344.npy`、`test_000359.npy`
- W4A4 original：`test_000376.npy`、`test_000388.npy`、`test_000397.npy`

## 重要口径

- 论文 W4A8/W4A4 主实验是原始统一激活量化结果。
- `w4a8-fixed` 和 `w4a4-fixed` 是 NE009 selector/search realization 后的方案。
- `w4a4-fixed` 不是纯 W4A4；它是在 W4A4 峰值显存约束下加入局部 A8 的 mixed precision 结果。
- NE006r 不是普通 W4A4；它是 A4-G4 低显存参考。
- 峰值显存表使用 NE008/NE008H theoretical ideal packed protocol-v1 估计，不是真实 PyTorch fake-quant 显存。

## 验证入口

```bash
python scripts/verify_paper_tables.py --repo-root .

python scripts/verify_paper_reproduction.py \
  --repo-root . \
  --require-paper-reference \
  --require-generated-figures
```
