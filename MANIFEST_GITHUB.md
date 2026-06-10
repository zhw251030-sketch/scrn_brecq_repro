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
- `scripts/README.md`
- `scripts/verify_paper_reproduction.py`
- `scripts/verify_paper_tables.py`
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
- `tests/test_verify_paper_reproduction.py`
- `tests/test_verify_paper_tables.py`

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
- `docs/stage_reviews/STAGE_11H_PAPER_FINAL_SELECTED_PATCH_REPRO_REVIEW.md`
- `docs/stage_reviews/STAGE_11I_FP32_EXAMPLE_FIGURE_REPRO_REVIEW.md`
- `docs/stage_reviews/STAGE_11J_PAPER_FIGURE_TESTSET_RECHECK_REVIEW.md`
- `docs/stage_reviews/STAGE_11K_PAPER_TABLE_METRICS_REPRO_REVIEW.md`
- `docs/repro_audit/PAPER_REPRO_TARGET_MATRIX.md`

阶段 11 计划文档纳入 GitHub，用于指导后续公开仓库边界审计、完整包审计、脚本覆盖确认、文档一致性审计、环境复核、分层复现实跑和问题修复。当前已完成公开仓库边界、模型资产、完整包、文档一致性、环境和脚本覆盖审计；主表 5 个对象的轻量摘要、完整包 metrics 和完整 JSONL 行数已闭合；阶段 11K 已新增 `scripts/verify_paper_tables.py`，可程序化验证 21 行论文质量指标表格、5 个完整包 metrics 和 5 个 JSONL 行数。`fp32_example.png`、W4A32、W4A8 original、W4A4 original 四张最终实验图已可由完整包资产复现到与最终论文 PNG 的 SHA256 一致。阶段 13A 后当前完整测试集合为 108 个测试通过，并新增 `scripts/verify_paper_reproduction.py` 统一检查论文表格和四张最终图件 SHA256。clean atlas、shot window atlas 和 full-shot recovery 只作为样本选择或诊断辅助，不作为最终论文图完成证据；阶段 11J 已复核最终三张量化图使用 selected-patch 口径，W4A8 的 patch 组不同于 W4A32/W4A4。阶段 11 进入 GitHub 的只有源码、测试和轻量文档，不包含 checkpoint、完整 JSONL、`.npy`、L4/L3 输出 JSON/JSONL、FP32 单样本 `prediction.npy`、图件候选 PNG/PDF/manifest/metrics/CSV/summary、conda 环境目录、pip 缓存或 packed `.bin` 文件；`.gitignore` 已补充保护图件脚本候选输出 `paper_artifacts/experiments/**/candidates/**`、`final/**` 和 `runs/**`，仅保留 README 锚点可跟踪。

阶段 12A 新增 `docs/repro_audit/REPO_STRUCTURE_SLIMMING_AUDIT.md` 和 `docs/stage_reviews/STAGE_12A_REPO_STRUCTURE_SLIMMING_AUDIT_REVIEW.md`，用于指导后续公开仓库瘦身。当前结论是 Git 跟踪内容体量约 2.6 MiB，大文件未误入 GitHub；真正需要瘦身的是历史文档和非最终图件脚本。阶段 12A 只列候选，不删除文件。

阶段 12B 新增 `docs/repro_audit/REPO_FILE_RESPONSIBILITY_MAP.md`、`docs/repro_audit/SLIMMING_EXECUTION_PLAN.md` 和 `docs/stage_reviews/STAGE_12B_FILE_RESPONSIBILITY_AND_SLIMMING_PLAN_REVIEW.md`。这三份文档把当前文件职责和后续删除/归档批次固化为可执行计划；本阶段仍不删除文件。

阶段 12B 补充新增 `docs/repro_audit/FIGURE_SCRIPT_SLIMMING_IMPACT_AUDIT.md` 和 `docs/stage_reviews/STAGE_12B_FIGURE_SCRIPT_DEPENDENCY_REVIEW.md`。该轮复核确认：单炮/full-shot 图件不属于最终论文图目标，但当时最终 selected-patch 图脚本仍动态依赖 W4A32/W4A8/W4A4 历史 helper 和元信息，因此相关历史图件目录不能整目录直接删除。

阶段 12B-2A 已完成最终 selected-patch 图脚本独立化：`make_selected_patch_visual_recovery.py` 不再动态导入历史 helper，也不再默认读取三个历史 `experiment_info.json`；三类图件所需 source artifacts 已并入最终 selected-patch 实验元信息。复跑 `--patch-preset paper-final --device cpu` 后，W4A32、W4A8 original、W4A4 original 三张最终量化 PNG 与 `paper/figures/` 中最终论文图 SHA256 完全一致。本阶段新增 `docs/stage_reviews/STAGE_12B_SELECTED_PATCH_SCRIPT_INDEPENDENCE_REVIEW.md`，并新增 1 个回归测试；候选 `v004` PNG/PDF/manifest/summary 仍为 ignored 本地输出，不进入 GitHub。

