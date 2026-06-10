# 仓库结构说明

本文档说明当前公开复现仓库中各目录和关键文件的职责。口径是“论文图表复现所需”，不是开发过程记录。

## 顶层文件

| 路径 | 职责 |
| --- | --- |
| `README.md` | 公开入口，给出环境、完整包边界、论文表格/图件复现命令和当前复现结果 |
| `environment.yml` | conda 环境摘要 |
| `requirements.txt` | pip 依赖摘要 |
| `pyproject.toml` | Python 包元数据，使 `scrn_repro` 和 `scrn_brecq` 可编辑安装 |
| `.gitignore` | 防止数据、checkpoint、完整 JSONL、runs、本地论文材料和缓存进入 Git |
| `MANIFEST_GITHUB.md` | GitHub 发布内容清单 |
| `MANIFEST_FULL_BUNDLE.md` | 完整离线包内容清单 |

逐文件职责见 `docs/FILE_ROLE_INDEX.md`。该索引由 `tests/test_repository_file_role_index.py` 检查，保证当前 Git 跟踪文件都有说明。

## 源码目录

| 路径 | 职责 | 支撑的复现功能 |
| --- | --- | --- |
| `scrn_repro/model/` | SCRN 网络结构 | FP32 checkpoint 加载、FP32 图件、量化模型基础结构 |
| `scrn_repro/data/` | 数据集、退化协议、patch 工具 | FP32 训练/测试、固定退化表格评估 |
| `scrn_repro/training/` | checkpoint 和训练 run 管理 | 从头训练 FP32 SCRN |
| `scrn_repro/utils/` | SNR、SSIM 等工具函数 | 表格指标和图件指标 |
| `scrn_repro/cli/` | SCRN 训练、测试和 FP32 评估入口 | FP32 训练、FP32 单样本图复现、FP32 评估 |
| `scrn_brecq/model/` | SCRN checkpoint 加载适配 | BRECQ 量化入口 |
| `scrn_brecq/data/` | 校准数据、论文数据集生成、per-patch 归一化 | 数据集复现、校准集加载 |
| `scrn_brecq/quant/` | 权重量化、激活量化、重建、诊断、mixed precision 核心逻辑 | W4A32、W4A8 original、W4A4 original、NE009 方案 |
| `scrn_brecq/utils/` | JSON/IO、模型大小、量化评估共享工具、packed 导出与恢复 | 结果写入、模型加载、设备选择、模型大小统计、packed 资产验证 |
| `scrn_brecq/cli/` | BRECQ 数据准备、量化、评估、验证、显存估计入口 | checkpoint 生成、固定网格评估、checkpoint verification、显存表 |

## 配置与轻量结果

| 路径 | 职责 |
| --- | --- |
| `configs/default_quant_config.json` | W4A32 权重量化主配置 |
| `configs/activation_quantization/baseline/` | 论文原始 W4A8/W4A4 激活量化配置 |
| `configs/activation_quantization/ne009/` | 保留的 NE009 selector/search realization 和 mixed precision 配置 |
| `results_reference/metrics/` | GitHub 轻量指标摘要 |
| `results_reference/paper_tables/` | 论文所有表格覆盖清单、结果表来源映射和逐行复现对照 |
| `results_reference/summaries/` | checkpoint 与结果来源说明 |
| `results_reference/full_jsonl/` | 完整包 full JSONL 挂载目录，GitHub 只保留目录锚点 |
| `results_reference/verification/` | 完整包 verification 挂载目录，GitHub 只保留目录锚点 |

## 数据、模型和图件资产边界

| 路径 | GitHub 内容 | 完整包内容 |
| --- | --- | --- |
| `data/` | 数据说明、小型 CSV、目录锚点 | 原始 SEG-Y、中间数据、最终 train/cali/test 数据集 |
| `checkpoints/` | checkpoint 说明和目录锚点 | FP32、W4A32、W4A8 original、W4A4 original、mixed precision、packed 资产 |
| `paper_artifacts/` | 最终 selected-patch 图件脚本、图件来源映射、最终图件 manifest | 四张最终实验 PNG；不保留 PDF、单 patch 图或候选图 |
| `bundles/` | 不进入 Git | 本地完整离线包根目录 |
| `runs/` | 不进入 Git | 本地复现和验证输出 |
| `paper/` | 不进入 Git | 本地论文正文和参考图 |

## 论文图表复现入口

| 任务 | 入口 |
| --- | --- |
| 论文表格验证 | `scripts/verify_paper_tables.py` |
| 论文表格可读对照导出 | `scripts/export_paper_table_comparison.py` |
| 论文图表总验证 | `scripts/verify_paper_reproduction.py` |
| FP32 单样本图 | `python -m scrn_repro.cli.test_scrn --save-figure --figure-output paper_artifacts/final_figures/fp32_example.png` |
| 三张量化视觉图 | `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py` |
| W4A32 checkpoint 生成 | `python -m scrn_brecq.cli.quantize_scrn --config configs/default_quant_config.json` |
| W4A8/W4A4/NE009 checkpoint 生成 | `python -m scrn_brecq.cli.activation_only_quantize_scrn --config ...` |
| 固定退化网格评估 | `python -m scrn_brecq.cli.evaluate_quantized_scrn_grid` |
| checkpoint 验证 | `python -m scrn_brecq.cli.verify_quantized_scrn` |

