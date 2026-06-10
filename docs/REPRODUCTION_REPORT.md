# 复现实验报告（GitHub 精简版）

生成日期：2026-06-09

本报告面向公开 GitHub 仓库，说明当前仓库已经保留哪些复现材料、哪些实验结果可以从轻量摘要追踪、哪些内容必须依赖完整离线包。GitHub 版本不包含原始 SEG-Y、NumPy 数据集、模型检查点、完整 JSONL、checkpoint verification 原始输出和最终论文图件。

## 仓库边界

GitHub 当前提供：

- SCRN FP32 训练、评估和数据准备源码。
- BRECQ 权重量化、激活量化、mixed precision selector、评估、验证和图件脚本。
- 论文主表轻量指标、NE009 selector 摘要、结果来源映射和 checkpoint 来源映射。
- 精简环境文件、短时间测试和阶段迁移记录。

完整实验复现仍需要完整离线包补齐：

- `data/raw_segy/`
- `data/full/`
- `checkpoints/fp32/`
- `checkpoints/quantized/`
- `results_reference/full_jsonl/`
- `results_reference/verification/`
- `paper_artifacts/final_figures/`
- `SHA256SUMS.txt`

## 环境与短时间验证

当前精简依赖来自阶段 9A 的源码 import 审计：

```text
torch
numpy
matplotlib
scikit-image
segyio
```

环境创建：

```bash
conda env create -f environment.yml
conda activate quant
```

短时间测试：

```bash
PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m unittest discover -s tests -p 'test_*.py'
```

阶段 9A 和阶段 9B 的验证结果均为 96 个测试通过；阶段 11G 新增 3 个回归测试后为 99 个测试通过；阶段 11H 新增 3 个 selected-patch patch preset 回归测试后为 102 个测试通过；阶段 11K 新增 2 个论文表格验证测试后为 104 个测试通过；阶段 12B-2A 新增 1 个最终图脚本独立化回归测试后为 105 个测试通过；阶段 13A 新增 3 个论文图表闭合验证脚本测试后，当前完整测试集合为 108 个测试通过。阶段 9C 只生成报告，不运行长时间训练、量化、固定网格评估或图件生成。

## 数据复现边界

最终主线数据集为 energy-filtered + per-patch absmax 三个 split：

| split | 完整包目标目录 | 样本数 |
| --- | --- | ---: |
| train | `data/full/scrn_paper5_energy_filtered_perpatch_absmax_train_10750/` | 10750 |
| calibration | `data/full/scrn_paper5_energy_filtered_perpatch_absmax_cali_1024_stratified/` | 1024 |
| test | `data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478/` | 478 |

如果完整包提供原始 SEG-Y，可重新生成数据：

```bash
conda run -n quant python -m scrn_brecq.cli.prepare_scrn_paper_datasets \
  --protocol paper5-energy-filtered \
  --mode all \
  --raw-segy-dir data/raw_segy \
  --overwrite
```

```bash
conda run -n quant python -m scrn_brecq.cli.prepare_per_patch_normalized_datasets \
  --mode energy-filtered \
  --overwrite
```

数据协议与原始文件清单见 `data/manifests/DATA_PREPARATION.md`。

## 论文主表指标

GitHub 保留 `results_reference/metrics/main_metrics_summary.csv` 和 `results_reference/metrics/main_metrics_summary.json`。主线指标如下：

| 对象 | 说明 | source final SNR/dB | source final SSIM | 论文报告值 |
| --- | --- | ---: | ---: | --- |
| FP32 SCRN | 全精度基线 | 17.8346 | 0.96437 | 17.83 / 0.9643 |
| W4A32 | 权重量化基线，单卡主来源 | 17.7856 | 0.96414 | 同源 run measured |
| W4A8 original | 论文原始全激活 A8 主实验 | 17.4495 | 0.96287 | 17.45 / 0.9629 |
| W4A4 + 选择性 A8 | 论文 mixed precision 主方案 | 17.0693 | 0.96219 | 17.07 / 0.9622 |
| W4A4 original | 论文原始全激活 A4 主实验 | 12.9150 | 0.93956 | 12.92 / 0.9396 |

W4A8 和 W4A4 的论文主表与图件使用 NE000 原始激活量化结果；`w4a8-fixed` 与 `w4a4-fixed` 属于后续 NE009 selector/search realization，不作为论文原始 W4A8/W4A4 主实验来源。固定网格评估的测试样本数为 478，缺失率与噪声组合为 25 个条件，总样本条件数为 11950。

## 主要复现命令

FP32 训练：

```bash
conda run -n quant python -m scrn_repro.cli.train_scrn \
  --dataset-dir data/full/scrn_paper5_energy_filtered_perpatch_absmax_train_10750 \
  --run-root runs/scrn_repro/train \
  --run-name paper5_fp32
```

W4A32 权重量化：

```bash
conda run -n quant python -m scrn_brecq.cli.quantize_scrn \
  --config configs/default_quant_config.json \
  --device cuda \
  --gpus 0
```

W4A8 激活量化：

```bash
conda run -n quant python -m scrn_brecq.cli.activation_only_quantize_scrn \
  --config configs/activation_quantization/baseline/w4a8-original.json \
  --device cuda \
  --gpus 0
```

W4A4 激活量化：

```bash
conda run -n quant python -m scrn_brecq.cli.activation_only_quantize_scrn \
  --config configs/activation_quantization/baseline/w4a4-original.json \
  --device cuda \
  --gpus 0
```

选择性 A8 mixed precision 主方案：

```bash
conda run -n quant python -m scrn_brecq.cli.activation_only_quantize_scrn \
  --config configs/activation_quantization/ne009/ne007a-fixed.json \
  --device cuda \
  --gpus 0
```

固定网格评估示例：

```bash
conda run -n quant python -m scrn_brecq.cli.evaluate_quantized_scrn_grid \
  --checkpoint checkpoints/quantized/ne009/ne007a-fixed/quantized_scrn_brecq.pth \
  --pre-recon-checkpoint checkpoints/quantized/ne009/ne007a-fixed/quantized_scrn_brecq_pre_act_recon.pth \
  --eval-dataset-dir data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478 \
  --run-root runs/scrn_brecq/eval \
  --run-name ne007a_fixed_grid478
```

以上命令中的数据和 checkpoint 需要完整包提供。公开仓库阶段默认不重跑长时间实验。

## 图件复现

GitHub 保留图件脚本和来源映射，不保留最终 PNG/PDF。图件资产边界见：

- `paper_artifacts/FIGURE_SOURCE_MAP.md`
- `paper_artifacts/final_figures/FIGURE_MANIFEST.md`
- `paper_artifacts/scripts/README.md`

阶段 10D 已将四张最终实验图件复制到完整包；阶段 11 脚本覆盖审计已再次确认图件脚本 `--help` 可运行。GitHub 只保留图件脚本、来源映射和最终图件 manifest，不保留 PNG/PDF 本体。

## 来源追踪

本报告依赖以下轻量文件：

- `results_reference/metrics/main_metrics_summary.csv`
- `results_reference/metrics/ne009_selector_summary.csv`
- `results_reference/summaries/result_source_map.md`
- `results_reference/summaries/checkpoint_source_map.md`
- `data/manifests/DATA_PREPARATION.md`
- `docs/CHECKPOINT_RESULT_AUDIT.md`
- `paper_artifacts/FIGURE_SOURCE_MAP.md`

完整包资产复制和 SHA256 校验已在阶段 11D 补齐默认评估样本后再次完成；当前完整包 SHA256 条目数为 12394。压缩包生成、远端发布准备和发布前最终检查仍属于后续发布阶段。
