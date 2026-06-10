# 完整包清单

本清单记录计划进入完整离线复现包的文件范围，其中部分文件不适合发布到 GitHub。

## 策略

完整包可包含离线复现所需的大型资产：

- 原始 SEG-Y 数据。
- 最终主线 SCRN 预处理数据集。
- 论文复现所需的 FP32 与量化模型检查点。
- 必要的完整 JSONL 实验日志。
- 最终图件。
- 模型检查点验证输出。
- SHA256 校验和。

完整包应排除重复运行记录、失败运行记录、临时冒烟测试运行记录、缓存，以及复现论文不需要的历史开发产物。

## 初始完整包专属目录

- `data/raw_segy/`
- `data/full/`
- `data/intermediate/`
- `checkpoints/fp32/`
- `checkpoints/quantized/`
- `checkpoints/packed/`
- `results_reference/full_jsonl/`
- `results_reference/verification/`
- `paper_artifacts/final_figures/`
- `bundles/`

## 待分类内容

阶段一审计后，完整包初步候选如下。以下内容仍需在对应迁移阶段逐项确认，确认后再复制和生成校验和。

## 初步完整包候选

阶段 10A 已生成最终复制前确认清单：

- `docs/FULL_BUNDLE_ASSET_PLAN.md`
- `docs/stage_reviews/STAGE_10A_FULL_BUNDLE_ASSET_PLAN_REVIEW.md`

后续阶段应以 `docs/FULL_BUNDLE_ASSET_PLAN.md` 为复制前基准，先处理必选资产，再由用户确认可选资产。

阶段 10B 已复制数据资产到完整包目录：

- `bundles/scrn_brecq_repro_full/data/raw_segy/`
- `bundles/scrn_brecq_repro_full/data/full/`

已复制五个原始 SEG-Y/SGY 文件和三份最终主线数据集；阶段 11D 已补入 W4A32/激活量化默认评估样本 `data/intermediate/scrn_main_test/`。阶段 10E 已生成 SHA256，阶段 11D 已再次更新。

阶段 10C 已复制模型与结果资产到完整包目录：

- `bundles/scrn_brecq_repro_full/checkpoints/`
- `bundles/scrn_brecq_repro_full/results_reference/full_jsonl/`
- `bundles/scrn_brecq_repro_full/results_reference/verification/`
- `bundles/scrn_brecq_repro_full/results_reference/resource_analysis/ne008/`

已复制必选 FP32、W4A32 和 NE009 主线 checkpoint、完整 JSONL、verification 原始输出和 NE008 资源分析 JSON；可选 selector checkpoint 与结果未复制。阶段 10E 已生成 SHA256。

阶段 11B 已追加论文原始 W4A8/W4A4 激活量化主实验资产到完整包目录：

- `bundles/scrn_brecq_repro_full/checkpoints/quantized/activation_baseline/w4a8-original/`
- `bundles/scrn_brecq_repro_full/checkpoints/quantized/activation_baseline/w4a4-original/`
- `bundles/scrn_brecq_repro_full/results_reference/full_jsonl/activation_baseline/w4a8-original/`
- `bundles/scrn_brecq_repro_full/results_reference/full_jsonl/activation_baseline/w4a4-original/`
- `bundles/scrn_brecq_repro_full/results_reference/verification/activation_baseline/w4a8-original/`
- `bundles/scrn_brecq_repro_full/results_reference/verification/activation_baseline/w4a4-original/`

阶段 11B 新增资产后已重新生成并验证 `SHA256SUMS.txt`。

阶段 11C 后续已按用户确认补齐论文模型资产：

