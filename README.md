# scrn_brecq_repro

SCRN 地震数据重建与 BRECQ 后训练量化论文复现仓库。

本仓库用于复现论文中的主要表格指标和最终实验图件。GitHub 仓库保留源码、配置、复现脚本、轻量结果和说明；数据集、checkpoint、完整 JSONL 评估结果和原论文目标图表由本地完整包 `bundles/` 提供。原始 SEG-Y/SGY 体积过大，当前 GitHub 仓库和完整包均不直接包含，只保留来源清单。

**作者**：张瀚文
**指导教师**：于四伟
**完成时间**：2026.06.10
**复现**：王玉莹

## 复现目标

本仓库面向两个核心复现目标：

| 目标 | 输出位置 |
| --- | --- |
| 论文表格指标复现 | `results/new/tables/` 和 `results/new/evidence/` |
| 四张论文最终图件复现 | `results/new/figures/` |

当前已经完成并保留的复现结果位于 `results/already/`。读者重新运行命令时，默认输出到 `results/new/`。

## 仓库内容

### 源码

| 路径 | 主要结构 | 作用 |
| --- | --- | --- |
| `scrn_repro/` | `cli/`、`data/`、`model/`、`training/`、`utils/` | FP32 SCRN 的模型、数据退化、训练、测试、固定退化评估和基础指标计算。 |
| `scrn_brecq/` | `cli/`、`data/`、`model/`、`quant/`、`utils/` | SCRN 上的 BRECQ 权重量化、激活量化、mixed precision、评估、验证、资源估计和 packed 工具。 |

### 配置、脚本和测试

| 路径 | 主要结构 | 作用 |
| --- | --- | --- |
| `configs/` | `activation_quantization/baseline/`、`activation_quantization/ne009/` | 论文主线 W4A32、W4A8 original、W4A4 original 和 NE009 mixed precision 配置。 |
| `scripts/` | `figure_reproduction/` | 论文表格重评估、表格验证、表格对照导出、图件生成和总验证脚本。 |
| `tests/` | `reproduction/`、`scrn/`、`data/`、`brecq/` | 不依赖大数据和 checkpoint 的短时间回归测试。 |

### 数据、模型和结果

| 路径 | 主要结构 | 作用 |
| --- | --- | --- |
| `data/` | `manifests/`、`raw_segy/`、`intermediate/`、`full/` | GitHub 中的数据清单和目录锚点；完整数据由 `bundles/data/` 提供。 |
| `checkpoints/` | `fp32/`、`quantized/`、`packed/` | GitHub 中的模型目录锚点；实际模型由 `bundles/checkpoints/` 提供。 |
| `bundles/` | `data/`、`checkpoints/`、`figures/`、`results_reference/`、`tables/` | 本地完整离线包，Git 忽略。提供复现所需大文件资产和原论文目标图表。 |
| `results/` | `already/`、`new/` | 复现输出目录。`already/` 保存当前已完成结果，`new/` 留给读者重新复现。 |

更细的目录职责见各目录下的 `README.md`。

仓库结构总览：

```text
scrn_brecq_repro/
  README.md
  .gitignore
  environment.yml
  requirements.txt
  pyproject.toml

  scrn_repro/
    cli/
    data/
    model/
    training/
    utils/

  scrn_brecq/
    cli/
    data/
    model/
    quant/
    utils/

  configs/
    default_quant_config.json
    activation_quantization/
      baseline/
      ne009/

  scripts/
    figure_reproduction/

  tests/
    reproduction/
    scrn/
    data/
    brecq/

  data/
    manifests/
    raw_segy/
    intermediate/
    full/

  checkpoints/
    fp32/
    quantized/
    packed/

  results/
    already/
      figures/
      tables/
      evidence/
    new/
      figures/
      tables/
      evidence/

  bundles/        # 本地完整离线包，Git 忽略
```

## 资产边界

GitHub 不包含 `.npy`、`.pth`、`.pt`、`.ckpt`、`.jsonl`、`runs/`、完整数据集或 checkpoint。复现论文图表前，需要在仓库根目录准备完整包：

```text
bundles/
  data/
  checkpoints/
  figures/
  results_reference/
  tables/
```

其中：

