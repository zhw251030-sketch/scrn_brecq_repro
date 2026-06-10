# scrn_brecq_repro

SCRN 地震数据重建与 BRECQ 量化复现仓库。

本仓库从较大的开发工作区中重新整理得到，目标是提供可发布到 GitHub 的论文源码、配置、轻量结果和复现说明。大型数据、模型检查点、完整 JSONL、最终图件和校验和不进入 GitHub，只进入完整离线复现包。

## 当前边界

GitHub 当前包含：

- SCRN FP32 训练、评估和数据准备源码。
- BRECQ 权重量化、激活量化、mixed precision selector、评估、验证和图件脚本。
- 论文主表轻量指标、结果来源映射和 checkpoint 来源映射。
- 数据、checkpoint、结果和图件的完整包清单。
- 精简环境文件和非长时间测试。

GitHub 当前不包含：

- 原始 SEG-Y/SGY 数据。
- 预处理后的 NumPy 数据集。
- FP32 或量化模型 checkpoint。
- 完整 per-sample JSONL。
- 最终论文图件。
- 历史重复 run、失败 run、临时 run 和缓存。

完整实验复现需要先获得完整离线包，并使其目录结构与本仓库相同。

## 目录结构

| 路径 | 作用 |
| --- | --- |
| `scrn_repro/` | SCRN FP32 模型、数据退化、训练、评估和工具函数 |
| `scrn_brecq/` | BRECQ 量化核心、CLI、数据生成、packed/export 和验证工具 |
| `configs/` | W4A32、论文原始 W4A8/W4A4 与 NE009 mixed precision 配置 |
| `data/` | 数据说明和完整包数据目标目录 |
| `checkpoints/` | 完整包 checkpoint 目标目录 |
| `results_reference/` | GitHub 轻量结果与完整包结果目标目录 |
| `paper_artifacts/` | 论文图件脚本、图件来源映射和最终图件目标目录 |
| `docs/` | 迁移协议、阶段验收、依赖审计、结果审计和复现映射 |
| `tests/` | 不依赖大数据和 checkpoint 的短时间测试 |

## 环境

当前发布环境基于源码 import 审计整理，不是原开发环境 `quant` 的完整导出。

```bash
conda env create -f environment.yml
conda activate quant
```

或使用 pip 依赖摘要：

```bash
pip install -r requirements.txt
```

直接依赖为：

```text
torch
numpy
matplotlib
scikit-image
segyio
```

PyTorch wheel 与本机 CUDA/驱动相关。当前验证环境为 `torch 2.10.0+cu128`、CUDA `12.8`；如果复现机器 CUDA 不同，应先安装匹配的 PyTorch，再安装其余依赖。依赖依据见 `docs/DEPENDENCY_AUDIT.md`。

## 快速检查

不需要完整包即可运行短时间测试：

```bash
PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m unittest discover -s tests -p 'test_*.py'
```

阶段 9A 验证结果为 96 个测试通过；阶段 11G 新增 3 个回归测试后为 99 个测试通过；阶段 11H 新增 3 个 selected-patch patch preset 回归测试后为 102 个测试通过；阶段 11K 新增 2 个论文表格验证测试后为 104 个测试通过；阶段 12B-2A 新增 1 个最终图脚本独立化回归测试后为 105 个测试通过；阶段 13A 新增 3 个论文图表闭合验证脚本测试后，当前完整测试集合为 108 个测试通过。

## 数据准备

GitHub 不包含真实数据。完整包应提供：

```text
data/raw_segy/
data/intermediate/
data/full/
```

阶段 6 确认的最终主线数据集为：

| split | 完整包目标目录 | 样本数 |
| --- | --- | ---: |
| train | `data/full/scrn_paper5_energy_filtered_perpatch_absmax_train_10750/` | 10750 |
| calibration | `data/full/scrn_paper5_energy_filtered_perpatch_absmax_cali_1024_stratified/` | 1024 |
| test | `data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478/` | 478 |

如果完整包只提供原始 SEG-Y，可按相对路径重新生成主线数据：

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

数据来源和清单见 `data/manifests/DATA_PREPARATION.md`、`data/manifests/raw_segy_sources.csv` 和 `data/manifests/final_dataset_summary.csv`。

## 三种复现路径

### 1. 使用完整包直接复现论文表格

完整包补齐 checkpoint、数据和完整 JSONL 后，可直接查看 GitHub 轻量结果：

```text
results_reference/metrics/main_metrics_summary.csv
results_reference/metrics/main_metrics_summary.json
results_reference/metrics/ne009_selector_summary.csv
results_reference/paper_tables/table_metric_mapping.csv
```

完整包还应包含 W4A32/激活量化命令默认使用的单样本评估输入：

```text
data/intermediate/scrn_main_test/clear.npy
data/intermediate/scrn_main_test/noise_and_miss.npy
```

固定网格量化评估示例：

```bash
conda run -n quant python -m scrn_brecq.cli.evaluate_quantized_scrn_grid \
  --checkpoint checkpoints/quantized/ne009/ne007a-fixed/quantized_scrn_brecq.pth \
  --pre-recon-checkpoint checkpoints/quantized/ne009/ne007a-fixed/quantized_scrn_brecq_pre_act_recon.pth \
  --eval-dataset-dir data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478 \
  --run-root runs/scrn_brecq/eval \
  --run-name ne007a_fixed_grid478
```

checkpoint 和结果来源见：

- `results_reference/summaries/checkpoint_source_map.md`
- `results_reference/summaries/result_source_map.md`
- `docs/CHECKPOINT_RESULT_AUDIT.md`

### 2. 从头训练 FP32 SCRN

需要完整包中的训练数据。

