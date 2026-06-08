# 阶段 10B 数据资产复制验收

## 基本信息

- 阶段编号：10B
- 阶段名称：完整包数据资产复制
- 对应计划：`docs/MIGRATION_PLAN.md` 阶段 10
- 对应提交：`文档：记录完整包数据资产复制`
- 审查日期：2026-06-09

## 阶段目标

本阶段目标是把完整离线包必选数据资产复制到 `bundles/scrn_brecq_repro_full/`，包括五个原始 SEG-Y/SGY 文件和三份最终主线 per-patch absmax 数据集。

本阶段不复制中间数据，不复制 checkpoint、完整 JSONL、verification 输出或最终图件，不生成 SHA256。

## 完成范围

已复制到完整包目录：

```text
bundles/scrn_brecq_repro_full/data/raw_segy/
bundles/scrn_brecq_repro_full/data/full/
```

原始 SEG-Y/SGY：

| 文件 | 字节数 | 状态 |
| --- | ---: | --- |
| `1997_2.5D_shots.segy` | 175046160 | 已复制 |
| `7m_shots_0201_0329.segy` | 947884560 | 已复制 |
| `Anisotropic_FD_Model_Shots_part1.sgy` | 1937603600 | 已复制 |
| `Kerry3D.segy` | 1107042960 | 已复制 |
| `shots0001_0200.segy` | 1980212400 | 已复制 |

最终主线数据集：

| 目录 | `.npy` 数量 | 状态 |
| --- | ---: | --- |
| `scrn_paper5_energy_filtered_perpatch_absmax_train_10750/` | 10750 | 已复制 |
| `scrn_paper5_energy_filtered_perpatch_absmax_cali_1024_stratified/` | 1024 | 已复制 |
| `scrn_paper5_energy_filtered_perpatch_absmax_test_478/` | 478 | 已复制 |

## 迁移后结构

```text
bundles/scrn_brecq_repro_full/
  data/
    raw_segy/
      1997_2.5D_shots.segy
      7m_shots_0201_0329.segy
      Anisotropic_FD_Model_Shots_part1.sgy
      Kerry3D.segy
      shots0001_0200.segy
    full/
      scrn_paper5_energy_filtered_perpatch_absmax_train_10750/
      scrn_paper5_energy_filtered_perpatch_absmax_cali_1024_stratified/
      scrn_paper5_energy_filtered_perpatch_absmax_test_478/
```

## 文件足够性判断

| 功能块 | 当前文件 | 是否足够 | 依据 | 后续依赖 |
| --- | --- | --- | --- | --- |
| 原始数据复现 | `data/raw_segy/` 五个 SEG-Y/SGY | 足够 | 覆盖阶段 6 确认的五源集合 | 阶段 10E 生成 SHA256 |
| FP32 训练数据 | train 10750 数据集 | 足够 | `.npy` 数量为 10750 | 阶段 10E 生成 SHA256 |
| BRECQ 校准数据 | calibration 1024 数据集 | 足够 | `.npy` 数量为 1024 | 阶段 10E 生成 SHA256 |
| 固定网格评估数据 | test 478 数据集 | 足够 | `.npy` 数量为 478 | 阶段 10C checkpoint/JSONL，阶段 10E SHA256 |
| 中间数据 | 未复制 | 当前主线足够 | 原始 SEG-Y 和最终数据集已覆盖复现链条 | 用户如需要可后续单独追加 |

## 当前可验证内容

已执行验证：

- 原始 SEG-Y/SGY 目标文件大小与阶段 6 清单一致。
- train/cali/test `.npy` 数量分别为 `10750`、`1024`、`478`。
- `rsync -ain` dry-run 对原始 SEG-Y/SGY 无输出。
- `rsync -ain` dry-run 对三份最终主线数据集无输出。
- `bundles/scrn_brecq_repro_full/` 被 Git 忽略，未进入 GitHub 跟踪。
- `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m unittest discover -s tests -p 'test_*.py'` 运行 96 个测试，结果为 `OK`。
- 源仓库状态检查无输出，源仓库未被修改。

## 当前不可验证内容

本阶段暂不能验证：

- 数据 SHA256 校验和。
- checkpoint 与数据的最终评估结果。
- 图件脚本是否能基于完整包数据生成最终图件。

这些内容留到阶段 10C 到 10E。

## 明确排除内容

- `data/intermediate/` 中间数据不默认复制。
- checkpoint、完整 JSONL、verification 和最终图件不在本阶段复制。
- `bundles/` 下的大文件不进入 GitHub。

## 风险与待确认问题

- 完整包目前已有数据资产，后续阶段复制 checkpoint 和 JSONL 时应继续写入同一根目录。
- 阶段 10E 必须生成 `SHA256SUMS.txt`，至少覆盖本阶段复制的数据文件和 manifest。
- 若用户后续要求支持从中间数据快速重建最终数据集，需要单独确认并追加复制 `data/intermediate/`。

## 进入下一阶段条件

- 用户确认阶段 10B 数据复制结果。
- 可进入阶段 10C：复制 checkpoint、完整 JSONL、verification 和资源分析文件。