| 路径 | 内容 |
| --- | --- |
| `bundles/data/full/` | train、calibration、test 三个最终主线数据集。 |
| `bundles/data/intermediate/` | FP32 示例图所需 `clear.npy` 和 `noise_and_miss.npy`。 |
| `bundles/checkpoints/` | FP32、W4A32、W4A8 original、W4A4 original、mixed precision、NE009 和 packed 资产。 |
| `bundles/results_reference/full_jsonl/` | 从原始仓库整理出的完整 fixed-grid 参考评估结果。 |
| `bundles/figures/` | 原论文最终目标图。 |
| `bundles/tables/` | 原论文表格目标值。 |

读者重新运行得到的新结果应写入 `results/new/`，不要写回 `bundles/`。

## 环境安装

```bash
conda env create -f environment.yml
conda activate quant
pip install -e .
```

也可以参考 `requirements.txt` 使用 pip 安装依赖。直接依赖为 `torch`、`numpy`、`matplotlib`、`scikit-image`、`segyio`。PyTorch 需要按本机 CUDA/驱动选择合适版本；当前验证环境为 `torch 2.10.0+cu128`。

## 快速检查

该检查不依赖完整数据、checkpoint 或 GPU：

```bash
PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m unittest discover -s tests -p 'test_*.py'
```

## 复现论文图件

最终图件共四张：

| 图件 | 输出 |
| --- | --- |
| FP32 单样本图 | `results/new/figures/fp32_example.png` |
| W4A32 selected-patch 图 | `results/new/figures/w4a32_visual_results.png` |
| W4A8 original selected-patch 图 | `results/new/figures/w4a8_visual_results.png` |
| W4A4 original selected-patch 图 | `results/new/figures/w4a4_visual_results.png` |

生成 FP32 示例图：

```bash
conda run -n quant python -B -m scrn_repro.cli.test_scrn \
  --checkpoint bundles/checkpoints/fp32/best.pth \
  --clean-path bundles/data/intermediate/clear.npy \
  --input-path bundles/data/intermediate/noise_and_miss.npy \
  --save-figure \
  --figure-output results/new/figures/fp32_example.png \
  --device cuda
```

生成三张量化 selected-patch 图：

```bash
conda run -n quant python -B scripts/figure_reproduction/make_selected_patch_visual_recovery.py \
  --figure-set all \
  --device cuda \
  --cuda-device-index 0
```

三张量化图使用论文最终选定 patch 组：

| 图件 | patch |
| --- | --- |
| W4A32 | `test_000376.npy`、`test_000388.npy`、`test_000397.npy` |
| W4A8 original | `test_000320.npy`、`test_000344.npy`、`test_000359.npy` |
| W4A4 original | `test_000376.npy`、`test_000388.npy`、`test_000397.npy` |

## 复现论文表格

论文表格使用完整测试集固定退化协议：

| 项 | 数值 |
| --- | ---: |
| test patch 数 | 478 |
| 退化条件数 | 25 |
| 样本条件组合数 | 11950 |
| seed | 20260507 |

重新生成表格评估数据：

```bash
conda run -n quant python -B scripts/reproduce_paper_table_metrics.py \
  --output-root results/new/evidence/full_jsonl \
  --manifest-json results/new/evidence/table_reproduction_manifest.json \
  --device cuda \
  --cuda-device-index 0
```

重复运行同一输出目录时增加 `--overwrite`。

验证表格指标：

```bash
conda run -n quant python -B scripts/verify_paper_tables.py \
  --repo-root . \
  --metrics-root results/new/evidence/full_jsonl \
  --output-json results/new/evidence/paper_table_reproduction_report.json
```

导出人可读表格对照：

```bash
conda run -n quant python -B scripts/export_paper_table_comparison.py \
  --input-json results/new/evidence/paper_table_reproduction_report.json \
  --output-md results/new/tables/paper_table_reproduction_comparison.md
```

该流程会生成：

| 输出 | 作用 |
| --- | --- |
| `results/new/evidence/full_jsonl/` | 本次重新评估的完整 metrics 和 per-sample JSONL。 |
| `results/new/evidence/table_reproduction_manifest.json` | 本次重评估对象、路径、环境和耗时记录。 |
| `results/new/evidence/paper_table_reproduction_report.json` | 表格验证 JSON 报告。 |
| `results/new/tables/paper_table_reproduction_comparison.md` | 论文值与复现值的 Markdown 对照表。 |

