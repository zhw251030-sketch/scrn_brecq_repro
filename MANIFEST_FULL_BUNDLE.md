# 完整离线包清单

本文档记录完整离线包应比 GitHub 仓库额外包含的内容。完整包目标是支持不联网复现论文表格、最终实验图件和关键模型验证。

## 完整包原则

- 完整包包含论文复现所需的大文件资产：最终数据集、checkpoint、完整 JSONL、verification 输出和最终图件。
- 完整包不包含重复 run、失败 run、临时 probe/smoke run、缓存或与论文图表无关的历史开发产物。
- 完整包也按论文复现目标整理，不作为原始仓库备份；结果资产只保留论文表格需要的固定退化全测试集 JSONL 和最终图件需要的 PNG。
- 完整包额外提供原论文表格目标值 Markdown，作为读者查看“需要复现什么”的阅读入口；该文件不记录本次复现值。
- GitHub 中的源码、配置、README、测试和说明文件应随完整包一起保留。
- 原始 SEG-Y/SGY 体积过大，当前完整包不直接包含；仅在 GitHub 的 `data/manifests/raw_segy_sources.csv` 中保留来源清单。

## 完整包根目录

默认完整包根目录为：

```text
bundles/
```

该目录受 `.gitignore` 保护，不进入 GitHub。

## 数据资产

完整包应包含：

- `data/full/scrn_paper5_energy_filtered_perpatch_absmax_train_10750/`
- `data/full/scrn_paper5_energy_filtered_perpatch_absmax_cali_1024_stratified/`
- `data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478/`
- `data/intermediate/clear.npy`
- `data/intermediate/noise_and_miss.npy`

可选保留的中间数据：

- `data/intermediate/scrn_paper5_energy_filtered_train_10750/`
- `data/intermediate/scrn_paper5_energy_filtered_cali_1024_stratified/`
- `data/intermediate/scrn_paper5_energy_filtered_test_478/`

数据生成说明随 GitHub 保留在 `data/manifests/`。

## Checkpoint 资产

完整包应包含论文表格、图件和模型验证需要的 checkpoint：

| 目标目录 | 内容 |
| --- | --- |
| `checkpoints/fp32/best.pth` | FP32 `best.pth` |
| `checkpoints/quantized/w4a32/` | W4A32 pre-recon、weight-recon、final |
| `checkpoints/quantized/activation_baseline/w4a8-original/` | 论文原始 W4A8 pre-act-recon 和 final |
| `checkpoints/quantized/activation_baseline/w4a4-original/` | 论文原始 W4A4 pre-act-recon 和 final |
| `checkpoints/quantized/activation_granularity/ne006r-rerun2/` | 原始 A4-G4 低显存参考 |
| `checkpoints/quantized/mixed_precision/ne007a-original/` | 人工 mixed precision NE007a |
| `checkpoints/quantized/mixed_precision/ne007b-original/` | 人工 mixed precision NE007b |
| `checkpoints/quantized/mixed_precision/ne007c-original/` | 人工 mixed precision NE007c |
| `checkpoints/quantized/ne009/w4a4-fixed/` | NE009 selector realization W4A4-fixed |
| `checkpoints/quantized/ne009/w4a8-fixed/` | NE009 selector realization W4A8-fixed |
| `checkpoints/quantized/ne009/ne006r-fixed/` | NE009 低显存参考 |
| `checkpoints/quantized/ne009/budget-500/` | NE009 500 MiB 预算方案 |
| `checkpoints/quantized/ne009/ne007a-fixed/` | 论文 W4A4 + 选择性 A8 主方案 |
| `checkpoints/packed/w4a32/` | W4A32 packed 部署格式 |
| `checkpoints/packed/w4a8/` | W4A8 packed 部署格式 |
| `checkpoints/packed/w4a4/` | W4A4 packed 部署格式 |

其它 NE009 历史候选 checkpoint 不进入当前完整包；GitHub 也不保留对应配置。

论文主实验中的 `W4A8` 和 `W4A4` 指原始统一激活量化配置；`w4a8-fixed` 和 `w4a4-fixed` 是 NE009 selector/search realization 结果，不能混写。

## 完整结果资产

完整包应包含：

- `bundles/results_reference/full_jsonl/fp32/`
- `bundles/results_reference/full_jsonl/w4a32/`
- `bundles/results_reference/full_jsonl/activation_baseline/w4a8-original/`
- `bundles/results_reference/full_jsonl/activation_baseline/w4a4-original/`
- `bundles/results_reference/full_jsonl/activation_granularity/ne006r-rerun2/`
- `bundles/results_reference/full_jsonl/mixed_precision/ne007a-original/`
- `bundles/results_reference/full_jsonl/mixed_precision/ne007b-original/`
- `bundles/results_reference/full_jsonl/mixed_precision/ne007c-original/`
- `bundles/results_reference/full_jsonl/ne009/`
- `bundles/results_reference/verification/`
- `bundles/results_reference/resource_analysis/ne008/`

表格验证要求主表对象的 `per_sample_metrics.jsonl` 行数为 `478 x 25 = 11950`。GitHub 只保留轻量 CSV/JSON 摘要和 source map。

## 原论文表格目标值

完整包应包含：

- `tables/paper_table_values.md`

该文件只记录原论文中需要复现的表格目标值，包括表格 ID、论文行、对象、类型、论文 SNR 和论文 SSIM；不记录本次复现值、差值或验证状态。复现对照由 GitHub 中的 `results/already/tables/paper_table_reproduction_comparison.md` 提供。

## 最终图件

完整包应包含四张最终实验图：

- `figures/fp32_example.png`
- `figures/w4a32_visual_results.png`
- `figures/w4a8_visual_results.png`
- `figures/w4a4_visual_results.png`

当前最终图件 SHA256：

| 图件 | SHA256 |
| --- | --- |
| `fp32_example.png` | `7d58f8377b0abf43d7d0a51212f24daf44326f1b020ae5713c10703fa864d4f9` |
| `w4a32_visual_results.png` | `4b6d5b354bae68199ed9ce34a1018e64307ff91b6b8b3b9d9d821dc88748abb5` |
| `w4a8_visual_results.png` | `8f9c8a655d4a7f7a5f67c02dbd67c1b740ba5b289d414e03b04b53179f19b23e` |
| `w4a4_visual_results.png` | `87173289a9b49f2f1077203c1926458d84a1dacf5fac44cfcd05616269bf56b7` |

其中三张量化图均为论文使用的 selected-patch 三样本合成 PNG。模型结构图由论文材料单独管理；未用于论文实验复现的候选图、单 patch 图、PDF 和历史 atlas 图不进入当前完整包。

## 论文复现验证

完整包内应能运行：

```bash
python scripts/verify_paper_tables.py --repo-root .
```

完整图表闭合验证：

```bash
python scripts/verify_paper_reproduction.py \
  --repo-root . \
  --require-paper-reference \
  --require-generated-figures
```

其中 `--require-paper-reference` 需要本地 `paper/figures/` 参考图；`--require-generated-figures` 需要先用仓库脚本生成对应图件输出。

## 明确排除

- 原始 SEG-Y/SGY。
- `SHA256SUMS.txt`。
- 重复 run。
- 失败 run。
- 临时 smoke/probe run。
- `__pycache__/`、`.pytest_cache/`、conda 环境目录、pip 缓存。
- 非论文最终图件目录中的候选图。
- 单 patch 图、PDF 图件、历史 atlas 图和其它未进入论文最终结果的视觉中间产物。
- 与论文表格、最终图件、checkpoint 验证无关的历史开发日志。
