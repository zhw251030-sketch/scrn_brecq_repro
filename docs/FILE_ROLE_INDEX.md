# 文件职责索引

本文档覆盖当前 Git 跟踪文件，说明每个文件在论文复现仓库中的作用。口径是“论文复现、资产映射、验证、测试”，不是原始开发仓库备份。

## 顶层文件

| 文件 | 职责 |
| --- | --- |
| `.gitignore` | 排除完整包大文件、运行输出、本地论文材料和 Python 缓存。 |
| `README.md` | 公开入口，给出环境、完整包边界、表格/图件复现命令和当前复现结论。 |
| `MANIFEST_GITHUB.md` | 定义 GitHub 发布内容与明确排除项。 |
| `MANIFEST_FULL_BUNDLE.md` | 定义完整离线包中的数据、checkpoint、JSONL、图件和校验和。 |
| `environment.yml` | conda 环境摘要。 |
| `requirements.txt` | pip 依赖摘要。 |
| `pyproject.toml` | Python 包元数据和可编辑安装配置。 |

## 数据、模型和结果锚点

| 文件 | 职责 |
| --- | --- |
| `data/README.md` | 说明 GitHub 数据目录和完整包数据目录的边界。 |
| `data/raw_segy/.gitkeep` | 可选原始 SEG-Y 外部挂载目录；当前 GitHub 和完整包不直接包含原始数据。 |
| `data/intermediate/.gitkeep` | 保留中间数据挂载目录。 |
| `data/full/.gitkeep` | 保留最终数据集挂载目录。 |
| `data/manifests/README.md` | 数据 manifest 文件说明。 |
| `data/manifests/DATA_PREPARATION.md` | 从外部原始 SEG-Y 到 train/cali/test 数据集的生成流程。 |
| `data/manifests/raw_segy_sources.csv` | 原始 SEG-Y/SGY 来源清单。 |
| `data/manifests/final_dataset_summary.csv` | 论文最终数据集划分和样本数量摘要。 |
| `checkpoints/README.md` | checkpoint 挂载目录和完整包模型边界说明。 |
| `checkpoints/fp32/.gitkeep` | 保留 FP32 checkpoint 挂载目录。 |
| `checkpoints/quantized/.gitkeep` | 保留量化 checkpoint 挂载目录。 |
| `checkpoints/packed/.gitkeep` | 保留 packed 部署资产挂载目录。 |
| `results/README.md` | 统一说明复现结果目录和 `already`、`old`、`new` 三类输出边界。 |
| `results/already/README.md` | 说明当前已得到复现结果的内容和用途。 |
| `results/already/figures/fp32_example.png` | 整理阶段已生成的 FP32 示例复现图。 |
| `results/already/figures/w4a32_visual_results.png` | 整理阶段已生成的 W4A32 selected-patch 复现图。 |
| `results/already/figures/w4a8_visual_results.png` | 整理阶段已生成的 W4A8 selected-patch 复现图。 |
| `results/already/figures/w4a4_visual_results.png` | 整理阶段已生成的 W4A4 selected-patch 复现图。 |
| `results/already/evidence/main_metrics_summary.csv` | 论文主汇总质量指标轻量 CSV。 |
| `results/already/evidence/main_metrics_summary.json` | 论文主汇总质量指标结构化 JSON。 |
| `results/already/evidence/ne009_selector_summary.csv` | NE009 selector realization、A8 数量和理论 peak memory 摘要。 |
| `results/already/evidence/table_metric_mapping.csv` | 需要数值验证的论文结果表到来源文件的映射。 |
| `results/already/evidence/paper_table_coverage.csv` | 论文所有表格的覆盖类型、证据和验证策略。 |
| `results/already/evidence/paper_reproduction_report.json` | 当前已通过的论文表格与完整包图件验证 JSON，是表格对照 Markdown 的直接输入。 |
| `results/already/tables/paper_table_reproduction_comparison.md` | 论文表格值与当前复现值的逐行 Markdown 对照。 |
| `results/already/evidence/result_source_map.md` | metrics、JSONL、资源分析结果来源和完整包目标路径。 |
| `results/already/evidence/checkpoint_source_map.md` | checkpoint 来源路径和完整包目标路径。 |
| `results/already/evidence/figure_source_map.md` | 四张最终实验图到脚本、数据和 checkpoint 的映射。 |
| `results/already/evidence/figure_manifest.md` | 完整包四张最终 PNG 的 SHA256 清单。 |
| `results/already/evidence/figure_sha256.txt` | 当前 `results/already/figures/` 四张 PNG 的 SHA256。 |
| `results/old/README.md` | 说明整理完成后内部复跑结果的预留位置。 |
| `results/old/figures/.gitkeep` | 保留内部复跑图件目录。 |
| `results/old/tables/.gitkeep` | 保留内部复跑表格目录。 |
| `results/old/evidence/.gitkeep` | 保留内部复跑证据目录。 |
| `results/new/README.md` | 说明读者复现命令的默认输出位置。 |
| `results/new/figures/.gitkeep` | 保留读者复现图件输出目录。 |
| `results/new/tables/.gitkeep` | 保留读者复现表格输出目录。 |
| `results/new/evidence/.gitkeep` | 保留读者复现证据输出目录。 |

