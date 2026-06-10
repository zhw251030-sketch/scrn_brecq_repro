# configs 目录说明

本目录保存论文复现所需的轻量配置文件。配置文件描述模型生成和评估所需参数，不包含模型权重、数据或运行结果。

## 子目录作用

| 路径 | 作用 |
| --- | --- |
| `activation_quantization/baseline/` | 原始统一激活量化配置。 |
| `activation_quantization/ne009/` | NE009 selector/search realization 相关 mixed precision 配置。 |

## 文件作用

| 文件 | 作用 |
| --- | --- |
| `README.md` | 说明配置目录结构和各配置文件作用。 |
| `default_quant_config.json` | W4A32 权重量化主配置。 |
| `activation_quantization/baseline/w4a8-original.json` | 论文原始 W4A8 激活量化配置。 |
| `activation_quantization/baseline/w4a4-original.json` | 论文原始 W4A4 激活量化配置。 |
| `activation_quantization/ne009/ne006r-fixed.json` | NE009 低显存 fixed 参考配置。 |
| `activation_quantization/ne009/budget-500.json` | NE009 500 MiB 显存预算配置。 |
| `activation_quantization/ne009/ne007a-fixed.json` | 论文 W4A4 + 选择性 A8 主 mixed precision 配置。 |
| `activation_quantization/ne009/w4a4-fixed.json` | NE009 W4A4 fixed anchor 配置。 |
| `activation_quantization/ne009/w4a8-fixed.json` | NE009 W4A8 fixed anchor 配置。 |
| `activation_quantization/ne009/selector_manifest.json` | 记录 NE009 selector 来源和 A8 模块清单。 |
