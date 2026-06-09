# 整体迁移整理计划

> 给执行者：执行本计划时必须同时遵守 `docs/MIGRATION_PROTOCOL.md`。每个大阶段执行前先给用户确认计划清单；每个大阶段完成后停止，等待用户审查后再进入下一阶段。

## 目标

将开发仓库整理为一个可独立 GitHub 发布、并可通过完整包复现实验的论文源码仓库。

## 当前状态

- 新仓库骨架已创建。
- 迁移协议、迁移日志、逐文件迁移清单、GitHub 清单和完整包清单已建立。
- 已完成原仓库审计、SCRN FP32 复现源码迁移、BRECQ 核心源码迁移、量化实验谱系总览、论文复现映射。
- 已完成阶段 4A 主线量化 CLI、论文必要配置和校准数据加载辅助源码迁移。
- 已完成阶段 5 非冒烟测试迁移与补齐。
- 已完成阶段 6 数据说明、数据生成源码、数据测试和完整包数据清单。
- 已完成阶段 7A 模型检查点与结果候选只读审计。
- 已完成阶段 7B 轻量结果摘要、结果来源映射和 checkpoint 来源映射。
- 已完成阶段 8 论文图件脚本、图件来源映射和完整包最终图件边界。
- 已完成阶段 9A 精简环境依赖、阶段 9B GitHub README 和阶段 9C 复现实验报告。
- 已完成阶段 10A 完整包资产计划、10B 数据资产复制、10C 模型与结果资产复制、10D 最终实验图件复制、10E SHA256 与完整包一致性验证。
- 已完成阶段 11A 公开仓库边界审计和阶段 11B 论文激活量化结果口径修正。
- 尚未生成压缩包，尚未完成发布前最终检查和远端发布准备。
- 原仓库仍然只读。

## 总体原则

- 原仓库只读，新仓库是唯一写入目标。
- 每个阶段先给计划，确认后执行。
- 每轮操作记录 Git 状态、差异统计和迁移日志。
- 每个迁移文件记录到 `docs/MIGRATION_MANIFEST.md`。
- GitHub 只放轻量源码、配置、文档和参考结果。
- 大型数据、模型检查点、完整 JSONL 和最终图件只进入完整包。
- 不迁移冒烟测试，不迁移旧兼容入口。
- 所有可运行路径使用相对路径。
- 默认不运行长时间训练、量化或大型评估。

## 阶段 0：仓库骨架与操作协议

状态：已完成。

目标：

- 建立新仓库基础目录。
- 建立 `.gitignore`、迁移协议、迁移日志和清单文件。

已完成文件：

- `README.md`
- `.gitignore`
- `MANIFEST_GITHUB.md`
- `MANIFEST_FULL_BUNDLE.md`
- `docs/MIGRATION_PROTOCOL.md`
- `docs/MIGRATION_LOG.md`
- `docs/MIGRATION_MANIFEST.md`
- `docs/MIGRATION_PLAN.md`

审查点：

- 新仓库是否只包含骨架和协议类文件。
- 大文件忽略规则是否足够。
- 协议是否覆盖后续整理约束。

## 阶段 1：原仓库审计与文件分类

目标：

- 在不修改原仓库的前提下，形成完整文件结构理解。
- 输出可执行的迁移候选清单。

只读来源：

- `SCRN_BRECQ_app/`
- `SCRN_BRECQ_app/scrn_repro/`
- `SCRN_BRECQ_app/scrn_brecq/`
- `SCRN_BRECQ_app/paper_artifacts/`
- `SCRN_BRECQ_app/scrn_repro/datasets/`
- `SCRN_BRECQ_app/scrn_brecq/runs/`

计划动作：

- 使用只读命令统计目录、文件类型、Git 跟踪状态和大文件位置。
- 将文件初步分为 GitHub、完整包、排除三类。
- 明确每个候选模块的用途和依赖。