- `bundles/scrn_brecq_repro_full/checkpoints/quantized/w4a32-single/`
- `bundles/scrn_brecq_repro_full/checkpoints/quantized/activation_granularity/ne006r-rerun2/`
- `bundles/scrn_brecq_repro_full/checkpoints/quantized/mixed_precision/ne007a-original/`
- `bundles/scrn_brecq_repro_full/checkpoints/quantized/mixed_precision/ne007b-original/`
- `bundles/scrn_brecq_repro_full/checkpoints/quantized/mixed_precision/ne007c-original/`
- `bundles/scrn_brecq_repro_full/checkpoints/packed/w4a32/`
- `bundles/scrn_brecq_repro_full/checkpoints/packed/w4a8/`
- `bundles/scrn_brecq_repro_full/checkpoints/packed/w4a4/`
- `bundles/scrn_brecq_repro_full/results_reference/full_jsonl/w4a32-single/`
- `bundles/scrn_brecq_repro_full/results_reference/full_jsonl/activation_granularity/ne006r-rerun2/`
- `bundles/scrn_brecq_repro_full/results_reference/full_jsonl/mixed_precision/ne007a-original/`
- `bundles/scrn_brecq_repro_full/results_reference/full_jsonl/mixed_precision/ne007b-original/`
- `bundles/scrn_brecq_repro_full/results_reference/full_jsonl/mixed_precision/ne007c-original/`
- `bundles/scrn_brecq_repro_full/results_reference/verification/w4a32-single/`
- `bundles/scrn_brecq_repro_full/results_reference/verification/activation_granularity/ne006r-rerun2/`
- `bundles/scrn_brecq_repro_full/results_reference/verification/mixed_precision/ne007a-original/`
- `bundles/scrn_brecq_repro_full/results_reference/verification/mixed_precision/ne007b-original/`
- `bundles/scrn_brecq_repro_full/results_reference/verification/mixed_precision/ne007c-original/`

当前 W4A32 主来源为单卡 run，原 `checkpoints/quantized/w4a32/` 和 `results_reference/full_jsonl/w4a32/` 保留为分布式重跑旁证。

阶段 10D 已复制最终实验图件到完整包目录：

- `bundles/scrn_brecq_repro_full/paper_artifacts/final_figures/fp32_example.png`
- `bundles/scrn_brecq_repro_full/paper_artifacts/final_figures/w4a32_visual_results.png`
- `bundles/scrn_brecq_repro_full/paper_artifacts/final_figures/w4a8_visual_results.png`
- `bundles/scrn_brecq_repro_full/paper_artifacts/final_figures/w4a4_visual_results.png`

模型结构图和未引用 PDF 未复制。阶段 10E 已生成 SHA256。

阶段 10E 已生成并验证完整包 SHA256：

- `bundles/scrn_brecq_repro_full/SHA256SUMS.txt`

阶段 11D 新增默认评估样本后已重新生成该文件；当前包含 12394 个被校验文件条目，`sha256sum -c --quiet SHA256SUMS.txt` 已通过。

### 数据

- `data/raw_segy/1997_2.5D_shots.segy`
- `data/raw_segy/7m_shots_0201_0329.segy`
- `data/raw_segy/Anisotropic_FD_Model_Shots_part1.sgy`
- `data/raw_segy/Kerry3D.segy`
- `data/raw_segy/shots0001_0200.segy`
- `data/full/scrn_paper5_energy_filtered_perpatch_absmax_train_10750/`
- `data/full/scrn_paper5_energy_filtered_perpatch_absmax_cali_1024_stratified/`
- `data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478/`
- `data/intermediate/scrn_main_test/clear.npy`：W4A32/激活量化默认评估 clean 输入。
- `data/intermediate/scrn_main_test/noise_and_miss.npy`：W4A32/激活量化默认评估 degraded 输入。
- `data/intermediate/scrn_paper5_energy_filtered_train_10750/`：若完整包需要支持从中间数据继续生成最终数据集，则保留。
- `data/intermediate/scrn_paper5_energy_filtered_cali_1024_stratified/`：若完整包需要支持从中间数据继续生成最终数据集，则保留。
- `data/intermediate/scrn_paper5_energy_filtered_test_478/`：若完整包需要支持从中间数据继续生成最终数据集，则保留。
- `data/manifests/DATA_PREPARATION.md`
- `data/manifests/raw_segy_sources.csv`
- `data/manifests/final_dataset_summary.csv`

阶段 6 已确认最终主线数据集为 energy-filtered + per-patch absmax 三个 split。阶段 10E 已在完整包根目录生成 `SHA256SUMS.txt`。

### 模型检查点

