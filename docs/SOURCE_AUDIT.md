# 源仓库审计

审计日期：2026-06-08

审计范围：`SCRN_BRECQ_app/`

本阶段只读检查源仓库，不迁移源码、数据、模型检查点或实验输出。本文用于后续逐阶段迁移时判断哪些文件进入 GitHub，哪些文件只进入完整包，哪些文件应排除。

## 总体结论

源仓库是开发型仓库，包含可复现论文结果所需的核心源码、配置、数据处理脚本、模型检查点和实验结果，也包含大量历史运行、临时探针、冒烟测试、缓存和开发日志。新仓库不应整目录复制，应按模块和用途小步迁移。

初步分类如下：

| 类别 | 结论 |
| --- | --- |
| SCRN FP32 复现源码 | 进入 GitHub，后续迁移到 `scrn_repro/` |
| BRECQ 核心量化源码 | 进入 GitHub，后续迁移到 `scrn_brecq/` |
| 论文必要配置 | 进入 GitHub，后续迁移到 `configs/` |
| 非冒烟测试 | 进入 GitHub，后续迁移到 `tests/` |
| 论文主表 metrics、summary、小型参考 JSON | 进入 GitHub，后续迁移到 `results_reference/` |
| 原始 SEG-Y、最终主线 NumPy 数据集 | 只进入完整包 |
| FP32 与量化模型检查点 | 只进入完整包，复制前先列清单 |
| 完整 JSONL、checkpoint 验证输出、最终图件 | 只进入完整包 |
| 冒烟测试、失败运行、重复运行、缓存、`__pycache__` | 排除 |
| 旧顶层兼容入口 | 排除 |

## 规模概况

源目录约 `7.4G`。主要体量来自数据集和实验运行输出：

- `scrn_repro/` 约 `5.6G`，其中 `scrn_repro/datasets/` 约 `4.7G`。
- `scrn_brecq/` 约 `1.9G`，其中 `scrn_brecq/runs/` 约 `1.8G`。
- `scrn_brecq/paper_artifacts/` 约 `119M`。

按文件扩展名统计，主要文件包括：

| 扩展名 | 数量 | 初步处理 |
| --- | ---: | --- |
| `.npy` | 71351 | 只进完整包或排除 |
| `.json` | 1190 | 配置和小型结果可进 GitHub，大型 manifest 需审查 |
| `.md` | 558 | 只迁移复现说明和必要报告 |
| `.pth` | 315 | 只进完整包 |
| `.jsonl` | 278 | 只进完整包 |
| `.png` | 226 | 最终图件只进完整包，脚本进 GitHub |
| `.csv` | 156 | 仅保留论文必要摘要 |
| `.pyc` | 155 | 排除 |
| `.py` | 121 | 按源码、脚本、测试分类迁移 |
| `.pdf` | 117 | 最终图件只进完整包 |

源仓库 Git 已跟踪 `245` 个 `SCRN_BRECQ_app/` 内文件，主要是 Python 源码、Markdown 文档和 JSON 配置；大型数据、模型检查点和多数运行产物大多不适合进入 GitHub。

## 顶层结构

| 路径 | 作用 | 初步处理 |
| --- | --- | --- |
| `SCRN_BRECQ_app/scrn_repro/` | SCRN FP32 训练、数据准备、评估和复现实验 | 分阶段迁移源码；数据和运行输出另行分类 |
| `SCRN_BRECQ_app/scrn_brecq/` | BRECQ 权重量化、激活量化、混合精度、评估、导出和论文图件 | 分阶段迁移核心源码、配置、命令和必要脚本 |
| `SCRN_BRECQ_app/scrn_repro/datasets/` | SCRN 预处理数据集 | 只进完整包，GitHub 只放说明和轻量元数据 |
| `SCRN_BRECQ_app/scrn_repro/runs/` | SCRN 训练与评估运行输出 | 只保留论文必要 checkpoint 和结果摘要 |
| `SCRN_BRECQ_app/scrn_brecq/runs/` | BRECQ 量化、评估和验证运行输出 | 只保留论文必要 checkpoint、metrics、summary、JSONL 和验证输出 |
| `SCRN_BRECQ_app/scrn_brecq/paper_artifacts/` | 论文图件脚本和候选图件 | 脚本进 GitHub，最终图件进完整包 |
| `SCRN_BRECQ_app/__init__.py` | 旧顶层包入口 | 排除 |
| `SCRN_BRECQ_app/paths.py` | 旧顶层路径辅助 | 排除 |
| `SCRN_BRECQ_app/scrn_loader.py` | 旧顶层加载辅助 | 排除 |

## SCRN 复现源码候选

后续阶段 2 的 GitHub 候选文件：

