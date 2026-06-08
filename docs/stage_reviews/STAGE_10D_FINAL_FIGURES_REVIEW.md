# 阶段 10D 验收：完整包最终论文图件复制

日期：2026-06-09

## 本阶段目标

- 从本地论文参考目录 `paper/figures/` 复制最终实验图件到完整包目录。
- 只处理论文复现实验图件，不处理模型结构图、未引用 PDF 或候选图目录。
- 保持最终图件本体只进入完整包，不进入 GitHub。

## 已复制图件

完整包目标目录：

```text
bundles/scrn_brecq_repro_full/paper_artifacts/final_figures/
```

已复制文件：

| 文件 | 字节数 | 说明 |
| --- | ---: | --- |
| `fp32_example.png` | 276613 | FP32 典型恢复示例 |
| `w4a32_visual_results.png` | 775876 | W4A32 权重量化视觉恢复图 |
| `w4a8_visual_results.png` | 787456 | W4A8 激活量化视觉恢复图 |
| `w4a4_visual_results.png` | 891363 | W4A4 激活量化视觉恢复图 |

## 明确未复制内容

- `paper/figures/scrn_network_structure.png`：论文正文引用了模型结构图，但用户已明确“模型结构不用管”，因此阶段 10D 排除。
- `paper/figures/empty-resolution.pdf`：未在 `paper/main.tex` 中发现明确引用，阶段 10D 排除。
- 原仓库 `paper_artifacts/experiments/**/candidates/`：候选图不整目录复制。
- 原仓库 `paper_artifacts/experiments/**/final/`：阶段 8 审计时只有 README，没有最终 PNG/PDF 本体。

## 验证结果

- `paper/main.tex` 图件引用审计确认 4 张实验图和 1 张模型结构图。
- 完整包 `final_figures/` 中存在 4 张实验图。
- `rsync -ain` dry-run 无输出，说明源图与目标图一致。
- `git status --ignored --short bundles/scrn_brecq_repro_full/paper_artifacts/final_figures` 显示完整包目录被忽略。

## 边界

- 本阶段不生成 `SHA256SUMS.txt`，校验和留到阶段 10E。
- 本阶段不重新生成图件，不运行图件脚本。
- 本阶段不复制候选图、候选 manifest、完整 JSONL、checkpoint 或数据文件。

## 结论

阶段 10D 已完成完整包最终实验图件复制。当前完整包已包含数据、主线 checkpoint、完整结果、verification、资源分析文件和最终实验图件；后续应进入阶段 10E，生成 SHA256 并做完整包一致性验证。
