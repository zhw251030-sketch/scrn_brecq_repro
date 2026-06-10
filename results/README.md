# 复现结果目录

本目录统一存放论文复现运行得到的轻量结果。它替代旧的 `paper_artifacts/`、`results_reference/` 和 `runs/` 顶层结果入口。

## 子目录

| 目录 | 作用 |
| --- | --- |
| `already/` | 整理过程中已经得到的复现结果，用于当前审查和对照。 |
| `old/` | 仓库整理完成后，内部重新跑一次复现时的临时归档位置。 |
| `new/` | 面向读者的默认复现输出位置。README 中的复现命令默认写入这里。 |

三个子目录保持相同结构：

| 子目录 | 内容 |
| --- | --- |
| `figures/` | 四张论文目标复现图。 |
| `tables/` | 论文表格值与复现值的 Markdown 对照。 |
| `evidence/` | 生成表格对照和确认图件来源所需的小型证据文件。大型 JSONL 不进入 GitHub，保留在完整包 `bundles/results_reference/full_jsonl/` 中。 |

## 边界

- GitHub 保留小型 Markdown、CSV、JSON 和必要 PNG。
- `.npy`、`.pth`、`.jsonl` 等大型数据、模型和逐样本结果仍由完整包提供。
- `already/` 是当前已有复现结果，不等同于读者新运行输出。
- `new/` 是读者执行复现命令后的默认输出目录。
