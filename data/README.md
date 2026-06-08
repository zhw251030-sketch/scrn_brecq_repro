# 数据

本目录用于区分 GitHub 公开仓库和完整离线复现包的数据边界。

## GitHub 内容

GitHub 只跟踪：

- 本 README。
- `data/manifests/` 下的小型说明和 CSV 清单。
- 生成数据所需的源码：`scrn_brecq/data/paper_scrn_datasets.py`、`scrn_brecq/data/per_patch_normalization.py`。
- 生成数据所需的命令入口：`scrn_brecq/cli/prepare_scrn_paper_datasets.py`、`scrn_brecq/cli/prepare_per_patch_normalized_datasets.py`。

GitHub 不包含 `.segy`、`.sgy`、`.npy`、完整 `manifest.json` 或校验和结果文件。

## 完整包内容

完整离线包应包含：

- `data/raw_segy/`：五个原始 SEG-Y/SGY 文件。
- `data/intermediate/`：从原始 SEG-Y 生成最终主线数据集时需要的中间 energy-filtered 数据。
- `data/full/`：论文主线使用的最终 per-patch absmax 数据集。
- `data/manifests/`：本目录下的小型清单，以及完整包生成后的 `SHA256SUMS.txt`。

大型数组和 SEG-Y 文件由 Git 忽略，只能进入完整包。

## 最终主线数据集

阶段 6 确认的最终主线数据集为：

| split | 完整包目标目录 | 样本数 |
| --- | --- | ---: |
| train | `data/full/scrn_paper5_energy_filtered_perpatch_absmax_train_10750/` | 10750 |
| calibration | `data/full/scrn_paper5_energy_filtered_perpatch_absmax_cali_1024_stratified/` | 1024 |
| test | `data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478/` | 478 |

详细来源、大小和配比见：

- `data/manifests/raw_segy_sources.csv`
- `data/manifests/final_dataset_summary.csv`
- `data/manifests/DATA_PREPARATION.md`

## 数据生成命令

完整包中放入原始 SEG-Y 后，可按以下顺序生成最终主线数据：

```bash
python -m scrn_brecq.cli.prepare_scrn_paper_datasets \
  --protocol paper5-energy-filtered \
  --mode all \
  --raw-segy-dir data/raw_segy \
  --overwrite
```

```bash
python -m scrn_brecq.cli.prepare_per_patch_normalized_datasets \
  --mode energy-filtered \
  --overwrite
```

读取 SEG-Y 需要安装 `segyio`。上述命令默认使用相对路径，不依赖本机绝对路径。
