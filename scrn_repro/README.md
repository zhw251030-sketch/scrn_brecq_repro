# SCRN FP32 复现包说明

`scrn_repro/` 存放论文中 FP32 SCRN 的独立复现代码。它负责模型结构、数据退化、训练、单样本测试、固定退化网格评估和基础指标计算；`scrn_brecq/` 的量化流程也依赖这里的 SCRN 模型定义和数据退化协议。

本目录不存放数据、checkpoint 或运行结果。实际数据和模型位于完整包 `bundles/`；读者新运行结果应写入 `results/new/` 或 `runs/`。

## 目录职责

| 目录 | 作用 |
| --- | --- |
| `cli/` | SCRN 训练、单样本测试和 FP32 固定退化网格评估入口。 |
| `data/` | clean patch 数据集封装、在线退化协议、patch 裁剪与数据准备工具。 |
| `model/` | SCRN 网络结构定义和按配置构建模型的入口。 |
| `training/` | checkpoint 读写、run 目录、环境信息和实验记录工具。 |
| `utils/` | SNR、SSIM、随机种子和设备等通用工具。 |

## 文件职责

| 文件 | 作用 | 复现中的位置 |
| --- | --- | --- |
| `__init__.py` | 包初始化，说明该包是 SCRN 独立复现实现。 | 支持 `import scrn_repro`。 |
| `cli/train_scrn.py` | FP32 SCRN 训练入口。 | 用于从训练集重新得到 FP32 checkpoint。 |
| `cli/test_scrn.py` | 单样本 FP32 测试入口。 | 生成 `fp32_example.png`。 |
| `cli/evaluate_scrn_multi.py` | FP32 固定退化网格评估入口。 | 重新生成 FP32 表格评估 `metrics.json` 和 `per_sample_metrics.jsonl`。 |
| `data/dataset.py` | 训练/测试数据集封装和 patch 文件发现。 | 训练、FP32 评估、量化校准数据加载均依赖。 |
| `data/degradation.py` | 缺失道和加噪固定退化协议。 | 论文表格的 25 个固定退化条件依赖该协议。 |
| `data/patches.py` | 从原始地震数据裁剪、增强并保存 clean patch。 | 支撑论文数据集重建说明。 |
| `model/scrn.py` | SCRN 网络结构、配置和构建函数。 | FP32 推理、训练、BRECQ 量化模型构建的共同基础。 |
| `training/checkpoint.py` | checkpoint 保存和加载工具。 | FP32 checkpoint 加载、训练保存、测试评估。 |
| `training/run_manager.py` | run 目录、JSON/JSONL、summary 和环境信息记录。 | 训练、测试和评估过程记录。 |
| `utils/metrics.py` | SNR、SSIM 等恢复质量指标。 | 图件和表格评估的数值来源。 |
| `utils/misc.py` | 随机种子和设备等通用工具。 | 训练与可重复实验设置。 |

各子包中的 `__init__.py` 只负责导出稳定接口，便于 CLI、测试和 `scrn_brecq/` 复用。

## 复现链路

| 目标 | 入口 | 关键依赖 |
| --- | --- | --- |
| 训练 FP32 SCRN | `python -m scrn_repro.cli.train_scrn` | `data/dataset.py`、`data/degradation.py`、`model/scrn.py`、`training/` |
| 生成 FP32 示例图 | `python -m scrn_repro.cli.test_scrn` | `model/scrn.py`、`training/checkpoint.py`、`utils/metrics.py` |
| 生成 FP32 表格数据 | `python -m scrn_repro.cli.evaluate_scrn_multi` | `data/degradation.py`、`model/scrn.py`、`utils/metrics.py` |
| 量化模型构建 | 由 `scrn_brecq/` 调用 | `model/scrn.py`、`training/checkpoint.py` |
| 数据集重建 | 数据准备脚本间接调用 | `data/patches.py`、`data/degradation.py` |

## 保留边界

当前目录下的文件均属于论文复现的基础源码层，不建议删除：

- 即使只做测试复现，`model/`、`data/degradation.py`、`utils/metrics.py`、`cli/test_scrn.py` 和 `cli/evaluate_scrn_multi.py` 仍是必要路径。
- `cli/train_scrn.py` 和 `data/patches.py` 对测试复现不是每次都运行，但它们解释 FP32 模型和数据集如何从头得到，属于论文源码仓库应保留内容。
- 运行产物不应写入本目录；训练、测试和评估结果应写入 `runs/`、`results/new/` 或完整包目录。
