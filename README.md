# scrn_brecq_repro

SCRN 地震数据重建与 BRECQ 后训练量化论文复现仓库。

本仓库用于复现论文中的主要表格和最终实验图件。GitHub 只保留源码、配置、轻量结果摘要、复现脚本和说明；NumPy 数据集、checkpoint、完整 JSONL 和最终图件本体由完整离线包提供。原始 SEG-Y/SGY 体积过大，当前仓库和完整包只保留来源清单，不直接打包原始数据。

## 仓库结构

| 路径 | 作用 |
| --- | --- |
| `scrn_repro/` | SCRN FP32 数据退化、数据集、模型、训练、评估和单样本图件生成 |
| `scrn_brecq/` | BRECQ 权重量化、激活量化、mixed precision、评估、显存估计、packed 导出和验证 |
| `configs/` | 论文主线 W4A32、W4A8 original、W4A4 original、NE009 mixed precision 配置 |
| `scripts/` | 论文表格验证、图件复现和结果导出脚本 |
| `results/` | 复现运行得到的轻量结果，分为 `already/`、`old/`、`new/` |
| `data/` | 数据说明和完整包数据挂载目录 |
| `checkpoints/` | 完整包 checkpoint 挂载目录 |
| `tests/` | 不依赖大数据和 checkpoint 的短时间回归测试 |
| `bundles/` | 本地完整离线包，Git 忽略 |
| `paper/` | 本地论文正文和参考图，当前 Git 忽略 |

更细的目录职责见各目录下的 `README.md`，例如 `scrn_repro/README.md`、`scrn_brecq/README.md`、`data/README.md`、`checkpoints/README.md`、`configs/README.md`、`scripts/README.md`、`results/README.md` 和 `tests/README.md`。

## 环境

```bash
conda env create -f environment.yml
conda activate quant
```

也可以使用 pip 依赖摘要：

```bash
pip install -r requirements.txt
pip install -e .
```

直接依赖为 `torch`、`numpy`、`matplotlib`、`scikit-image`、`segyio`。PyTorch wheel 需要按复现机器的 CUDA/驱动选择；当前验证环境为 `torch 2.10.0+cu128`。

## 完整包边界

GitHub 不包含大文件。完整离线包需要补齐同名目录：

```text
data/intermediate/
data/full/
checkpoints/
bundles/results_reference/full_jsonl/
bundles/results_reference/verification/
figures/
tables/
```

当前本地完整包根目录为 `bundles/`，其中的 `data/`、`checkpoints/`、`results_reference/`、`figures/` 和 `tables/` 直接位于该目录下。完整包不是原始仓库备份，只保留论文复现所需的数据、模型、完整评估证据和原论文目标图表；重复 run、失败 run、临时 probe/smoke 输出、缓存和原始 SEG-Y/SGY 不进入当前完整包。

GitHub 只保留源码、配置、复现脚本、短时间测试、必要 README、轻量验证结果和必要 PNG。`.npy`、`.pth`、`.jsonl`、`runs/`、`bundles/`、完整数据集和 checkpoint 均不进入 GitHub。`bundles/results_reference/full_jsonl/` 是原始仓库整理出的论文表格参考结果；真正重新评估生成的新表格数据应输出到 `results/new/evidence/full_jsonl/` 或当前审查用的 `results/already/evidence/full_jsonl/`。`bundles/tables/paper_table_values.md` 只记录原论文表格目标值，便于阅读，不记录本次复现值。

主线数据集：

| split | 完整包目标目录 | 样本数 |
| --- | --- | ---: |
| train | `data/full/scrn_paper5_energy_filtered_perpatch_absmax_train_10750/` | 10750 |
| calibration | `data/full/scrn_paper5_energy_filtered_perpatch_absmax_cali_1024_stratified/` | 1024 |
| test | `data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478/` | 478 |

数据来源和生成流程见 `data/manifests/DATA_PREPARATION.md`。

## 快速验证

不需要完整包的大文件测试：

```bash
PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m unittest discover -s tests -p 'test_*.py'
```

当前测试集合只覆盖不依赖大数据、checkpoint 和 GPU 的短时间回归检查。论文图表验证以 `scripts/verify_paper_reproduction.py` 为准。

## 论文表格复现

论文质量表格使用完整测试集固定退化协议：

```text
test patch 数: 478
退化条件数: 25
样本条件组合数: 11950
seed: 20260507
```

重新生成表格评估数据：

```bash
conda run -n quant python scripts/reproduce_paper_table_metrics.py \
  --output-root results/new/evidence/full_jsonl \
  --manifest-json results/new/evidence/table_reproduction_manifest.json \
  --device cuda \
  --cuda-device-index 0
```