计划新增或更新：

- `docs/SOURCE_AUDIT.md`
- `docs/MIGRATION_MANIFEST.md`
- `MANIFEST_GITHUB.md`
- `MANIFEST_FULL_BUNDLE.md`
- `docs/MIGRATION_LOG.md`

验证：

- 源仓库 `git status --short -- SCRN_BRECQ_app` 无输出。
- 新仓库只新增审计文档，不复制源码或大文件。

阶段审查：

- 确认文件分类是否合理。
- 确认是否有遗漏的论文复现必要文件。
- 确认排除列表是否包含不该公开的历史噪音。

## 阶段 2：迁移 SCRN 复现源码

目标：

- 迁移 SCRN FP32 训练、数据准备和评估所需的最小源码集合。

候选来源：

- `SCRN_BRECQ_app/scrn_repro/model/`
- `SCRN_BRECQ_app/scrn_repro/data/`
- `SCRN_BRECQ_app/scrn_repro/training/`
- `SCRN_BRECQ_app/scrn_repro/utils/`
- `SCRN_BRECQ_app/scrn_repro/cli/prepare_patches.py`
- `SCRN_BRECQ_app/scrn_repro/cli/train_scrn.py`
- `SCRN_BRECQ_app/scrn_repro/cli/test_scrn.py`
- `SCRN_BRECQ_app/scrn_repro/cli/evaluate_scrn_multi.py`

目标位置：

- `scrn_repro/`

明确排除：

- 冒烟测试文件。
- 临时实验脚本。
- 缓存、运行输出和历史失败结果。

验证：

- 检查 import 是否仍依赖旧包名或本机绝对路径。
- 先做静态检查和轻量导入检查，不运行训练。

阶段审查：

- SCRN 复现源码是否足够但不过量。
- 是否存在旧兼容入口依赖。
- README 后续命令是否可以使用相对路径描述。

## 阶段 3：迁移 BRECQ 核心源码

目标：

- 迁移 BRECQ 权重量化、激活量化、重构、校准、导出和验证所需核心源码。

候选来源：

- `SCRN_BRECQ_app/scrn_brecq/quant/`
- `SCRN_BRECQ_app/scrn_brecq/model/`
- `SCRN_BRECQ_app/scrn_brecq/utils/`

目标位置：

- `scrn_brecq/quant/`
- `scrn_brecq/model/`
- `scrn_brecq/utils/`

明确排除：

- 与论文复现无关的历史探针代码。
- 已确认不需要的旧兼容入口。
- 冒烟测试相关代码。

验证：

- 检查核心模块 import。
- 检查是否存在本机绝对路径。
- 不运行 BRECQ 长时间量化。

阶段审查：

- BRECQ 核心文件是否可解释其论文贡献。
- 是否包含过多历史实验分支。

## 阶段 3A：量化实验谱系总览

目标：

- 在迁移 CLI、配置、结果和 checkpoint 之前，先整理原仓库量化实验主线。
- 明确权重量化、激活量化、mixed precision、显存分析和最终 selector realization 之间的关系。
- 区分论文主线、诊断探索、负结果、历史运行和后续应排除内容。

阶段性质：

- 本阶段是补充审计阶段，不复制源码、数据、模型检查点、JSONL 或图件。
- 本阶段只生成文档，用于指导阶段 4、阶段 7 和阶段 8 的筛选。

只读来源：

- `SCRN_BRECQ_app/scrn_brecq/DEVELOPMENT_LOG.md`
- `SCRN_BRECQ_app/scrn_brecq/ACTIVATION_QUANTIZATION_LOG.md`
- `SCRN_BRECQ_app/scrn_brecq/NE008_MEMORY_PROFILING_LOG.md`
- `SCRN_BRECQ_app/scrn_brecq/configs/activation_quantization/`
- `SCRN_BRECQ_app/scrn_brecq/runs/`
- `SCRN_BRECQ_app/scrn_brecq/paper_artifacts/ARTIFACTS_LOG.md`

