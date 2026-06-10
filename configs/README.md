# 配置文件说明

本目录保存论文复现所需的量化实验配置。配置文件本身很小，进入 GitHub；它们引用的模型、数据和完整结果不进入 GitHub，由完整包提供。

## 是否能删除

不建议删除当前配置。它们不是运行时缓存，而是说明“论文里的模型如何生成”的实验配方。

更准确地说：

- `default_quant_config.json`、`baseline/w4a8-original.json`、`baseline/w4a4-original.json` 是主实验配置，不能删。
- `ne009/ne006r-fixed.json`、`ne009/budget-500.json`、`ne009/ne007a-fixed.json` 是论文显存约束搜索和主 mixed precision 结果配置，不能删。
- `ne009/w4a4-fixed.json`、`ne009/w4a8-fixed.json` 是 NE009 fixed anchor 和诊断参考配置，建议保留。
- `ne009/selector_manifest.json` 是解释 NE009 配置中 A8 selector 来源的审计文件，建议保留。

如果将来要继续瘦身，只能在确认论文正文、表格、图件和复现实验都不再引用某个配置后再删除。

## 文件夹作用

```text
configs/
  default_quant_config.json
  activation_quantization/
    baseline/
    ne009/
```

### `default_quant_config.json`

W4A32 权重量化主配置。用于从 FP32 checkpoint 和 1024 校准样本生成 W4A32 模型。

### `activation_quantization/baseline/`

原始激活量化主实验配置。

- `w4a8-original.json`：论文原始 W4A8。
- `w4a4-original.json`：论文原始 W4A4。

这里的 original 表示没有使用 NE009 selector/search realization。

### `activation_quantization/ne009/`

NE009 selector/search realization 相关配置。

- `ne006r-fixed.json`：低显存 fixed 参考。
- `budget-500.json`：500 MiB 显存预算方案。
- `ne007a-fixed.json`：论文主线 W4A4 + 选择性 A8 方案。
- `w4a4-fixed.json`：NE009 W4A4 fixed anchor。
- `w4a8-fixed.json`：NE009 W4A8 fixed anchor。
- `selector_manifest.json`：A8 selector 来源和候选模块清单。

## 使用方式

W4A32 权重量化：

```bash
python -m scrn_brecq.cli.quantize_scrn \
  --config configs/default_quant_config.json
```

激活量化：

```bash
python -m scrn_brecq.cli.activation_only_quantize_scrn \
  --config configs/activation_quantization/baseline/w4a8-original.json
```

NE009 配置同样通过 `activation_only_quantize_scrn --config ...` 运行。