阶段 12B-2B 新增 `docs/repro_audit/FIGURE_DIRECTORY_CLEANUP_CANDIDATES.md` 和 `docs/stage_reviews/STAGE_12B_FIGURE_DIRECTORY_CLEANUP_CANDIDATES_REVIEW.md`。本阶段只列出 `paper_artifacts/experiments/` 下 6 个非最终图件目录的删除/归档候选，记录 44 个 Git 跟踪文件、ignored 候选输出边界、同步修改范围和后续验收命令；未删除、移动或重命名任何文件。

阶段 12B-2C 新增 `docs/repro_audit/FIGURE_DIRECTORY_CLEANUP_EXECUTION_PLAN.md` 和 `docs/stage_reviews/STAGE_12B_FIGURE_DIRECTORY_CLEANUP_EXECUTION_PLAN_REVIEW.md`。本阶段推荐 GitHub 发布版采用删除策略而不是仓库内归档；阶段 14B 预检后已更正执行顺序，不再建议先单独删除历史专用量化候选图目录，而是合并删除全部 6 个非最终图件目录和 full-shot 辅助测试。当前仍未删除、移动或重命名任何文件。

阶段 12B-2D 已降级公开图件命令入口：`paper_artifacts/scripts/README.md` 当前只展示最终 selected-patch 图脚本和通用 grid 可视化辅助入口；历史专用图件脚本和 common 辅助图件脚本保留为历史审计记录，不再作为当前公开入口。本阶段新增 `docs/stage_reviews/STAGE_12B_FIGURE_COMMAND_ENTRY_CLEANUP_REVIEW.md`，未删除、移动或重命名任何文件。

阶段 12B-2E 已统一剩余审计文档中的图件入口口径：`docs/repro_audit/ENVIRONMENT_AUDIT.md`、`docs/repro_audit/FULL_BUNDLE_AUDIT.md`、`docs/REPRODUCTION_FULL_REPORT.md` 和 `docs/repro_audit/SCRIPT_COVERAGE_AUDIT_PLAN.md` 均明确最终论文图不包含 single-shot/full-shot，且 W4A8 final selected patch 组不同于 W4A32/W4A4。本阶段新增 `docs/stage_reviews/STAGE_12B_FIGURE_AUDIT_ENTRY_ALIGNMENT_REVIEW.md`，未删除、移动或重命名任何文件。

阶段 13A 新增 `scripts/verify_paper_reproduction.py`、`tests/test_verify_paper_reproduction.py` 和 `docs/stage_reviews/STAGE_13A_PAPER_REPRODUCTION_CLOSURE_REVIEW.md`。该脚本统一调用表格验证，并检查四张最终实验图件 SHA256；在本地完整审计模式下，同时要求 `paper/figures/` 参考图和已生成图件输出存在并匹配。阶段 13A 后当前完整测试集合为 108 个测试通过。

阶段 14A 新增 `docs/repro_audit/REPO_SLIMMING_BASELINE_AFTER_REPRO.md` 和 `docs/stage_reviews/STAGE_14A_REPO_SLIMMING_BASELINE_REVIEW.md`。该阶段在论文图表复现闭合后重新固定整理执行基线：后续仓库瘦身必须保持 `scripts/verify_paper_reproduction.py` 通过。阶段 14B 预检新增 `docs/stage_reviews/STAGE_14B_FIGURE_SLIMMING_PREFLIGHT_REVIEW.md`，发现 full-shot 辅助脚本仍引用 W4A32 历史目录，因此推荐下一步合并删除 6 个非最终图件目录和 full-shot 辅助测试；执行后完整测试数应从 108 降为 106。本阶段仍未删除、移动或重命名任何文件。

阶段 12B-1 已删除 8 个冗余目录锚点：`configs/.gitkeep`、`data/manifests/.gitkeep`、`results_reference/metrics/.gitkeep`、`results_reference/paper_tables/.gitkeep`、`results_reference/summaries/.gitkeep`、`paper_artifacts/scripts/.gitkeep`、`paper_artifacts/final_figures/.gitkeep` 和 `scripts/.gitkeep`。这些目录均已有其它 Git 跟踪文件。保留的 `.gitkeep` 仅用于 checkpoint、data 和 full JSONL/verification 等完整包挂载目录。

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