计划新增或更新：

- `docs/QUANT_EXPERIMENT_OVERVIEW.md`
- `docs/stage_reviews/STAGE_03A_QUANT_EXPERIMENT_OVERVIEW_REVIEW.md`
- `docs/STAGE_REVIEW_INDEX.md`
- `docs/MIGRATION_LOG.md`
- `docs/MIGRATION_MANIFEST.md`
- `MANIFEST_GITHUB.md`

验证：

- 确认本阶段没有迁入大文件。
- 确认本阶段没有迁入 generated runs、checkpoint、JSONL、图件或缓存。
- 确认源仓库状态不变。

阶段审查：

- 量化实验谱系是否足以指导后续 CLI/configs/results/checkpoints 筛选。
- 是否明确说明阶段三只完成核心源码，不等于完整量化实验整理完成。
- 是否把 NE008 理论 packed memory 与真实 packed backend 实测边界说清楚。

## 阶段 3B：论文复现映射

目标：

- 基于用户复制到 `paper/` 的论文正文和图件，建立论文内容到新仓库代码、配置、数据、checkpoint、结果和图件脚本的映射。
- 明确论文中每个表格和图件后续需要哪些复现资产支撑。
- 识别论文表格数值与原仓库实验日志之间可能存在的口径差异，避免后续阶段误选结果。

阶段性质：

- 本阶段是补充审计阶段，不复制源仓库资产。
- `paper/` 作为本地参考材料使用，默认忽略，不进入 GitHub。
- 本阶段生成公开可追踪的复现映射文档。

本地参考：

- `paper/main.tex`
- `paper/figures/`

计划新增或更新：

- `.gitignore`
- `docs/PAPER_REPRO_MAPPING.md`
- `docs/stage_reviews/STAGE_03B_PAPER_REPRO_MAPPING_REVIEW.md`
- `docs/STAGE_REVIEW_INDEX.md`
- `docs/MIGRATION_LOG.md`
- `docs/MIGRATION_MANIFEST.md`
- `MANIFEST_GITHUB.md`
- `MANIFEST_FULL_BUNDLE.md`

验证：

- 确认 `paper/` 未进入 Git 跟踪。
- 确认本阶段只提交文档和忽略规则。
- 确认源仓库状态不变。

阶段审查：

- 论文表格和图件是否均有后续复现资产映射。
- 是否明确需要阶段 7 核对的指标口径差异。
- 是否足以指导阶段 4 的 CLI/configs 筛选。

## 阶段 4：迁移命令入口、配置和轻量脚本

目标：

- 迁移复现实验所需命令入口、配置文件和轻量编排脚本。
- 本阶段拆分执行，先完成主线量化与论文配置，再按需要补充历史消融、诊断或资源分析脚本。

候选来源：

- `SCRN_BRECQ_app/scrn_brecq/cli/`
- `SCRN_BRECQ_app/scrn_brecq/configs/`
- 原仓库中用于论文主表、图件和验证的必要脚本。

目标位置：

- `scrn_brecq/cli/`
- `configs/`
- `scripts/`

阶段 4A 已迁移：

- `scrn_brecq/cli/quantize_scrn.py`
- `scrn_brecq/cli/activation_only_quantize_scrn.py`
- `scrn_brecq/cli/evaluate_quantized_scrn.py`
- `scrn_brecq/cli/evaluate_quantized_scrn_multi.py`
- `scrn_brecq/cli/evaluate_quantized_scrn_grid.py`
- `scrn_brecq/cli/verify_quantized_scrn.py`
- `scrn_brecq/cli/materialize_ne008h_activation_selectors.py`
- `scrn_brecq/cli/profile_quantized_scrn_memory.py`
- `scrn_brecq/cli/estimate_deployment_memory.py`
- `scrn_brecq/data/calibration_loader.py`
- `configs/default_quant_config.json`
- `configs/activation_quantization/ne009/`

