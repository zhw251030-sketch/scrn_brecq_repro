# GitHub 复现报告

本文档面向公开 GitHub 仓库，说明在完整包资产就位后如何复现论文主表和最终实验图件。

论文所有表格的覆盖类型、证据来源和验证策略见 `results_reference/paper_tables/paper_table_coverage.csv`；当前脚本直接验证其中的实验质量 SNR/SSIM 表格。

## 复现范围

GitHub 保留：

- SCRN FP32 与 BRECQ 量化源码。
- 论文主线配置。
- 表格验证脚本和图件验证脚本。
- 轻量指标摘要和来源映射。
- 不依赖大文件的短时间测试。

GitHub 不保留：

- 原始 SEG-Y/SGY。
- NumPy 数据集。
- checkpoint。
- 完整 JSONL。
- 最终 PNG 图件。
- 本地 `runs/` 输出和完整离线包。

## 数据协议

论文主表使用完整测试集固定退化协议：

| 项目 | 数值 |
| --- | ---: |
| test patch 数 | 478 |
| 退化条件数 | 25 |
| 样本条件组合数 | 11950 |
| seed | 20260507 |

完整包需要提供：

- `data/full/scrn_paper5_energy_filtered_perpatch_absmax_train_10750/`
- `data/full/scrn_paper5_energy_filtered_perpatch_absmax_cali_1024_stratified/`
- `data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478/`

原始 SEG-Y/SGY 不进入当前完整包；如需从源重新生成数据，按 `data/manifests/raw_segy_sources.csv` 另行准备到 `data/raw_segy/`。

## 表格复现结果

表格验证入口：

```bash
python scripts/verify_paper_tables.py --repo-root .
```

当前表格复现验证共检查 39 行固定退化 SNR/SSIM，覆盖主质量表、人工 mixed precision 表、显存约束搜索表和主汇总表。下表列出主汇总对象：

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

说明：论文中的 W4A8/W4A4 主实验使用原始统一激活量化结果；`w4a8-fixed` 和 `w4a4-fixed` 是 NE009 selector/search realization 结果，不替代原始 W4A8/W4A4。

## 图件复现结果

最终论文实验图件为四张：

| 图件 | SHA256 |
| --- | --- |
| `fp32_example.png` | `7d58f8377b0abf43d7d0a51212f24daf44326f1b020ae5713c10703fa864d4f9` |
| `w4a32_visual_results.png` | `4b6d5b354bae68199ed9ce34a1018e64307ff91b6b8b3b9d9d821dc88748abb5` |
| `w4a8_visual_results.png` | `8f9c8a655d4a7f7a5f67c02dbd67c1b740ba5b289d414e03b04b53179f19b23e` |
| `w4a4_visual_results.png` | `87173289a9b49f2f1077203c1926458d84a1dacf5fac44cfcd05616269bf56b7` |

三张量化图均为 selected-patch 图，不是 single-shot/full-shot 图。

| 图件 | patch |
| --- | --- |
| W4A32 | `test_000376.npy`、`test_000388.npy`、`test_000397.npy` |
| W4A8 original | `test_000320.npy`、`test_000344.npy`、`test_000359.npy` |
| W4A4 original | `test_000376.npy`、`test_000388.npy`、`test_000397.npy` |

生成三张量化图：

```bash
python paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py \
  --device cpu
```

## 总验证命令

```bash
python scripts/verify_paper_reproduction.py \
  --repo-root . \
  --require-paper-reference \
  --require-generated-figures
```

该命令同时检查论文表格、完整包最终图件、本地论文参考图和本地已生成图件。若只检查完整包和轻量结果，可去掉两个 `--require-*` 参数。

## 来源文件

- `results_reference/metrics/main_metrics_summary.csv`
- `results_reference/paper_tables/table_metric_mapping.csv`
- `results_reference/summaries/result_source_map.md`
- `results_reference/summaries/checkpoint_source_map.md`
- `paper_artifacts/FIGURE_SOURCE_MAP.md`
- `paper_artifacts/final_figures/FIGURE_MANIFEST.md`
- `docs/CHECKPOINT_RESULT_AUDIT.md`