## 总验证

图件和表格都生成后，运行：

```bash
conda run -n quant python -B scripts/verify_paper_reproduction.py \
  --repo-root . \
  --metrics-root results/new/evidence/full_jsonl \
  --generated-figures-dir results/new/figures \
  --require-generated-figures \
  --output-json results/new/evidence/paper_reproduction_report.json
```

该命令检查：

- 论文表格指标。
- `bundles/figures/` 中的原论文目标图是否匹配内置 SHA256。
- `results/new/figures/` 中本次生成的四张图是否存在，并在报告中记录 SHA256。

## 当前已完成复现结果

仓库已保留一份当前复现结果：

| 内容 | 路径 |
| --- | --- |
| 四张复现图 | `results/already/figures/` |
| 表格复现对照 | `results/already/tables/paper_table_reproduction_comparison.md` |
| 表格验证报告 | `results/already/evidence/paper_table_reproduction_report.json` |
| 表格重评估 manifest | `results/already/evidence/table_reproduction_manifest.json` |

主表汇总如下，完整逐行对照见 `results/already/tables/paper_table_reproduction_comparison.md`。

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

原论文目标图 SHA256 如下。`results/already/figures/` 中的复现图用于视觉对照和脚本可复跑检查，二进制哈希可能因渲染环境或图像元数据存在差异。

| 图件 | SHA256 |
| --- | --- |
| `fp32_example.png` | `7d58f8377b0abf43d7d0a51212f24daf44326f1b020ae5713c10703fa864d4f9` |
| `w4a32_visual_results.png` | `4b6d5b354bae68199ed9ce34a1018e64307ff91b6b8b3b9d9d821dc88748abb5` |
| `w4a8_visual_results.png` | `8f9c8a655d4a7f7a5f67c02dbd67c1b740ba5b289d414e03b04b53179f19b23e` |
| `w4a4_visual_results.png` | `87173289a9b49f2f1077203c1926458d84a1dacf5fac44cfcd05616269bf56b7` |

## 从头生成数据和模型

这一部分用于复现实验产物来源，不属于快速复现默认流程。重新生成主线数据需要先按 `data/manifests/raw_segy_sources.csv` 准备原始 SEG-Y/SGY 到 `data/raw_segy/`。

生成数据集：

```bash
conda run -n quant python -B -m scrn_brecq.cli.prepare_scrn_paper_datasets \
  --protocol paper5-energy-filtered \
  --mode all \
  --raw-segy-dir data/raw_segy \
  --overwrite

conda run -n quant python -B -m scrn_brecq.cli.prepare_per_patch_normalized_datasets \
  --mode energy-filtered \
  --overwrite
```

训练 FP32 SCRN：

```bash
conda run -n quant python -B -m scrn_repro.cli.train_scrn \
  --dataset-dir data/full/scrn_paper5_energy_filtered_perpatch_absmax_train_10750 \
  --run-root runs/scrn_repro/train \
  --run-name paper5_fp32
```

下面的量化命令不只是生成简单 fake-quant 模型，也会执行对应的 BRECQ 重建过程：W4A32 执行权重重建，W4A8、W4A4 和 NE009 mixed precision 执行激活重建。

运行 W4A32 权重量化与权重重建：

```bash
conda run -n quant python -B -m scrn_brecq.cli.quantize_scrn \
  --config configs/default_quant_config.json \
  --device cuda \
  --gpus 0
```

运行 W4A8、W4A4 和 NE009 mixed precision 激活量化与激活重建：

```bash
conda run -n quant python -B -m scrn_brecq.cli.activation_only_quantize_scrn \
  --config configs/activation_quantization/baseline/w4a8-original.json \
  --device cuda \
  --gpus 0

conda run -n quant python -B -m scrn_brecq.cli.activation_only_quantize_scrn \
  --config configs/activation_quantization/baseline/w4a4-original.json \
  --device cuda \
  --gpus 0

conda run -n quant python -B -m scrn_brecq.cli.activation_only_quantize_scrn \
  --config configs/activation_quantization/ne009/ne007a-fixed.json \
  --device cuda \
  --gpus 0
```

## 目录说明

各一级目录下均有 `README.md` 说明该目录的子目录结构和文件作用。根 README 只提供仓库入口、资产边界和复现流程。