阶段 4A 边界：

- 已覆盖 W4A32、W4A8、W4A4、NE006R、NE007、budget selector 等论文主线配置。
- 已覆盖 selector manifest 的配置闭包，包括 `budget-640.json`、`budget-680.json` 和 `ne007b-fixed.json`。
- 未迁移历史临时 probe 脚本、失败运行脚本或大规模结果资产。

明确排除：

- 冒烟测试入口。
- 重复运行和失败运行使用的临时脚本。
- 只服务历史开发调试的脚本。

验证：

- 命令帮助或静态入口检查。
- 配置文件路径改为相对路径。
- 记录每个脚本路径修改原因。

阶段审查：

- 命令入口是否覆盖 README 的三种复现层级。
- 配置是否只保留论文必要项。

## 阶段 5：迁移非冒烟测试

状态：已完成。

目标：

- 迁移或新建必要的非冒烟测试，验证核心代码和复现资产。

候选来源：

- 原仓库中非冒烟测试。
- 后续为新路径适配新增的轻量测试。

目标位置：

- `tests/`

测试类别：

- 单元测试。
- 模型检查点验证。
- 复现实验命令检查。

明确排除：

- 冒烟测试。
- 冒烟测试运行产物。
- 临时冒烟测试命令。

验证：

- 运行短时间、确定性、CPU 兼容测试。
- 不默认运行长时间训练或量化。

阶段审查：

- 测试是否真正覆盖迁移风险。
- 是否误迁移冒烟测试。

已完成文件：

- `tests/test_evaluate_scrn_multi.py`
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

验证结果：

- `conda run -n quant python -B -m unittest discover -s tests -p 'test_*.py'` 运行 77 个测试，结果为 `OK`。

## 阶段 6：整理数据说明与完整包数据清单

状态：已完成。

目标：

- 明确 GitHub 不含大数据，但完整包可离线复现数据准备流程。

候选来源：

- 原始 SEG-Y 文件位置。
- 最终主线 SCRN 数据集。
- 数据准备脚本和数据集 manifest。

目标位置：

- `data/README.md`
- `data/manifests/`
- `MANIFEST_FULL_BUNDLE.md`
- `SHA256SUMS.txt`

已完成文件：

- `data/README.md`
- `data/manifests/README.md`
- `data/manifests/DATA_PREPARATION.md`
- `data/manifests/raw_segy_sources.csv`
- `data/manifests/final_dataset_summary.csv`
- `scrn_brecq/data/paper_scrn_datasets.py`
- `scrn_brecq/data/per_patch_normalization.py`
- `scrn_brecq/cli/prepare_scrn_paper_datasets.py`
- `scrn_brecq/cli/prepare_per_patch_normalized_datasets.py`
- `tests/test_paper_scrn_datasets.py`
- `tests/test_per_patch_normalization.py`
- `docs/stage_reviews/STAGE_06_DATA_MANIFEST_REVIEW.md`

GitHub 内容：

- 数据说明。
- 数据集生成步骤。
- 小型 manifest 或元数据。

完整包内容：

- 原始 SEG-Y。
- 最终主线预处理数据集。
- 必要中间产物。

验证：

- 大文件不进入 Git。
- 完整包数据列清单后再复制。
- 关键数据生成校验和。

当前结论：

- GitHub 只包含轻量源码、说明和小型清单。
- 完整包目标已明确为五个原始 SEG-Y、三份最终主线数据集和可选中间 energy-filtered 数据。
- `SHA256SUMS.txt` 需要在阶段 10 实际复制完整包资产后生成。

阶段审查：

- 最终主线数据集是否明确。
- 是否包含原始 SEG-Y 到最终数据集的路径说明。

## 阶段 7：整理模型检查点与结果参考

