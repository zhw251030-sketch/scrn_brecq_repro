# 完整包复现实验报告

生成日期：2026-06-09

本报告面向完整离线复现包。它说明完整包包含哪些资产、如何从原始数据复现最终数据集、如何复现 SCRN FP32 与 BRECQ 量化主线结果，以及阶段 10 后续还需要完成哪些打包和发布准备动作。

## 完整包目录

完整包根目录应包含以下目录和文件：

```text
data/raw_segy/
data/intermediate/
data/full/
checkpoints/fp32/
checkpoints/quantized/
results_reference/full_jsonl/
results_reference/verification/
paper_artifacts/final_figures/
SHA256SUMS.txt
```

完整包应继续排除重复运行记录、失败运行记录、临时检查运行、缓存、`__pycache__` 和不支撑论文主表或图件复现的历史产物。

## 数据资产

完整包原始 SEG-Y/SGY 目标文件：

| 目标路径 | 字节数 |
| --- | ---: |
| `data/raw_segy/1997_2.5D_shots.segy` | 175046160 |
| `data/raw_segy/7m_shots_0201_0329.segy` | 947884560 |
| `data/raw_segy/Anisotropic_FD_Model_Shots_part1.sgy` | 1937603600 |
| `data/raw_segy/Kerry3D.segy` | 1107042960 |
| `data/raw_segy/shots0001_0200.segy` | 1980212400 |

最终主线数据集：

| split | 完整包目标目录 | 样本数 |
| --- | --- | ---: |
| train | `data/full/scrn_paper5_energy_filtered_perpatch_absmax_train_10750/` | 10750 |
| calibration | `data/full/scrn_paper5_energy_filtered_perpatch_absmax_cali_1024_stratified/` | 1024 |
| test | `data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478/` | 478 |

数据协议：

- 随机种子：20260507。
- patch 大小：128 x 128。
- stride：48 x 48。
- 能量过滤：`min_std=0.001`，`min_absmax=0.001`。
- train split 使用 4 倍 seeded geometric augmentation。
- calibration split 从 train 候选中分层抽取 1024 个样本。
- test split 不重叠、不增强。
- 最终归一化：per-patch absmax。

从原始 SEG-Y 重新生成：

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

## 模型检查点资产

FP32 主线：

```text
checkpoints/fp32/paper5/best.pth
```

W4A32：

```text
checkpoints/quantized/w4a32-single/pre_recon.pth
checkpoints/quantized/w4a32-single/weight_recon.pth
checkpoints/quantized/w4a32-single/final.pth
```

阶段 11C 后续已将 W4A32 主来源切换为单卡 run，并保留 `weight_recon.pth`。原 `checkpoints/quantized/w4a32/` 仍保留为分布式重跑旁证。

论文原始激活量化主实验：

```text
checkpoints/quantized/activation_baseline/w4a8-original/input_weight_recon.pth
checkpoints/quantized/activation_baseline/w4a8-original/pre_act_recon.pth
checkpoints/quantized/activation_baseline/w4a8-original/final.pth
checkpoints/quantized/activation_baseline/w4a4-original/input_weight_recon.pth
checkpoints/quantized/activation_baseline/w4a4-original/pre_act_recon.pth
checkpoints/quantized/activation_baseline/w4a4-original/final.pth
```

NE009 selector/search realization 主线：

```text
checkpoints/quantized/ne009/w4a4-fixed/quantized_scrn_brecq_pre_act_recon.pth
checkpoints/quantized/ne009/w4a4-fixed/quantized_scrn_brecq.pth
checkpoints/quantized/ne009/w4a8-fixed/quantized_scrn_brecq_pre_act_recon.pth
checkpoints/quantized/ne009/w4a8-fixed/quantized_scrn_brecq.pth
checkpoints/quantized/ne009/ne006r-fixed/quantized_scrn_brecq_pre_act_recon.pth
checkpoints/quantized/ne009/ne006r-fixed/quantized_scrn_brecq.pth
checkpoints/quantized/ne009/budget-500/quantized_scrn_brecq_pre_act_recon.pth
checkpoints/quantized/ne009/budget-500/quantized_scrn_brecq.pth
checkpoints/quantized/ne009/ne007a-fixed/quantized_scrn_brecq_pre_act_recon.pth
checkpoints/quantized/ne009/ne007a-fixed/quantized_scrn_brecq.pth
```

