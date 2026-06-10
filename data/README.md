# data 目录说明

本目录是数据文件的挂载位置，并保存公开数据清单。GitHub 仓库只保留说明、清单和目录锚点；实际 `.npy` 数据由完整包提供。

## 子目录作用

| 路径 | 作用 |
| --- | --- |
| `manifests/` | 保存数据来源、最终数据集摘要和数据准备流程说明。 |
| `raw_segy/` | 原始 SEG-Y/SGY 的本地挂载位置；当前仓库和完整包不直接包含原始数据。 |
| `intermediate/` | 中间数据和 FP32 示例图输入挂载位置，例如 `clear.npy` 与 `noise_and_miss.npy`。 |
| `full/` | 最终主线 train/calibration/test 数据集挂载位置。 |

## 文件作用

| 文件 | 作用 |
| --- | --- |
| `README.md` | 说明数据目录结构和数据挂载边界。 |
| `raw_segy/.gitkeep` | 保留原始数据挂载目录。 |
| `intermediate/.gitkeep` | 保留中间数据挂载目录。 |
| `full/.gitkeep` | 保留最终数据集挂载目录。 |
| `manifests/README.md` | 说明数据清单目录中的文件作用。 |
| `manifests/raw_segy_sources.csv` | 记录从源重新准备原始 SEG-Y/SGY 时需要的来源清单。 |
| `manifests/final_dataset_summary.csv` | 记录最终主线 train/calibration/test 数据集摘要。 |
| `manifests/DATA_PREPARATION.md` | 记录从原始 SEG-Y 到最终数据集的处理流程。 |
