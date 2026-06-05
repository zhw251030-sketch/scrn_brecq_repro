# 数据

本目录用于区分 GitHub 文档与完整包数据资产。

## GitHub

GitHub 只跟踪本 README、清单文件和小型元数据文件。

## 完整包

完整离线包可包含：

- `raw_segy/`：原始 SEG-Y 文件。
- `full/`：论文使用的最终主线预处理数据集。
- `intermediate/`：仅在重新生成最终数据集确有需要时保留的中间文件。
- `manifests/`：数据集清单、校验和与准备说明。

大型数组和 SEG-Y 文件由 Git 忽略。
