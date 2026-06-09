# 文件职责总表

日期：2026-06-10

## 定位

本文档回答“当前仓库每个目录和关键文件负责什么”。它不是源仓库开发日志，而是面向后续论文复现仓库整理的职责表。

判定口径：

- `保留`：直接支撑论文图、表、训练、量化、测试或完整包边界。
- `暂保留`：仍支撑诊断表、辅助验证或尚未合并到最终文档。
- `归档候选`：历史迁移、审计、候选选择过程；对最终复现用户不是入口。
- `删除候选`：明显冗余或不再支撑最终论文复现目标。
- `完整包资产`：不进入 GitHub，但在完整包中需要存在。
- `本地忽略`：只用于本机审计或临时输出。

## 顶层文件

| 文件 | 职责 | 复现关系 | 当前判断 |
| --- | --- | --- | --- |
| `.gitignore` | 保护数据、checkpoint、JSONL、runs、paper 本地参考不误入 Git | 发布边界必需 | 保留 |
| `README.md` | GitHub 主入口，说明环境、数据、模型、图表复现命令 | 用户复现必需 | 保留，最终发布前继续精简 |
| `environment.yml` | conda 环境摘要 | 环境复现必需 | 保留 |
| `requirements.txt` | pip 依赖摘要 | 环境复现必需 | 保留 |
| `MANIFEST_GITHUB.md` | 公开仓库内容边界 | GitHub 发布边界必需 | 保留，最终发布前压缩 |
| `MANIFEST_FULL_BUNDLE.md` | 完整包内容边界 | 完整包复现必需 | 保留 |

## 资产挂载目录

| 目录或文件 | 职责 | GitHub | 完整包 | 当前判断 |
| --- | --- | --- | --- | --- |
| `data/README.md` | 说明数据目录和 GitHub/完整包边界 | 是 | 是 | 保留 |
| `data/raw_segy/.gitkeep` | 保留 raw SEG-Y 挂载目录 | 是 | 是 | 保留，因目录无其它跟踪文件 |
| `data/full/.gitkeep` | 保留完整数据集挂载目录 | 是 | 是 | 保留，因目录无其它跟踪文件 |
| `data/intermediate/.gitkeep` | 保留中间/单样本数据挂载目录 | 是 | 是 | 保留，因目录无其它跟踪文件 |
| `data/manifests/README.md` | 数据 manifest 说明 | 是 | 是 | 保留 |
| `data/manifests/DATA_PREPARATION.md` | 原始 SEG-Y 到最终数据集流程 | 是 | 是 | 保留 |
| `data/manifests/final_dataset_summary.csv` | train/cali/test 数量和数据集摘要 | 是 | 是 | 保留 |
| `data/manifests/raw_segy_sources.csv` | 原始 SEG-Y 来源清单 | 是 | 是 | 保留 |
| `data/manifests/.gitkeep` | 目录锚点 | 是 | 是 | 删除候选，目录已有实际文件 |
| `checkpoints/README.md` | checkpoint 目录和完整包边界说明 | 是 | 是 | 保留 |
| `checkpoints/fp32/.gitkeep` | FP32 checkpoint 挂载目录 | 是 | 是 | 保留 |
| `checkpoints/quantized/.gitkeep` | quantized checkpoint 挂载目录 | 是 | 是 | 保留 |
| `checkpoints/packed/.gitkeep` | packed 目录挂载锚点 | 是 | 是 | 保留 |
| `results_reference/full_jsonl/.gitkeep` | full JSONL 完整包挂载目录 | 是 | 是 | 保留 |
| `results_reference/verification/.gitkeep` | verification 完整包挂载目录 | 是 | 是 | 保留 |

## `scrn_repro/` 职责

