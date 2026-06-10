# 阶段 11D 核心复现支撑与完整包审计

日期：2026-06-10

## 定位

本阶段按用户确认的三个核心支撑检查复现仓库，而不是继续泛泛搬文件：

1. 数据链路：原始 SEG-Y、最终数据集、默认评估样本和数据生成脚本是否闭合。
2. 环境链路：精简依赖、主包导入和关键命令入口是否可用。
3. 结果映射：论文表格、图件、checkpoint、完整 JSONL 和 verification 是否能对应到 GitHub 轻量文件或完整包资产。

本阶段不运行 SCRN 全量训练、BRECQ 长时间量化或全量 fixed-grid eval。

## 开始状态

- 新仓库阶段开始前 `git status --short` 无输出。
- 阶段开始前最新提交为 `f115134 补齐完整包论文模型资产`。
- 原仓库仍为只读检查对象，本阶段不修改原仓库。

## 一、数据链路

### 已验证资产

完整包目录：`bundles/scrn_brecq_repro_full/`

| 对象 | 检查命令摘要 | 结果 |
| --- | --- | ---: |
| 原始 SEG-Y/SGY | `find data/raw_segy -maxdepth 1 -type f` | 5 |
| train `.npy` | `find data/full/...train_10750 -name '*.npy'` | 10750 |
| calibration `.npy` | `find data/full/...cali_1024_stratified -name '*.npy'` | 1024 |
| test `.npy` | `find data/full/...test_478 -name '*.npy'` | 478 |
| 默认量化评估 `.npy` | `find data/intermediate/scrn_main_test -name '*.npy'` | 2 |

公开仓库中保留的数据说明和 manifest：

- `data/manifests/DATA_PREPARATION.md`
- `data/manifests/raw_segy_sources.csv`
- `data/manifests/final_dataset_summary.csv`

数据生成入口 `--help` 均通过：

- `python -m scrn_brecq.cli.prepare_scrn_paper_datasets --help`
- `python -m scrn_brecq.cli.prepare_per_patch_normalized_datasets --help`

### 本阶段修复

阶段 11D 发现 `default_quant_config.json` 和 CLI 默认配置需要：

```text
data/intermediate/scrn_main_test/clear.npy
data/intermediate/scrn_main_test/noise_and_miss.npy
```

但阶段 10B 未复制 `data/intermediate/`，导致 W4A32 权重量化默认评估输入不闭合。

本阶段已从原仓库只读复制：

| 来源 | 完整包目标 | 进入 GitHub |
| --- | --- | --- |
| `SCRN-main/test_data/clear.npy` | `bundles/scrn_brecq_repro_full/data/intermediate/scrn_main_test/clear.npy` | 否 |
| `SCRN-main/test_data/noise_and_miss.npy` | `bundles/scrn_brecq_repro_full/data/intermediate/scrn_main_test/noise_and_miss.npy` | 否 |

复制后重新生成并校验 `SHA256SUMS.txt`，当前条目数为 12394。

## 二、环境链路

### 依赖策略

`environment.yml` 和 `requirements.txt` 仍采用阶段 9A 的精简依赖策略，不是原开发环境 `quant` 的完整导出。

直接依赖：

- `torch`
- `numpy`
- `matplotlib`
- `scikit-image`
- `segyio`

依赖依据见 `docs/DEPENDENCY_AUDIT.md`。

### 导入和命令入口

主包导入通过：

```bash
conda run -n quant python -B -c "import scrn_repro, scrn_brecq; print('import ok')"
```

短时间单元测试通过：

```bash
PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m unittest discover -s tests -p 'test_*.py'
```

结果：96 个测试通过。

关键“得到模型”入口 `--help` 均通过：

- `python -m scrn_repro.cli.train_scrn --help`
- `python -m scrn_repro.cli.evaluate_scrn_multi --help`
- `python -m scrn_brecq.cli.quantize_scrn --help`
- `python -m scrn_brecq.cli.activation_only_quantize_scrn --help`
- `python -m scrn_brecq.cli.materialize_ne008h_activation_selectors --help`

关键“使用模型测试和出图”入口 `--help` 均通过。阶段 12B-2D 后，当前公开图件入口只保留最终 selected-patch 脚本；历史专用图件脚本不再作为当前公开入口。

