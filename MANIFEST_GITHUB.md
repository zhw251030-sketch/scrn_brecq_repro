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
- `scrn_repro/`
- `scrn_brecq/`
- `configs/`
- `scripts/`
- `tests/`
- `data/README.md`
- `checkpoints/README.md`
- `results_reference/README.md`
- `paper_artifacts/README.md`

## 待分类内容

以下类别将在后续迁移阶段继续分类：

- SCRN FP32 复现源码。
- BRECQ 量化源码。
- 论文表格与图件所需的实验配置。
- 轻量论文指标与摘要。
- 精简复现实验报告。
