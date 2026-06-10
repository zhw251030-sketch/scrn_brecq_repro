# checkpoints 目录说明

本目录是模型文件的挂载位置。GitHub 仓库只保留目录锚点；实际 checkpoint 和 packed 文件由完整包提供。

## 子目录作用

| 路径 | 作用 |
| --- | --- |
| `fp32/` | 放置 FP32 SCRN 基准模型，例如 `best.pth`。 |
| `quantized/` | 放置 BRECQ 量化模型，包括 W4A32、W4A8、W4A4、mixed precision 和 NE009 结果。 |
| `packed/` | 放置 packed 部署格式文件，包括 `weights.bin`、`aux_fp32.bin`、`manifest.json` 和 `summary.json`。 |

## 文件作用

| 文件 | 作用 |
| --- | --- |
| `README.md` | 说明本目录结构和模型挂载位置。 |
| `fp32/.gitkeep` | 保留 FP32 checkpoint 目录。 |
| `quantized/.gitkeep` | 保留量化 checkpoint 目录。 |
| `packed/.gitkeep` | 保留 packed 资产目录。 |
