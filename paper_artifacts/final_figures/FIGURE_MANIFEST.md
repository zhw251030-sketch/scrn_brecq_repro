# 最终图件完整包清单

## 当前状态

阶段 8 没有把最终图件文件放入 GitHub。原仓库 `paper_artifacts/experiments/*/final/` 只包含 README，没有最终 PNG/PDF 本体；本地 `paper/figures/` 中有用户复制的论文图件，但该目录默认只作为参考材料。

阶段 10D 已将四张最终实验图复制到完整包目录：

```text
bundles/scrn_brecq_repro_full/paper_artifacts/final_figures/
```

阶段 11B 已修正 W4A8/W4A4 图件的实验结果来源：`w4a8_visual_results.png` 与 `w4a4_visual_results.png` 应对应 NE000 原始激活量化结果，而不是 NE009 `w4a8-fixed` / `w4a4-fixed` realization。

阶段 11H/11I 已完成四张最终实验图件复现验证：`fp32_example.png`、`w4a32_visual_results.png`、`w4a8_visual_results.png`、`w4a4_visual_results.png` 均可由完整包资产生成，并与 `paper/figures/` 中最终 PNG 的 SHA256 一致。

## 完整包目标

阶段 10D 已按用户确认将以下四张论文图件放入完整包目标目录：

| 目标文件 | 对应论文图件 | 来源候选 | 当前状态 |
| --- | --- | --- | --- |
| `paper_artifacts/final_figures/fp32_example.png` | `fig:fp32_example` | `paper/figures/fp32_example.png` | 已复制到完整包；阶段 11I 已复现到 SHA256 一致 |
| `paper_artifacts/final_figures/w4a32_visual_results.png` | `fig:w4a32_visual_results` | `paper/figures/w4a32_visual_results.png` | 已复制到完整包；阶段 11H 已复现到 SHA256 一致 |
| `paper_artifacts/final_figures/w4a8_visual_results.png` | `fig:w4a8_visual_results` | `paper/figures/w4a8_visual_results.png` | 已复制到完整包；阶段 11H 已复现到 SHA256 一致 |
| `paper_artifacts/final_figures/w4a4_visual_results.png` | `fig:w4a4_visual_results` | `paper/figures/w4a4_visual_results.png` | 已复制到完整包；阶段 11H 已复现到 SHA256 一致 |

`scrn_network_structure.png` 本轮不处理；`empty-resolution.pdf` 未发现论文正文引用，暂不列入完整包目标。

## 后续验证

阶段 10E 和阶段 11D 已完成：

- 生成 `bundles/scrn_brecq_repro_full/SHA256SUMS.txt`。
- 阶段 11D 补齐默认评估样本后重新生成并校验 `SHA256SUMS.txt`，当前条目数为 12394。
- 确认最终图件不进入 GitHub 跟踪文件。