```bash
conda run -n quant python -m scrn_repro.cli.train_scrn \
  --dataset-dir data/full/scrn_paper5_energy_filtered_perpatch_absmax_train_10750 \
  --run-root runs/scrn_repro/train \
  --run-name paper5_fp32
```

评估 FP32 checkpoint：

```bash
conda run -n quant python -m scrn_repro.cli.evaluate_scrn_multi \
  --preset fp32-two-model-two-testset-478 \
  --run-root runs/scrn_repro/test_multi \
  --run-name fp32_grid478 \
  --device cuda \
  --cuda-device-index 0
```

论文主线 FP32 checkpoint 的完整包目标为：

```text
checkpoints/fp32/paper5/best.pth
```

### 3. 从 FP32 checkpoint 重新运行 BRECQ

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

论文选择性 A8 mixed precision 主方案：

```bash
conda run -n quant python -m scrn_brecq.cli.activation_only_quantize_scrn \
  --config configs/activation_quantization/ne009/ne007a-fixed.json \
  --device cuda \
  --gpus 0
```

这些命令需要完整包中的 FP32/W4A32 checkpoint、校准数据和评估输入。长时间重建默认不在仓库整理阶段运行。

## 论文主表轻量结果

`results_reference/metrics/main_metrics_summary.csv` 已保留 GitHub 轻量摘要。主要对象如下：

| 对象 | 说明 | final SNR/dB | final SSIM |
| --- | --- | ---: | ---: |
| FP32 SCRN | 全精度基线 | 17.8346 | 0.96437 |
| W4A32 | 权重量化基线，单卡主来源 | 17.7856 | 0.96414 |
| W4A8 original | 论文原始全激活 A8 主实验 | 17.4495 | 0.96287 |
| W4A4 + 选择性 A8 | 论文 mixed precision 主方案 | 17.0693 | 0.96219 |
| W4A4 original | 论文原始全激活 A4 主实验 | 12.9150 | 0.93956 |

论文 W4A8/W4A4 主表和图件使用 NE000 原始激活量化结果。`w4a8-fixed` 与 `w4a4-fixed` 属于后续 NE009 selector/search realization，不作为论文原始 W4A8/W4A4 主实验来源；其中 `w4a4-fixed` 是 W4A4 峰值显存约束下加入局部 A8 的 mixed-precision 结果。

论文质量指标表格可用完整包结果执行程序化验证：

```bash
conda run -n quant python scripts/verify_paper_tables.py --repo-root .
```

该脚本读取 GitHub 轻量摘要、完整包 `metrics.json` 和 `per_sample_metrics.jsonl` 行数，验证论文固定退化质量表和主汇总表中的 SNR/SSIM 口径。阶段 11K 验证结果为 21 行表格指标通过；其中少数行使用论文 `paper_reported` 或显示值差分口径，脚本会显式标注。

论文图表闭合验证可同时检查表格指标和四张最终实验图件 SHA256：

```bash
conda run -n quant python scripts/verify_paper_reproduction.py \
  --repo-root . \
  --require-paper-reference \
  --require-generated-figures \
  --output-json runs/repro_audit/test_repro/paper_reproduction/paper_reproduction_report.json
```

该命令要求本地 `paper/figures/` 论文参考图、完整包 `paper_artifacts/final_figures/` 和已生成图件输出同时存在，并验证它们的 SHA256 是否与论文最终图一致。若只检查完整包最终图和表格指标，可去掉两个 `--require-*` 参数。

## 论文图件

GitHub 保留图件脚本和来源映射，不保留最终图件本体。

最终论文量化图复现主脚本：

```bash
conda run -n quant python paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py --help
```

W4A32/W4A8/W4A4 的专用图件脚本仍作为候选/历史链路保留；最终论文三张量化视觉图以 common selected-patch 脚本为闭合证据。最终论文没有采用单炮/full-shot recovery 图。

最终论文量化图使用 selected-patch 口径，其中 W4A8 与 W4A32/W4A4 的测试 patch 不完全相同。`make_selected_patch_visual_recovery.py` 默认使用 `--patch-preset paper-final`：

| 图件 | patch |
| --- | --- |
| W4A32 | `test_000376.npy`、`test_000388.npy`、`test_000397.npy` |
| W4A8 original | `test_000320.npy`、`test_000344.npy`、`test_000359.npy` |
| W4A4 original | `test_000376.npy`、`test_000388.npy`、`test_000397.npy` |

阶段 11H/11I 已确认四张最终实验图均可由完整包资产复现到 SHA256 一致：`fp32_example.png` 使用 `scrn_repro.cli.test_scrn --save-figure`，三张量化图使用 `make_selected_patch_visual_recovery.py --patch-preset paper-final`。

图件映射和完整包目标见：

- `paper_artifacts/FIGURE_SOURCE_MAP.md`
- `docs/repro_audit/PAPER_REPRO_TARGET_MATRIX.md`
- `paper_artifacts/final_figures/FIGURE_MANIFEST.md`
- `paper_artifacts/scripts/README.md`

## 迁移记录与审查

仓库整理过程按阶段记录：

- `docs/MIGRATION_PROTOCOL.md`：整理操作协议。
- `docs/MIGRATION_PLAN.md`：整体迁移计划。
- `docs/MIGRATION_LOG.md`：阶段操作日志。
- `docs/MIGRATION_MANIFEST.md`：逐文件迁移清单。
- `docs/STAGE_REVIEW_INDEX.md`：阶段验收索引。

当前 README 对应阶段 9B，复现实验报告对应阶段 9C：

- `docs/REPRODUCTION_REPORT.md`：GitHub 精简复现实验报告。
- `docs/REPRODUCTION_FULL_REPORT.md`：完整离线包复现实验报告。