阶段 7A 已确认以下完整包候选。阶段 10C 已复制必选项，阶段 10E 已生成 SHA256 校验和。

- `checkpoints/fp32/paper5/best.pth`：FP32 主线模型检查点。
- `checkpoints/quantized/w4a32-single/pre_recon.pth`：W4A32 单卡主来源 pre-recon checkpoint。
- `checkpoints/quantized/w4a32-single/weight_recon.pth`：W4A32 单卡权重重建过程 checkpoint。
- `checkpoints/quantized/w4a32-single/final.pth`：W4A32 单卡 final checkpoint。
- `checkpoints/quantized/w4a32/`：W4A32 分布式重跑旁证 pre/final checkpoint。
- `checkpoints/quantized/activation_baseline/w4a8-original/`：论文原始 W4A8 input、pre-act-recon 与 final checkpoint，阶段 11B 已复制。
- `checkpoints/quantized/activation_baseline/w4a4-original/`：论文原始 W4A4 input、pre-act-recon 与 final checkpoint，阶段 11B 已复制。
- `checkpoints/quantized/activation_granularity/ne006r-rerun2/`：原始 A4-G4 低显存参考 checkpoint。
- `checkpoints/quantized/mixed_precision/ne007a-original/`：人工 mixed precision NE007a checkpoint。
- `checkpoints/quantized/mixed_precision/ne007b-original/`：人工 mixed precision NE007b checkpoint。
- `checkpoints/quantized/mixed_precision/ne007c-original/`：人工 mixed precision NE007c checkpoint。
- `checkpoints/packed/w4a32/`、`checkpoints/packed/w4a8/`、`checkpoints/packed/w4a4/`：packed 部署格式文件。
- `checkpoints/quantized/ne009/w4a4-fixed/`：NE009 selector realization pre-act-recon 与 final checkpoint。
- `checkpoints/quantized/ne009/w4a8-fixed/`：NE009 selector realization pre-act-recon 与 final checkpoint。
- `checkpoints/quantized/ne009/ne006r-fixed/`：低显存全 A4/g4 参考 checkpoint。
- `checkpoints/quantized/ne009/budget-500/`：500 MiB 预算 mixed checkpoint。
- `checkpoints/quantized/ne009/ne007a-fixed/`：论文选择性 A8 主方案 checkpoint。
- `checkpoints/quantized/ne009/budget-640/`：补充预算候选，阶段 10C 未复制。
- `checkpoints/quantized/ne009/budget-680/`：补充预算候选，阶段 10C 未复制。
- `checkpoints/quantized/ne009/ne007g-fixed/`：补充 mixed anchor，阶段 10C 未复制。
- `checkpoints/quantized/ne009/ne007i-fixed/`：与 NE007G realization 后等价，阶段 10C 未复制。
- `checkpoints/quantized/ne009/ne007c-fixed/`：高质量 mixed anchor，阶段 10C 未复制。

### 结果

- `results_reference/full_jsonl/fp32/`：FP32 固定网格完整 JSONL，阶段 10C 已复制。
- `results_reference/full_jsonl/w4a32-single/`：W4A32 单卡固定网格完整 JSONL，阶段 11C 后续已复制。
- `results_reference/full_jsonl/w4a32/`：W4A32 分布式固定网格完整 JSONL，阶段 10C 已复制并保留为旁证。
- `results_reference/full_jsonl/activation_baseline/w4a8-original/`：论文原始 W4A8 完整 JSONL，阶段 11B 已复制。
- `results_reference/full_jsonl/activation_baseline/w4a4-original/`：论文原始 W4A4 完整 JSONL，阶段 11B 已复制。
- `results_reference/full_jsonl/activation_granularity/ne006r-rerun2/`：原始 NE006r 完整 JSONL。
- `results_reference/full_jsonl/mixed_precision/ne007a-original/`、`ne007b-original/`、`ne007c-original/`：原始 NE007 人工 mixed precision 完整 JSONL。
- `results_reference/full_jsonl/ne009/`：W4A4、W4A8、NE006R、budget-500、NE007A 的完整 JSONL，阶段 10C 已复制；补充候选未复制。
- `results_reference/verification/`：W4A32、论文原始 W4A8/W4A4、原始 NE006r、原始 NE007a/b/c 与 NE009 final checkpoint verification 原始输出，阶段 10C/11B/11C 后续已复制。
- `results_reference/metrics/`：GitHub 轻量指标随完整包保留。
- `results_reference/summaries/`：结果来源和 checkpoint 来源映射随完整包保留。
- `results_reference/paper_tables/table_metric_mapping.csv`：论文表格到结果来源映射随完整包保留。
- NE008 理论 packed memory 和 budget search 的必要 summary/JSON，阶段 10C 已复制；memory composition 仍为可选。
- 完整复现实验报告。
- `docs/QUANT_EXPERIMENT_OVERVIEW.md` 中确认的量化实验谱系摘要。
- `docs/PAPER_REPRO_MAPPING.md` 中确认的论文表格与图件复现映射。
- `docs/CHECKPOINT_RESULT_AUDIT.md` 中确认的阶段 7A 候选审计。

