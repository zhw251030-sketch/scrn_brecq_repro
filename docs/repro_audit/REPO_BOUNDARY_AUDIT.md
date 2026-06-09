# 阶段 11A：公开仓库边界审计

日期：2026-06-09

## 审计目标

本轮审计目标是确认当前公开仓库边界是否适合作为 GitHub 论文源码仓库：公开仓库应只包含源码、配置、轻量参考结果、文档和短时间测试，不应包含原始数据、预处理大数据、模型检查点、完整 JSONL、最终图件、历史 run、失败 run、临时冒烟运行或缓存。

## 审计范围

纳入检查：

- Git 跟踪文件。
- 公开仓库工作区中除 `paper/` 和 `bundles/` 外的普通文件。
- `README.md`、`configs/`、`docs/`、`scrn_repro/`、`scrn_brecq/`、`tests/`、`results_reference/`、`paper_artifacts/`。
- `.gitignore` 对完整包、论文参考目录、大文件和运行产物的保护效果。

排除检查：

- `bundles/scrn_brecq_repro_full/` 内部大文件内容的 SHA256 复核，本项留到阶段 11B。
- README 命令逐条运行，本项留到阶段 11D 和 11E。
- 长时间训练、量化或固定网格评估。

## 开始状态

- 目标仓库阶段开始前 `git status --short` 无输出。
- 源仓库 `Project/SCRN_Quant` 中 `git status --short -- SCRN_BRECQ_app` 无输出。
- 目标仓库当前 Git 跟踪文件数为 210。

## 大文件与受禁扩展检查

执行检查：

```bash
find . -path ./.git -prune -o -path ./paper -prune -o -path ./bundles -prune -o -type f -size +5M -print
git ls-files | rg '\.(npy|npz|pth|pt|ckpt|segy|sgy|jsonl|png|pdf|log)$'
git ls-files paper bundles runs
```

结果：

- 排除 `paper/` 和 `bundles/` 后，公开仓库区域未发现超过 5MB 的文件。
- Git 跟踪文件中未发现 `.npy`、`.npz`、`.pth`、`.pt`、`.ckpt`、`.segy`、`.sgy`、`.jsonl`、`.png`、`.pdf` 或 `.log`。
- `paper/`、`bundles/`、`runs/` 没有文件进入 Git 跟踪。

结论：

- 当前 GitHub 边界没有误纳入大文件、完整 JSONL、checkpoint、原始 SEG-Y、最终图片或运行日志。

## 本机绝对路径检查

执行检查：

```bash
rg -n '/home/data1' README.md configs data checkpoints results_reference paper_artifacts scrn_repro scrn_brecq tests docs/REPRODUCTION_REPORT.md docs/REPRODUCTION_FULL_REPORT.md docs/DEPENDENCY_AUDIT.md
```

结果：

- 未发现 `/home/data1/...` 本机绝对路径。

结论：

- 当前公开 README、配置、源码、测试和复现实验报告没有依赖本机绝对路径。

## 旧包名 `SCRN_BRECQ_app` 检查

执行检查：

```bash
rg -n 'SCRN_BRECQ_app' README.md configs data checkpoints results_reference paper_artifacts scrn_repro scrn_brecq tests docs/REPRODUCTION_REPORT.md docs/REPRODUCTION_FULL_REPORT.md docs/DEPENDENCY_AUDIT.md
```

结果：

- `results_reference/summaries/result_source_map.md`、`results_reference/summaries/checkpoint_source_map.md`、`results_reference/metrics/main_metrics_summary.*` 和 `results_reference/paper_tables/table_metric_mapping.csv` 中保留了原仓库 source run/source metrics/source checkpoint 路径，用于来源追踪。
- `paper_artifacts/FIGURE_SOURCE_MAP.md` 中保留了一处说明性文字，用于说明图件脚本迁移时已将旧包名导入改为新仓库包名。
- 未在 `README.md`、`configs/`、`scrn_repro/`、`scrn_brecq/`、`tests/` 或复现报告中发现旧包名作为可运行依赖。

结论：

- 旧包名目前只作为来源追踪和迁移说明存在，不构成运行依赖风险。
- 后续文档一致性审计可继续检查这些 source path 是否需要在公开说明中进一步解释。

