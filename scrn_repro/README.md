# scrn_repro 目录说明

本目录保存 FP32 SCRN 的复现源码，负责模型结构、数据退化、训练、测试、固定退化评估和基础指标计算。

## 子目录作用

| 路径 | 作用 |
| --- | --- |
| `cli/` | SCRN 训练、单样本测试和 FP32 固定退化评估入口。 |
| `data/` | clean patch 数据集封装、退化协议和 patch 处理工具。 |
| `model/` | SCRN 网络结构和模型构建函数。 |
| `training/` | checkpoint 读写、run 目录和实验记录工具。 |
| `utils/` | 指标、随机种子和设备等通用工具。 |

## 文件作用

| 文件 | 作用 |
| --- | --- |
| `__init__.py` | 包初始化，支持 `import scrn_repro`。 |
| `cli/__init__.py` | CLI 子包初始化。 |
| `cli/train_scrn.py` | FP32 SCRN 训练入口。 |
| `cli/test_scrn.py` | 单样本 FP32 测试和 `fp32_example.png` 生成入口。 |
| `cli/evaluate_scrn_multi.py` | FP32 固定退化网格评估入口。 |
| `data/__init__.py` | 数据子包初始化。 |
| `data/dataset.py` | clean patch 数据集封装和 patch 文件发现。 |
| `data/degradation.py` | 缺失道和加噪固定退化协议。 |
| `data/patches.py` | 从原始地震数据裁剪和保存 clean patch 的工具。 |
| `model/__init__.py` | 模型子包初始化。 |
| `model/scrn.py` | SCRN 网络结构、配置和构建函数。 |
| `training/__init__.py` | 训练工具子包初始化。 |
| `training/checkpoint.py` | FP32 checkpoint 保存和加载工具。 |
| `training/run_manager.py` | run 目录、JSON/JSONL、summary 和环境信息记录工具。 |
| `utils/__init__.py` | 工具子包初始化。 |
| `utils/metrics.py` | SNR、SSIM 等恢复质量指标。 |
| `utils/misc.py` | 随机种子和设备选择等通用工具。 |