## 测试

`tests/` 保留不依赖大数据和 checkpoint 的短时间回归测试，覆盖数据生成、配置、量化模块、packed 工具、评估入口、论文表格验证和最终图件脚本。完整复现能力由单元测试和 `scripts/verify_paper_reproduction.py` 共同确认。

## 文件级索引

### 顶层与文档

| 文件 | 职责 |
| --- | --- |
| `README.md` | 用户入口和复现命令索引 |
| `MANIFEST_GITHUB.md` | GitHub 发布范围 |
| `MANIFEST_FULL_BUNDLE.md` | 完整离线包资产范围 |
| `environment.yml` | conda 环境摘要 |
| `requirements.txt` | pip 依赖摘要 |
| `pyproject.toml` | Python 包安装元数据 |
| `docs/DEPENDENCY_AUDIT.md` | 最小依赖说明 |
| `docs/FILE_ROLE_INDEX.md` | 当前 Git 跟踪文件的职责索引 |
| `docs/REPRODUCTION_REPORT.md` | GitHub 复现报告 |
| `docs/REPRODUCTION_FULL_REPORT.md` | 完整包复现报告 |
| `docs/PAPER_REPRO_MAPPING.md` | 论文图表与资产映射 |
| `docs/QUANT_EXPERIMENT_OVERVIEW.md` | 量化实验谱系摘要 |
| `docs/CHECKPOINT_RESULT_AUDIT.md` | checkpoint 与结果资产边界 |

### 复现验证脚本

| 文件 | 职责 |
| --- | --- |
| `scripts/export_paper_table_comparison.py` | 从验证 JSON 导出论文值/复现值 Markdown/CSV 对照表 |
| `scripts/verify_paper_tables.py` | 验证论文 fixed-grid 表格 SNR/SSIM 和 full JSONL 行数 |
| `scripts/verify_paper_reproduction.py` | 验证论文表格和四张最终图件 SHA256 |
| `scripts/README.md` | 复现验证和表格对照导出脚本的命令说明 |

### 图件资产

| 文件 | 职责 |
| --- | --- |
| `paper_artifacts/FIGURE_SOURCE_MAP.md` | 图件到脚本、数据、checkpoint 的映射 |
| `paper_artifacts/final_figures/FIGURE_MANIFEST.md` | 完整包最终图件清单和 SHA256 |
| `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/experiment_info.json` | 最终 selected-patch 图件的样本、条件和 source artifacts |
| `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py` | 生成 W4A32/W4A8/W4A4 三张最终 selected-patch 图 |

### 结果索引

| 文件 | 职责 |
| --- | --- |
| `results_reference/metrics/main_metrics_summary.csv` / `.json` | 论文主汇总轻量指标 |
| `results_reference/metrics/ne009_selector_summary.csv` | NE009 selector realization 摘要 |
| `results_reference/paper_tables/table_metric_mapping.csv` | 论文表格到结果来源映射 |
| `results_reference/paper_tables/paper_table_coverage.csv` | 论文所有表格的覆盖类型、证据和验证策略 |
| `results_reference/paper_tables/paper_table_reproduction_comparison.md` | 论文表格值与当前复现值的逐行 Markdown 对照 |
| `results_reference/paper_tables/paper_table_reproduction_comparison.csv` | 同一逐行对照的 CSV 版本 |
| `results_reference/summaries/result_source_map.md` | metrics/JSONL 来源映射 |
| `results_reference/summaries/checkpoint_source_map.md` | checkpoint 来源映射 |

### 核心包

| 目录 | 关键文件职责 |
| --- | --- |
| `scrn_repro/cli/` | SCRN 训练、测试、FP32 多条件评估入口 |
| `scrn_repro/data/` | 数据集封装、退化协议、patch 生成 |
| `scrn_repro/model/scrn.py` | SCRN 模型定义 |
| `scrn_repro/training/` | checkpoint 与训练 run 管理 |
| `scrn_repro/utils/` | 指标和通用工具 |
| `scrn_brecq/cli/` | 数据准备、量化、评估、verification、显存估计和图件辅助入口 |
| `scrn_brecq/data/` | 校准集、论文数据集、per-patch 归一化 |
| `scrn_brecq/model/scrn_loader.py` | SCRN checkpoint 加载适配 |
| `scrn_brecq/quant/` | BRECQ、激活量化、mixed precision、诊断和重建核心 |
| `scrn_brecq/utils/` | JSON/IO、模型大小、量化评估共享工具、packed 导出和恢复 |
