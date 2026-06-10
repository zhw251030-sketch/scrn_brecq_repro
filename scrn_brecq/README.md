# SCRN-BRECQ 量化复现包说明

`scrn_brecq/` 存放论文中 BRECQ 后训练量化应用到 SCRN 模型上的源码。它负责数据集构建、校准数据加载、FP32 checkpoint 适配、权重量化、激活量化、mixed precision、固定退化网格评估、checkpoint 验证、理论资源估计和 packed 部署格式验证。

本目录只存放源码，不存放 checkpoint、数据集或运行结果。实际模型和数据位于完整包 `bundles/`；读者新运行结果应写入 `results/new/` 或临时 `runs/`。

## 目录职责

| 目录 | 作用 |
| --- | --- |
| `cli/` | 数据准备、量化、评估、验证、selector materialize 和理论显存估计入口。 |
| `data/` | 论文数据集生成、校准集加载、per-patch absmax 归一化和恢复。 |
| `model/` | 从 SCRN FP32 checkpoint 恢复模型结构和权重，供量化流程使用。 |
| `quant/` | BRECQ 核心算法，包括量化层、AdaRound、block/layer reconstruction、激活量化范围、mixed precision 和诊断。 |
| `utils/` | JSON/checkpoint I/O、量化评估模型加载、模型大小统计、packed 导出和恢复。 |

## 文件职责

| 文件 | 作用 | 复现中的位置 |
| --- | --- | --- |
| `__init__.py` | 包初始化，说明该包是 SCRN-BRECQ 独立量化实现。 | 支持 `import scrn_brecq`。 |
| `cli/quantize_scrn.py` | W4A32 权重量化和权重重建入口。 | 重新得到 W4A32 pre/final checkpoint。 |
| `cli/activation_only_quantize_scrn.py` | 从 W4A32 checkpoint 继续做 W4A8/W4A4/NE009 激活量化和激活重建。 | 重新得到论文激活量化和 mixed precision checkpoint。 |
| `cli/evaluate_quantized_scrn_grid.py` | 对量化模型执行 478 patches x 25 固定退化网格评估。 | 生成论文表格复现所需 `metrics.json` 和 `per_sample_metrics.jsonl`。 |
| `cli/evaluate_quantized_scrn.py` | 单个 clean/input 对上的量化模型评估。 | 用于单样本调试、图件和 checkpoint 检查。 |
| `cli/verify_quantized_scrn.py` | 验证量化 checkpoint 可加载、量化层状态和整数级别。 | 支撑 checkpoint verification 结果。 |
| `cli/prepare_scrn_paper_datasets.py` | 从原始 SEG-Y 构建论文 train/cali/test clean patch。 | 说明数据集如何从原始数据得到。 |
| `cli/prepare_per_patch_normalized_datasets.py` | 生成 per-patch absmax 归一化主线数据集。 | 说明最终主线数据集如何得到。 |
| `cli/materialize_ne008h_activation_selectors.py` | 将 NE008H 搜索结果 materialize 成 NE009 fixed selector 配置。 | 支撑 NE009 mixed precision 配置来源。 |
| `cli/estimate_deployment_memory.py` | 根据 profiling rows 估计 packed activation 部署峰值显存。 | 支撑论文资源表和显存约束讨论。 |
| `data/calibration_loader.py` | 从 calibration clean patch 中收集退化输入。 | BRECQ weight/activation reconstruction 使用。 |
| `data/paper_scrn_datasets.py` | 论文数据源、patch 裁剪、能量过滤、校准集抽样和 manifest 生成。 | 数据集从原始 SEG-Y 到 clean patch 的主逻辑。 |
| `data/per_patch_normalization.py` | per-patch absmax 归一化、恢复和归一化 manifest 生成。 | 主线数据集归一化协议。 |
| `model/scrn_loader.py` | 加载 FP32 SCRN checkpoint，恢复 `SCRNConfig` 和 `SCRN` 模型。 | W4A32 量化入口的模型来源。 |
| `quant/quant_layer.py` | `UniformAffineQuantizer`、`QuantModule`、STE round 和 Lp loss。 | 所有权重/激活量化的基础层。 |
| `quant/adaptive_rounding.py` | AdaRound 权重量化器。 | W4A32 权重重建核心。 |
| `quant/quant_model.py` | 折叠 BN，并把 SCRN 中 Conv2d/Linear 包装为 `QuantModule`。 | FP32 SCRN 到量化模型的转换。 |
| `quant/quant_block.py` | SCRN `FeatureFusionBlock` 的量化 block 包装。 | block reconstruction 的识别和状态控制。 |
| `quant/block_recon.py` | block-level 权重和激活重建。 | W4A32、W4A8/W4A4 activation reconstruction 主流程。 |
| `quant/layer_recon.py` | layer-level 权重和激活重建。 | 保留细粒度重构能力和 BRECQ 完整实现。 |
| `quant/data_utils.py` | reconstruction 前缓存目标层/块输入输出和梯度。 | block/layer reconstruction 的数据支撑。 |
| `quant/fold_bn.py` | Conv-BN 折叠和 BN 占位替换。 | 量化前模型等价变换。 |
| `quant/activation_range.py` | 激活范围校准，支持 percentile、max、MSE grid、group-wise 等策略。 | 激活量化优化实验和 NE006/NE009 配置。 |
| `quant/activation_precision.py` | 激活 bitwidth override 和 mixed precision 应用。 | NE007/NE009 局部 A8 方案。 |
| `quant/activation_sensitivity.py` | 激活量化器选择、启停和分组敏感性控制。 | mixed precision 搜索和诊断工具。 |
| `quant/activation_diagnostics.py` | 收集激活量化器结构、delta、zero point、有效整数级别等诊断。 | 论文诊断表和配置审计。 |
| `utils/io.py` | 文件存在性检查、JSON 读取、PyTorch checkpoint 读取。 | 各 CLI 共享 I/O 基础。 |
| `utils/eval_helpers.py` | 恢复量化评估模型和选择 CUDA 设备。 | 图件和表格复现脚本复用。 |
| `utils/model_size.py` | 统计 checkpoint 文件大小、理论部署大小和压缩率。 | 资源表、summary 和模型大小审计。 |
| `utils/packed_export.py` | 导出 packed deployment 目录。 | packed 模型大小和部署格式验证。 |
| `utils/packed_deployment.py` | 从 packed deployment 目录恢复模型。 | packed 导出/恢复等价性验证。 |

