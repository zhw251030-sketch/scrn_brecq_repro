# 复现脚本

本目录只放置论文复现需要的可执行脚本和脚本配置，不存放模型、数据或运行结果。读者复现生成的结果应写入 `results/new/`。

## 文件作用

| 文件 | 作用 | 是否必需 |
| --- | --- | --- |
| `reproduce_paper_table_metrics.py` | 从 `bundles/checkpoints/` 和 `bundles/data/full/...test_478/` 重新跑论文表格固定退化测试，生成新的 `metrics.json` 和 `per_sample_metrics.jsonl`。 | 是 |
| `verify_paper_tables.py` | 表格复现验证脚本。读取指定 `full_jsonl/` 目录中的 `metrics.json` 和 `per_sample_metrics.jsonl`，验证论文表格中的 SNR/SSIM、完整 JSONL 行数和主表覆盖情况。 | 是 |
| `export_paper_table_comparison.py` | 将验证 JSON 导出为可读 Markdown 对照表，逐行列出论文值、复现值、差值和状态。 | 是 |
| `verify_paper_reproduction.py` | 总验证入口。调用表格验证脚本，并检查四张最终论文图件是否存在和匹配。 | 是 |
| `figure_reproduction/experiment_info.json` | 图件复现元数据，记录固定 patch 组、退化条件、模型路径、输入数据和输出策略。 | 是 |
| `figure_reproduction/make_selected_patch_visual_recovery.py` | 图件复现核心脚本，生成 W4A32、W4A8、W4A4 三张 selected-patch 视觉恢复 PNG。 | 是 |

## 表格复现

先重新生成表格评估数据：

```bash
python scripts/reproduce_paper_table_metrics.py \
  --output-root results/new/evidence/full_jsonl \
  --manifest-json results/new/evidence/table_reproduction_manifest.json \
  --device cuda \
  --cuda-device-index 0
```

再验证论文表格指标：

```bash
python scripts/verify_paper_tables.py \
  --repo-root . \
  --metrics-root results/new/evidence/full_jsonl
```

如需保存验证证据：

```bash
python scripts/verify_paper_tables.py \
  --repo-root . \
  --metrics-root results/new/evidence/full_jsonl \
  --output-json results/new/evidence/paper_table_reproduction_report.json
```

再导出人可读的表格对照：

```bash
python scripts/export_paper_table_comparison.py \
  --input-json results/new/evidence/paper_table_reproduction_report.json \
  --output-md results/new/tables/paper_table_reproduction_comparison.md
```

## 图件复现

FP32 示例图由 `scrn_repro.cli.test_scrn` 生成：

```bash
python -m scrn_repro.cli.test_scrn \
  --checkpoint bundles/checkpoints/fp32/best.pth \
  --clean-path bundles/data/intermediate/clear.npy \
  --input-path bundles/data/intermediate/noise_and_miss.npy \
  --save-figure \
  --figure-output results/new/figures/fp32_example.png \
  --device cuda
```

`figure_reproduction/make_selected_patch_visual_recovery.py` 按论文固定 patch 组生成三张量化视觉图：

- `w4a32_visual_results.png`
- `w4a8_visual_results.png`
- `w4a4_visual_results.png`

默认输出目录为 `results/new/figures/`。该脚本不生成 PDF、单 patch 图、manifest 或 selection summary。

示例命令：

```bash
python scripts/figure_reproduction/make_selected_patch_visual_recovery.py \
  --figure-set all \
  --device cuda \
  --cuda-device-index 0
```

## 总验证

完整闭合验证命令：

```bash
python scripts/verify_paper_reproduction.py \
  --repo-root . \
  --metrics-root results/new/evidence/full_jsonl \
  --generated-figures-dir results/new/figures \
  --require-paper-reference \
  --require-generated-figures \
  --output-json results/new/evidence/paper_reproduction_report.json
```

输出到 `results/new/evidence/` 的 JSON 报告属于读者本次复现证据。

注意：图件总验证中的 `--require-generated-figures` 是二进制 SHA256 级别检查，适合最终确认输出是否与论文参考图完全一致；如果只检查表格复现，应使用 `verify_paper_tables.py` 和 `export_paper_table_comparison.py`。