- `scrn_repro/model/scrn.py`
- `scrn_repro/data/dataset.py`
- `scrn_repro/data/degradation.py`
- `scrn_repro/data/patches.py`
- `scrn_repro/training/checkpoint.py`
- `scrn_repro/training/run_manager.py`
- `scrn_repro/utils/metrics.py`
- `scrn_repro/utils/misc.py`
- `scrn_repro/cli/prepare_patches.py`
- `scrn_repro/cli/train_scrn.py`
- `scrn_repro/cli/test_scrn.py`
- `scrn_repro/cli/evaluate_scrn_multi.py`
- `scrn_repro/tests/test_evaluate_scrn_multi.py`

明确排除：

- `scrn_repro/cli/smoke_check.py`
- `scrn_repro/__pycache__/`
- `scrn_repro/runs/**` 中重复、失败、临时和冒烟运行。
- `scrn_repro/runs/test_multi/` 下的手动评估脚本，除非后续确认它们是论文主表复现的唯一来源。

## SCRN 数据候选

完整包主线数据集初步候选：

| 路径 | 样本数 | 作用 |
| --- | ---: | --- |
| `scrn_repro/datasets/scrn_paper5_energy_filtered_perpatch_absmax_train_10750/` | 10750 | 最终主线训练集 |
| `scrn_repro/datasets/scrn_paper5_energy_filtered_perpatch_absmax_cali_1024_stratified/` | 1024 | BRECQ 校准集 |
| `scrn_repro/datasets/scrn_paper5_energy_filtered_perpatch_absmax_test_478/` | 478 | 论文测试集 |

这些目录包含大量 `.npy` 文件，不进入 GitHub。GitHub 后续只保留数据说明、生成命令和必要的小型元数据；完整包复制前需要进一步列出文件清单并生成校验和。

## BRECQ 源码候选

后续阶段 3 和阶段 4 的 GitHub 候选文件：

核心量化模块：

- `scrn_brecq/quant/activation_diagnostics.py`
- `scrn_brecq/quant/activation_precision.py`
- `scrn_brecq/quant/activation_range.py`
- `scrn_brecq/quant/activation_sensitivity.py`
- `scrn_brecq/quant/adaptive_rounding.py`
- `scrn_brecq/quant/block_recon.py`
- `scrn_brecq/quant/data_utils.py`
- `scrn_brecq/quant/fold_bn.py`
- `scrn_brecq/quant/layer_recon.py`
- `scrn_brecq/quant/quant_block.py`
- `scrn_brecq/quant/quant_layer.py`
- `scrn_brecq/quant/quant_model.py`

数据与模型辅助：

- `scrn_brecq/data/calibration_loader.py`
- `scrn_brecq/data/paper_scrn_datasets.py`
- `scrn_brecq/data/per_patch_normalization.py`
- `scrn_brecq/data/stratified_scrn_datasets.py`
- `scrn_brecq/model/scrn_loader.py`
- `scrn_brecq/utils/io.py`
- `scrn_brecq/utils/model_size.py`
- `scrn_brecq/utils/packed_deployment.py`
- `scrn_brecq/utils/packed_export.py`

命令入口候选：

- `scrn_brecq/cli/quantize_scrn.py`
- `scrn_brecq/cli/evaluate_quantized_scrn.py`
- `scrn_brecq/cli/evaluate_quantized_scrn_grid.py`
- `scrn_brecq/cli/evaluate_quantized_scrn_multi.py`
- `scrn_brecq/cli/verify_quantized_scrn.py`
- `scrn_brecq/cli/activation_only_quantize_scrn.py`
- `scrn_brecq/cli/evaluate_activation_sensitivity.py`
- `scrn_brecq/cli/evaluate_activation_sensitivity_grid.py`
- `scrn_brecq/cli/diagnose_activation_quantization.py`
- `scrn_brecq/cli/visualize_quantized_scrn_grid.py`
- `scrn_brecq/cli/export_quantized_scrn.py`
- `scrn_brecq/cli/evaluate_packed_scrn.py`
- `scrn_brecq/cli/evaluate_packed_scrn_grid.py`
- `scrn_brecq/cli/prepare_scrn_paper_datasets.py`
- `scrn_brecq/cli/prepare_scrn_stratified_datasets.py`
- `scrn_brecq/cli/prepare_per_patch_normalized_datasets.py`
- `scrn_brecq/cli/estimate_deployment_memory.py`
- `scrn_brecq/cli/profile_quantized_scrn_memory.py`
- `scrn_brecq/cli/analyze_memory_composition.py`
- `scrn_brecq/cli/analyze_deployment_memory_sensitivity.py`
- `scrn_brecq/cli/analyze_multi_baseline_a8_search.py`
- `scrn_brecq/cli/analyze_peak_preserving_search.py`
- `scrn_brecq/cli/materialize_ne008h_activation_selectors.py`

