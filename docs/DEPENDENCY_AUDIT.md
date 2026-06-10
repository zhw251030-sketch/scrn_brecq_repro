# 阶段 9A 依赖审计

## 结论

本仓库环境文件不是原开发环境 `quant` 的完整导出，而是从当前新仓库源码、测试和图件脚本的实际 import 反推得到的精简复现依赖。

阶段 9A 不参考其它项目的 `requirements.txt`、`Makefile` 或复现报告；只审计 `scrn_repro/`、`scrn_brecq/`、`tests/` 和 `paper_artifacts/experiments/`。

## 直接依赖

| 包 | 当前验证版本 | 作用 | 是否必须 |
| --- | --- | --- | --- |
| `torch` | `2.10.0` | SCRN 模型、训练、评估、BRECQ 重建、量化 checkpoint 加载与测试 | 是 |
| `numpy` | `2.2.6` | 数据集、退化模拟、指标、结果聚合和测试 | 是 |
| `matplotlib` | `3.10.8` | 评估曲线、网格可视化和论文图件脚本 | 图件/可视化必须 |
| `scikit-image` | `0.25.2` | `skimage.metrics.structural_similarity`，用于 SSIM | 是 |
| `segyio` | `1.9.14` | 原始 SEG-Y 读取、数据生成和 shot/window 图件 | 从原始 SEG-Y 复现必须 |

当前 `quant` 环境中的参考信息：

- Python：`3.10.20`
- PyTorch CUDA：`12.8`
- CUDA 可用：是

## 不纳入环境文件的包

以下包存在于其它项目或可能存在于开发环境中，但当前仓库源码未直接导入，因此不写入 `environment.yml` 或 `requirements.txt`：

- `pandas`
- `scipy`
- `scikit-learn`
- `opencv-python`
- `pillow`
- `pyyaml`
- `tqdm`
- `pylops`
- `curvelops`
- `deepwave`
- `torchvision`

如果后续阶段新增脚本确实导入这些包，必须重新更新本审计文档和环境文件。

## 环境文件策略

- `environment.yml` 保留环境名 `quant`，与当前已验证命令保持一致。
- `requirements.txt` 只作为 pip 依赖摘要，不替代 CUDA/PyTorch 安装判断。
- PyTorch wheel 与 CUDA/驱动相关；若复现机器 CUDA 与当前验证环境不同，应先安装匹配 PyTorch，再安装其余依赖。
- `segyio` 是从原始 SEG-Y 重新生成数据所需依赖；如果只使用完整包中已生成的 NumPy 数据集，也仍建议安装，因为 `scrn_repro.data` 的公开导入会触达 SEG-Y 读取模块。

## 阶段 11F 后续验证

阶段 11F 使用用户手动创建的 `test` 环境安装 `requirements.txt`，验证结果如下：

- Python 3.10.20。
- torch 2.10.0+cu128。
- numpy 2.2.6。
- matplotlib 3.10.8。
- scikit-image 0.25.2。
- segyio import 通过。
- `import scrn_repro, scrn_brecq` 通过。
- `python -m unittest discover -s tests -p "test_*.py"` 阶段 11F 通过 96 个测试；阶段 11G 新增 3 个回归测试后通过 99 个测试；阶段 11H 新增 3 个 selected-patch patch preset 回归测试后通过 102 个测试；阶段 11K 新增 2 个论文表格验证测试后通过 104 个测试；阶段 12B-2A 新增 1 个最终图脚本独立化回归测试后通过 105 个测试；阶段 13A 新增 3 个论文图表闭合验证脚本测试后，当前通过 108 个测试。
- 16 个 SCRN/BRECQ CLI 和 6 个图件脚本 `--help` 均通过。

因此当前精简依赖清单已通过独立 `test` 环境复核。`test` 是本轮验证环境名称，不要求发布环境文件改名。

## 审计命令

阶段 9A 使用以下方式审计依赖：

```bash
rg -n "^(import|from) " scrn_repro scrn_brecq tests paper_artifacts/experiments
```

并用 AST 过滤标准库、相对导入和本地包，得到外部依赖集合：

```text
torch
numpy
matplotlib
scikit-image
segyio
```
