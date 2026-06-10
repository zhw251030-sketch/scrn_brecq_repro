# GitHub 发布清单

本文档记录当前计划发布到 GitHub 的内容边界。口径是论文复现源码仓库，不保留过程记录、重复 run、失败 run、缓存或大文件资产。

## 发布原则

- GitHub 保留源码、配置、轻量结果摘要、必要 PNG、论文图表验证脚本、短时间测试和复现说明。
- GitHub 不保留原始 SEG-Y、NumPy 数据集、checkpoint、完整 JSONL、本地 `runs/` 输出或完整离线包。
- 论文最终图件保留生成脚本、来源映射、SHA256 清单和 `results/already/figures/` 中的已复现 PNG；完整包仍保留原论文目标图。
- “不进入 GitHub”不等于不整理。完整包中的数据、checkpoint、JSONL 和最终图件同样按论文表格与图件需要筛选，不保留完整历史 run。
- 所有公开命令使用相对路径。

## 顶层文件

- `README.md`
- `.gitignore`
- `environment.yml`
- `requirements.txt`
- `pyproject.toml`
- `MANIFEST_GITHUB.md`
- `MANIFEST_FULL_BUNDLE.md`

## 源码

- `scrn_repro/`
  - SCRN 模型、数据集、退化协议、训练/测试 CLI、指标工具。
  - 支撑 FP32 训练、FP32 测试、FP32 示例图和固定退化评估。
- `scrn_brecq/`
  - BRECQ 权重量化、激活量化、mixed precision、显存估计、packed 导出和验证。
  - 支撑 W4A32、W4A8 original、W4A4 original、NE009 选择性 A8 方案。

## 配置

- `configs/README.md`
- `configs/default_quant_config.json`
- `configs/activation_quantization/baseline/w4a8-original.json`
- `configs/activation_quantization/baseline/w4a4-original.json`
- `configs/activation_quantization/ne009/*.json`

这些配置只记录论文复现和补充 mixed precision 所需的轻量文本参数，不包含 checkpoint 或运行输出。

## 数据说明

- `data/README.md`
- `data/manifests/README.md`
- `data/manifests/DATA_PREPARATION.md`
- `data/manifests/raw_segy_sources.csv`
- `data/manifests/final_dataset_summary.csv`
- `data/raw_segy/.gitkeep`
- `data/intermediate/.gitkeep`
- `data/full/.gitkeep`

GitHub 只提供数据来源、生成流程和目录锚点；实际数据进入完整离线包。

## 模型目录锚点

- `checkpoints/README.md`
- `checkpoints/fp32/.gitkeep`
- `checkpoints/quantized/.gitkeep`
- `checkpoints/packed/.gitkeep`

GitHub 不包含 `.pth`、`.pt`、`.ckpt`、packed `weights.bin` 或 `aux_fp32.bin`。

## 轻量结果

- `results/README.md`
- `results/already/README.md`
- `results/already/figures/*.png`
- `results/already/evidence/main_metrics_summary.csv`
- `results/already/evidence/main_metrics_summary.json`
- `results/already/evidence/ne009_selector_summary.csv`
- `results/already/evidence/table_metric_mapping.csv`
- `results/already/evidence/paper_table_coverage.csv`
- `results/already/evidence/paper_reproduction_report.json`
- `results/already/tables/paper_table_reproduction_comparison.md`
- `results/already/evidence/result_source_map.md`
- `results/already/evidence/checkpoint_source_map.md`
- `results/already/evidence/figure_source_map.md`
- `results/already/evidence/figure_manifest.md`
- `results/already/evidence/figure_sha256.txt`
- `results/old/README.md`
- `results/old/figures/.gitkeep`
- `results/old/tables/.gitkeep`
- `results/old/evidence/.gitkeep`
- `results/new/README.md`
- `results/new/figures/.gitkeep`
- `results/new/tables/.gitkeep`
- `results/new/evidence/.gitkeep`

GitHub 中的结果只用于说明论文表格数值、来源和完整包挂载位置。完整 `per_sample_metrics.jsonl` 不进入 GitHub。

## 论文图件脚本

- `scripts/figure_reproduction/README.md`
- `scripts/figure_reproduction/experiment_info.json`
- `scripts/figure_reproduction/make_selected_patch_visual_recovery.py`

当前只保留最终 selected-patch 图件链路。非最终 single-shot、full-shot、clean atlas、shot window atlas 和历史专用候选图目录已从公开仓库删除。

## 复现脚本

- `scripts/README.md`
- `scripts/export_paper_table_comparison.py`
- `scripts/verify_paper_tables.py`
- `scripts/verify_paper_reproduction.py`

这些脚本是当前论文结果闭合和人工审查的主要入口：

- `export_paper_table_comparison.py` 从验证 JSON 导出论文值/复现值 Markdown 对照表。
- `verify_paper_tables.py` 验证固定退化协议下的论文表格指标。
- `verify_paper_reproduction.py` 同时验证表格指标、完整包最终图件 SHA256、论文参考图和本地已生成图件。

## 文档

- `docs/REPOSITORY_STRUCTURE.md`
- `docs/FILE_ROLE_INDEX.md`
- `docs/REPRODUCTION_REPORT.md`
- `docs/REPRODUCTION_FULL_REPORT.md`
- `docs/DEPENDENCY_AUDIT.md`
- `docs/PAPER_REPRO_MAPPING.md`
- `docs/QUANT_EXPERIMENT_OVERVIEW.md`
- `docs/CHECKPOINT_RESULT_AUDIT.md`
- `docs/RESULT_CLEANUP_AUDIT.md`

这些文档面向复现和发布。过程记录已从发布清单中移除。

## 测试

- `tests/`

测试集合只保留不依赖真实大数据和 checkpoint 的短时间回归测试，覆盖配置、数据准备、量化核心逻辑、评估入口、packed 工具、论文表格验证和最终图件脚本。

## 明确排除

- `bundles/`
- `runs/`
- `paper/`
- `data/raw_segy/*`
- `data/intermediate/*`
- `data/full/*`
- `checkpoints/**/*.pth`
- `checkpoints/**/*.pt`
- `checkpoints/**/*.ckpt`
- `checkpoints/**/weights.bin`
- `checkpoints/**/aux_fp32.bin`
- `bundles/results_reference/full_jsonl/**/*`
- `bundles/results_reference/verification/**/*`
- `results/old/figures/*`
- `results/old/tables/*`
- `results/old/evidence/*`
- `results/new/figures/*`
- `results/new/tables/*`
- `results/new/evidence/*`
- `__pycache__/`
- `.pytest_cache/`
