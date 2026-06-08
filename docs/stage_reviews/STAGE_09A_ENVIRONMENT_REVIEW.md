# 阶段 9A 验收：环境依赖整理

## 结论

阶段 9A 已完成精简环境文件整理。新仓库现在包含：

- `environment.yml`
- `requirements.txt`
- `docs/DEPENDENCY_AUDIT.md`

这些文件基于当前仓库实际 import 生成，不是原开发环境 `quant` 的完整导出，也不参考其它无关项目。

## 已纳入依赖

- `torch`
- `numpy`
- `matplotlib`
- `scikit-image`
- `segyio`

## 明确未纳入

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

这些包没有在当前仓库源码中直接导入。

## 足够性判断

对阶段 9A 的目标而言，当前环境文件足够：它们覆盖 SCRN 训练/评估、BRECQ 量化、数据生成、图件脚本和非冒烟测试的直接依赖。

对完整论文复现而言，阶段 9A 仍不够：后续阶段 9B/9C 还需要重写 README、复现实验报告和命令层级；阶段 10 还需要完整包大文件和最终验证。

## 验证

- 使用 import 审计确认外部依赖集合为 `torch`、`numpy`、`matplotlib`、`scikit-image`、`segyio`。
- 当前 `quant` 环境中五个依赖导入检查通过。
- 当前 `quant` 环境 PyTorch CUDA 信息为 `torch.version.cuda = 12.8`。
- `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m unittest discover -s tests -p 'test_*.py'` 运行 96 个测试，结果为 `OK`。
