# 阶段验收索引

本索引用于回答“每个阶段完成到了什么程度、是否足够、还缺什么”。每个迁移阶段完成后，必须在这里登记对应验收报告。

## 状态说明

- 已完成：该阶段已有提交、日志、清单和验收报告。
- 已完成第一批：该阶段按确认的第一批范围已有提交、日志、清单和验收报告，但同阶段可能仍有后续补充批次。
- 待补充：阶段已执行但验收报告需要补写或扩展。
- 未开始：阶段尚未执行。
- 阻塞：阶段无法继续，需要用户确认或外部条件。

## 阶段列表

| 阶段 | 名称 | 状态 | 验收报告 | 结论 |
| --- | --- | --- | --- | --- |
| 0 | 仓库骨架与操作协议 | 待补充 | 待补 | 骨架已建立，后续可按需要补写验收 |
| 1 | 原仓库审计与文件分类 | 已完成 | `docs/SOURCE_AUDIT.md` | 已形成源仓库结构和迁移边界审计 |
| 2 | SCRN FP32 复现源码 | 已完成 | `docs/stage_reviews/STAGE_02_SCRN_FP32_REVIEW.md` | 源码层面足够，完整复现实验仍依赖数据、环境、模型检查点和结果阶段 |
| 3 | BRECQ 核心源码 | 已完成 | `docs/stage_reviews/STAGE_03_BRECQ_CORE_REVIEW.md` | 核心量化源码层面足够，完整量化实验仍依赖 CLI、configs、校准数据、checkpoint 和结果阶段 |
| 3A | 量化实验谱系总览 | 已完成 | `docs/stage_reviews/STAGE_03A_QUANT_EXPERIMENT_OVERVIEW_REVIEW.md` | 已梳理权重量化、激活量化、mixed precision、显存分析和 NE009 最终对象，用于指导后续筛选 |
| 3B | 论文复现映射 | 已完成 | `docs/stage_reviews/STAGE_03B_PAPER_REPRO_MAPPING_REVIEW.md` | 已将论文表格和图件映射到后续 CLI、配置、数据、checkpoint、结果和图件阶段 |
| 4 | 命令入口、配置和轻量脚本 | 已完成第一批 | `docs/stage_reviews/STAGE_04_CLI_CONFIGS_BATCH1_REVIEW.md` | 主线量化 CLI、论文必要配置和校准加载辅助源码已迁移；历史消融和诊断脚本是否补充仍待确认 |
| 5 | 非冒烟测试 | 已完成 | `docs/stage_reviews/STAGE_05_TESTS_REVIEW.md` | 已迁移和补齐 77 个可短时间运行的非冒烟测试，覆盖核心量化逻辑、配置解析、评估聚合和 packed/memory 工具 |
| 6 | 数据说明与完整包数据清单 | 已完成 | `docs/stage_reviews/STAGE_06_DATA_MANIFEST_REVIEW.md` | 已确认五个原始 SEG-Y、三份最终主线数据集、生成命令和完整包数据边界；大文件未进入 GitHub |
| 7A | 模型检查点与结果候选审计 | 已完成 | `docs/stage_reviews/STAGE_07A_CHECKPOINT_RESULT_AUDIT_REVIEW.md` | 已明确 GitHub 轻量结果、完整包 checkpoint/JSONL/verification 候选和排除边界 |
| 7B | 轻量结果摘要与来源映射 | 已完成 | `docs/stage_reviews/STAGE_07B_RESULTS_SUMMARY_REVIEW.md` | 已生成主表 metrics、NE009 selector 摘要、result source map、checkpoint source map 和 paper table mapping |
| 8 | 论文图件脚本与最终图件 | 已完成 | `docs/stage_reviews/STAGE_08_PAPER_ARTIFACTS_REVIEW.md` | 已迁移图件脚本、轻量元信息和来源映射；最终图件本体仍留到完整包阶段 |
| 9 | 环境、README 和复现实验报告 | 已完成 | `docs/stage_reviews/STAGE_09A_ENVIRONMENT_REVIEW.md`、`docs/stage_reviews/STAGE_09B_README_REVIEW.md`、`docs/stage_reviews/STAGE_09C_REPRODUCTION_REPORTS_REVIEW.md` | 9A 已完成精简环境依赖，9B 已完成 GitHub README，9C 已完成 GitHub 精简复现报告和完整包复现报告 |
| 10 | 最终验证、打包与发布准备 | 已完成第五批 | `docs/stage_reviews/STAGE_10A_FULL_BUNDLE_ASSET_PLAN_REVIEW.md`、`docs/stage_reviews/STAGE_10B_DATA_ASSETS_REVIEW.md`、`docs/stage_reviews/STAGE_10C_CHECKPOINT_RESULTS_REVIEW.md`、`docs/stage_reviews/STAGE_10D_FINAL_FIGURES_REVIEW.md`、`docs/stage_reviews/STAGE_10E_FULL_BUNDLE_VERIFICATION_REVIEW.md` | 10A 已完成完整包资产确认计划，10B 已复制完整包数据资产，10C 已复制完整包模型与结果资产，10D 已复制最终实验图件，10E 已生成 SHA256 并完成一致性验证；压缩包生成和发布前最终检查仍待 10F |
| 11 | 复现审计、试运行与仓库改进 | 已完成第二十批 | `docs/repro_audit/REPRO_AUDIT_PLAN.md`、`docs/repro_audit/REPO_BOUNDARY_AUDIT.md`、`docs/repro_audit/PAPER_ACTIVATION_RESULT_ALIGNMENT.md`、`docs/repro_audit/PAPER_MODEL_ASSET_ALIGNMENT_AUDIT.md`、`docs/repro_audit/FULL_BUNDLE_AUDIT.md`、`docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md`、`docs/repro_audit/REPRO_COMMAND_RESULTS.md`、`docs/repro_audit/ISSUES_AND_FIXES.md`、`docs/repro_audit/DOCUMENTATION_AUDIT.md`、`docs/repro_audit/ENVIRONMENT_AUDIT.md`、`docs/repro_audit/TEST_REPRO_COMMAND_PLAN.md`、`docs/repro_audit/PAPER_REPRO_TARGET_MATRIX.md`、`docs/stage_reviews/STAGE_11A_REPO_BOUNDARY_AUDIT_REVIEW.md`、`docs/stage_reviews/STAGE_11B_PAPER_ACTIVATION_RESULT_ALIGNMENT_REVIEW.md`、`docs/stage_reviews/STAGE_11C_PAPER_MODEL_ASSET_ALIGNMENT_AUDIT_REVIEW.md`、`docs/stage_reviews/STAGE_11C_FULL_BUNDLE_MODEL_ASSET_COMPLETION_REVIEW.md`、`docs/stage_reviews/STAGE_11D_FULL_BUNDLE_AUDIT_REVIEW.md`、`docs/stage_reviews/STAGE_11_SCRIPT_COVERAGE_AUDIT_REVIEW.md`、`docs/stage_reviews/STAGE_11E_DOCUMENTATION_AUDIT_REVIEW.md`、`docs/stage_reviews/STAGE_11_L4_CHECKPOINT_VERIFICATION_REVIEW.md`、`docs/stage_reviews/STAGE_11F_ENVIRONMENT_AUDIT_REVIEW.md`、`docs/stage_reviews/STAGE_11G_TEST_REPRO_COMMAND_PLAN_REVIEW.md`、`docs/stage_reviews/STAGE_11G_TEST_REPRO_SMALL_GRID_REVIEW.md`、`docs/stage_reviews/STAGE_11G_RESULT_ASSET_ALIGNMENT_REVIEW.md`、`docs/stage_reviews/STAGE_11G_FP32_SINGLE_SAMPLE_REVIEW.md`、`docs/stage_reviews/STAGE_11G_SELECTED_PATCH_FIGURE_REVIEW.md`、`docs/stage_reviews/STAGE_11G_SELECTED_PATCH_THREE_SAMPLE_REVIEW.md`、`docs/stage_reviews/STAGE_11G_COMMON_ATLAS_FULL_SHOT_REVIEW.md`、`docs/stage_reviews/STAGE_11H_PAPER_FINAL_SELECTED_PATCH_REPRO_REVIEW.md`、`docs/stage_reviews/STAGE_11I_FP32_EXAMPLE_FIGURE_REPRO_REVIEW.md`、`docs/stage_reviews/STAGE_11J_PAPER_FIGURE_TESTSET_RECHECK_REVIEW.md`、`docs/stage_reviews/STAGE_11K_PAPER_TABLE_METRICS_REPRO_REVIEW.md` | 11A 已完成公开仓库边界审计；11B 已将论文 W4A8/W4A4 主实验对齐到 NE000 原始激活量化结果；11C 已完成论文模型资产审计和后续补齐；11D 已完成完整包审计；脚本覆盖审计已完成 L0-L2，L4 已完成 W4A32/W4A8 original/W4A4 original 三个 checkpoint 的最小 verification；11E 已完成文档一致性审计并修正 4 处当前-facing 过时表述；11F 已在用户创建的 `test` 环境中完成依赖、导入、96 个单元测试和 22 个入口检查，阶段 11G 新增 3 个回归测试后为 99 个测试通过，阶段 11H 新增 3 个 selected-patch patch preset 回归测试后为 102 个测试通过，阶段 11K 新增 2 个论文表格验证测试后为 104 个测试通过，阶段 12B-2A 新增 1 个最终图脚本独立化回归测试后为 105 个测试通过，阶段 13A 新增 3 个论文图表闭合验证脚本测试后当前完整测试集合为 108 个测试通过；11G-L3 已生成测试复现命令计划，并完成 W4A32 single、W4A8 original、W4A4 original 三个量化对象的小样本 fixed-grid eval；这些小样本结果只验证脚本链路，论文表格复现仍以完整 test set 固定退化协议的 11950 条 full JSONL/metrics 为准；第二批结果资产对照已确认 5 个主表对象的轻量摘要、完整包 metrics 和完整 JSONL 行数闭合；第六批 common atlas 与 full-shot 辅助脚本已生成 clean patch atlas、shot window atlas 和 W4A32 full-shot `v001` 候选/诊断输出，并修复 full-shot CPU 参数问题；阶段 11H 已修正 selected-patch 最终论文 patch 口径，W4A32、W4A8 original、W4A4 original 三张量化图可由完整包资产复现到与最终论文 PNG 的 SHA256 一致；阶段 11I 已确认 `fp32_example.png` 可由完整包 FP32 checkpoint 和默认样本复现到 SHA256 一致；阶段 11J 已复核最终论文量化图不是单炮/full-shot 图，且 W4A8 selected patch 组不同于 W4A32/W4A4；阶段 11K 已用 `scripts/verify_paper_tables.py` 程序化验证 21 行论文质量指标表格、5 个完整包 metrics 和 5 个 JSONL 行数；阶段 13A 已新增 `scripts/verify_paper_reproduction.py` 统一检查论文表格和四张最终图件 SHA256；FP32 fixed-grid eval、专用候选视觉脚本和 L5 仍待后续处理 |
| 12 | 仓库结构整理与瘦身 | 已完成第九批 | `docs/repro_audit/REPO_STRUCTURE_SLIMMING_AUDIT.md`、`docs/repro_audit/REPO_FILE_RESPONSIBILITY_MAP.md`、`docs/repro_audit/SLIMMING_EXECUTION_PLAN.md`、`docs/repro_audit/FIGURE_SCRIPT_SLIMMING_IMPACT_AUDIT.md`、`docs/repro_audit/FIGURE_DIRECTORY_CLEANUP_CANDIDATES.md`、`docs/repro_audit/FIGURE_DIRECTORY_CLEANUP_EXECUTION_PLAN.md`、`docs/stage_reviews/STAGE_12A_REPO_STRUCTURE_SLIMMING_AUDIT_REVIEW.md`、`docs/stage_reviews/STAGE_12B_FILE_RESPONSIBILITY_AND_SLIMMING_PLAN_REVIEW.md`、`docs/stage_reviews/STAGE_12B_FIGURE_SCRIPT_DEPENDENCY_REVIEW.md`、`docs/stage_reviews/STAGE_12B_GITKEEP_CLEANUP_REVIEW.md`、`docs/stage_reviews/STAGE_12B_SELECTED_PATCH_SCRIPT_INDEPENDENCE_REVIEW.md`、`docs/stage_reviews/STAGE_12B_FIGURE_DIRECTORY_CLEANUP_CANDIDATES_REVIEW.md`、`docs/stage_reviews/STAGE_12B_FIGURE_DIRECTORY_CLEANUP_EXECUTION_PLAN_REVIEW.md`、`docs/stage_reviews/STAGE_12B_FIGURE_COMMAND_ENTRY_CLEANUP_REVIEW.md`、`docs/stage_reviews/STAGE_12B_FIGURE_AUDIT_ENTRY_ALIGNMENT_REVIEW.md` | 12A 已完成结构瘦身审计，明确各顶层目录职责、源码目录功能、配置保留边界、图件脚本瘦身候选、文档归档候选和 ignored 本地内容处理建议；12B 已补充文件职责总表和实际瘦身执行计划；12B 补充复核已确认 full-shot 不属于最终论文图；12B-1 已删除 8 个冗余 `.gitkeep`，仅保留 8 个完整包挂载目录 `.gitkeep`；12B-2A 已完成最终 selected-patch 图脚本独立化，不再依赖 W4A32/W4A8/W4A4 历史 helper 或历史 `experiment_info.json`，并复跑三张最终量化图到 SHA256 完全一致；12B-2B 已列出 6 个非最终图件目录的删除/归档候选清单；12B-2C 已给出推荐删除策略和两批实际执行方案；12B-2D 已降级公开图件命令入口，当前公开说明只展示最终 selected-patch 图脚本；12B-2E 已统一剩余审计文档图件入口口径，明确最终论文没有采用 single-shot/full-shot，且 W4A8 selected patch 组不同于 W4A32/W4A4；尚未删除或移动历史图件目录 |
| 13 | 论文图表复现闭合验证 | 已完成第一批 | `docs/stage_reviews/STAGE_13A_PAPER_REPRODUCTION_CLOSURE_REVIEW.md` | 13A 已新增 `scripts/verify_paper_reproduction.py` 和 `tests/test_verify_paper_reproduction.py`；当前可用一个命令同时验证 21 行论文表格指标、5 个完整包 full JSONL 行数和四张最终实验图件 SHA256；本地完整审计模式下已确认表格、完整包最终图、论文参考图和已生成图件输出总状态均为 `pass`；当前完整测试集合为 108 个测试通过 |
| 14 | 复现闭合后的仓库整理基线 | 已完成第二批 | `docs/repro_audit/REPO_SLIMMING_BASELINE_AFTER_REPRO.md`、`docs/stage_reviews/STAGE_14A_REPO_SLIMMING_BASELINE_REVIEW.md`、`docs/stage_reviews/STAGE_14B_FIGURE_SLIMMING_PREFLIGHT_REVIEW.md` | 14A 已在阶段 13A 复现闭合后重新固定仓库瘦身执行基线；14B 预检发现 full-shot 辅助脚本仍引用 W4A32 历史目录，因此不应单独删除 3 个历史专用量化候选图目录；后续推荐改为合并删除 6 个非最终图件目录和 full-shot 辅助测试，执行后测试数应从 108 降为 106，且 `verify_paper_reproduction.py` 必须继续通过；文档归档和 `paper/` 是否纳入 GitHub 留到后续批次确认 |

## 后续固定要求

- 每个阶段结束后，必须新增对应 `docs/stage_reviews/STAGE_XX_<name>_REVIEW.md`。
- 阶段验收报告必须明确区分“源码已足够”和“实验可完整复现”。
- 不能只写迁移了哪些文件，还必须写当前不能做什么、缺少哪些后续资产。
- 用户审查通过后，才能进入下一阶段。