验证命令：

```bash
conda run -n quant python scripts/verify_paper_tables.py \
  --repo-root . \
  --metrics-root results/new/evidence/full_jsonl \
  --output-json results/new/evidence/paper_table_reproduction_report.json
```

该脚本读取本次重新生成的：

- `results/new/evidence/full_jsonl/*/metrics.json`
- `results/new/evidence/full_jsonl/*/per_sample_metrics.jsonl`

该脚本当前验证 39 行固定退化 SNR/SSIM，覆盖 FP32、W4A32、W4A8 original、W4A4 original、人工 mixed precision、显存约束搜索和 W4A4 + 选择性 A8。`w4a8-fixed` 与 `w4a4-fixed` 是 NE009 selector/search realization 结果，不是论文原始 W4A8/W4A4 主实验来源。

如需查看人可读的论文值/复现值逐行对照表，先生成 `paper_table_reproduction_report.json`，再运行：

```bash
conda run -n quant python scripts/export_paper_table_comparison.py \
  --input-json results/new/evidence/paper_table_reproduction_report.json \
  --output-md results/new/tables/paper_table_reproduction_comparison.md
```

仓库中已保留一份当前已生成对照：`results/already/tables/paper_table_reproduction_comparison.md`。该文件由 `results/already/evidence/paper_table_reproduction_report.json` 导出；底层指标证据来自 `results/already/evidence/full_jsonl/`。

如需从 FP32 checkpoint 重新生成 FP32 固定退化评估结果，使用：

```bash
conda run -n quant python -m scrn_repro.cli.evaluate_scrn_multi \
  --preset fp32-paper5-energy-filtered-perpatch-478 \
  --device cuda \
  --cuda-device-index 0
```

该入口默认读取 `checkpoints/fp32/best.pth` 和 `data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478/`，输出 `metrics.json` 与 `per_sample_metrics.jsonl` 到 `runs/scrn_repro/test_multi/`。

## 复现结果目录

复现运行结果统一放在 `results/`：

| 目录 | 作用 |
| --- | --- |
| `results/already/` | 整理过程中已经得到的四张复现图、表格对照和证据文件。 |
| `results/old/` | 整理完成后内部复跑的临时归档位置。 |
| `results/new/` | 读者执行复现命令时的默认输出位置。 |

每个子目录都按 `figures/`、`tables/`、`evidence/` 三类组织。

## 论文图件复现

最终实验图件为四张：

| 图件 | 复现入口 |
| --- | --- |
| `fp32_example.png` | `python -m scrn_repro.cli.test_scrn --save-figure --figure-output results/new/figures/fp32_example.png` |
| `w4a32_visual_results.png` | `make_selected_patch_visual_recovery.py --figure-set w4a32` |
| `w4a8_visual_results.png` | `make_selected_patch_visual_recovery.py --figure-set w4a8` |
| `w4a4_visual_results.png` | `make_selected_patch_visual_recovery.py --figure-set w4a4` |

三张量化视觉图不是 single-shot/full-shot 图，而是 selected-patch 图。最终 patch 组为：

| 图件 | patch |
| --- | --- |
| W4A32 | `test_000376.npy`、`test_000388.npy`、`test_000397.npy` |
| W4A8 original | `test_000320.npy`、`test_000344.npy`、`test_000359.npy` |
| W4A4 original | `test_000376.npy`、`test_000388.npy`、`test_000397.npy` |

生成三张量化图：

```bash
conda run -n quant python scripts/figure_reproduction/make_selected_patch_visual_recovery.py \
  --device cpu
```

脚本输出固定为 `results/new/figures/w4a32_visual_results.png`、`w4a8_visual_results.png`、`w4a4_visual_results.png`，不再生成 PDF、单 patch 图或候选版本目录。

## 论文图表总验证

完整闭合验证命令：

```bash
conda run -n quant python scripts/verify_paper_reproduction.py \
  --repo-root . \
  --metrics-root results/new/evidence/full_jsonl \
  --generated-figures-dir results/new/figures \
  --require-paper-reference \
  --require-generated-figures \
  --output-json results/new/evidence/paper_reproduction_report.json
```

该命令同时检查：

- 论文表格指标。
- 完整包最终图件 SHA256。
- 本地 `paper/figures/` 参考图 SHA256。
- 本地已生成图件输出 SHA256。

如果只检查完整包最终图和表格指标，可去掉两个 `--require-*` 参数。

## 当前复现结果

表格复现结果如下。验证脚本共检查 39 行固定退化 SNR/SSIM；论文表格值与当前复现 raw 指标一致，少数行存在论文显示值或 `paper_reported` 口径，验证脚本会显式标注。下表列出主汇总对象：