明确排除：

- `scrn_brecq/cli/smoke_check.py`
- `scrn_brecq/__pycache__/`
- `scrn_brecq/runs/**` 中重复、失败、临时和冒烟运行。

## 配置候选

后续阶段 4 的 GitHub 候选配置：

- `scrn_brecq/configs/default_quant_config.json`
- `scrn_brecq/configs/activation_quantization/README.md`
- `scrn_brecq/configs/activation_quantization/e001_w4a8_reconstruction.json`
- `scrn_brecq/configs/activation_quantization/e005_w4a8_group4_partial_a8.json`
- `scrn_brecq/configs/activation_quantization/e006_w4a8_group4_stagewise.json`
- `scrn_brecq/configs/activation_quantization/ne007/*.json`
- `scrn_brecq/configs/activation_quantization/ne009/*.json`

配置迁移时必须把旧包名和路径改为新仓库相对路径。

## 结果与模型检查点候选

完整包候选：

- FP32 主线模型检查点：以 `scrn_repro/runs/train/20260509_001355_paper5_energy_filtered_perpatch_absmax_10750_ddp4_seed20260425_nodecay_lr1p5e-3/` 为重点继续审查。
- W4A32 基线量化结果：`scrn_brecq/runs/quant/20260509_144941_normalized_w4a32_1024cali_w20000_single_gpu1/` 及后续分布式重跑目录。
- W4A8、W4A4 激活量化结果：以 `scrn_brecq/runs/activation_quantization/NE000_*` 和 `NE006_*` 中论文表格实际引用的目录为重点继续审查。
- NE007 混合精度结果：重点候选为 NE007c、NE007i、NE007g 的量化、评估重跑和验证输出。
- NE009 selector 结果：重点候选为 `ne009` 固定配置与 budget 配置的评估输出。

GitHub 候选：

- 论文主表 metrics。
- 精简 summary。
- 小型 reference JSON。

完整包候选：

- 必要 `.pth` 模型检查点。
- 必要 `per_sample_metrics.jsonl`。
- checkpoint 验证输出。

明确排除：

- 重复 run。
- 失败 run。
- 临时 probe run。
- 冒烟 run。
- 缓存。

## 论文图件候选

GitHub 候选脚本：

- `scrn_brecq/paper_artifacts/experiments/ch4_2_exp01_w4a32_visual_recovery/make_w4a32_visual_recovery.py`
- `scrn_brecq/paper_artifacts/experiments/ch4_3_exp01_w4a8_visual_recovery/make_activation_visual_recovery.py`
- `scrn_brecq/paper_artifacts/experiments/ch4_3_exp02_w4a4_visual_recovery/make_activation_visual_recovery.py`
- `scrn_brecq/paper_artifacts/experiments/ch4_common_exp01_testset_clean_patch_atlas/make_testset_clean_atlas.py`
- `scrn_brecq/paper_artifacts/experiments/ch4_common_exp02_shot_window_visualization/make_shot_window_atlas.py`
- `scrn_brecq/paper_artifacts/experiments/ch4_common_exp03_shots0001_full_shot_recovery/make_full_shot_recovery.py`
- `scrn_brecq/paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/make_selected_patch_visual_recovery.py`

完整包候选：

- 最终论文图件。
- 必要候选图件的 manifest、selection summary 和中间选择结果。

图件目录中的 `final/` 当前主要是说明文件，实际最终图件仍需在后续图件阶段确认。

## 路径与依赖风险

审计发现多处旧包名和旧路径引用：

- `SCRN_BRECQ_app...` 形式的 Python import。
- `SCRN_BRECQ_app/...` 形式的默认配置、数据集、模型检查点和输出路径。
- 旧 README 与历史日志中的命令示例。

后续迁移源码、配置和 README 时必须统一为新包名和相对路径。历史日志如果进入完整包，可以保留原文；公开 README、可运行代码和配置不得依赖本机绝对路径。

旧顶层兼容入口依赖检查未发现必须保留的直接引用，因此以下文件继续排除：

- `SCRN_BRECQ_app/__init__.py`
- `SCRN_BRECQ_app/paths.py`
- `SCRN_BRECQ_app/scrn_loader.py`

## 下一阶段建议

阶段 2 建议先迁移 SCRN FP32 最小源码集合，不迁移数据和运行输出。迁移时重点检查：

- import 是否仍指向 `SCRN_BRECQ_app`。
- 默认路径是否仍指向原仓库目录。
- 是否误包含 `smoke_check.py`。
- 是否需要在 `tests/` 中先保留非冒烟的轻量测试。
