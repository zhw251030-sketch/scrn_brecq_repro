# 完整包复现报告

本文档面向完整离线包，说明除 GitHub 源码外还需要哪些大文件资产，以及如何用这些资产复现论文结果。

## 完整包目录

完整包根目录推荐为：

```text
bundles/scrn_brecq_repro_full/
```

完整包应包含：

```text
data/raw_segy/
data/intermediate/
data/full/
checkpoints/fp32/
checkpoints/quantized/
checkpoints/packed/
results_reference/full_jsonl/
results_reference/verification/
results_reference/resource_analysis/
paper_artifacts/final_figures/
SHA256SUMS.txt
```

若完整包保留在 `bundles/scrn_brecq_repro_full/`，可用复制或符号链接方式将其中的大文件目录挂载到仓库根目录同名路径。图件生成脚本和评估 CLI 默认读取根目录相对路径；总验证脚本会额外检查 `bundles/scrn_brecq_repro_full/` 中的完整包最终图。

## 数据资产

原始 SEG-Y/SGY：

| 文件 | 字节数 |
| --- | ---: |
| `1997_2.5D_shots.segy` | 175046160 |
| `7m_shots_0201_0329.segy` | 947884560 |
| `Anisotropic_FD_Model_Shots_part1.sgy` | 1937603600 |
| `Kerry3D.segy` | 1107042960 |
| `shots0001_0200.segy` | 1980212400 |

最终主线数据集：

| split | 路径 | 样本数 |
| --- | --- | ---: |
| train | `data/full/scrn_paper5_energy_filtered_perpatch_absmax_train_10750/` | 10750 |
| calibration | `data/full/scrn_paper5_energy_filtered_perpatch_absmax_cali_1024_stratified/` | 1024 |
| test | `data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478/` | 478 |

默认评估样本：

- `data/intermediate/scrn_main_test/clear.npy`
- `data/intermediate/scrn_main_test/noise_and_miss.npy`

## 模型资产

必选 checkpoint：

- `checkpoints/fp32/paper5/best.pth`
- `checkpoints/quantized/w4a32-single/`
- `checkpoints/quantized/activation_baseline/w4a8-original/`
- `checkpoints/quantized/activation_baseline/w4a4-original/`
- `checkpoints/quantized/activation_granularity/ne006r-rerun2/`
- `checkpoints/quantized/mixed_precision/ne007a-original/`
- `checkpoints/quantized/mixed_precision/ne007b-original/`
- `checkpoints/quantized/mixed_precision/ne007c-original/`
- `checkpoints/quantized/ne009/ne006r-fixed/`
- `checkpoints/quantized/ne009/budget-500/`
- `checkpoints/quantized/ne009/ne007a-fixed/`
- `checkpoints/quantized/ne009/w4a4-fixed/`
- `checkpoints/quantized/ne009/w4a8-fixed/`
- `checkpoints/packed/w4a32/`
- `checkpoints/packed/w4a8/`
- `checkpoints/packed/w4a4/`

W4A32 论文主来源为 `checkpoints/quantized/w4a32-single/`，不再保留分布式重跑旁证。

## 结果资产

完整包应保留：

- 主表对象的 `metrics.json`。
- 主表对象的 `per_sample_metrics.jsonl`。
- checkpoint verification 原始 JSON。
- NE008 理论 packed memory 和 selector/search 相关结果。

主表对象的 JSONL 行数应为 `11950`，对应 `478` 个测试 patch 和 `25` 个固定退化条件。

## 最终图件

完整包应保留四张最终实验图：

- `paper_artifacts/final_figures/fp32_example.png`
- `paper_artifacts/final_figures/w4a32_visual_results.png`
- `paper_artifacts/final_figures/w4a8_visual_results.png`
- `paper_artifacts/final_figures/w4a4_visual_results.png`

这些图件已可由仓库脚本复现并与论文参考图 SHA256 一致。

## 复现命令

表格验证：

```bash
python scripts/verify_paper_tables.py --repo-root .
```

从 FP32 checkpoint 重新生成 FP32 固定退化评估结果：

```bash
python -m scrn_repro.cli.evaluate_scrn_multi \
  --preset fp32-paper5-energy-filtered-perpatch-478 \
  --device cuda \
  --cuda-device-index 0
```

总验证：

```bash
python scripts/verify_paper_reproduction.py \
  --repo-root . \
  --require-paper-reference \
  --require-generated-figures
```

从原始 SEG-Y 生成数据：

```bash
python -m scrn_brecq.cli.prepare_scrn_paper_datasets \
  --protocol paper5-energy-filtered \
  --mode all \
  --raw-segy-dir data/raw_segy \
  --overwrite

python -m scrn_brecq.cli.prepare_per_patch_normalized_datasets \
  --mode energy-filtered \
  --overwrite
```

从 checkpoint 复现最终量化图：

```bash
python paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py \
  --device cpu
```

## 校验

完整包根目录应包含 `SHA256SUMS.txt`。校验命令：

```bash
sha256sum -c --quiet SHA256SUMS.txt
```

若替换任何数据、checkpoint、JSONL 或最终图件，必须重新生成并验证该文件。