## 文档

| 文件 | 职责 |
| --- | --- |
| `docs/REPOSITORY_STRUCTURE.md` | 仓库目录职责和主要入口说明。 |
| `docs/FILE_ROLE_INDEX.md` | 当前文件级职责索引。 |
| `docs/REPRODUCTION_REPORT.md` | 面向 GitHub 的复现报告。 |
| `docs/REPRODUCTION_FULL_REPORT.md` | 面向完整包的复现报告。 |
| `docs/DEPENDENCY_AUDIT.md` | 最小依赖和测试环境说明。 |
| `docs/PAPER_REPRO_MAPPING.md` | 论文图表、表格类别、结果对象和仓库资产映射。 |
| `docs/QUANT_EXPERIMENT_OVERVIEW.md` | 量化实验谱系和当前保留对象说明。 |
| `docs/CHECKPOINT_RESULT_AUDIT.md` | 模型与结果资产保留边界。 |
| `docs/RESULT_CLEANUP_AUDIT.md` | 复现结果清理后的保留边界、删除候选和证据链说明。 |

## 配置

| 文件 | 职责 |
| --- | --- |
| `configs/README.md` | 说明配置目录边界、保留理由和各配置子目录作用。 |
| `configs/default_quant_config.json` | W4A32 权重量化主配置。 |
| `configs/activation_quantization/baseline/w4a8-original.json` | 论文原始 W4A8 激活量化配置。 |
| `configs/activation_quantization/baseline/w4a4-original.json` | 论文原始 W4A4 激活量化配置。 |
| `configs/activation_quantization/ne009/selector_manifest.json` | 保留 NE009 selector 对象的 A8 位置来源和 materialization 审计。 |
| `configs/activation_quantization/ne009/w4a4-fixed.json` | NE009 W4A4 fixed anchor 配置。 |
| `configs/activation_quantization/ne009/w4a8-fixed.json` | NE009 W4A8 fixed anchor 配置。 |
| `configs/activation_quantization/ne009/ne006r-fixed.json` | NE009 低显存 fixed 参考配置。 |
| `configs/activation_quantization/ne009/budget-500.json` | NE009 500 MiB 预算配置。 |
| `configs/activation_quantization/ne009/ne007a-fixed.json` | 论文 W4A4 + 选择性 A8 主方案配置。 |

## 论文图件

| 文件 | 职责 |
| --- | --- |
| `scripts/figure_reproduction/README.md` | selected-patch 图生成脚本说明。 |
| `scripts/figure_reproduction/experiment_info.json` | 三张量化图的 patch、退化条件、列定义和输出策略。 |
| `scripts/figure_reproduction/make_selected_patch_visual_recovery.py` | 生成 W4A32、W4A8、W4A4 三张最终 selected-patch PNG。 |

## 复现脚本

