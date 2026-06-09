# 结果来源映射

## 定位

本文档记录阶段 7B 公开轻量结果摘要对应的源仓库 metrics、summary、完整 JSONL 和后续完整包目标。GitHub 不包含完整 JSONL，也不复制原始 run 目录。

## 主表结果

| object_id | GitHub 摘要 | source metrics | source JSONL | 完整包目标 |
| --- | --- | --- | --- | --- |
| `fp32` | `results_reference/metrics/main_metrics_summary.*` | `SCRN_BRECQ_app/scrn_repro/runs/test_multi/20260508_212429_fp32_nodecay_matching_normalized_grid478_seed20260507/metrics.json` | 同目录 `per_sample_metrics.jsonl` | `results_reference/full_jsonl/fp32/` |
| `w4a32` | `results_reference/metrics/main_metrics_summary.*` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/E009_normalized_w4a32_dist4_global128_probe/eval/20260509_202444_normalized_w4a32_dist4_bsz32_global128_grid478_seed20260507/metrics.json` | 同目录 `per_sample_metrics.jsonl` | `results_reference/full_jsonl/w4a32/` |
| `w4a8-original` | `results_reference/metrics/main_metrics_summary.*` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE000_0_normalized_w4a8_activation_reconstruction/eval/20260509_221644_normalized_w4a8_tensor_a5000_grid478_seed20260507/metrics.json` | 同目录 `per_sample_metrics.jsonl` | `results_reference/full_jsonl/activation_baseline/w4a8-original/` |
| `ne007a-fixed` | `results_reference/metrics/main_metrics_summary.*`、`results_reference/metrics/ne009_selector_summary.csv` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/eval/20260518_163711_ne009_ne007a_fixed_grid478_seed20260507/metrics.json` | 同目录 `per_sample_metrics.jsonl` | `results_reference/full_jsonl/ne009/ne007a-fixed/` |
| `w4a4-original` | `results_reference/metrics/main_metrics_summary.*` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE000_2_normalized_w4a4_activation_reconstruction_probe/eval/20260509_234948_normalized_w4a4_tensor_a5000_grid478_seed20260507/metrics.json` | 同目录 `per_sample_metrics.jsonl` | `results_reference/full_jsonl/activation_baseline/w4a4-original/` |

## Selector 补充结果

| object_id | GitHub 摘要 | source metrics | 完整包 JSONL 策略 |
| --- | --- | --- | --- |
| `ne006r-fixed` | `results_reference/metrics/ne009_selector_summary.csv` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/eval/20260518_155150_ne009_ne006r_fixed_grid478_seed20260507/metrics.json` | 保留 |
| `w4a4-fixed` | `results_reference/metrics/ne009_selector_summary.csv` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/eval/20260518_155150_ne009_w4a4_fixed_grid478_seed20260507/metrics.json` | 保留，NE009 realization，不作为论文原始 W4A4 主表来源 |
| `budget-500` | `results_reference/metrics/ne009_selector_summary.csv` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/eval/20260518_155150_ne009_budget_500_grid478_seed20260507/metrics.json` | 保留 |
| `ne007b-fixed` | `results_reference/metrics/ne009_selector_summary.csv` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/eval/20260518_155150_ne009_ne007b_fixed_grid478_seed20260507/metrics.json` | 不默认保留，只保留负结果摘要 |
| `budget-640` | `results_reference/metrics/ne009_selector_summary.csv` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/eval/20260518_163711_ne009_budget_640_grid478_seed20260507/metrics.json` | 待确认 |
| `budget-680` | `results_reference/metrics/ne009_selector_summary.csv` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/eval/20260518_163711_ne009_budget_680_grid478_seed20260507/metrics.json` | 待确认 |
| `ne007g-fixed` | `results_reference/metrics/ne009_selector_summary.csv` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/eval/20260518_173503_ne009_ne007g_fixed_grid478_seed20260507/metrics.json` | 待确认 |
| `ne007i-fixed` | `results_reference/metrics/ne009_selector_summary.csv` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/eval/20260518_173503_ne009_ne007i_fixed_grid478_seed20260507/metrics.json` | 待确认 |
| `ne007c-fixed` | `results_reference/metrics/ne009_selector_summary.csv` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/eval/20260518_173503_ne009_ne007c_fixed_grid478_seed20260507/metrics.json` | 待确认 |
| `w4a8-fixed` | `results_reference/metrics/ne009_selector_summary.csv` | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/eval/20260518_180215_ne009_w4a8_fixed_grid478_seed20260507/metrics.json` | 保留，NE009 realization，不作为论文原始 W4A8 主表来源 |

## 资源与显存来源

| 用途 | source file | GitHub 策略 | 完整包策略 |
| --- | --- | --- | --- |
| W4A32 存储统计 | `SCRN_BRECQ_app/scrn_brecq/runs/quant/20260509_182611_normalized_w4a32_1024cali_w20000_dist4_bsz32_global128/metrics.json` | 后续可生成 storage summary | 保留 summary/verification |
| W4A32 summary | 同 run 的 `summary.md` | 后续可精简摘录 | 保留 |
| NE008 theoretical packed memory | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE008_memory_profiling/deployment_estimates/20260518_004624_ne008h_existing_ne007_all_candidate_deployment_estimate/model_deployment_estimates.json` | 只保留 selector summary 中的 peak MiB | 保留原始 JSON |
| NE008 budget search | `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE008_memory_profiling/multi_baseline_a8_search/20260518_132947_ne008h_2_budget_sweep_protocol_v1_budget_fill_final/combined_policy_summary.json` | 只保留 budget peak MiB | 保留原始 JSON |

## 排除规则

- `per_sample_metrics.jsonl` 不进入 GitHub，只进入完整包。
- 名称包含 `smoke` 的 run 不进入 GitHub 或完整包。
- 失败 run、重复 run、临时 probe run、单样本 `.npy`、缓存和整段 `runs/` 目录不迁移。
