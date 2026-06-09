# GitHub 清单

本清单记录计划发布到 GitHub 的文件范围。

## 策略

GitHub 应包含源码、配置、轻量参考指标、论文表格摘要、精简文档，以及从已准备完整包或本地生成资产复现实验所需的脚本。

GitHub 不应包含原始 SEG-Y 文件、NumPy 数据集、模型检查点、完整 JSONL 日志、重复运行记录、失败运行记录、临时冒烟测试运行记录、缓存或本地打包输出。

## 初始骨架

- `README.md`
- `.gitignore`
- `MANIFEST_GITHUB.md`
- `MANIFEST_FULL_BUNDLE.md`
- `docs/MIGRATION_PROTOCOL.md`
- `docs/MIGRATION_LOG.md`
- `docs/MIGRATION_MANIFEST.md`
- `docs/MIGRATION_PLAN.md`
- `docs/SOURCE_AUDIT.md`
- `docs/QUANT_EXPERIMENT_OVERVIEW.md`
- `docs/PAPER_REPRO_MAPPING.md`
- `docs/CHECKPOINT_RESULT_AUDIT.md`
- `docs/STAGE_REVIEW_INDEX.md`
- `docs/STAGE_REVIEW_TEMPLATE.md`
- `scrn_repro/`
- `scrn_brecq/`
- `configs/`
- `scripts/`
- `tests/`
- `data/README.md`
- `checkpoints/README.md`
- `results_reference/README.md`
- `paper_artifacts/README.md`

## 已纳入内容

### 阶段二：SCRN FP32 复现源码

- `docs/stage_reviews/STAGE_02_SCRN_FP32_REVIEW.md`
- `scrn_repro/__init__.py`
- `scrn_repro/cli/__init__.py`
- `scrn_repro/cli/prepare_patches.py`
- `scrn_repro/cli/train_scrn.py`
- `scrn_repro/cli/test_scrn.py`
- `scrn_repro/cli/evaluate_scrn_multi.py`
- `scrn_repro/data/__init__.py`
- `scrn_repro/data/dataset.py`
- `scrn_repro/data/degradation.py`
- `scrn_repro/data/patches.py`
- `scrn_repro/model/__init__.py`
- `scrn_repro/model/scrn.py`
- `scrn_repro/training/__init__.py`
- `scrn_repro/training/checkpoint.py`
- `scrn_repro/training/run_manager.py`
- `scrn_repro/utils/__init__.py`
- `scrn_repro/utils/metrics.py`
- `scrn_repro/utils/misc.py`
- `tests/test_evaluate_scrn_multi.py`

### 阶段三：BRECQ 核心源码

- `docs/stage_reviews/STAGE_03_BRECQ_CORE_REVIEW.md`
- `scrn_brecq/__init__.py`
- `scrn_brecq/model/__init__.py`
- `scrn_brecq/model/scrn_loader.py`
- `scrn_brecq/quant/__init__.py`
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
- `scrn_brecq/utils/__init__.py`
- `scrn_brecq/utils/io.py`
- `scrn_brecq/utils/model_size.py`
- `scrn_brecq/utils/packed_deployment.py`
- `scrn_brecq/utils/packed_export.py`

### 阶段 3A：量化实验谱系总览

- `docs/QUANT_EXPERIMENT_OVERVIEW.md`
- `docs/stage_reviews/STAGE_03A_QUANT_EXPERIMENT_OVERVIEW_REVIEW.md`

### 阶段 3B：论文复现映射

- `docs/PAPER_REPRO_MAPPING.md`
- `docs/stage_reviews/STAGE_03B_PAPER_REPRO_MAPPING_REVIEW.md`

`paper/` 是本地论文参考目录，默认不进入 GitHub。

### 阶段 4A：主线量化 CLI 与配置