| 文件 | 职责 |
| --- | --- |
| `scripts/README.md` | 论文结果验证脚本说明。 |
| `scripts/export_paper_table_comparison.py` | 从论文复现 JSON 导出可读 Markdown 表格对照。 |
| `scripts/verify_paper_tables.py` | 验证论文 fixed-grid 表格 SNR/SSIM、完整 JSONL 行数和 full bundle metrics。 |
| `scripts/verify_paper_reproduction.py` | 汇总验证表格指标、完整包最终图、论文参考图和本地已生成图。 |

## SCRN FP32 包

| 文件 | 职责 |
| --- | --- |
| `scrn_repro/__init__.py` | SCRN FP32 包初始化。 |
| `scrn_repro/cli/__init__.py` | SCRN CLI 子包初始化。 |
| `scrn_repro/cli/train_scrn.py` | FP32 SCRN 训练入口。 |
| `scrn_repro/cli/test_scrn.py` | FP32 单样本测试和 `fp32_example.png` 生成入口。 |
| `scrn_repro/cli/evaluate_scrn_multi.py` | FP32 固定退化网格评估入口。 |
| `scrn_repro/data/__init__.py` | SCRN 数据子包初始化。 |
| `scrn_repro/data/dataset.py` | 训练/测试数据集封装。 |
| `scrn_repro/data/degradation.py` | 固定噪声与缺失道退化协议。 |
| `scrn_repro/data/patches.py` | patch 裁剪和数据准备工具。 |
| `scrn_repro/model/__init__.py` | SCRN 模型子包初始化。 |
| `scrn_repro/model/scrn.py` | SCRN 网络结构定义。 |
| `scrn_repro/training/__init__.py` | 训练工具子包初始化。 |
| `scrn_repro/training/checkpoint.py` | FP32 checkpoint 保存和加载工具。 |
| `scrn_repro/training/run_manager.py` | 训练 run 目录管理。 |
| `scrn_repro/utils/__init__.py` | SCRN 工具子包初始化。 |
| `scrn_repro/utils/metrics.py` | SNR、SSIM 等恢复质量指标。 |
| `scrn_repro/utils/misc.py` | 随机种子、设备等通用工具。 |

## BRECQ 量化包

| 文件 | 职责 |
| --- | --- |
| `scrn_brecq/__init__.py` | BRECQ 包初始化。 |
| `scrn_brecq/model/__init__.py` | BRECQ 模型适配子包初始化。 |
| `scrn_brecq/model/scrn_loader.py` | 加载 FP32 SCRN checkpoint 并适配量化流程。 |
| `scrn_brecq/data/__init__.py` | BRECQ 数据子包初始化。 |
| `scrn_brecq/data/calibration_loader.py` | 校准集加载工具。 |
| `scrn_brecq/data/paper_scrn_datasets.py` | 论文 train/cali/test 数据集生成逻辑。 |
| `scrn_brecq/data/per_patch_normalization.py` | per-patch absmax 归一化数据生成逻辑。 |
| `scrn_brecq/quant/__init__.py` | 量化核心子包初始化。 |
| `scrn_brecq/quant/quant_layer.py` | Conv2d/Linear 量化层封装。 |
| `scrn_brecq/quant/quant_block.py` | 量化块封装和状态控制。 |
| `scrn_brecq/quant/quant_model.py` | 整网量化包装、量化器收集和配置应用。 |
| `scrn_brecq/quant/adaptive_rounding.py` | AdaRound 权重量化舍入。 |
| `scrn_brecq/quant/layer_recon.py` | 单层/单元权重重建。 |
| `scrn_brecq/quant/block_recon.py` | 块级权重和激活重建。 |
| `scrn_brecq/quant/fold_bn.py` | Conv-BN 折叠工具。 |
| `scrn_brecq/quant/data_utils.py` | 重建和校准过程的数据工具。 |
| `scrn_brecq/quant/activation_range.py` | 激活量化范围初始化、截断和搜索。 |
| `scrn_brecq/quant/activation_precision.py` | mixed precision 激活量化选择和配置应用。 |
| `scrn_brecq/quant/activation_sensitivity.py` | 激活量化分组敏感性分析。 |
| `scrn_brecq/quant/activation_diagnostics.py` | 有效整数级别、离群值等激活诊断。 |
| `scrn_brecq/utils/__init__.py` | BRECQ 工具子包初始化。 |
| `scrn_brecq/utils/io.py` | JSON/路径 IO 工具。 |
| `scrn_brecq/utils/model_size.py` | 模型参数和存储大小统计。 |
| `scrn_brecq/utils/packed_export.py` | packed 权重导出。 |
| `scrn_brecq/utils/packed_deployment.py` | packed 权重恢复和部署等价性工具。 |
| `scrn_brecq/utils/eval_helpers.py` | 量化评估流程复用的模型加载和设备选择工具。 |

