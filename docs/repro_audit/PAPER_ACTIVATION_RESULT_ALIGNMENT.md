# 论文激活量化结果口径修正

日期：2026-06-09

## 定位

本文档记录阶段 11B 对论文 W4A8/W4A4 主实验口径的修正。修正目标是让公开仓库、完整包、图件来源和复现命令统一对应论文真实结果，而不是误用后续 NE009 selector/search realization 结果。

## 修正结论

- 论文 W4A8/W4A4 主表和图件对应 NE000 原始激活量化实验。
- `w4a8-fixed` 与 `w4a4-fixed` 属于 NE009 selector/search realization 结果，不作为论文原始 W4A8/W4A4 主实验来源。
- `w4a4-fixed` 不是纯 W4A4，而是在 W4A4 峰值显存约束下加入局部 A8 的 mixed-precision realization。
- `w4a4-fixed` 的理论 peak memory 仍可等于 W4A4，是因为局部 A8 不主要落在决定峰值的 stage-output 路径上。

## 源结果

| 对象 | source eval | pre SNR | pre SSIM | final SNR | final SSIM | 论文报告值 |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| `w4a8-original` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE000_0_normalized_w4a8_activation_reconstruction/eval/20260509_221644_normalized_w4a8_tensor_a5000_grid478_seed20260507/metrics.json` | 17.372734 | 0.962674 | 17.449507 | 0.962868 | 17.45 / 0.9629 |
| `w4a4-original` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE000_2_normalized_w4a4_activation_reconstruction_probe/eval/20260509_234948_normalized_w4a4_tensor_a5000_grid478_seed20260507/metrics.json` | 11.172733 | 0.941492 | 12.914963 | 0.939563 | 12.92 / 0.9396 |

固定网格评估规模为 478 个 test 样本乘 25 个缺失率/噪声条件，总样本条件数为 11950。

## 完整包新增资产

阶段 11B 已将以下大文件或完整结果复制到被 Git 忽略的完整包目录。

| 类型 | 目标 |
| --- | --- |
| W4A8 checkpoint | `bundles/scrn_brecq_repro_full/checkpoints/quantized/activation_baseline/w4a8-original/` |
| W4A4 checkpoint | `bundles/scrn_brecq_repro_full/checkpoints/quantized/activation_baseline/w4a4-original/` |
| W4A8 完整结果 | `bundles/scrn_brecq_repro_full/results_reference/full_jsonl/activation_baseline/w4a8-original/` |
| W4A4 完整结果 | `bundles/scrn_brecq_repro_full/results_reference/full_jsonl/activation_baseline/w4a4-original/` |
| W4A8 verification | `bundles/scrn_brecq_repro_full/results_reference/verification/activation_baseline/w4a8-original/` |
| W4A4 verification | `bundles/scrn_brecq_repro_full/results_reference/verification/activation_baseline/w4a4-original/` |

这些资产不进入 GitHub；完整包 SHA256 会在本阶段末尾重新生成并验证。

阶段 11B 验证结果：

- `SHA256SUMS.txt` 已在阶段 11C 后续补齐大文件后再次重新生成，当时条目数为 12392；阶段 11D 补齐默认评估样本后，当前条目数为 12394。
- `sha256sum -c SHA256SUMS.txt` 全部通过。
- 完整包当前包含 checkpoint `.pth` 19 个、完整 `per_sample_metrics.jsonl` 9 个、评测 `metrics.json` 9 个、verification JSON 10 个。

## GitHub 轻量修正

阶段 11B 更新以下轻量文件：

- `configs/activation_quantization/baseline/w4a8-original.json`
- `configs/activation_quantization/baseline/w4a4-original.json`
- `results_reference/metrics/main_metrics_summary.csv`
- `results_reference/metrics/main_metrics_summary.json`
- `results_reference/summaries/result_source_map.md`
- `results_reference/summaries/checkpoint_source_map.md`
- `results_reference/paper_tables/table_metric_mapping.csv`
- `paper_artifacts/FIGURE_SOURCE_MAP.md`
- `paper_artifacts/experiments/ch4_3_exp01_w4a8_visual_recovery/experiment_info.json`
- `paper_artifacts/experiments/ch4_3_exp02_w4a4_visual_recovery/experiment_info.json`
- `README.md`
- `docs/REPRODUCTION_REPORT.md`
- `docs/REPRODUCTION_FULL_REPORT.md`
- `docs/PAPER_REPRO_MAPPING.md`
- `docs/CHECKPOINT_RESULT_AUDIT.md`
- `docs/FULL_BUNDLE_ASSET_PLAN.md`

## 未做事项

- 本阶段不重跑 W4A8/W4A4 激活量化。
- 本阶段不重跑全量 fixed-grid eval。
- 本阶段不重新生成最终论文图件，只修正图件来源和完整包资产边界。
- 本阶段不删除 NE009 `w4a8-fixed` 或 `w4a4-fixed` 资产；它们仍作为 selector/search realization 参考对象保留。