- `docs/stage_reviews/STAGE_04_CLI_CONFIGS_BATCH1_REVIEW.md`
- `scrn_brecq/cli/__init__.py`
- `scrn_brecq/cli/quantize_scrn.py`
- `scrn_brecq/cli/activation_only_quantize_scrn.py`
- `scrn_brecq/cli/evaluate_quantized_scrn.py`
- `scrn_brecq/cli/evaluate_quantized_scrn_multi.py`
- `scrn_brecq/cli/evaluate_quantized_scrn_grid.py`
- `scrn_brecq/cli/verify_quantized_scrn.py`
- `scrn_brecq/cli/materialize_ne008h_activation_selectors.py`
- `scrn_brecq/cli/profile_quantized_scrn_memory.py`
- `scrn_brecq/cli/estimate_deployment_memory.py`
- `scrn_brecq/data/__init__.py`
- `scrn_brecq/data/calibration_loader.py`
- `configs/default_quant_config.json`
- `configs/activation_quantization/baseline/w4a4-original.json`
- `configs/activation_quantization/baseline/w4a8-original.json`
- `configs/activation_quantization/ne009/budget-500.json`
- `configs/activation_quantization/ne009/budget-640.json`
- `configs/activation_quantization/ne009/budget-680.json`
- `configs/activation_quantization/ne009/ne006r-fixed.json`
- `configs/activation_quantization/ne009/ne007a-fixed.json`
- `configs/activation_quantization/ne009/ne007b-fixed.json`
- `configs/activation_quantization/ne009/ne007c-fixed.json`
- `configs/activation_quantization/ne009/ne007g-fixed.json`
- `configs/activation_quantization/ne009/ne007i-fixed.json`
- `configs/activation_quantization/ne009/selector_manifest.json`
- `configs/activation_quantization/ne009/w4a4-fixed.json`
- `configs/activation_quantization/ne009/w4a8-fixed.json`

本阶段配置和 CLI 只包含轻量文本源码，不包含模型检查点、完整 JSONL 或运行输出。

### 阶段五：非冒烟测试

- `docs/stage_reviews/STAGE_05_TESTS_REVIEW.md`
- `tests/test_brecq_activation_only_config.py`
- `tests/test_brecq_activation_precision.py`
- `tests/test_brecq_activation_range.py`
- `tests/test_brecq_activation_scale_constraints.py`
- `tests/test_brecq_estimate_deployment_memory.py`
- `tests/test_brecq_evaluate_quantized_scrn_grid.py`
- `tests/test_brecq_evaluate_quantized_scrn_multi.py`
- `tests/test_brecq_ne009_selector_manifest.py`
- `tests/test_brecq_packed_deployment.py`
- `tests/test_brecq_packed_export.py`
- `tests/test_brecq_profile_quantized_scrn_memory.py`
- `tests/test_brecq_verify_quantized_scrn.py`

阶段五测试均为短时间非冒烟测试，不依赖真实大数据、模型检查点或历史完整 run。

### 阶段六：数据说明、数据生成源码和完整包数据清单

- `docs/stage_reviews/STAGE_06_DATA_MANIFEST_REVIEW.md`
- `data/README.md`
- `data/manifests/README.md`
- `data/manifests/DATA_PREPARATION.md`
- `data/manifests/raw_segy_sources.csv`
- `data/manifests/final_dataset_summary.csv`
- `scrn_brecq/cli/prepare_scrn_paper_datasets.py`
- `scrn_brecq/cli/prepare_per_patch_normalized_datasets.py`
- `scrn_brecq/data/paper_scrn_datasets.py`
- `scrn_brecq/data/per_patch_normalization.py`
- `tests/test_paper_scrn_datasets.py`
- `tests/test_per_patch_normalization.py`

阶段六只纳入轻量源码、说明和小型 CSV 清单，不包含原始 SEG-Y、NumPy 数据集或完整数据集 manifest。

### 阶段 7A：模型检查点与结果候选审计

- `docs/CHECKPOINT_RESULT_AUDIT.md`
- `docs/stage_reviews/STAGE_07A_CHECKPOINT_RESULT_AUDIT_REVIEW.md`

阶段 7A 只纳入候选审计文档，不包含 `.pth`、`.jsonl`、`.npy`、完整 run 目录、checkpoint verification 原始文件或图件。

阶段 7B 计划纳入的 GitHub 轻量结果：

