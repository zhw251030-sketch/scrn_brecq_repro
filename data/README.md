# 数据

本目录用于区分 GitHub 公开仓库和完整离线包的数据边界。

## GitHub 内容

GitHub 只跟踪：

- 本 README。
- `data/manifests/` 下的小型说明和 CSV 清单。
- 数据生成源码：`scrn_brecq/data/paper_scrn_datasets.py`、`scrn_brecq/data/per_patch_normalization.py`。
- 数据生成命令入口：`scrn_brecq/cli/prepare_scrn_paper_datasets.py`、`scrn_brecq/cli/prepare_per_patch_normalized_datasets.py`。

GitHub 不包含 `.segy`、`.sgy`、`.npy` 或完整 `manifest.json`。

## 完整包内容

当前完整离线包应包含：

- `data/intermediate/clear.npy` 和 `data/intermediate/noise_and_miss.npy`：FP32 示例图所需默认样本。
- `data/full/`：论文主线使用的最终 per-patch absmax 数据集。

大型数组由 Git 忽略，只进入完整包。原始 SEG-Y/SGY 不进入当前 GitHub 仓库或完整包；如需从源重新生成数据，应按 `data/manifests/raw_segy_sources.csv` 另行准备到 `data/raw_segy/`。

## 最终主线数据集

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

以下命令只用于从源重新生成数据。运行前需自行准备原始 SEG-Y/SGY 到 `data/raw_segy/`：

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

读取 SEG-Y 需要安装 `segyio`。上述命令使用相对路径，不依赖本机绝对路径。
