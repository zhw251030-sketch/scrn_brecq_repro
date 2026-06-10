# 阶段 13A 论文图表复现闭合验证验收

日期：2026-06-10

## 阶段定位

本阶段推进第一目标“复现得到与论文一致的结果”。此前表格验证和图件 SHA256 验证分散在阶段 11H、11I、11K 和 12B-2A 文档中；本阶段将其合并为一个仓库级可执行验证入口。

本阶段不重新训练 FP32 SCRN，不重新运行 BRECQ 权重量化或激活量化，不重新运行全量 fixed-grid eval，也不重新生成图件。

## 新增内容

| 文件 | 作用 |
| --- | --- |
| `scripts/verify_paper_reproduction.py` | 统一验证论文表格指标和四张最终实验图件 SHA256 |
| `tests/test_verify_paper_reproduction.py` | 覆盖图件缺失、SHA 不匹配和可选生成图要求 |

`verify_paper_reproduction.py` 的检查范围：

- 调用 `scripts/verify_paper_tables.py`，验证 21 行论文质量指标表格。
- 检查 5 个主表对象的完整包 `metrics.json` 和 `per_sample_metrics.jsonl` 行数。
- 检查四张最终实验图件：
  - `fp32_example.png`
  - `w4a32_visual_results.png`
  - `w4a8_visual_results.png`
  - `w4a4_visual_results.png`
- 在启用 `--require-paper-reference` 时，要求本地 `paper/figures/` 参考图存在并匹配内置 SHA256。
- 在启用 `--require-generated-figures` 时，要求本地已生成复现图存在并匹配内置 SHA256。

## 运行命令

新增测试：

```bash
PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B -m unittest tests.test_verify_paper_reproduction
```

结果：

```text
Ran 3 tests in 0.014s
OK
```

论文图表闭合验证：

```bash
PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B scripts/verify_paper_reproduction.py \
  --repo-root . \
  --require-paper-reference \
  --require-generated-figures \
  --output-json runs/repro_audit/test_repro/paper_reproduction/paper_reproduction_report.json
```

结果：退出码 0，报告总状态为 `pass`。

## 验证结果摘要

表格：

- 总状态：`pass`
- 数据集：`paper5_energy_filtered_perpatch_absmax_478`
- 每个对象 JSONL 行数：11950
- 退化条件数：25
- 论文表格行数：21

图件：

| 图件 | 完整包最终图 | 论文参考图 | 本地生成图 |
| --- | --- | --- | --- |
| `fig:fp32_example` | pass | pass | pass |
| `fig:w4a32_visual_results` | pass | pass | pass |
| `fig:w4a8_visual_results` | pass | pass | pass |
| `fig:w4a4_visual_results` | pass | pass | pass |

## 输出边界

- `runs/repro_audit/test_repro/paper_reproduction/paper_reproduction_report.json` 是本地审计输出，受 `.gitignore` 保护，不进入 GitHub。
- 完整包大文件、最终图件本体、checkpoint、完整 JSONL 和生成图件候选仍不进入 GitHub。
- 本阶段没有修改原仓库。

## 结论

阶段 13A 将论文图表复现从分散阶段记录提升为统一可执行验证入口。当前工作区中，表格指标、完整包最终图、论文参考图和本地生成图的验证总状态均为 `pass`，这说明当前复现仓库加完整包资产足以证明论文主要图表结果可复现。
