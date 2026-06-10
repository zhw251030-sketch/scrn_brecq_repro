# 数据准备说明

最终主线数据来自五个 SEG-Y/SGY 文件，先生成 paper-style energy-filtered 中间数据集，再生成 per-patch absmax 归一化后的 train/calibration/test 数据集。

## 原始 SEG-Y

当前 GitHub 仓库和完整包不直接包含原始 SEG-Y/SGY。若需要从源重新生成数据，应按以下清单另行准备到 `data/raw_segy/`：

| 文件 | 字节数 | 用途 |
| --- | ---: | --- |
| `1997_2.5D_shots.segy` | 175046160 | train、calibration |
| `7m_shots_0201_0329.segy` | 947884560 | train、calibration |
| `Anisotropic_FD_Model_Shots_part1.sgy` | 1937603600 | train、calibration、test |
| `Kerry3D.segy` | 1107042960 | train、calibration、test |
| `shots0001_0200.segy` | 1980212400 | train、calibration、test |

## 生成中间 energy-filtered 数据

```bash
python -m scrn_brecq.cli.prepare_scrn_paper_datasets \
  --protocol paper5-energy-filtered \
  --mode all \
  --raw-segy-dir data/raw_segy \
  --overwrite
```

默认输出：

- `data/intermediate/scrn_paper5_energy_filtered_train_10750/`
- `data/intermediate/scrn_paper5_energy_filtered_cali_1024_stratified/`
- `data/intermediate/scrn_paper5_energy_filtered_test_478/`

关键协议：

- seed：`20260507`
- patch size：`128 x 128`
- stride：`48 x 48`
- energy filter：`min_std=0.001`，`min_absmax=0.001`，拒绝全零和非有限值 patch
- train augmentation：原始 patch 加 4 个 seeded geometric augmentation
- calibration：从 train manifest 分层抽样 1024 个原始 train patch
- test：使用非重叠区域，不做 augmentation

## 生成最终 per-patch absmax 数据

```bash
python -m scrn_brecq.cli.prepare_per_patch_normalized_datasets \
  --mode energy-filtered \
  --overwrite
```

默认输出：

- `data/full/scrn_paper5_energy_filtered_perpatch_absmax_train_10750/`
- `data/full/scrn_paper5_energy_filtered_perpatch_absmax_cali_1024_stratified/`
- `data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478/`

归一化协议：

- normalization method：`per_patch_absmax`
- formula：`normalized = patch / max(abs(patch))`
- restoration：`restored = normalized * normalization_scale`
- calibration 数据直接按 `train_file` 复制对应 normalized train patch，并保留 scale 信息

## 最终主线数据摘要

| split | dataset_type | 样本数 | 配比 |
| --- | --- | ---: | --- |
| train | `paper_style_energy_filtered_train_perpatch_absmax` | 10750 | `1997_2.5D_shots=300; 7m_shots_0201=3355; Anisotropic_FD_Model=750; Kerry3D=480; Shots0001_0200=5865` |
| calibration | `paper_style_energy_filtered_calibration_perpatch_absmax` | 1024 | `1997_2.5D_shots=28; 7m_shots_0201=320; Anisotropic_FD_Model=71; Kerry3D=46; Shots0001_0200=559` |
| test | `paper_style_energy_filtered_test_perpatch_absmax` | 478 | `Anisotropic=75; Kerry3D=16; Shots0001=387` |

## 校验

完整包中可检查最终数据数量：

```bash
find data/full/scrn_paper5_energy_filtered_perpatch_absmax_train_10750 -name '*.npy' | wc -l
find data/full/scrn_paper5_energy_filtered_perpatch_absmax_cali_1024_stratified -name '*.npy' | wc -l
find data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478 -name '*.npy' | wc -l
```

期望分别为 `10750`、`1024`、`478`。
