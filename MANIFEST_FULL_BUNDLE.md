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

具体数据集、模型检查点、JSONL 与图件文件将在源仓库审计和迁移选择阶段完成后列出。