| 对象 | 论文 SNR / SSIM | 当前复现 SNR / SSIM | 结论 |
| --- | ---: | ---: | --- |
| FP32 | 17.83 / 0.9643 | 17.8346 / 0.964373 | 一致 |
| W4A32 重建前 | 16.61 / 0.9355 | 16.6142 / 0.935462 | 一致 |
| W4A32 重建后 | 17.79 / 0.9641 | 17.7856 / 0.964137 | 一致 |
| W4A8 重建前 | 17.37 / 0.9627 | 17.3727 / 0.962674 | 一致 |
| W4A8 重建后 | 17.45 / 0.9629 | 17.4495 / 0.962868 | 一致 |
| W4A4 重建前 | 11.17 / 0.9415 | 11.1727 / 0.941492 | 一致 |
| W4A4 重建后 | 12.92 / 0.9396 | 12.9150 / 0.939563 | 一致 |
| W4A4 + 选择性 A8 | 17.07 / 0.9622 | 17.0693 / 0.962188 | 一致 |

最终图件复现结果如下。SHA256 一致表示完整包最终图、`paper/figures/` 参考图和本地已生成图件内容一致。

| 图件 | SHA256 |
| --- | --- |
| `fp32_example.png` | `7d58f8377b0abf43d7d0a51212f24daf44326f1b020ae5713c10703fa864d4f9` |
| `w4a32_visual_results.png` | `4b6d5b354bae68199ed9ce34a1018e64307ff91b6b8b3b9d9d821dc88748abb5` |
| `w4a8_visual_results.png` | `8f9c8a655d4a7f7a5f67c02dbd67c1b740ba5b289d414e03b04b53179f19b23e` |
| `w4a4_visual_results.png` | `87173289a9b49f2f1077203c1926458d84a1dacf5fac44cfcd05616269bf56b7` |

## 从头复现实验

如需从原始 SEG-Y 重新生成主线数据，需要先按 `data/manifests/raw_segy_sources.csv` 另行准备原始文件到 `data/raw_segy/`。当前 GitHub 仓库和完整包不直接包含这些原始 SEG-Y/SGY：

```bash
conda run -n quant python -m scrn_brecq.cli.prepare_scrn_paper_datasets \
  --protocol paper5-energy-filtered \
  --mode all \
  --raw-segy-dir data/raw_segy \
  --overwrite

conda run -n quant python -m scrn_brecq.cli.prepare_per_patch_normalized_datasets \
  --mode energy-filtered \
  --overwrite
```

训练 FP32 SCRN：

```bash
conda run -n quant python -m scrn_repro.cli.train_scrn \
  --dataset-dir data/full/scrn_paper5_energy_filtered_perpatch_absmax_train_10750 \
  --run-root runs/scrn_repro/train \
  --run-name paper5_fp32
```

运行 W4A32 权重量化：

```bash
conda run -n quant python -m scrn_brecq.cli.quantize_scrn \
  --config configs/default_quant_config.json \
  --device cuda \
  --gpus 0
```

运行 W4A8 / W4A4 / mixed precision 激活量化：

```bash
conda run -n quant python -m scrn_brecq.cli.activation_only_quantize_scrn \
  --config configs/activation_quantization/baseline/w4a8-original.json \
  --device cuda \
  --gpus 0

conda run -n quant python -m scrn_brecq.cli.activation_only_quantize_scrn \
  --config configs/activation_quantization/baseline/w4a4-original.json \
  --device cuda \
  --gpus 0

conda run -n quant python -m scrn_brecq.cli.activation_only_quantize_scrn \
  --config configs/activation_quantization/ne009/ne007a-fixed.json \
  --device cuda \
  --gpus 0
```

长时间训练、量化和 full fixed-grid eval 不作为快速验证默认运行。

## 关键说明文件

| 文件 | 作用 |
| --- | --- |
| `README.md` | 仓库总入口、复现命令、当前复现结果和从头复现实验说明 |
| `data/README.md`、`data/manifests/README.md` | 数据目录边界和数据清单说明 |
| `checkpoints/README.md` | checkpoint 挂载目录和完整包模型边界 |
| `configs/README.md` | 量化配置目录说明 |
| `scripts/README.md` | 表格复现、图件生成和总验证脚本说明 |
| `results/README.md` | 复现结果目录说明 |
| `scrn_repro/README.md` | SCRN FP32 源码包说明 |
| `scrn_brecq/README.md` | BRECQ 量化源码包说明 |
| `tests/README.md` | 测试目录结构和各测试文件作用 |