补充 selector 候选 `budget-640`、`budget-680`、`ne007g-fixed`、`ne007i-fixed` 和 `ne007c-fixed` 是否进入完整包，阶段 10 需要再次确认。

原始粒度和人工 mixed precision 实验：

```text
checkpoints/quantized/activation_granularity/ne006r-rerun2/pre_act_recon.pth
checkpoints/quantized/activation_granularity/ne006r-rerun2/final.pth
checkpoints/quantized/mixed_precision/ne007a-original/pre_act_recon.pth
checkpoints/quantized/mixed_precision/ne007a-original/final.pth
checkpoints/quantized/mixed_precision/ne007b-original/pre_act_recon.pth
checkpoints/quantized/mixed_precision/ne007b-original/final.pth
checkpoints/quantized/mixed_precision/ne007c-original/pre_act_recon.pth
checkpoints/quantized/mixed_precision/ne007c-original/final.pth
```

packed 部署格式：

```text
checkpoints/packed/w4a32/
checkpoints/packed/w4a8/
checkpoints/packed/w4a4/
```

## 结果资产

GitHub 轻量结果随完整包保留：

```text
results_reference/metrics/main_metrics_summary.csv
results_reference/metrics/main_metrics_summary.json
results_reference/metrics/ne009_selector_summary.csv
results_reference/paper_tables/table_metric_mapping.csv
results_reference/summaries/result_source_map.md
results_reference/summaries/checkpoint_source_map.md
```

完整包专属结果：

```text
results_reference/full_jsonl/fp32/
results_reference/full_jsonl/w4a32-single/
results_reference/full_jsonl/w4a32/
results_reference/full_jsonl/activation_baseline/
results_reference/full_jsonl/activation_granularity/
results_reference/full_jsonl/mixed_precision/
results_reference/full_jsonl/ne009/
results_reference/verification/
```

这些文件用于复核每个 checkpoint 的完整 per-sample 结果、固定网格聚合指标和 checkpoint verification 输出。阶段 11D 补齐默认评估样本后已重新生成并验证 `SHA256SUMS.txt`，当前条目数为 12394。

## 主表复现指标

| 对象 | source final SNR/dB | source final SSIM | 论文报告值 | 备注 |
| --- | ---: | ---: | --- | --- |
| FP32 SCRN | 17.8346 | 0.96437 | 17.83 / 0.9643 | 全精度基线 |
| W4A32 | 17.7856 | 0.96414 | 同源 run measured | 权重量化基线，阶段 11C 后续切换为单卡 run |
| W4A8 original | 17.4495 | 0.96287 | 17.45 / 0.9629 | 论文原始全激活 A8 主实验 |
| W4A4 + 选择性 A8 | 17.0693 | 0.96219 | 17.07 / 0.9622 | 论文 mixed precision 主方案 |
| W4A4 original | 12.9150 | 0.93956 | 12.92 / 0.9396 | 论文原始全激活 A4 主实验 |

固定网格评估使用 478 个 test 样本和 25 个缺失率/噪声条件，总样本条件数为 11950。
`w4a8-fixed` 与 `w4a4-fixed` 保留为 NE009 selector/search realization 参考对象，不替代论文原始 W4A8/W4A4 主实验；其中 `w4a4-fixed` 是 W4A4 峰值显存约束下加入局部 A8 的 mixed-precision 结果。

## 从完整包复现的建议顺序

1. 创建环境并运行短时间测试。
2. 检查 `data/raw_segy/` 和 `data/full/` 是否齐全。
3. 如只提供原始 SEG-Y，则运行数据生成命令。
4. 使用 `checkpoints/fp32/paper5/best.pth` 复核 FP32 评估。
5. 运行 W4A32 权重量化，或直接用完整包 W4A32 单卡 checkpoint 复核。
6. 运行原始 W4A8、原始 W4A4 和 `ne007a-fixed` 激活量化，或直接用完整包 checkpoint 复核。
7. 运行固定网格评估并与 `results_reference/metrics/main_metrics_summary.csv` 对照。
8. 运行图件脚本或使用完整包最终图件。
9. 检查 `SHA256SUMS.txt`。

## 环境检查

```bash
conda env create -f environment.yml
conda activate quant
```