- `python -m scrn_brecq.cli.evaluate_quantized_scrn_grid --help`
- `python -m scrn_brecq.cli.verify_quantized_scrn --help`
- `python paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py --help`

阶段 12B-2E 复核最终论文图清单后确认：单炮/full-shot 图件不是最终论文图完成证据。完整包中的图件复现链路应以 selected-patch 最终脚本为准；三类量化视觉图来自同一个基础测试集 `paper5_energy_filtered_perpatch_absmax_478`，但最终样本组不完全相同：

| 图件 | 最终样本 |
| --- | --- |
| W4A32 | `test_000376.npy`、`test_000388.npy`、`test_000397.npy` |
| W4A8 original | `test_000320.npy`、`test_000344.npy`、`test_000359.npy` |
| W4A4 original | `test_000376.npy`、`test_000388.npy`、`test_000397.npy` |

历史已验证但已降级的图件入口：

- `python paper_artifacts/experiments/ch4_2_exp01_w4a32_visual_recovery/scripts/make_w4a32_visual_recovery.py --help`
- `python paper_artifacts/experiments/ch4_3_exp01_w4a8_visual_recovery/scripts/make_activation_visual_recovery.py --help`

本阶段只检查入口解析，不启动长时间训练、量化、fixed-grid eval 或图件生成。

## 三、结果映射

### 完整包结果资产

| 对象 | 数量 |
| --- | ---: |
| checkpoint `.pth` | 30 |
| packed `.bin` | 6 |
| 完整 `metrics.json` | 14 |
| 完整 `per_sample_metrics.jsonl` | 14 |
| verification JSON | 15 |
| NE008 资源 JSON | 3 |
| 最终实验图件 | 4 |

以下映射文件已作为当前权威口径：

- `results_reference/summaries/checkpoint_source_map.md`
- `results_reference/summaries/result_source_map.md`
- `results_reference/paper_tables/table_metric_mapping.csv`
- `paper_artifacts/FIGURE_SOURCE_MAP.md`

### 配置输入路径检查

对 `configs/default_quant_config.json`、论文原始 W4A8/W4A4 配置和所有 NE009 配置中的关键输入字段进行结构化检查：

- `scrn_checkpoint`
- `calibration_dataset_dir`
- `eval_clean_path`
- `eval_input_path`
- `weight_recon_checkpoint`

结果：共检查 30 个关键输入字段，全部能在 GitHub 仓库或完整包中找到。

### 本阶段修复

阶段 11D 发现 11 个 NE009 配置和两个 CLI 默认常量仍指向旧 W4A32 输入：

```text
checkpoints/quantized/w4a32/e007_w4a32_nbitsa4_metadata_seed.pth
```

该文件不在当前完整包中。根据阶段 11C 已确认的 W4A32 单卡主来源，本阶段统一改为：

```text
checkpoints/quantized/w4a32-single/weight_recon.pth
```

修改范围：

- `configs/activation_quantization/ne009/*.json`
- `scrn_brecq/cli/activation_only_quantize_scrn.py`
- `scrn_brecq/cli/materialize_ne008h_activation_selectors.py`

修改后旧路径搜索无匹配，相关 CLI `--help` 仍通过。

## 四、SHA256

完整包新增两个默认评估 `.npy` 后重新生成：

```text
bundles/scrn_brecq_repro_full/SHA256SUMS.txt
```

当前条目数：12394。

校验命令：

```bash
sha256sum -c --quiet SHA256SUMS.txt
```

校验结果：通过，命令退出码为 0。

## 当前结论

三个支撑链路已经达到阶段 11D 的审计目标：

- 数据链路：完整包同时具备原始 SEG-Y、最终数据集、默认量化评估样本和数据生成入口。
- 环境链路：精简依赖说明存在，主包导入和关键 CLI/图件入口 `--help` 通过。
- 结果映射：主表、图件、checkpoint、完整 JSONL、verification 和配置关键输入路径已闭合。

## 未执行内容

- 未运行 SCRN FP32 全量训练。
- 未运行 W4A32 权重量化重建。
- 未运行 W4A8/W4A4/NE009 激活量化。
- 未运行全量 fixed-grid eval。
- 未生成新论文图件。

这些内容应放入后续分层复现实跑阶段，并在执行前明确 GPU、耗时、输出目录和是否写入 Git。
