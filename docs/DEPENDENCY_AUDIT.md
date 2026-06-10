# 依赖说明

本文档记录当前复现仓库的最小运行依赖。依赖来源只针对 `scrn_repro/`、`scrn_brecq/`、`scripts/`、`tests/` 和 `paper_artifacts/`，不继承原开发环境中的无关包。

## 环境文件

- `environment.yml`：conda 环境摘要。
- `requirements.txt`：pip 依赖摘要。

当前直接依赖：

| 依赖 | 用途 |
| --- | --- |
| `torch` | SCRN 模型、训练、量化、checkpoint 加载和推理 |
| `numpy` | 数据、指标、JSONL 汇总和图件输入输出 |
| `matplotlib` | 论文图件生成 |
| `scikit-image` | SSIM 指标 |
| `segyio` | 可选从源重建数据时读取外部原始 SEG-Y/SGY |

## 已验证环境

用户已创建 `test` 环境并完成基础验证：

```text
import torch, numpy, matplotlib, skimage, segyio -> deps ok
torch.__version__ -> 2.10.0+cu128
import scrn_repro, scrn_brecq -> repo import ok
```

PyTorch wheel 需要按机器 CUDA/驱动选择；论文复现不要求固定为 `2.10.0+cu128`，但当前仓库已在该版本下通过导入检查。

## 排除项

以下包不进入最小依赖，除非新增脚本明确直接导入：

- `pandas`
- `opencv-python`
- `scipy`
- `tqdm`
- `tensorboard`
- notebook/Jupyter 相关包
- 其它项目的依赖文件或 Makefile 中出现的包

## 验证命令

```bash
PYTHONDONTWRITEBYTECODE=1 python -B -c "import torch, numpy, matplotlib, skimage, segyio; print('deps ok'); print(torch.__version__)"
PYTHONDONTWRITEBYTECODE=1 python -B -c "import scrn_repro, scrn_brecq; print('repo import ok')"
PYTHONDONTWRITEBYTECODE=1 python -B -m unittest discover -s tests -p 'test_*.py'
```

当前短时间测试集合为 101 个测试通过；完整论文图表闭合由 `scripts/verify_paper_reproduction.py` 负责。