| 文件 | 职责 | 复现关系 | 当前判断 |
| --- | --- | --- | --- |
| `scrn_repro/__init__.py` | 包初始化 | import 入口 | 保留 |
| `scrn_repro/model/scrn.py` | SCRN 网络结构 | FP32、W4A32、W4A8、W4A4 checkpoint 加载和推理依赖 | 保留 |
| `scrn_repro/model/__init__.py` | 模型子包初始化 | import 入口 | 保留 |
| `scrn_repro/data/dataset.py` | SCRN 数据集类 | 训练和测试数据加载 | 保留 |
| `scrn_repro/data/degradation.py` | 固定退化协议和随机退化 | 表格 fixed-grid eval、图件退化输入 | 保留 |
| `scrn_repro/data/patches.py` | patch 提取工具 | 从 SEG-Y 构造数据集 | 保留 |
| `scrn_repro/data/__init__.py` | 数据子包初始化 | import 入口 | 保留 |
| `scrn_repro/training/checkpoint.py` | checkpoint 保存/加载 | FP32 训练和恢复 | 保留 |
| `scrn_repro/training/run_manager.py` | 训练 run 目录管理 | FP32 训练复现 | 保留 |
| `scrn_repro/training/__init__.py` | 训练子包初始化 | import 入口 | 保留 |
| `scrn_repro/utils/metrics.py` | SNR/SSIM 等指标 | 图表指标计算 | 保留 |
| `scrn_repro/utils/misc.py` | 通用工具 | 训练/测试辅助 | 保留 |
| `scrn_repro/utils/__init__.py` | 工具子包初始化 | import 入口 | 保留 |
| `scrn_repro/cli/prepare_patches.py` | 从 SEG-Y 准备基础 patch | 数据生成链路 | 保留 |
| `scrn_repro/cli/train_scrn.py` | FP32 训练入口 | 生成 FP32 checkpoint | 保留 |
| `scrn_repro/cli/test_scrn.py` | 单 checkpoint 测试和 `--save-figure` | `fp32_example.png` 复现必需 | 保留 |
| `scrn_repro/cli/evaluate_scrn_multi.py` | FP32 多模型/固定退化评估 | FP32 表格结果重跑入口 | 保留，后续可继续改进显式路径 |
| `scrn_repro/cli/__init__.py` | CLI 子包初始化 | import 入口 | 保留 |

## `scrn_brecq/` 职责