- `results_reference/metrics/main_metrics_summary.csv`
- `results_reference/metrics/main_metrics_summary.json`
- `results_reference/metrics/ne009_selector_summary.csv`
- `results_reference/summaries/result_source_map.md`
- `results_reference/summaries/checkpoint_source_map.md`
- `results_reference/paper_tables/table_metric_mapping.csv`

### 阶段 7B：轻量结果摘要与来源映射

- `docs/stage_reviews/STAGE_07B_RESULTS_SUMMARY_REVIEW.md`
- `results_reference/README.md`
- `results_reference/metrics/main_metrics_summary.csv`
- `results_reference/metrics/main_metrics_summary.json`
- `results_reference/metrics/ne009_selector_summary.csv`
- `results_reference/summaries/result_source_map.md`
- `results_reference/summaries/checkpoint_source_map.md`
- `results_reference/paper_tables/table_metric_mapping.csv`

阶段 7B 只纳入轻量结果摘要和来源映射，不包含 checkpoint、完整 JSONL、prediction `.npy`、verification 原始文件或完整 run。

### 阶段八：论文图件脚本与来源映射

- `docs/stage_reviews/STAGE_08_PAPER_ARTIFACTS_REVIEW.md`
- `paper_artifacts/README.md`
- `paper_artifacts/FIGURE_SOURCE_MAP.md`
- `paper_artifacts/scripts/README.md`
- `paper_artifacts/final_figures/FIGURE_MANIFEST.md`
- `paper_artifacts/experiments/ch4_2_exp01_w4a32_visual_recovery/`
- `paper_artifacts/experiments/ch4_3_exp01_w4a8_visual_recovery/`
- `paper_artifacts/experiments/ch4_3_exp02_w4a4_visual_recovery/`
- `paper_artifacts/experiments/ch4_common_exp01_testset_clean_patch_atlas/`
- `paper_artifacts/experiments/ch4_common_exp02_shot_window_visualization/`
- `paper_artifacts/experiments/ch4_common_exp03_shots0001_full_shot_recovery/`
- `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/`
- `scrn_brecq/cli/visualize_quantized_scrn_grid.py`

阶段八只纳入图件脚本、README 和 `experiment_info.json` 等轻量文本文件，不包含候选 PNG/PDF、候选 manifest、最终图件、checkpoint、完整 JSONL 或数据集。

### 阶段 9A：精简环境依赖

- `environment.yml`
- `requirements.txt`
- `docs/DEPENDENCY_AUDIT.md`
- `docs/stage_reviews/STAGE_09A_ENVIRONMENT_REVIEW.md`

阶段 9A 的环境文件只列出当前仓库源码直接导入的复现依赖，不是原开发环境 `quant` 的完整导出。

### 阶段 9B：GitHub README

- `README.md`
- `docs/stage_reviews/STAGE_09B_README_REVIEW.md`

阶段 9B 只重写公开仓库顶层 README，不生成完整复现实验报告，不复制完整包资产。

### 阶段 9C：复现实验报告

- `docs/REPRODUCTION_REPORT.md`
- `docs/REPRODUCTION_FULL_REPORT.md`
- `docs/stage_reviews/STAGE_09C_REPRODUCTION_REPORTS_REVIEW.md`

阶段 9C 只纳入纯文本复现实验报告和验收文档，不包含原始 SEG-Y、NumPy 数据集、模型检查点、完整 JSONL、verification 原始输出或最终图件。`docs/REPRODUCTION_FULL_REPORT.md` 是完整包报告的文本副本，会随完整包保留。

### 阶段 10A：完整包资产确认计划

- `docs/FULL_BUNDLE_ASSET_PLAN.md`
- `docs/stage_reviews/STAGE_10A_FULL_BUNDLE_ASSET_PLAN_REVIEW.md`

阶段 10A 只纳入完整包资产确认清单和验收文档，不复制任何原始 SEG-Y、NumPy 数据集、模型检查点、完整 JSONL、verification 原始输出或最终图件。

### 阶段 10B：完整包数据资产复制

- `docs/stage_reviews/STAGE_10B_DATA_ASSETS_REVIEW.md`