各子包中的 `__init__.py` 只负责导出稳定接口，便于 CLI、测试和外部复现脚本复用。

## 复现链路

| 目标 | 入口 | 关键依赖 |
| --- | --- | --- |
| 从原始 SEG-Y 重建数据集 | `python -m scrn_brecq.cli.prepare_scrn_paper_datasets` | `data/paper_scrn_datasets.py` |
| 生成主线归一化数据集 | `python -m scrn_brecq.cli.prepare_per_patch_normalized_datasets` | `data/per_patch_normalization.py` |
| 生成 W4A32 checkpoint | `python -m scrn_brecq.cli.quantize_scrn` | `model/scrn_loader.py`、`data/calibration_loader.py`、`quant/` |
| 生成 W4A8/W4A4/NE009 checkpoint | `python -m scrn_brecq.cli.activation_only_quantize_scrn` | `quant/activation_range.py`、`quant/activation_precision.py`、`quant/block_recon.py` |
| 复现论文量化表格 | `python -m scrn_brecq.cli.evaluate_quantized_scrn_grid` 或 `scripts/reproduce_paper_table_metrics.py` | `utils/eval_helpers.py`、`scrn_repro.data.degradation`、`scrn_repro.utils.metrics` |
| 验证量化 checkpoint | `python -m scrn_brecq.cli.verify_quantized_scrn` | `quant/activation_diagnostics.py`、`utils/model_size.py` |
| 估计理论部署显存 | `python -m scrn_brecq.cli.estimate_deployment_memory` | NE008 profiling rows、`utils/model_size.py` |
| 验证 packed 部署格式 | 由 packed 导出/恢复脚本或测试调用 | `utils/packed_export.py`、`utils/packed_deployment.py` |

## 保留边界

当前目录下的文件均属于论文源码仓库的量化复现层，不建议删除：

- 如果只做最小测试复现，部分数据准备、训练量化和 packed 工具不会被每次运行；但它们解释数据、checkpoint、资源表和部署结果如何得到，属于论文源码应保留内容。
- `quant/activation_*` 文件不是临时实验残留，它们支撑 W4A8/W4A4、NE006/NE007/NE009 以及激活量化优化和 mixed precision 分析。
- `estimate_deployment_memory.py`、`packed_export.py` 和 `packed_deployment.py` 对表格指标复现不是必需，但支撑论文资源结果和 packed 部署说明。
- 运行产物不应写入本目录；新复现图、表格和证据应写入 `results/new/`，临时过程输出可写入 `runs/`。
