# 阶段 9B 验收：GitHub README

## 结论

阶段 9B 已完成顶层 `README.md` 重写。README 现在可以作为 GitHub 公开仓库入口，说明仓库边界、环境、数据、三种复现路径、轻量结果、图件脚本和迁移记录。

本阶段不生成完整复现实验报告；`docs/REPRODUCTION_REPORT.md` 和 `docs/REPRODUCTION_FULL_REPORT.md` 留到阶段 9C。

## 完成范围

- 重写 `README.md`。
- 明确 GitHub 与完整离线包的边界。
- 写入环境创建和短时间测试命令。
- 写入数据生成、FP32 训练、FP32 评估、W4A32、W4A8、W4A4 和选择性 A8 mixed precision 的命令入口。
- 写入论文主表轻量结果摘要。
- 写入图件脚本和图件来源映射入口。
- 写入迁移记录入口。

## 足够性判断

| 功能块 | 是否足够 | 依据 | 后续依赖 |
| --- | --- | --- | --- |
| GitHub 入口说明 | 足够 | README 已说明仓库内容、排除内容和完整包边界 | 后续 9C 报告可补更多细节 |
| 环境说明 | 足够 | README 引用 `environment.yml`、`requirements.txt` 和依赖审计 | PyTorch/CUDA 仍需用户按本机匹配 |
| 数据说明 | 足够 | README 指向阶段 6 数据清单和生成命令 | 真实数据和 SHA256 留到阶段 10 |
| 训练/量化命令 | 源码层面足够 | 命令来自已迁移 CLI 和 configs | 运行依赖完整包 checkpoint/数据 |
| 结果和图件说明 | 轻量复现足够 | README 指向 GitHub 轻量结果和图件来源映射 | 最终图件和完整 JSONL 留到完整包 |

## 当前可验证内容

- README 中可运行命令使用相对路径。
- README 不引用本机绝对路径。
- README 不引用无关项目。
- README 不写完整包资产已经在 GitHub 中。
- `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m unittest discover -s tests -p 'test_*.py'` 运行 96 个测试，结果为 `OK`。

## 当前不可验证内容

- README 中依赖完整包的训练、量化、评估和图件生成命令未运行。
- 完整数据、checkpoint、完整 JSONL、最终图件和 SHA256 仍未进入完整包。
- 完整复现实验报告未生成。

## 明确排除内容

- 不新增 `docs/REPRODUCTION_REPORT.md`。
- 不新增 `docs/REPRODUCTION_FULL_REPORT.md`。
- 不复制大文件。
- 不运行长时间训练、量化、固定网格评估或图件生成。

## 下一步

进入阶段 9C：生成 GitHub 精简复现实验报告和完整包全文报告。