阶段 10B 只纳入数据资产复制验收文档。实际数据写入 `bundles/scrn_brecq_repro_full/`，受 `.gitignore` 保护，不进入 GitHub。

### 阶段 10C：完整包模型与结果资产复制

- `docs/stage_reviews/STAGE_10C_CHECKPOINT_RESULTS_REVIEW.md`

阶段 10C 只纳入模型与结果资产复制验收文档。实际 checkpoint、完整 JSONL、verification 和资源分析文件写入 `bundles/scrn_brecq_repro_full/`，受 `.gitignore` 保护，不进入 GitHub。

### 阶段 10D：完整包最终论文图件复制

- `docs/stage_reviews/STAGE_10D_FINAL_FIGURES_REVIEW.md`
- `paper_artifacts/final_figures/FIGURE_MANIFEST.md`

阶段 10D 只纳入最终图件复制验收文档和图件 manifest 更新。实际最终 PNG 图件写入 `bundles/scrn_brecq_repro_full/`，受 `.gitignore` 保护，不进入 GitHub。

### 阶段 10E：完整包 SHA256 与一致性验证

- `docs/stage_reviews/STAGE_10E_FULL_BUNDLE_VERIFICATION_REVIEW.md`

阶段 10E 只纳入 SHA256 与一致性验证验收文档。实际 `SHA256SUMS.txt` 写入 `bundles/scrn_brecq_repro_full/`，受 `.gitignore` 保护，不进入 GitHub。

### 阶段 11：复现审计、试运行与仓库改进

- `docs/repro_audit/REPRO_AUDIT_PLAN.md`
- `docs/repro_audit/REPO_BOUNDARY_AUDIT.md`
- `docs/repro_audit/PAPER_ACTIVATION_RESULT_ALIGNMENT.md`
- `docs/repro_audit/PAPER_MODEL_ASSET_ALIGNMENT_AUDIT.md`
- `docs/repro_audit/FULL_BUNDLE_AUDIT.md`
- `docs/repro_audit/SCRIPT_COVERAGE_AUDIT_PLAN.md`
- `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md`
- `docs/repro_audit/REPRO_COMMAND_RESULTS.md`
- `docs/repro_audit/ISSUES_AND_FIXES.md`
- `docs/repro_audit/DOCUMENTATION_AUDIT.md`
- `docs/repro_audit/ENVIRONMENT_AUDIT.md`
- `docs/repro_audit/TEST_REPRO_COMMAND_PLAN.md`
- `docs/stage_reviews/STAGE_11A_REPO_BOUNDARY_AUDIT_REVIEW.md`
- `docs/stage_reviews/STAGE_11B_PAPER_ACTIVATION_RESULT_ALIGNMENT_REVIEW.md`
- `docs/stage_reviews/STAGE_11C_PAPER_MODEL_ASSET_ALIGNMENT_AUDIT_REVIEW.md`
- `docs/stage_reviews/STAGE_11C_FULL_BUNDLE_MODEL_ASSET_COMPLETION_REVIEW.md`
- `docs/stage_reviews/STAGE_11D_FULL_BUNDLE_AUDIT_REVIEW.md`
- `docs/stage_reviews/STAGE_11_SCRIPT_COVERAGE_AUDIT_REVIEW.md`
- `docs/stage_reviews/STAGE_11E_DOCUMENTATION_AUDIT_REVIEW.md`
- `docs/stage_reviews/STAGE_11_L4_CHECKPOINT_VERIFICATION_REVIEW.md`
- `docs/stage_reviews/STAGE_11F_ENVIRONMENT_AUDIT_REVIEW.md`
- `docs/stage_reviews/STAGE_11G_TEST_REPRO_COMMAND_PLAN_REVIEW.md`
- `docs/stage_reviews/STAGE_11G_TEST_REPRO_SMALL_GRID_REVIEW.md`
- `docs/stage_reviews/STAGE_11G_RESULT_ASSET_ALIGNMENT_REVIEW.md`
- `docs/stage_reviews/STAGE_11G_FP32_SINGLE_SAMPLE_REVIEW.md`
- `docs/stage_reviews/STAGE_11G_SELECTED_PATCH_FIGURE_REVIEW.md`
- `docs/stage_reviews/STAGE_11G_SELECTED_PATCH_THREE_SAMPLE_REVIEW.md`
- `docs/stage_reviews/STAGE_11G_COMMON_ATLAS_FULL_SHOT_REVIEW.md`

