# 最终图件完整包清单

## 当前状态

阶段 8 没有把最终图件文件放入 GitHub。原仓库 `paper_artifacts/experiments/*/final/` 只包含 README，没有最终 PNG/PDF 本体；本地 `paper/figures/` 中有用户复制的论文图件，但该目录默认只作为参考材料。

## 完整包目标

后续完整包应在用户确认最终图件后，放入以下目标：

| 目标文件 | 对应论文图件 | 来源候选 | 当前状态 |
| --- | --- | --- | --- |
| `paper_artifacts/final_figures/fp32_example.png` | `fig:fp32_example` | 待确认：本地论文图或后续脚本生成 | 未复制 |
| `paper_artifacts/final_figures/w4a32_visual_results.png` | `fig:w4a32_visual_results` | `ch4_2_exp01_w4a32_visual_recovery/candidates/` 或本地论文图 | 未复制 |
| `paper_artifacts/final_figures/w4a8_visual_results.png` | `fig:w4a8_visual_results` | `ch4_3_exp01_w4a8_visual_recovery/candidates/` 或本地论文图 | 未复制 |
| `paper_artifacts/final_figures/w4a4_visual_results.png` | `fig:w4a4_visual_results` | `ch4_3_exp02_w4a4_visual_recovery/candidates/` 或本地论文图 | 未复制 |

`scrn_network_structure.png` 本轮不处理；`empty-resolution.pdf` 未发现论文正文引用，暂不列入完整包目标。

## 后续验证

阶段 10 制作完整包时需要：

- 记录每张最终图件的来源路径。
- 记录是否来自原仓库候选图、脚本重新生成或本地论文参考图。
- 生成 `SHA256SUMS.txt`。
- 确认最终图件不进入 GitHub 跟踪文件。