状态：已完成阶段 7A 候选审计和阶段 7B 轻量结果摘要，尚未迁移 checkpoint、完整 JSONL、verification 原始文件或完整 run。

目标：

- 只保留复现论文表格和图件必须的模型检查点与结果。

候选来源：

- FP32 主线模型检查点。
- BRECQ 权重量化模型检查点。
- 激活量化和混合精度必要模型检查点。
- 论文主表 metrics、summary、小型参考 JSON。
- 必要完整 JSONL 和验证结果。

目标位置：

- `checkpoints/`
- `results_reference/metrics/`
- `results_reference/summaries/`
- `results_reference/paper_tables/`
- `results_reference/full_jsonl/`
- `results_reference/verification/`

GitHub 内容：

- 主表指标。
- 精简 summary。
- 小型参考 JSON。

完整包内容：

- 必要模型检查点。
- 必要完整 JSONL。
- 模型检查点验证输出。

明确排除：

- 重复运行记录。
- 失败运行记录。
- 临时缓存。
- 冒烟测试运行产物。

验证：

- 模型检查点复制前先列清单。
- 大文件复制后生成校验和。
- 必要时运行模型检查点验证命令，运行前需确认。

阶段 7A 已完成：

- 新增 `docs/CHECKPOINT_RESULT_AUDIT.md`。
- 新增 `docs/stage_reviews/STAGE_07A_CHECKPOINT_RESULT_AUDIT_REVIEW.md`。
- 已确认 FP32、W4A32、W4A8、W4A4、NE006R、budget-500、NE007A 等论文主线结果和 checkpoint 候选。
- 已确认 budget-640、budget-680、NE007G、NE007I、NE007C 属于补充候选，是否复制 checkpoint 需要后续确认。
- 已确认 `smoke` run、重复 epoch checkpoint、单样本 `.npy`、整段 `runs/`、失败 run、临时 probe run 和缓存继续排除。

阶段 7B 建议输出：

阶段 7B 已完成：

- `results_reference/metrics/main_metrics_summary.csv`
- `results_reference/metrics/main_metrics_summary.json`
- `results_reference/metrics/ne009_selector_summary.csv`
- `results_reference/summaries/result_source_map.md`
- `results_reference/summaries/checkpoint_source_map.md`
- `results_reference/paper_tables/table_metric_mapping.csv`
- `results_reference/README.md`
- `docs/stage_reviews/STAGE_07B_RESULTS_SUMMARY_REVIEW.md`

阶段 7 当前边界：

- GitHub 已具备论文主表和 selector 补充结果的轻量参考。
- 完整 JSONL、checkpoint、verification 原始输出和 SHA256 仍留到阶段 10。

阶段审查：

- 模型检查点数量是否最小。
- 结果是否足以复现论文表格。

## 阶段 8：整理论文图件脚本与最终图件

状态：已完成。

目标：

- 迁移论文图件生成脚本，并区分 GitHub 脚本与完整包最终图件。

候选来源：

- `SCRN_BRECQ_app/scrn_brecq/paper_artifacts/`
- 相关图件生成脚本。
- 最终论文图件。

目标位置：

- `paper_artifacts/experiments/`
- `paper_artifacts/scripts/`
- `paper_artifacts/final_figures/`

GitHub 内容：

- 图件生成脚本。
- 图件生成说明。
- 图件来源映射。
- 图件实验轻量元信息。

完整包内容：

- 最终图件。
- 必要中间结果。

已完成内容：

- 迁移 `scrn_brecq/cli/visualize_quantized_scrn_grid.py`。
- 迁移七个 `paper_artifacts/experiments/` 图件实验目录的脚本、README 和 `experiment_info.json`。
- 新增 `paper_artifacts/FIGURE_SOURCE_MAP.md`。
- 新增 `paper_artifacts/final_figures/FIGURE_MANIFEST.md`。
- 新增 `paper_artifacts/scripts/README.md`。
- 新增 `docs/stage_reviews/STAGE_08_PAPER_ARTIFACTS_REVIEW.md`。