## 冒烟、失败运行、临时运行和缓存检查

执行检查：

```bash
rg -n 'smoke|__pycache__|\.pytest_cache|failed|failure|失败|临时|probe run|smoke run' README.md configs data checkpoints results_reference paper_artifacts scrn_repro scrn_brecq tests docs/REPRODUCTION_REPORT.md docs/REPRODUCTION_FULL_REPORT.md docs/DEPENDENCY_AUDIT.md
find . -path ./.git -prune -o -path ./paper -prune -o -path ./bundles -prune -o \( -name __pycache__ -o -name .pytest_cache -o -name runs -o -name outputs -o -name logs \) -print
find . -path ./.git -prune -o -path ./paper -prune -o -path ./bundles -prune -o -type f -name '*smoke*' -print
```

结果：

- 未发现 `*smoke*` 文件。
- 文档中存在“失败 run、临时 run、冒烟运行排除”的边界说明，属于公开仓库策略说明。
- `tests/README.md` 中有“临时冒烟测试命令”字样，用于说明测试边界，不是测试文件或运行产物。
- `scrn_brecq/cli/evaluate_quantized_scrn_grid.py` 中有一处 `optional smoke/debug` 的函数注释，描述小型 debug 可视化，不是冒烟测试入口。
- `runs/` 目录存在，但未被 Git 跟踪，且被 `.gitignore` 忽略；其中只有 `runs/paper_artifacts/matplotlib_cache/fontlist-v390.json`，大小约 124K。
- 未发现 `__pycache__`、`.pytest_cache`、`outputs/` 或 `logs/` 进入公开仓库。

结论：

- 当前公开仓库没有迁移 smoke test、smoke run、失败 run 或临时 run。
- `runs/` 下存在 ignored 的本地 Matplotlib 缓存残留，不影响 GitHub 发布边界；如后续需要清理，应先列出并由用户确认后再删除。
- `optional smoke/debug` 注释可视为低优先级措辞问题，不影响边界；如果希望公开仓库完全不出现 `smoke` 字样，可在后续问题修复阶段统一改写。

## `.gitignore` 保护检查

执行检查：

```bash
git check-ignore -v bundles/scrn_brecq_repro_full/SHA256SUMS.txt
git check-ignore -v paper/main.tex
git check-ignore -v bundles/scrn_brecq_repro_full/data/raw_segy/1997_2.5D_shots.segy
git check-ignore -v data/raw_segy/example.segy
git check-ignore -v checkpoints/fp32/example.pth
git check-ignore -v results_reference/full_jsonl/example.jsonl
git status --ignored --short paper bundles data/raw_segy data/full checkpoints results_reference/full_jsonl results_reference/verification paper_artifacts/final_figures
```

结果：

- `bundles/**` 成功忽略完整包内 `SHA256SUMS.txt` 和大文件。
- `paper/` 成功忽略本地论文 LaTeX 参考目录。
- `*.segy`、`*.pth`、`*.jsonl` 等受禁扩展成功被忽略。
- `git status --ignored --short` 显示 `bundles/` 和 `paper/` 被忽略。

结论：

- 当前 `.gitignore` 能覆盖阶段 11A 关心的公开仓库边界风险。

## 问题分级

P0/P1 问题：

- 未发现。

P2 待确认项：

- 工作区存在 ignored 的 `runs/paper_artifacts/matplotlib_cache/fontlist-v390.json`。该文件不进入 GitHub，不影响公开边界；是否清理应由用户确认。
- 公开文件中有少量 `smoke` 字样作为边界说明或 debug 注释存在。如果目标是“完全不出现 smoke 字符串”，后续可作为文本清理项处理；如果目标是“不迁移 smoke 测试和 smoke run”，当前已经满足。

## 结论

阶段 11A 公开仓库边界审计通过。当前 Git 跟踪内容没有大文件、受禁扩展、完整包资产、论文本地目录、运行产物或本机绝对路径依赖；旧包名只作为来源追踪出现，不是可运行依赖。

下一步建议进入阶段 11B：完整包审计，重点复核 `SHA256SUMS.txt`、数据/checkpoint/JSONL/verification/图件数量和完整包离线可校验性。