## BRECQ CLI

| 文件 | 职责 |
| --- | --- |
| `scrn_brecq/cli/__init__.py` | BRECQ CLI 子包初始化。 |
| `scrn_brecq/cli/prepare_scrn_paper_datasets.py` | 从原始 SEG-Y 生成论文数据集。 |
| `scrn_brecq/cli/prepare_per_patch_normalized_datasets.py` | 生成 per-patch absmax 归一化主线数据集。 |
| `scrn_brecq/cli/quantize_scrn.py` | W4A32 权重量化和权重重建入口。 |
| `scrn_brecq/cli/activation_only_quantize_scrn.py` | W4A8/W4A4/NE009 激活量化和激活重建入口。 |
| `scrn_brecq/cli/evaluate_quantized_scrn.py` | 单配置量化模型评估入口。 |
| `scrn_brecq/cli/evaluate_quantized_scrn_grid.py` | 固定退化网格量化评估入口。 |
| `scrn_brecq/cli/verify_quantized_scrn.py` | 量化 checkpoint 结构和可加载性验证。 |
| `scrn_brecq/cli/estimate_deployment_memory.py` | 论文资源表使用的理论部署峰值显存估计。 |
| `scrn_brecq/cli/materialize_ne008h_activation_selectors.py` | 从 NE008H 搜索结果 materialize 保留的 NE009 selector 配置。 |

## 测试

| 文件 | 职责 |
| --- | --- |
| `tests/README.md` | 测试边界说明，明确不保留 smoke test。 |
| `tests/test_repository_file_role_index.py` | 校验本文件覆盖所有 Git 跟踪文件。 |
| `tests/test_paper_table_coverage.py` | 校验论文表格覆盖清单和数值验证清单一致。 |
| `tests/test_verify_paper_tables.py` | 测试论文表格验证脚本和关键结果行。 |
| `tests/test_verify_paper_reproduction.py` | 测试论文图表总验证脚本。 |
| `tests/test_export_paper_table_comparison.py` | 测试表格对照报告导出脚本。 |
| `tests/test_paper_artifact_selected_patch_visual_recovery.py` | 测试最终 selected-patch 图脚本的样本、文件名和输出策略。 |
| `tests/test_paper_scrn_datasets.py` | 测试论文数据集生成和 manifest 逻辑。 |
| `tests/test_per_patch_normalization.py` | 测试 per-patch 归一化数据生成逻辑。 |
| `tests/test_evaluate_scrn_multi.py` | 测试 FP32 多条件评估入口。 |
| `tests/test_brecq_activation_only_config.py` | 测试激活量化配置解析和应用。 |
| `tests/test_brecq_ne009_selector_manifest.py` | 测试 NE009 selector manifest 与配置一致性。 |
| `tests/test_brecq_activation_precision.py` | 测试 mixed precision 激活选择逻辑。 |
| `tests/test_brecq_activation_range.py` | 测试激活范围初始化、截断和搜索。 |
| `tests/test_brecq_activation_scale_constraints.py` | 测试激活量化尺度约束。 |
| `tests/test_brecq_eval_helpers.py` | 测试量化评估共享工具。 |
| `tests/test_brecq_evaluate_quantized_scrn_grid.py` | 测试固定退化网格量化评估入口。 |
| `tests/test_brecq_verify_quantized_scrn.py` | 测试量化 checkpoint verification 逻辑。 |
| `tests/test_brecq_estimate_deployment_memory.py` | 测试理论峰值显存估计。 |
| `tests/test_brecq_packed_export.py` | 测试 packed 导出。 |
| `tests/test_brecq_packed_deployment.py` | 测试 packed 恢复和部署等价性。 |
