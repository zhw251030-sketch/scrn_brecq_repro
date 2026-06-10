# scrn_brecq 目录说明

本目录保存将 BRECQ 后训练量化应用到 SCRN 模型的源码，覆盖数据准备、权重量化、激活量化、mixed precision、评估、验证、资源估计和 packed 部署工具。

## 子目录作用

| 路径 | 作用 |
| --- | --- |
| `cli/` | 数据准备、量化、评估、验证、selector materialize 和资源估计入口。 |
| `data/` | 论文数据集生成、校准数据加载和 per-patch absmax 归一化工具。 |
| `model/` | 从 FP32 SCRN checkpoint 恢复模型结构和权重。 |
| `quant/` | BRECQ 核心量化、重建、激活范围、mixed precision 和诊断逻辑。 |
| `utils/` | I/O、评估模型加载、模型大小统计、packed 导出和恢复工具。 |

## 文件作用

| 文件 | 作用 |
| --- | --- |
| `__init__.py` | 包初始化，支持 `import scrn_brecq`。 |
| `cli/__init__.py` | CLI 子包初始化。 |
| `cli/quantize_scrn.py` | W4A32 权重量化和权重重建入口。 |
| `cli/activation_only_quantize_scrn.py` | W4A8、W4A4 和 NE009 激活量化入口。 |
| `cli/evaluate_quantized_scrn_grid.py` | 量化模型固定退化网格评估入口。 |
| `cli/evaluate_quantized_scrn.py` | 单个输入上的量化模型评估入口。 |
| `cli/verify_quantized_scrn.py` | 量化 checkpoint 加载和状态验证入口。 |
| `cli/prepare_scrn_paper_datasets.py` | 从原始 SEG-Y 构建论文 clean patch 数据集。 |
| `cli/prepare_per_patch_normalized_datasets.py` | 生成 per-patch absmax 归一化主线数据集。 |
| `cli/materialize_ne008h_activation_selectors.py` | 将 NE008H 搜索结果转换为 NE009 selector 配置。 |
| `cli/estimate_deployment_memory.py` | 估计 packed activation 部署峰值显存。 |
| `data/__init__.py` | 数据子包初始化。 |
| `data/calibration_loader.py` | 加载校准 clean patch 并生成退化输入。 |
| `data/paper_scrn_datasets.py` | 论文数据源、patch 裁剪、能量过滤、校准抽样和 manifest 生成逻辑。 |
| `data/per_patch_normalization.py` | per-patch absmax 归一化、恢复和归一化 manifest 生成逻辑。 |
| `model/__init__.py` | 模型适配子包初始化。 |
| `model/scrn_loader.py` | 加载 FP32 SCRN checkpoint 并恢复模型。 |
| `quant/__init__.py` | 量化子包初始化。 |
| `quant/quant_layer.py` | 量化器、量化模块、STE round 和量化损失。 |
| `quant/adaptive_rounding.py` | AdaRound 权重量化器。 |
| `quant/quant_model.py` | 将 SCRN 中 Conv2d/Linear 包装为量化模块。 |
| `quant/quant_block.py` | SCRN block 的量化包装和状态控制。 |
| `quant/block_recon.py` | block-level 权重和激活重建。 |
| `quant/layer_recon.py` | layer-level 权重和激活重建。 |
| `quant/data_utils.py` | reconstruction 所需输入、输出和梯度缓存工具。 |
| `quant/fold_bn.py` | Conv-BN 折叠和 BN 占位替换。 |
| `quant/activation_range.py` | 激活范围校准和 group-wise 激活量化范围设置。 |
| `quant/activation_precision.py` | 激活 bitwidth override 和 mixed precision 应用。 |
| `quant/activation_sensitivity.py` | 激活量化器选择、启停和分组敏感性控制。 |
| `quant/activation_diagnostics.py` | 激活量化器结构、整数级别和量化参数诊断。 |
| `utils/__init__.py` | 工具子包初始化。 |
| `utils/io.py` | JSON、文件存在性和 checkpoint 读取工具。 |
| `utils/eval_helpers.py` | 量化评估模型加载和 CUDA 设备选择工具。 |
| `utils/model_size.py` | checkpoint 大小、理论部署大小和压缩率统计工具。 |
| `utils/packed_export.py` | packed deployment 目录导出工具。 |
| `utils/packed_deployment.py` | 从 packed deployment 目录恢复模型的工具。 |