阶段 8 当前边界：

- 原仓库 `final/` 目录只有 README，没有最终 PNG/PDF 本体。
- GitHub 不包含候选 PNG/PDF、候选 manifest、完整 JSONL、checkpoint 或最终图件。
- 完整包阶段需要用户确认最终选用图件后再复制或重新生成，并生成 SHA256。

验证：

- 检查脚本路径是否相对。
- 默认不批量生成图件，除非明确要求。

阶段审查：

- 图件脚本是否覆盖论文图件。
- 最终图件是否仅进入完整包。

## 阶段 9：环境、README 和复现实验报告

状态：已完成。

目标：

- 形成可读、可执行、层次清晰的复现说明。

计划新增或更新：

- `README.md`
- `environment.yml`
- `requirements.txt`
- `docs/REPRODUCTION_REPORT.md`
- `docs/REPRODUCTION_FULL_REPORT.md`

阶段 9A 已完成：

- `environment.yml`
- `requirements.txt`
- `docs/DEPENDENCY_AUDIT.md`
- `docs/stage_reviews/STAGE_09A_ENVIRONMENT_REVIEW.md`

阶段 9B 已完成：

- 重写 `README.md`
- 新增 `docs/stage_reviews/STAGE_09B_README_REVIEW.md`

阶段 9C 已完成：

- 新增 `docs/REPRODUCTION_REPORT.md`
- 新增 `docs/REPRODUCTION_FULL_REPORT.md`
- 新增 `docs/stage_reviews/STAGE_09C_REPRODUCTION_REPORTS_REVIEW.md`

阶段 9A 边界：

- 环境文件基于当前新仓库源码 import 审计生成。
- 不导出原开发环境 `quant` 的完整包列表。
- 不参考其它无关项目的环境文件、Makefile 或复现报告。
- README 和复现实验报告已分别在阶段 9B/9C 完成。

阶段 9B 边界：

- README 已作为 GitHub 公开入口完成。
- README 中依赖完整包的命令只作为复现流程说明，本阶段不运行长时间训练、量化、固定网格评估或图件生成。

阶段 9C 边界：

- GitHub 精简报告和完整包报告均为纯文本说明，不包含数据、checkpoint、完整 JSONL、verification 原始文件或最终图件。
- `docs/REPRODUCTION_FULL_REPORT.md` 会随 GitHub 保留一份纯文本副本，完整包也应保留同一文件。
- 阶段 9C 不运行长时间训练、量化、固定网格评估或图件生成。

README 层级：

- 从原始 SEG-Y 准备数据、训练 SCRN、评估 FP32。
- 从 FP32 模型检查点重新运行 BRECQ 权重量化、激活量化、混合精度量化和评估。
- 从已有模型检查点直接复现论文表格、图件和验证结果。

验证：

- README 命令使用相对路径。
- 环境文件不绑定本机绝对路径。
- GitHub 放精简报告；完整包保留全文报告；纯文本全文报告在 GitHub 中保留一份副本以便提前审阅完整包边界。

阶段审查：

- 说明是否面向复现，而不是开发流水账。
- 命令是否和迁移后的目录一致。

## 阶段 10：最终验证、打包与发布准备

状态：已完成 10A 清单阶段、10B 数据资产复制、10C 模型与结果资产复制、10D 最终实验图件复制和 10E 完整包一致性验证。

目标：

- 确认 GitHub 仓库和完整包边界正确。
- 按确认后的完整包资产清单复制数据、checkpoint、完整 JSONL、verification 和最终图件。
- 生成 SHA256 校验和并完成发布前检查。

阶段 10A 已完成：

- 新增 `docs/FULL_BUNDLE_ASSET_PLAN.md`。
- 新增 `docs/stage_reviews/STAGE_10A_FULL_BUNDLE_ASSET_PLAN_REVIEW.md`。
- 确认完整包资产分为必选、可选和排除三类。