### 命令入口与配置

- GitHub 中的 `scrn_brecq/cli/`、`scrn_brecq/data/calibration_loader.py` 和 `configs/` 会随完整包一起保留。
- 阶段 4A 配置引用的数据集、模型检查点和历史 source run 目录仅以相对路径记录，实际大文件和必要结果需在阶段 6 与阶段 7 逐项确认后进入完整包。

### 环境

- `environment.yml` 随完整包保留。
- `requirements.txt` 随完整包保留。
- `docs/DEPENDENCY_AUDIT.md` 随完整包保留。
- 阶段 9A 环境文件不是原开发环境 `quant` 的完整导出，只记录当前仓库直接依赖。

### README 与报告

- `README.md` 随完整包保留，作为公开入口和命令索引。
- `docs/stage_reviews/STAGE_09B_README_REVIEW.md` 随完整包保留。
- `docs/REPRODUCTION_REPORT.md` 随完整包保留，作为 GitHub 精简复现实验报告。
- `docs/REPRODUCTION_FULL_REPORT.md` 随完整包保留，作为完整离线包复现实验报告。
- `docs/stage_reviews/STAGE_09C_REPRODUCTION_REPORTS_REVIEW.md` 随完整包保留。
- `docs/repro_audit/REPRO_AUDIT_PLAN.md` 随完整包保留，作为后续复现审计、试运行与仓库改进计划。
- `docs/repro_audit/REPO_BOUNDARY_AUDIT.md` 随完整包保留，作为阶段 11A 公开仓库边界审计报告。
- `docs/repro_audit/PAPER_ACTIVATION_RESULT_ALIGNMENT.md` 随完整包保留，作为阶段 11B 论文激活量化结果口径修正记录。
- `docs/repro_audit/PAPER_MODEL_ASSET_ALIGNMENT_AUDIT.md` 随完整包保留，作为阶段 11C 论文模型资产补齐审计记录。
- `docs/repro_audit/FULL_BUNDLE_AUDIT.md` 随完整包保留，作为阶段 11D 核心复现支撑与完整包审计记录。
- `docs/repro_audit/SCRIPT_COVERAGE_AUDIT_PLAN.md` 随完整包保留，作为后续模型生成脚本、测试脚本和图件脚本覆盖确认计划。
- `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md` 随完整包保留，作为阶段 11 脚本覆盖审计报告。
- `docs/repro_audit/REPRO_COMMAND_RESULTS.md` 随完整包保留，作为阶段 11 低成本命令检查结果记录。
- `docs/repro_audit/ISSUES_AND_FIXES.md` 随完整包保留，作为阶段 11 问题与修复记录。
- `docs/repro_audit/DOCUMENTATION_AUDIT.md` 随完整包保留，作为阶段 11E 文档一致性审计记录。
- `docs/repro_audit/ENVIRONMENT_AUDIT.md` 随完整包保留，作为阶段 11F 环境与依赖复核记录。
- `docs/repro_audit/TEST_REPRO_COMMAND_PLAN.md` 随完整包保留，作为阶段 11G-L3 测试复现命令计划。
- `docs/stage_reviews/STAGE_11A_REPO_BOUNDARY_AUDIT_REVIEW.md` 随完整包保留，作为阶段 11A 验收记录。
- `docs/stage_reviews/STAGE_11B_PAPER_ACTIVATION_RESULT_ALIGNMENT_REVIEW.md` 随完整包保留，作为阶段 11B 验收记录。
- `docs/stage_reviews/STAGE_11C_PAPER_MODEL_ASSET_ALIGNMENT_AUDIT_REVIEW.md` 随完整包保留，作为阶段 11C 验收记录。
- `docs/stage_reviews/STAGE_11C_FULL_BUNDLE_MODEL_ASSET_COMPLETION_REVIEW.md` 随完整包保留，作为阶段 11C 后续模型资产补齐验收记录。
- `docs/stage_reviews/STAGE_11D_FULL_BUNDLE_AUDIT_REVIEW.md` 随完整包保留，作为阶段 11D 验收记录。
- `docs/stage_reviews/STAGE_11_SCRIPT_COVERAGE_AUDIT_REVIEW.md` 随完整包保留，作为阶段 11 脚本覆盖审计验收记录。
- `docs/stage_reviews/STAGE_11E_DOCUMENTATION_AUDIT_REVIEW.md` 随完整包保留，作为阶段 11E 文档一致性审计验收记录。
- `docs/stage_reviews/STAGE_11_L4_CHECKPOINT_VERIFICATION_REVIEW.md` 随完整包保留，作为阶段 11 L4 最小 checkpoint verification 验收记录。
- `docs/stage_reviews/STAGE_11F_ENVIRONMENT_AUDIT_REVIEW.md` 随完整包保留，作为阶段 11F 环境与依赖复核验收记录。
- `docs/stage_reviews/STAGE_11G_TEST_REPRO_COMMAND_PLAN_REVIEW.md` 随完整包保留，作为阶段 11G-L3 测试复现命令计划验收记录。
- `docs/stage_reviews/STAGE_11G_TEST_REPRO_SMALL_GRID_REVIEW.md` 随完整包保留，作为阶段 11G-L3 第一批测试复现小样本 fixed-grid eval 验收记录。
- `docs/stage_reviews/STAGE_11G_RESULT_ASSET_ALIGNMENT_REVIEW.md` 随完整包保留，作为阶段 11G 第二批结果资产对照验收记录。
- `docs/stage_reviews/STAGE_11G_FP32_SINGLE_SAMPLE_REVIEW.md` 随完整包保留，作为阶段 11G 第三批 FP32 单样本测试复现验收记录。
- `docs/stage_reviews/STAGE_11G_SELECTED_PATCH_FIGURE_REVIEW.md` 随完整包保留，作为阶段 11G 第四批 selected-patch 图件最小复现验收记录。
- `docs/stage_reviews/STAGE_11G_SELECTED_PATCH_THREE_SAMPLE_REVIEW.md` 随完整包保留，作为阶段 11G 第五批 selected-patch 三样本图件复现验收记录。
- `docs/stage_reviews/STAGE_11G_COMMON_ATLAS_FULL_SHOT_REVIEW.md` 随完整包保留，作为阶段 11G 第六批 common atlas 与 full-shot 图件复现验收记录。
- `docs/stage_reviews/STAGE_11H_PAPER_FINAL_SELECTED_PATCH_REPRO_REVIEW.md` 随完整包保留，作为最终论文 selected-patch 量化图件复现验收记录。
- `docs/stage_reviews/STAGE_11I_FP32_EXAMPLE_FIGURE_REPRO_REVIEW.md` 随完整包保留，作为最终论文 FP32 示例图件复现验收记录。
- `docs/stage_reviews/STAGE_11J_PAPER_FIGURE_TESTSET_RECHECK_REVIEW.md` 随完整包保留，作为最终论文图件测试样本复核记录。
- `docs/stage_reviews/STAGE_11K_PAPER_TABLE_METRICS_REPRO_REVIEW.md` 随完整包保留，作为论文表格质量指标验证记录。
- `docs/repro_audit/PAPER_REPRO_TARGET_MATRIX.md` 随完整包保留，作为论文表格与图件复现目标矩阵。
- 阶段 11D 已补齐默认评估样本；`SHA256SUMS.txt` 已重新生成并校验通过，当前条目数为 12394。
- 阶段 11 L4 已使用完整包中的 W4A32 single final、W4A8 original final、W4A4 original final 执行 CPU 最小 verification；输出 JSON 当前保留在本地 `runs/repro_audit/script_coverage/l4_verification/`，不属于已纳入完整包并重新生成 SHA256 的资产。
- 阶段 11F 已在用户创建的 `test` 环境中验证 `requirements.txt`，通过包导入、96 个单元测试和 22 个 CLI/图件脚本入口检查；阶段 11G 新增 3 个回归测试后为 99 个测试通过；阶段 11H 新增 3 个 selected-patch patch preset 回归测试后为 102 个测试通过；阶段 11K 新增 2 个论文表格验证测试后为 104 个测试通过；阶段 12B-2A 新增 1 个最终图脚本独立化回归测试后为 105 个测试通过；阶段 13A 新增 3 个论文图表闭合验证脚本测试后，当前完整测试集合为 108 个测试通过；conda 环境目录和 pip 缓存不属于完整包资产。
- 阶段 11G-L3 已生成测试复现命令计划，并完成 W4A32 single、W4A8 original、W4A4 original 三个量化对象的小样本 fixed-grid eval；输出位于本地 `runs/repro_audit/test_repro/grid_eval/`，不属于已纳入完整包并重新生成 SHA256 的资产。
- 阶段 11G 第二批结果资产对照已确认 5 个主表对象的 GitHub 轻量摘要、完整包 metrics 和完整 JSONL 行数闭合；本轮不新增完整包大文件，也未重新生成 SHA256。
- 阶段 11G 第三批已完成 FP32 单样本测试复现；输出位于本地 `runs/repro_audit/test_repro/fp32_single/`，不属于已纳入完整包并重新生成 SHA256 的资产。
- 阶段 11G 第四批已完成 selected-patch 图件最小复现；W4A32、W4A8 original、W4A4 original 候选图输出位于本地 `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/candidates/`，不属于已纳入完整包并重新生成 SHA256 的资产。
- 阶段 11G 第五批已完成 selected-patch 三样本图件复现；三类 `v002` 候选图输出位于本地 `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/candidates/`，不属于已纳入完整包并重新生成 SHA256 的资产。
- 阶段 11G 第六批已完成 clean patch atlas、shot window atlas 和 W4A32 full-shot 图件复现；候选 PNG/PDF/manifest/metrics/CSV/summary 输出位于本地 `paper_artifacts/experiments/*/candidates/`，不属于已纳入完整包并重新生成 SHA256 的资产。
- 阶段 11H 已按 `paper-final` patch preset 复现 W4A32、W4A8 original、W4A4 original 三张 selected-patch 量化图，生成 PNG 与最终论文 PNG 的 SHA256 一致；`v003` 候选 PNG/PDF/manifest/summary 输出位于本地 ignored candidates 目录，不属于已纳入完整包并重新生成 SHA256 的资产。
- 阶段 11I 已使用 `scrn_repro.cli.test_scrn --save-figure` 复现 `fp32_example.png`，生成 PNG 与最终论文 PNG 的 SHA256 一致；`comparison.png`、`prediction.npy`、metrics 和 summary 输出位于本地 ignored `runs/` 目录，不属于已纳入完整包并重新生成 SHA256 的资产。
- 阶段 11K 已使用 `scripts/verify_paper_tables.py` 验证论文固定退化质量表和主汇总表；输出 JSON 位于本地 ignored `runs/repro_audit/test_repro/table_metrics/`，不属于已纳入完整包并重新生成 SHA256 的资产。
- 阶段 12A 已新增仓库结构瘦身审计文档，随完整包保留为整理依据；本阶段未新增或删除完整包大文件，未重新生成 SHA256。
- 阶段 12B 已新增文件职责总表和瘦身执行计划，随完整包保留为整理依据；本阶段仍未新增或删除完整包大文件，未重新生成 SHA256。
- 阶段 12B 补充新增图件脚本瘦身影响审计和验收记录，随完整包保留为后续整理依据；本阶段只修正文档口径，未新增或删除完整包大文件，未重新生成 SHA256。
- 阶段 12B-1 已删除 8 个 GitHub 冗余 `.gitkeep` 文件；完整包挂载目录所需 `.gitkeep` 继续保留。本阶段未新增或删除完整包大文件，未重新生成 SHA256。
- 阶段 12B-2A 已完成最终 selected-patch 图脚本独立化，新增 `docs/stage_reviews/STAGE_12B_SELECTED_PATCH_SCRIPT_INDEPENDENCE_REVIEW.md`；复跑 `paper-final` 后三张最终量化 PNG 与论文最终 PNG 的 SHA256 完全一致。新生成 `v004` 候选 PNG/PDF/manifest/summary 位于本地 ignored candidates 目录，不属于已纳入完整包并重新生成 SHA256 的资产。
- 阶段 12B-2B 已新增图件目录删除/归档候选清单和验收记录；6 个非最终图件目录均不是完整包最终图表复现必需入口，相关 ignored 候选输出可作为本地诊断痕迹，但不纳入完整包 SHA256 资产。实际删除或归档仍需后续确认后执行。
- 阶段 12B-2C 已新增图件目录实际瘦身执行计划和验收记录；推荐 GitHub 发布版删除非最终图件目录，不在公开仓库内归档。本阶段未删除或移动完整包资产，未重新生成 SHA256。
- 阶段 12B-2D 已降级公开图件命令入口；历史专用图件脚本和 common 辅助图件脚本保留为历史记录，不再作为当前公开入口。本阶段未删除或移动完整包资产，未重新生成 SHA256。
- 阶段 12B-2E 已统一剩余审计文档图件入口口径；最终论文图不包含 single-shot/full-shot，三张量化视觉图均走 selected-patch 最终脚本，但 W4A8 final selected patch 组不同于 W4A32/W4A4。本阶段未删除或移动完整包资产，未重新生成 SHA256。
- 阶段 13A 已新增论文图表闭合验证脚本；本地输出 `runs/repro_audit/test_repro/paper_reproduction/paper_reproduction_report.json` 受 `.gitignore` 保护，不属于已纳入完整包并重新生成 SHA256 的资产。
- 阶段 14A 已新增复现闭合后的仓库瘦身执行基线文档；阶段 14B 预检发现 full-shot 辅助脚本仍引用 W4A32 历史目录，因此后续推荐合并删除 6 个非最终图件目录和 full-shot 辅助测试。相关文档随完整包保留为后续删除/归档依据。本阶段未删除、移动或重命名文件，未新增或删除完整包大文件，未重新生成 SHA256。
- 图件脚本候选输出和实验 `final/` 输出受 `.gitignore` 保护；若后续要把新生成图件纳入完整包，应先确认最终文件，再重新生成完整包 `SHA256SUMS.txt`。

### 测试

- GitHub 中的 `tests/` 会随完整包一起保留。
- 阶段 5 测试不包含真实大数据或 checkpoint；完整包可在加入阶段 6/7 资产后补充 checkpoint verification 命令记录。

### 本地论文参考材料

- `paper/` 目前仅作为整理阶段本地参考材料，不默认进入 GitHub 或完整包。
- 若后续需要将论文 LaTeX 源文件纳入完整包，必须单独确认。

### 图件

- 最终论文实验图件，阶段 10D 已复制四张 PNG。
- 必要图件选择记录和中间 manifest。
- GitHub 中的图件脚本、`paper_artifacts/FIGURE_SOURCE_MAP.md` 和 `paper_artifacts/final_figures/FIGURE_MANIFEST.md` 随完整包保留。
- 原仓库候选 PNG/PDF 不整目录进入完整包；阶段 10 仅复制用户确认的最终图件或重新生成后的最终图件。
- 原仓库 `paper_artifacts/experiments/*/final/` 目前只有 README，没有最终 PNG/PDF 本体。

## 初步排除

- 重复运行记录。
- 失败运行记录。
- 临时 probe 运行记录。
- 冒烟测试运行记录。
- 缓存和 `__pycache__`。
