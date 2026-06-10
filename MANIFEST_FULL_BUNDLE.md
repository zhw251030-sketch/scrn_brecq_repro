# 完整离线包清单

本文档记录完整离线包应比 GitHub 仓库额外包含的内容。完整包目标是支持不联网复现论文表格、最终实验图件和关键模型验证。

## 完整包原则

- 完整包包含论文复现所需的大文件资产：原始 SEG-Y、最终数据集、checkpoint、完整 JSONL、verification 输出、最终图件和 SHA256 校验和。
- 完整包不包含重复 run、失败 run、临时 probe/smoke run、缓存或与论文图表无关的历史开发产物。
- GitHub 中的源码、配置、README、测试和文档应随完整包一起保留。
- 每次新增或替换完整包大文件后，需要重新生成并验证 `SHA256SUMS.txt`。

## 完整包根目录

默认完整包根目录为：

```text
bundles/scrn_brecq_repro_full/
```

该目录受 `.gitignore` 保护，不进入 GitHub。

## 数据资产

完整包应包含：

- `data/raw_segy/1997_2.5D_shots.segy`
- `data/raw_segy/7m_shots_0201_0329.segy`
- `data/raw_segy/Anisotropic_FD_Model_Shots_part1.sgy`
- `data/raw_segy/Kerry3D.segy`
- `data/raw_segy/shots0001_0200.segy`
- `data/full/scrn_paper5_energy_filtered_perpatch_absmax_train_10750/`
- `data/full/scrn_paper5_energy_filtered_perpatch_absmax_cali_1024_stratified/`
- `data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478/`
- `data/intermediate/scrn_main_test/clear.npy`
- `data/intermediate/scrn_main_test/noise_and_miss.npy`

可选保留的中间数据：

- `data/intermediate/scrn_paper5_energy_filtered_train_10750/`
- `data/intermediate/scrn_paper5_energy_filtered_cali_1024_stratified/`
- `data/intermediate/scrn_paper5_energy_filtered_test_478/`

数据生成说明随 GitHub 保留在 `data/manifests/`。

## Checkpoint 资产

完整包应包含论文表格、图件和模型验证需要的 checkpoint：

| 目标目录 | 内容 |
| --- | --- |
| `checkpoints/fp32/paper5/` | FP32 `best.pth` |
| `checkpoints/quantized/w4a32-single/` | W4A32 单卡 pre-recon、weight-recon、final |
| `checkpoints/quantized/w4a32/` | W4A32 分布式重跑旁证 |
| `checkpoints/quantized/activation_baseline/w4a8-original/` | 论文原始 W4A8 pre-act-recon 和 final |
| `checkpoints/quantized/activation_baseline/w4a4-original/` | 论文原始 W4A4 pre-act-recon 和 final |
| `checkpoints/quantized/activation_granularity/ne006r-rerun2/` | 原始 A4-G4 低显存参考 |
| `checkpoints/quantized/mixed_precision/ne007a-original/` | 人工 mixed precision NE007a |
| `checkpoints/quantized/mixed_precision/ne007b-original/` | 人工 mixed precision NE007b |
| `checkpoints/quantized/mixed_precision/ne007c-original/` | 人工 mixed precision NE007c |
| `checkpoints/quantized/ne009/w4a4-fixed/` | NE009 selector realization W4A4-fixed |
| `checkpoints/quantized/ne009/w4a8-fixed/` | NE009 selector realization W4A8-fixed |
| `checkpoints/quantized/ne009/ne006r-fixed/` | NE009 低显存参考 |
| `checkpoints/quantized/ne009/budget-500/` | NE009 500 MiB 预算方案 |
| `checkpoints/quantized/ne009/ne007a-fixed/` | 论文 W4A4 + 选择性 A8 主方案 |
| `checkpoints/packed/w4a32/` | W4A32 packed 部署格式 |
| `checkpoints/packed/w4a8/` | W4A8 packed 部署格式 |
| `checkpoints/packed/w4a4/` | W4A4 packed 部署格式 |

可选补充 checkpoint：

- `checkpoints/quantized/ne009/budget-640/`
- `checkpoints/quantized/ne009/budget-680/`
- `checkpoints/quantized/ne009/ne007g-fixed/`
- `checkpoints/quantized/ne009/ne007i-fixed/`
- `checkpoints/quantized/ne009/ne007c-fixed/`

论文主实验中的 `W4A8` 和 `W4A4` 指原始统一激活量化配置；`w4a8-fixed` 和 `w4a4-fixed` 是 NE009 selector/search realization 结果，不能混写。

## 完整结果资产

完整包应包含：

- `results_reference/full_jsonl/fp32/`
- `results_reference/full_jsonl/w4a32-single/`
- `results_reference/full_jsonl/w4a32/`
- `results_reference/full_jsonl/activation_baseline/w4a8-original/`
- `results_reference/full_jsonl/activation_baseline/w4a4-original/`
- `results_reference/full_jsonl/activation_granularity/ne006r-rerun2/`
- `results_reference/full_jsonl/mixed_precision/ne007a-original/`
- `results_reference/full_jsonl/mixed_precision/ne007b-original/`
- `results_reference/full_jsonl/mixed_precision/ne007c-original/`
- `results_reference/full_jsonl/ne009/`
- `results_reference/verification/`
- `results_reference/resource_analysis/ne008/`

表格验证要求主表对象的 `per_sample_metrics.jsonl` 行数为 `478 x 25 = 11950`。GitHub 只保留轻量 CSV/JSON 摘要和 source map。

## 最终图件

完整包应包含四张最终实验图：

- `paper_artifacts/final_figures/fp32_example.png`
- `paper_artifacts/final_figures/w4a32_visual_results.png`
- `paper_artifacts/final_figures/w4a8_visual_results.png`
- `paper_artifacts/final_figures/w4a4_visual_results.png`

当前最终图件 SHA256：

| 图件 | SHA256 |
| --- | --- |
| `fp32_example.png` | `7d58f8377b0abf43d7d0a51212f24daf44326f1b020ae5713c10703fa864d4f9` |
| `w4a32_visual_results.png` | `4b6d5b354bae68199ed9ce34a1018e64307ff91b6b8b3b9d9d821dc88748abb5` |
| `w4a8_visual_results.png` | `8f9c8a655d4a7f7a5f67c02dbd67c1b740ba5b289d414e03b04b53179f19b23e` |
| `w4a4_visual_results.png` | `87173289a9b49f2f1077203c1926458d84a1dacf5fac44cfcd05616269bf56b7` |

模型结构图和未用于论文实验复现的候选 PNG/PDF 不默认进入完整包。

## 论文复现验证

完整包内应能运行：

```bash
python scripts/verify_paper_tables.py --repo-root .
```

完整图表闭合验证：

```bash
python scripts/verify_paper_reproduction.py \
  --repo-root . \
  --require-paper-reference \
  --require-generated-figures
```

其中 `--require-paper-reference` 需要本地 `paper/figures/` 参考图；`--require-generated-figures` 需要先用仓库脚本生成对应图件输出。

## 校验和

完整包根目录应包含：

- `SHA256SUMS.txt`

当前完整包已生成并验证过 SHA256；若后续移动、替换或新增任何大文件，需要重新生成该文件，并运行：

```bash
sha256sum -c --quiet SHA256SUMS.txt
```

## 明确排除

- 重复 run。
- 失败 run。
- 临时 smoke/probe run。
- `__pycache__/`、`.pytest_cache/`、conda 环境目录、pip 缓存。
- 非论文最终图件目录中的候选 PNG/PDF。
- 与论文表格、最终图件、checkpoint 验证无关的历史开发日志。