阶段 10A 边界：

- 只生成清单和验收文档，不复制大文件。
- 不运行训练、量化、固定网格评估、checkpoint verification 或图件生成。
- 当时进入 10B 前需要用户确认可选 checkpoint、可选中间数据和最终图件来源；这些取舍已在阶段 10B、10C、10D 和阶段 11C 后续补齐中落实。

阶段 10B 已完成：

- 在 `bundles/scrn_brecq_repro_full/data/raw_segy/` 复制五个原始 SEG-Y/SGY 文件。
- 在 `bundles/scrn_brecq_repro_full/data/full/` 复制三份最终主线数据集。
- 验证 train/cali/test `.npy` 数量分别为 `10750`、`1024`、`478`。
- 保持中间数据不默认复制。

阶段 10B 边界：

- 复制的数据资产仅进入完整包目录，仍受 `.gitignore` 保护，不进入 GitHub。
- 本阶段不生成 SHA256，留到阶段 10E。
- 本阶段不复制 checkpoint、完整 JSONL、verification 或最终图件。

阶段 10C 已完成：

- 在 `bundles/scrn_brecq_repro_full/checkpoints/` 复制 FP32、W4A32 和 NE009 五个主线对象的必选 checkpoint。
- 在 `bundles/scrn_brecq_repro_full/results_reference/full_jsonl/` 复制 FP32、W4A32 和 NE009 五个主线对象的完整 `metrics.json` 与 `per_sample_metrics.jsonl`。
- 在 `bundles/scrn_brecq_repro_full/results_reference/verification/` 复制 W4A32 与 NE009 final checkpoint verification 原始输出。
- 在 `bundles/scrn_brecq_repro_full/results_reference/resource_analysis/ne008/` 复制 NE008 理论 packed memory 与 budget search 必要 JSON。

阶段 10C 边界：

- 复制的 checkpoint、完整 JSONL、verification 和资源分析文件仅进入完整包目录，仍受 `.gitignore` 保护，不进入 GitHub。
- 未复制 `w4a32-weight`、`budget-640`、`budget-680`、`ne007g-fixed`、`ne007i-fixed`、`ne007c-fixed` 和 `ne007b-fixed`。
- 本阶段不生成 SHA256，留到阶段 10E。
- 本阶段不复制最终图件，留到阶段 10D。

阶段 10D 已完成：

- 在 `bundles/scrn_brecq_repro_full/paper_artifacts/final_figures/` 复制四张最终实验图件。
- 图件来源为本地论文参考目录 `paper/figures/`。
- 更新 `paper_artifacts/final_figures/FIGURE_MANIFEST.md` 和阶段 10D 验收记录。

阶段 10D 边界：

- 最终图件本体仅进入完整包目录，仍受 `.gitignore` 保护，不进入 GitHub。
- 未复制 `scrn_network_structure.png`，因为用户已明确模型结构图不用管。
- 未复制 `empty-resolution.pdf`，因为未在 `paper/main.tex` 中发现明确引用。
- 本阶段不生成 SHA256，留到阶段 10E。

阶段 10E 已完成：

- 在 `bundles/scrn_brecq_repro_full/SHA256SUMS.txt` 生成完整包校验清单。
- 阶段 11B 新增论文原始 W4A8/W4A4 资产后，校验清单已重新生成并覆盖完整包内除自身外的 12329 个文件；阶段 11C 后续补齐 W4A32 单卡、原始 NE006r、原始 NE007a/b/c 和 packed 资产后，条目数更新为 12392；阶段 11D 补齐默认评估样本后，当前条目数更新为 12394。
- 执行 `sha256sum -c SHA256SUMS.txt`，所有条目校验成功。
- 复核完整包资产数量、Git 忽略状态、公开区大文件边界和源仓库只读状态。