```bash
PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m unittest discover -s tests -p 'test_*.py'
```

## FP32 训练和评估

从头训练：

```bash
conda run -n quant python -m scrn_repro.cli.train_scrn \
  --dataset-dir data/full/scrn_paper5_energy_filtered_perpatch_absmax_train_10750 \
  --run-root runs/scrn_repro/train \
  --run-name paper5_fp32
```

评估完整包 FP32 checkpoint：

```bash
conda run -n quant python -m scrn_repro.cli.evaluate_scrn_multi \
  --preset fp32-two-model-two-testset-478 \
  --run-root runs/scrn_repro/test_multi \
  --run-name fp32_grid478 \
  --device cuda \
  --cuda-device-index 0
```

## BRECQ 权重量化

```bash
conda run -n quant python -m scrn_brecq.cli.quantize_scrn \
  --config configs/default_quant_config.json \
  --device cuda \
  --gpus 0
```

W4A32 固定网格评估：

```bash
conda run -n quant python -m scrn_brecq.cli.evaluate_quantized_scrn_grid \
  --checkpoint checkpoints/quantized/w4a32-single/final.pth \
  --pre-recon-checkpoint checkpoints/quantized/w4a32-single/pre_recon.pth \
  --eval-dataset-dir data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478 \
  --run-root runs/scrn_brecq/eval \
  --run-name w4a32_grid478
```

## BRECQ 激活量化

W4A8：

```bash
conda run -n quant python -m scrn_brecq.cli.activation_only_quantize_scrn \
  --config configs/activation_quantization/baseline/w4a8-original.json \
  --device cuda \
  --gpus 0
```

W4A4：

```bash
conda run -n quant python -m scrn_brecq.cli.activation_only_quantize_scrn \
  --config configs/activation_quantization/baseline/w4a4-original.json \
  --device cuda \
  --gpus 0
```

选择性 A8：

```bash
conda run -n quant python -m scrn_brecq.cli.activation_only_quantize_scrn \
  --config configs/activation_quantization/ne009/ne007a-fixed.json \
  --device cuda \
  --gpus 0
```

选择性 A8 固定网格评估：

```bash
conda run -n quant python -m scrn_brecq.cli.evaluate_quantized_scrn_grid \
  --checkpoint checkpoints/quantized/ne009/ne007a-fixed/quantized_scrn_brecq.pth \
  --pre-recon-checkpoint checkpoints/quantized/ne009/ne007a-fixed/quantized_scrn_brecq_pre_act_recon.pth \
  --eval-dataset-dir data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478 \
  --run-root runs/scrn_brecq/eval \
  --run-name ne007a_fixed_grid478
```

## 图件复现

完整包应包含最终图件：

```text
paper_artifacts/final_figures/
```

图件脚本和来源映射：

```text
paper_artifacts/FIGURE_SOURCE_MAP.md
paper_artifacts/final_figures/FIGURE_MANIFEST.md
paper_artifacts/scripts/README.md
```

帮助命令：

```bash
conda run -n quant python paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py --help
```

阶段 12B-2D 后，历史 W4A32/W4A8/W4A4 专用图件脚本不再作为当前公开图件入口；最终论文三张量化图统一由 selected-patch 脚本复现。

最终论文图清单不包含单炮/full-shot 图件。三张量化视觉图均由 selected-patch 脚本生成，但 W4A8 original 与 W4A32/W4A4 使用的最终样本组不同：

| 图件 | 最终样本 |
| --- | --- |
| W4A32 | `test_000376.npy`、`test_000388.npy`、`test_000397.npy` |
| W4A8 original | `test_000320.npy`、`test_000344.npy`、`test_000359.npy` |
| W4A4 original | `test_000376.npy`、`test_000388.npy`、`test_000397.npy` |

## 阶段 10 状态与待完成事项

- 已复制完整包数据、checkpoint、完整 JSONL、verification 输出和最终图件。
- 阶段 11D 补齐默认评估样本后已对完整包内 12394 个文件生成并验证 `SHA256SUMS.txt`。
- 按 `results_reference/summaries/checkpoint_source_map.md` 复核 checkpoint 目标路径。
- 按 `results_reference/summaries/result_source_map.md` 复核 full JSONL 目标路径。
- 做压缩包生成、发布前大文件、绝对路径、忽略规则和 Git 状态最终检查。