| 文件 | 职责 | 复现关系 | 当前判断 |
| --- | --- | --- | --- |
| `scrn_brecq/__init__.py` | 包初始化 | import 入口 | 保留 |
| `scrn_brecq/model/scrn_loader.py` | 加载 SCRN FP32 模型并适配 checkpoint | 量化入口依赖 | 保留 |
| `scrn_brecq/model/__init__.py` | 模型子包初始化 | import 入口 | 保留 |
| `scrn_brecq/data/calibration_loader.py` | BRECQ 校准数据加载 | W4A32、激活量化重建 | 保留 |
| `scrn_brecq/data/paper_scrn_datasets.py` | 论文主线数据集生成 | 数据表和数据复现链路 | 保留 |
| `scrn_brecq/data/per_patch_normalization.py` | per-patch absmax 归一化 | 主线数据集和 fixed-grid 测试 | 保留 |
| `scrn_brecq/data/__init__.py` | 数据子包初始化 | import 入口 | 保留 |
| `scrn_brecq/quant/quant_layer.py` | 量化层和量化器 | 所有 BRECQ 量化模型核心 | 保留 |
| `scrn_brecq/quant/quant_block.py` | 量化 block 包装 | block reconstruction | 保留 |
| `scrn_brecq/quant/quant_model.py` | 整网量化替换和状态管理 | W4A32/W4A8/W4A4 checkpoint | 保留 |
| `scrn_brecq/quant/adaptive_rounding.py` | AdaRound 权重舍入 | W4A32 权重重建 | 保留 |
| `scrn_brecq/quant/block_recon.py` | block reconstruction | W4A32 权重重建主逻辑 | 保留 |
| `scrn_brecq/quant/layer_recon.py` | layer reconstruction | 层级重建辅助 | 保留 |
| `scrn_brecq/quant/fold_bn.py` | BN 折叠 | 量化前结构处理 | 保留 |
| `scrn_brecq/quant/data_utils.py` | 校准/重建数据工具 | 量化重建辅助 | 保留 |
| `scrn_brecq/quant/activation_range.py` | 激活范围初始化和粒度 | W4A8/W4A4/NE006/NE009 | 保留 |
| `scrn_brecq/quant/activation_precision.py` | 激活 mixed precision 位宽选择 | NE007/NE009 mixed precision | 保留 |
| `scrn_brecq/quant/activation_sensitivity.py` | 激活敏感性分析 | 敏感性表和 mixed precision 依据 | 保留 |
| `scrn_brecq/quant/activation_diagnostics.py` | 激活有效整数级别/离群值诊断 | 诊断表依据 | 保留 |
| `scrn_brecq/quant/__init__.py` | quant 子包初始化 | import 入口 | 保留 |
| `scrn_brecq/utils/io.py` | JSON/IO 工具 | CLI 输出和配置读取 | 保留 |
| `scrn_brecq/utils/model_size.py` | 模型大小统计 | 参数存储表 | 保留 |
| `scrn_brecq/utils/packed_export.py` | packed 权重导出 | W4A32 packed 组成表 | 保留 |
| `scrn_brecq/utils/packed_deployment.py` | packed 恢复 | packed 验证和部署一致性 | 保留 |
| `scrn_brecq/utils/__init__.py` | utils 子包初始化 | import 入口 | 保留 |
| `scrn_brecq/cli/prepare_scrn_paper_datasets.py` | 生成论文主线数据集 | 数据复现链路 | 保留 |
| `scrn_brecq/cli/prepare_per_patch_normalized_datasets.py` | 生成 per-patch normalized 数据集 | 主线数据集复现 | 保留 |
| `scrn_brecq/cli/quantize_scrn.py` | W4A32 权重量化 | 生成权重量化 checkpoint | 保留 |
| `scrn_brecq/cli/activation_only_quantize_scrn.py` | W4A8/W4A4/NE006/NE007/NE009 激活量化 | 生成激活量化 checkpoint | 保留 |
| `scrn_brecq/cli/evaluate_quantized_scrn_grid.py` | 固定退化网格评估 | 量化质量表格重跑入口 | 保留 |
| `scrn_brecq/cli/verify_quantized_scrn.py` | checkpoint 加载和前向验证 | 模型资产验证 | 保留 |
| `scrn_brecq/cli/estimate_deployment_memory.py` | theoretical ideal_packed 显存估计 | 资源表和显存约束表 | 保留 |
| `scrn_brecq/cli/materialize_ne008h_activation_selectors.py` | NE008H selector 到 NE009 配置 | 显存约束 mixed precision | 保留 |
| `scrn_brecq/cli/profile_quantized_scrn_memory.py` | fake-quant profiling | 辅助诊断，不是论文主口径 | 暂保留 |
| `scrn_brecq/cli/evaluate_quantized_scrn.py` | 单样本量化评估 | 辅助入口 | 暂保留 |
| `scrn_brecq/cli/evaluate_quantized_scrn_multi.py` | 多样本量化评估 | 辅助入口 | 暂保留 |
| `scrn_brecq/cli/visualize_quantized_scrn_grid.py` | fixed-grid 可视化辅助 | 辅助入口 | 暂保留 |
| `scrn_brecq/cli/__init__.py` | CLI 子包初始化 | import 入口 | 保留 |

## `configs/` 职责

| 文件 | 职责 | 当前判断 |
| --- | --- | --- |
| `configs/default_quant_config.json` | W4A32 权重量化默认配置 | 保留 |
| `configs/activation_quantization/baseline/w4a8-original.json` | 论文原始 W4A8 主实验配置 | 保留 |
| `configs/activation_quantization/baseline/w4a4-original.json` | 论文原始 W4A4 主实验配置 | 保留 |
| `configs/activation_quantization/ne009/ne006r-fixed.json` | 低显存 A4/g4 参考 | 保留 |
| `configs/activation_quantization/ne009/budget-500.json` | 500 MiB 预算搜索结果 | 保留 |
| `configs/activation_quantization/ne009/ne007a-fixed.json` | 论文 W4A4 + 选择性 A8 主方案 | 保留 |
| `configs/activation_quantization/ne009/selector_manifest.json` | NE009 配置索引 | 保留 |
| `budget-640.json`、`budget-680.json` | 预算搜索轨迹补充 | 暂保留，归档候选 |
| `ne007b-fixed.json`、`ne007c-fixed.json`、`ne007g-fixed.json`、`ne007i-fixed.json` | mixed precision 补充候选 | 暂保留，归档候选 |
| `w4a4-fixed.json`、`w4a8-fixed.json` | NE009 fixed 参考，不是 original 主实验 | 暂保留 |
| `configs/.gitkeep` | 目录锚点 | 删除候选 |