阶段 10E 边界：

- 本阶段不生成压缩包，留到阶段 10F。
- 本阶段不推送 GitHub。
- 本阶段不运行长时间训练、量化或固定网格评估。

验证内容：

- GitHub 跟踪文件检查。
- 大文件忽略规则检查。
- 绝对路径扫描。
- 冒烟测试文件扫描。
- 旧兼容入口扫描。
- 单元测试。
- 可选模型检查点验证。
- 可选复现实验命令检查。

计划产物：

- `docs/FULL_BUNDLE_ASSET_PLAN.md`
- `SHA256SUMS.txt`
- 完整包目录或压缩包。
- 最终 `MANIFEST_GITHUB.md`
- 最终 `MANIFEST_FULL_BUNDLE.md`
- 最终 `docs/MIGRATION_MANIFEST.md`

阶段审查：

- 是否可以发布 GitHub。
- 是否可以生成完整包。
- 是否需要继续删减公开仓库内容。

## 阶段 11：复现审计、试运行与仓库改进

状态：已完成 11A 公开仓库边界审计、11B 论文激活量化口径修正、11C 论文模型资产补齐审计和 11D 核心复现支撑审计。

目标：

- 将当前仓库当作论文源码交付物审计，而不是继续无选择地迁移文件。
- 检查公开仓库边界、完整包资产、文档一致性、环境依赖和分层复现实跑。
- 将发现的问题形成清单，并按影响级别修复。

阶段 11 计划已完成：

- 新增 `docs/repro_audit/REPRO_AUDIT_PLAN.md`。
- 明确 11A 到 11G 的审计、试运行和修复路线。

阶段 11A 已完成：

- 新增 `docs/repro_audit/REPO_BOUNDARY_AUDIT.md`。
- 新增 `docs/stage_reviews/STAGE_11A_REPO_BOUNDARY_AUDIT_REVIEW.md`。
- 检查 Git 跟踪文件、大文件、受禁扩展、本机绝对路径、旧包名、smoke/失败/临时 run 痕迹、缓存和 `.gitignore` 保护。
- 未发现 P0/P1 公开仓库边界问题。

阶段 11A 边界：

- 本阶段不删除 ignored 缓存。
- 本阶段不修改源码、配置、数据、checkpoint、完整 JSONL、verification、图件或完整包资产。
- 本阶段不运行训练、量化、固定网格评估或压缩打包。

阶段 11B 已完成：

- 将论文 W4A8/W4A4 主实验口径对齐到 NE000 原始激活量化结果。
- 补齐完整包中的原始 W4A8/W4A4 checkpoint、完整 JSONL 和 verification。

阶段 11C 已完成：

- 根据用户确认的论文模型路径补齐 W4A32 单卡主来源、原始 NE006r、原始 NE007a/b/c 和 packed 三类目录。
- 将 W4A32 主表来源切换为单卡 run，分布式 run 保留为旁证。

阶段 11D 已完成：

- 按数据链路、环境链路和结果映射三个支撑审计完整包。
- 补入 `data/intermediate/scrn_main_test/{clear.npy,noise_and_miss.npy}`。
- 将 NE009 配置和相关 CLI 默认 W4A32 输入统一改为 `checkpoints/quantized/w4a32-single/weight_recon.pth`。
- 重新生成并验证完整包 `SHA256SUMS.txt`，当前条目数为 12394。

## 当前下一步

阶段 11E 文档一致性审计、阶段 11 L4 最小 checkpoint verification 和阶段 11F 环境与依赖复核均已完成。

下一步建议二选一：

- 进入阶段 11I 发布前总审计，检查 Git 状态、公开仓库边界、完整包 SHA256、README/manifest 一致性和远端发布状态。
- 如还想增加运行覆盖，在用户确认设备、预计耗时和输出目录后执行 L3 小样本 fixed-grid eval 或图件小范围生成。