阶段 11 计划文档纳入 GitHub，用于指导后续公开仓库边界审计、完整包审计、脚本覆盖确认、文档一致性审计、环境复核、分层复现实跑和问题修复。阶段 11A 已纳入公开仓库边界审计报告和验收记录；阶段 11B 已将论文 W4A8/W4A4 主表、图件来源和复现命令对齐到 NE000 原始激活量化结果。阶段 11C 已记录论文模型资产闭包缺口，并在用户确认后补齐完整包中的 W4A32 单卡来源、原始 NE006r、原始 NE007a/b/c 和 packed 三类目录。阶段 11D 已按数据链路、环境链路和结果映射三项支撑完成完整包审计，并修正 NE009 配置默认 checkpoint 路径。脚本覆盖审计已完成 L0-L2，新增 `SCRIPT_COVERAGE_AUDIT.md`、`REPRO_COMMAND_RESULTS.md` 和 `ISSUES_AND_FIXES.md`；阶段 11 L4 已对 W4A32 single final、W4A8 original final、W4A4 original final 执行最小 checkpoint verification，并只将结论写入轻量文档。阶段 11E 已完成文档一致性审计，修正当前-facing 文档中的 4 处过时表述。阶段 11F 已在用户创建的 `test` 环境中完成依赖、导入、96 个单元测试和 22 个入口检查；阶段 11G 新增 3 个回归测试后，当前完整测试集合为 99 个测试通过。阶段 11G-L3 已新增测试复现命令计划，并完成 W4A32 single、W4A8 original、W4A4 original 三个量化对象的小样本 fixed-grid eval；第二批结果资产对照已确认 5 个主表对象的 GitHub 轻量摘要、完整包 metrics 和完整 JSONL 行数闭合；第三批 FP32 单样本测试复现已确认 `scrn_repro.cli.test_scrn` 可使用完整包 FP32 checkpoint 和默认样本生成指标；第四批 selected-patch 图件最小复现已确认图件脚本可生成 W4A32、W4A8 original、W4A4 original 单 patch 候选 PNG/PDF 和 manifest；第五批 selected-patch 三样本图件复现已确认三类图件均可生成 `v002` combined 图、single-row 图和 manifest；第六批 common atlas 与 full-shot 图件复现已确认 clean patch atlas、shot window atlas 和 W4A32 full-shot recovery 均可生成 `v001` 候选输出；执行中发现的两个 CPU 参数默认值问题已修复并补充单元测试。NE009 `w4a8-fixed` 与 `w4a4-fixed` 保留为 selector/search realization 参考对象，不作为论文原始 W4A8/W4A4 主实验来源。阶段 11D、脚本覆盖审计、L4、11E、11F 和 11G 进入 GitHub 的只有轻量审计、验收文档、配置、源码默认路径修正和单元测试，不包含 checkpoint、完整 JSONL、`.npy`、L4/L3 输出 JSON/JSONL、FP32 单样本 `prediction.npy`、图件候选 PNG/PDF/manifest/metrics/CSV/summary、conda 环境目录、pip 缓存或 packed `.bin` 文件；`.gitignore` 已补充保护图件脚本候选输出 `paper_artifacts/experiments/**/candidates/**` 和 `final/**`，仅保留 README 锚点可跟踪。

## 待分类内容

阶段一审计后，以下类别初步确定为 GitHub 候选，但仍需在对应迁移阶段逐文件确认：

- 论文表格与图件所需的实验配置。
- 轻量论文指标与摘要。
- 精简复现实验报告。
- 非冒烟测试。
- 论文图件生成脚本。

以下类别不进入 GitHub：

- 原始 SEG-Y 数据。
- NumPy 预处理数据集。
- 模型检查点。
- 完整 JSONL。
- checkpoint 验证输出。
- 最终图件文件。
- 重复运行、失败运行、临时 probe 运行和冒烟运行。