## `results_reference/` 职责

| 文件或目录 | 职责 | 当前判断 |
| --- | --- | --- |
| `results_reference/README.md` | 说明轻量结果和完整包 full JSONL 边界 | 保留 |
| `metrics/main_metrics_summary.csv`、`.json` | FP32/W4A32/W4A8 original/W4A4 original/ne007a-fixed 主质量摘要 | 保留 |
| `metrics/ne009_selector_summary.csv` | NE009 selector、mixed precision、预算搜索摘要 | 保留 |
| `paper_tables/table_metric_mapping.csv` | 论文表格到结果来源映射 | 保留 |
| `summaries/result_source_map.md` | metrics、JSONL、资源和显存来源 | 保留 |
| `summaries/checkpoint_source_map.md` | checkpoint 来源和完整包目标 | 保留 |
| `full_jsonl/.gitkeep` | 完整包 full JSONL 挂载锚点 | 保留 |
| `verification/.gitkeep` | 完整包 verification 挂载锚点 | 保留 |
| `metrics/.gitkeep`、`paper_tables/.gitkeep`、`summaries/.gitkeep` | 已有实际文件的目录锚点 | 删除候选 |

## `paper_artifacts/` 职责

| 路径 | 职责 | 当前判断 |
| --- | --- | --- |
| `paper_artifacts/README.md` | 图件资产总说明 | 保留 |
| `paper_artifacts/FIGURE_SOURCE_MAP.md` | 论文图件到脚本/资产映射 | 保留，后续随脚本瘦身同步改 |
| `paper_artifacts/final_figures/FIGURE_MANIFEST.md` | 完整包最终图件清单 | 保留 |
| `paper_artifacts/final_figures/.gitkeep` | 目录锚点 | 删除候选，目录已有 manifest |
| `paper_artifacts/scripts/README.md` | 图件脚本总说明 | 保留 |
| `paper_artifacts/scripts/.gitkeep` | 目录锚点 | 删除候选 |
| `experiments/ch4_common_exp04_selected_patch_visual_recovery/` | 最终 W4A32/W4A8/W4A4 图件生成脚本和元信息 | 保留 |
| `experiments/ch4_2_exp01_w4a32_visual_recovery/` | W4A32 专用候选图脚本；当前被最终 selected-patch 脚本动态导入 helper | 先保留最小 helper，或先重构再删除 |
| `experiments/ch4_3_exp01_w4a8_visual_recovery/` | W4A8/W4A4 专用候选图脚本；当前被最终 selected-patch 脚本动态导入 helper | 先保留最小 helper，或先重构再删除 |
| `experiments/ch4_3_exp02_w4a4_visual_recovery/` | W4A4 候选图目录；当前提供最终 selected-patch 脚本默认 W4A4 元信息 | 先保留最小元信息，或先重构再删除 |
| `experiments/ch4_common_exp01_testset_clean_patch_atlas/` | clean patch atlas 辅助脚本 | 删除或归档候选 |
| `experiments/ch4_common_exp02_shot_window_visualization/` | shot/window atlas 辅助脚本 | 删除或归档候选 |
| `experiments/ch4_common_exp03_shots0001_full_shot_recovery/` | full-shot 候选脚本 | 删除或完整包附录候选 |

## `scripts/` 和 `tests/` 职责

| 文件 | 职责 | 当前判断 |
| --- | --- | --- |
| `scripts/verify_paper_tables.py` | 程序化验证论文质量主表和主汇总表 | 保留 |
| `scripts/README.md` | 仓库级辅助脚本说明 | 保留 |
| `scripts/.gitkeep` | 目录锚点 | 删除候选 |
| `tests/test_verify_paper_tables.py` | 表格验证脚本回归测试 | 保留 |
| `tests/test_paper_artifact_selected_patch_visual_recovery.py` | 最终 selected-patch 图件脚本回归测试 | 保留 |
| `tests/test_paper_artifact_full_shot_recovery.py` | full-shot 辅助脚本回归测试 | 若删除 full-shot 脚本，同步删除 |
| 其它 `tests/test_*.py` | 数据、SCRN、BRECQ、配置、packed、memory、评估入口回归测试 | 保留 |
| `tests/README.md` | 测试目录说明 | 保留 |

## `docs/` 职责

| 文件或目录 | 职责 | 当前判断 |
| --- | --- | --- |
| `docs/REPRODUCTION_REPORT.md` | GitHub 精简复现报告 | 保留 |
| `docs/REPRODUCTION_FULL_REPORT.md` | 完整包全文复现报告 | GitHub 归档候选，完整包保留 |
| `docs/DEPENDENCY_AUDIT.md` | 环境依赖审计 | 保留 |
| `docs/PAPER_REPRO_MAPPING.md` | 论文图表到代码/资产映射 | 保留或合并 |
| `docs/QUANT_EXPERIMENT_OVERVIEW.md` | 量化实验谱系总览 | 保留或合并 |
| `docs/CHECKPOINT_RESULT_AUDIT.md` | checkpoint 和结果候选审计 | 保留或合并到 manifest |
| `docs/FULL_BUNDLE_ASSET_PLAN.md` | 完整包资产计划 | 保留到完整包最终发布 |
| `docs/repro_audit/PAPER_REPRO_TARGET_MATRIX.md` | 当前复现目标矩阵 | 保留 |
| `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md` | 脚本覆盖和测试链路审计 | 保留，后续随瘦身更新 |
| `docs/repro_audit/REPO_STRUCTURE_SLIMMING_AUDIT.md` | 结构瘦身候选审计 | 保留到整理完成 |
| `docs/repro_audit/REPO_FILE_RESPONSIBILITY_MAP.md` | 本职责总表 | 保留到整理完成，最终可压缩 |
| `docs/repro_audit/SLIMMING_EXECUTION_PLAN.md` | 实际瘦身执行计划 | 保留到整理完成 |
| `docs/repro_audit/REPRO_COMMAND_RESULTS.md` | 实跑命令记录 | 保留或压缩 |
| `docs/repro_audit/ISSUES_AND_FIXES.md` | 问题和修复记录 | 保留或压缩 |
| `docs/repro_audit/*_PLAN.md` | 审计/执行计划 | 最终归档候选 |
| `docs/MIGRATION_*` | 迁移过程协议、计划、日志和 manifest | 整理阶段保留，最终公开发布归档候选 |
| `docs/SOURCE_AUDIT.md` | 原仓库审计 | 归档候选 |
| `docs/STAGE_REVIEW_INDEX.md`、`docs/STAGE_REVIEW_TEMPLATE.md` | 阶段验收机制 | 归档候选 |
| `docs/stage_reviews/*.md` | 各阶段验收历史 | 归档候选 |

## 当前不进入 GitHub 的本地内容

| 路径 | 职责 | 当前判断 |
| --- | --- | --- |
| `paper/` | 论文正文和最终图本地参考 | 当前 ignored；第三阶段决定是否作为论文源码纳入 |
| `bundles/` | 完整包本体 | ignored；完整包发布资产 |
| `runs/` | 审计/复现实跑输出 | ignored；本地记录 |
| `paper_artifacts/experiments/**/candidates/` | 候选图件输出 | ignored；不进入 GitHub |
| `__pycache__/`、`tests/tmp/` | 运行缓存 | ignored；可本地清理 |

## 下一步动作依赖

- 删除 `.gitkeep`：低风险，但仍需要按协议确认后执行。
- 删除非最终图件脚本：需要同步删除或改写对应测试、README、figure map 和 script coverage 文档。
- 归档历史文档：需要先确定 GitHub 是否保留迁移历史，还是只放最终复现文档。
- 纳入 `paper/`：需要先确定论文源码发布格式和是否提供 `.bib`、cls/style、最终图件。
