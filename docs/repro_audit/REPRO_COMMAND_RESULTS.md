# 复现命令结果记录

日期：2026-06-10

## 阶段 11 脚本覆盖审计

已运行导入、`--help`、路径闭合、边界检查命令，并补充完成 L4 最小 checkpoint verification、阶段 11G-L3 第一批小样本 fixed-grid eval、第二批结果资产对照、第三批 FP32 单样本测试复现、第四批 selected-patch 图件最小复现、第五批 selected-patch 三样本图件复现和第六批 common atlas/full-shot 图件复现；未运行训练、量化或全量 fixed-grid eval。

口径说明：

- 表格复现以论文固定退化协议的完整 test set 为准，当前完整结果由 `results_reference/full_jsonl/*/metrics.json` 和 `per_sample_metrics.jsonl` 支撑，行数应为 478 x 25 = 11950。小样本 fixed-grid eval 只是链路验证。
- 图件复现以最终论文实际采用的图件对象为准。最终量化图采用 selected-patch `paper-final` preset；clean atlas、shot window atlas 和 full-shot 输出只作为样本选择或诊断辅助脚本验证。

## L1 导入与帮助入口

下表保留阶段 11 实际运行过的历史命令结果。阶段 12B-2D 后，当前公开图件命令入口只展示最终 selected-patch 图脚本；历史专用图件脚本和 common 辅助图件脚本不再作为当前公开入口。

| 命令 | 结果 |
| --- | --- |
| `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -c "import scrn_repro, scrn_brecq; print('import ok')"` | 通过 |
| `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m scrn_brecq.cli.prepare_scrn_paper_datasets --help` | 通过 |
| `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m scrn_brecq.cli.prepare_per_patch_normalized_datasets --help` | 通过 |
| `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m scrn_repro.cli.prepare_patches --help` | 通过 |
| `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m scrn_repro.cli.train_scrn --help` | 通过 |
| `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m scrn_repro.cli.evaluate_scrn_multi --help` | 通过 |
| `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m scrn_repro.cli.test_scrn --help` | 通过 |
| `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m scrn_brecq.cli.quantize_scrn --help` | 通过 |
| `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m scrn_brecq.cli.activation_only_quantize_scrn --help` | 通过 |
| `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m scrn_brecq.cli.evaluate_quantized_scrn_grid --help` | 通过 |
| `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m scrn_brecq.cli.verify_quantized_scrn --help` | 通过 |
| `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m scrn_brecq.cli.visualize_quantized_scrn_grid --help` | 通过 |
| `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m scrn_brecq.cli.estimate_deployment_memory --help` | 通过 |
| `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m scrn_brecq.cli.materialize_ne008h_activation_selectors --help` | 通过 |
| `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m scrn_brecq.cli.evaluate_quantized_scrn --help` | 通过 |
| `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m scrn_brecq.cli.evaluate_quantized_scrn_multi --help` | 通过 |
| `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m scrn_brecq.cli.profile_quantized_scrn_memory --help` | 通过 |
| `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B paper_artifacts/experiments/ch4_2_exp01_w4a32_visual_recovery/scripts/make_w4a32_visual_recovery.py --help` | 通过 |
| `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B paper_artifacts/experiments/ch4_3_exp01_w4a8_visual_recovery/scripts/make_activation_visual_recovery.py --help` | 通过 |
| `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B paper_artifacts/experiments/ch4_common_exp01_testset_clean_patch_atlas/scripts/make_testset_clean_atlas.py --help` | 通过 |
| `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B paper_artifacts/experiments/ch4_common_exp02_shot_window_visualization/scripts/make_shot_window_atlas.py --help` | 通过 |
| `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B paper_artifacts/experiments/ch4_common_exp03_shots0001_full_shot_recovery/scripts/make_full_shot_recovery.py --help` | 通过 |
| `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py --help` | 通过 |

## L2 路径与边界检查

| 检查 | 结果 |
| --- | --- |
| 结构化 JSON 路径检查 | 22 个 JSON 文件、56 个关键输入路径，缺失 0 个 |
| 结构化 JSON 本机绝对路径检查 | `/home/data1` 和 `/home/hanwen` 命中 0 个 |
| 结构化 JSON 旧包名检查 | `SCRN_BRECQ_app` 命中 0 个 |
| README/报告/配置/源码本机路径扫描 | 无命中 |
| README/报告/配置/源码旧包名扫描 | 无命中 |
| `git check-ignore -v runs/repro_audit/script_coverage/example.log` | 通过，命中 `.gitignore` 的 `runs/` 规则 |
| 完整包 checkpoint `.pth` 数量 | 30 |
| 完整包 packed `.bin` 数量 | 6 |
| 完整包 verification JSON 数量 | 15 |

## L4 最小 checkpoint verification

统一输入：

- clean：`bundles/scrn_brecq_repro_full/data/intermediate/scrn_main_test/clear.npy`
- degraded：`bundles/scrn_brecq_repro_full/data/intermediate/scrn_main_test/noise_and_miss.npy`
- 输出目录：`runs/repro_audit/script_coverage/l4_verification/`
- 输出边界：输出 JSON 被 `.gitignore` 的 `runs/` 规则忽略，不进入 GitHub。

| 命令 | 结果 |
| --- | --- |
| `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m scrn_brecq.cli.verify_quantized_scrn --checkpoint bundles/scrn_brecq_repro_full/checkpoints/quantized/w4a32-single/final.pth --eval-clean-path bundles/scrn_brecq_repro_full/data/intermediate/scrn_main_test/clear.npy --eval-input-path bundles/scrn_brecq_repro_full/data/intermediate/scrn_main_test/noise_and_miss.npy --output-json runs/repro_audit/script_coverage/l4_verification/w4a32_single_final.json --device cpu` | 通过 |
| `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m scrn_brecq.cli.verify_quantized_scrn --checkpoint bundles/scrn_brecq_repro_full/checkpoints/quantized/activation_baseline/w4a8-original/final.pth --eval-clean-path bundles/scrn_brecq_repro_full/data/intermediate/scrn_main_test/clear.npy --eval-input-path bundles/scrn_brecq_repro_full/data/intermediate/scrn_main_test/noise_and_miss.npy --output-json runs/repro_audit/script_coverage/l4_verification/w4a8_original_final.json --device cpu` | 通过 |
| `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m scrn_brecq.cli.verify_quantized_scrn --checkpoint bundles/scrn_brecq_repro_full/checkpoints/quantized/activation_baseline/w4a4-original/final.pth --eval-clean-path bundles/scrn_brecq_repro_full/data/intermediate/scrn_main_test/clear.npy --eval-input-path bundles/scrn_brecq_repro_full/data/intermediate/scrn_main_test/noise_and_miss.npy --output-json runs/repro_audit/script_coverage/l4_verification/w4a4_original_final.json --device cpu` | 通过 |

| checkpoint | final_quant_state | activation_bit_counts | quant_snr_db | quant_ssim | 结论 |
| --- | --- | --- | --- | --- | --- |
| W4A32 single final | `weight_quant=true`，`act_quant=false` | 8bit: 52 | 13.891336 | 0.928876 | 权重量化 final 可恢复并完成前向验证 |
| W4A8 original final | `weight_quant=true`，`act_quant=true` | 8bit: 52 | 13.868962 | 0.928425 | 原始 W4A8 主实验 checkpoint 可恢复并完成前向验证 |
| W4A4 original final | `weight_quant=true`，`act_quant=true` | 4bit: 50；8bit: 2 | 13.269950 | 0.903083 | 原始 W4A4 主实验 checkpoint 可恢复并完成前向验证 |

## 未运行命令

以下命令类别本轮未运行：

- SCRN FP32 全量训练。
- BRECQ W4A32 权重量化。
- W4A8/W4A4/NE006/NE007/NE009 激活量化。
- 全量 fixed-grid eval。
- 图件生成实跑。

原因：这些属于更高成本完整复现或图件候选生成，需要用户确认设备、预计耗时、输出目录和是否保留结果。阶段 11G-L3 已完成第一批 2 样本、1 个退化条件的小样本 fixed-grid eval。

## 阶段 11F 环境与依赖复核

验证环境：用户手动创建的 `test` 环境。

| 命令/检查 | 结果 |
| --- | --- |
| `conda run -n test python -B -c "import sys, torch, numpy, matplotlib, skimage, segyio; ..."` | 通过；Python 3.10.20，torch 2.10.0+cu128，numpy 2.2.6，matplotlib 3.10.8，scikit-image 0.25.2，segyio import 通过 |
| 静态 import 扫描 `scrn_repro/`、`scrn_brecq/`、`tests/`、`paper_artifacts/experiments/` | 外部依赖集合为 `matplotlib`、`numpy`、`segyio`、`skimage`、`torch` |
| `MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B -c "import scrn_repro, scrn_brecq; print('repo import ok')"` | 通过 |
| `MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B -m unittest discover -s tests -p "test_*.py"` | 阶段 11F 通过，96 个测试；阶段 11G 新增 3 个回归测试后复跑通过，99 个测试；阶段 11H 新增 3 个回归测试后复跑通过，102 个测试；阶段 11K 新增 2 个论文表格验证测试后复跑通过，104 个测试；阶段 12B-2A 新增 1 个最终图脚本独立化回归测试后复跑通过，105 个测试；阶段 13A 新增 3 个论文图表闭合验证测试后复跑通过，108 个测试 |
| 16 个 SCRN/BRECQ CLI `--help` | 全部通过 |
| 6 个图件脚本 `--help` | 历史全部通过；阶段 12B-2D 后当前公开图件主入口为 1 个 selected-patch 脚本 |

边界：本轮未运行训练、量化、fixed-grid eval 或图件生成；`test` conda 环境和 pip 缓存不进入 GitHub 或完整包。

## 阶段 11G-L3 第一批测试复现小样本 fixed-grid eval

验证环境：用户手动创建的 `test` 环境。

统一输入：

- test 数据：`bundles/scrn_brecq_repro_full/data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478`
- 样本数：2
- 退化条件：`snr=1.0`、`missing_rate=0.18`
- batch size：2
- seed：20260507
- device：CPU
- 输出目录：`runs/repro_audit/test_repro/grid_eval/`

执行中发现并修复一个 P1 级 CLI 问题：`evaluate_quantized_scrn_grid.py` 原先默认 `--cuda-device-index=1`，导致 `--device cpu` 仍传入 CUDA index 并失败。已将默认值改为 `None`，并新增单元测试 `test_parser_allows_cpu_without_cuda_device_index`。

收尾验证：

- `MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B -m unittest tests.test_brecq_evaluate_quantized_scrn_grid`：通过，7 个测试。
- `MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B -m unittest discover -s tests -p "test_*.py"`：阶段 11H 通过，102 个测试；阶段 11K 新增论文表格验证测试后通过，104 个测试；阶段 12B-2A 新增最终图脚本独立化回归测试后通过，105 个测试；阶段 13A 新增论文图表闭合验证测试后通过，108 个测试。

| 命令 | 结果 |
| --- | --- |
| `MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B -m scrn_brecq.cli.evaluate_quantized_scrn_grid --checkpoint bundles/scrn_brecq_repro_full/checkpoints/quantized/w4a32-single/final.pth --pre-recon-checkpoint bundles/scrn_brecq_repro_full/checkpoints/quantized/w4a32-single/pre_recon.pth --eval-dataset-dir bundles/scrn_brecq_repro_full/data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478 --testset-id paper5_energy_filtered_perpatch_absmax_478 --num-eval-samples 2 --snr-settings 1.0 --missing-rates 0.18 --batch-size 2 --seed 20260507 --run-root runs/repro_audit/test_repro/grid_eval --run-name w4a32_single_n2_snr1_missing018 --device cpu` | 通过 |
| `MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B -m scrn_brecq.cli.evaluate_quantized_scrn_grid --checkpoint bundles/scrn_brecq_repro_full/checkpoints/quantized/activation_baseline/w4a8-original/final.pth --pre-recon-checkpoint bundles/scrn_brecq_repro_full/checkpoints/quantized/activation_baseline/w4a8-original/pre_act_recon.pth --eval-dataset-dir bundles/scrn_brecq_repro_full/data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478 --testset-id paper5_energy_filtered_perpatch_absmax_478 --num-eval-samples 2 --snr-settings 1.0 --missing-rates 0.18 --batch-size 2 --seed 20260507 --run-root runs/repro_audit/test_repro/grid_eval --run-name w4a8_original_n2_snr1_missing018 --device cpu` | 通过 |
| `MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B -m scrn_brecq.cli.evaluate_quantized_scrn_grid --checkpoint bundles/scrn_brecq_repro_full/checkpoints/quantized/activation_baseline/w4a4-original/final.pth --pre-recon-checkpoint bundles/scrn_brecq_repro_full/checkpoints/quantized/activation_baseline/w4a4-original/pre_act_recon.pth --eval-dataset-dir bundles/scrn_brecq_repro_full/data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478 --testset-id paper5_energy_filtered_perpatch_absmax_478 --num-eval-samples 2 --snr-settings 1.0 --missing-rates 0.18 --batch-size 2 --seed 20260507 --run-root runs/repro_audit/test_repro/grid_eval --run-name w4a4_original_n2_snr1_missing018 --device cpu` | 通过 |

| 对象 | run_dir | sample_count | patch_count | condition_count | fp32_snr_db_mean | quant_pre_recon_snr_db_mean | quant_post_recon_snr_db_mean | quant_post_recon_ssim_mean | quant_post_minus_fp32_snr_db_mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W4A32 single | `20260610_022619_w4a32_single_n2_snr1_missing018` | 2 | 2 | 1 | 19.012517 | 18.127769 | 18.928293 | 0.977021 | -0.084224 |
| W4A8 original | `20260610_022652_w4a8_original_n2_snr1_missing018` | 2 | 2 | 1 | 19.012517 | 18.831093 | 18.849778 | 0.975999 | -0.162739 |
| W4A4 original | `20260610_022713_w4a4_original_n2_snr1_missing018` | 2 | 2 | 1 | 19.012517 | 11.831918 | 14.666599 | 0.951451 | -4.345917 |

输出边界：

- 三个输出目录均位于 `runs/repro_audit/test_repro/grid_eval/`，包含 `config.json`、`metrics.json`、`per_sample_metrics.jsonl` 和 `summary.md`。
- `git status --ignored --short runs/repro_audit/test_repro/grid_eval` 显示 `!! runs/`，确认输出受 `.gitignore` 保护。
- 本轮小样本输出不进入 GitHub，也未纳入完整包 `SHA256SUMS.txt`。
- 运行时 PyTorch 在 CPU 模式下输出 `Can't initialize NVML` 警告，但命令退出码为 0，不影响本轮 CPU 测试复现结论。

## 阶段 11G 第二批结果资产对照

本轮不重新推理，只读取 GitHub 轻量摘要和完整包 full JSONL/metrics，确认论文主表对象的结果来源闭合。

检查对象：

- `fp32`
- `w4a32`
- `w4a8-original`
- `ne007a-fixed`
- `w4a4-original`

运行方式：

- 使用一次性 Python JSON 对照脚本读取 `results_reference/metrics/main_metrics_summary.json`。
- 对照完整包中 5 个 `metrics.json` 的 `groups.overall[0]` 聚合指标。
- 统计对应 `per_sample_metrics.jsonl` 行数。
- 再读取 `results_reference/metrics/main_metrics_summary.csv`，确认 CSV 与 JSON 轻量摘要一致。

完整命令输出结论：

```text
fp32,PASS,11950,11950,11950,25,25,None,None,17.834603923155,17.834603923155008,0.964373455953,0.9643734559525579
w4a32,PASS,11950,11950,11950,25,25,16.614249799851,16.614249799851173,17.785581718901,17.785581718901433,0.964137083526,0.9641370835256929
w4a8-original,PASS,11950,11950,11950,25,25,17.372734291369,17.372734291368758,17.449507172027,17.449507172027232,0.962868417905,0.9628684179046055
ne007a-fixed,PASS,11950,11950,11950,25,25,16.046810128084,16.046810128083816,17.069269460288,17.069269460288115,0.962187948814,0.9621879488141319
w4a4-original,PASS,11950,11950,11950,25,25,11.172732549756,11.172732549755858,12.914963390392,12.914963390391554,0.939563063795,0.939563063795463
ALL_ASSET_ALIGNMENT_CHECKS_PASS
```

CSV/JSON 轻量摘要对照：

```text
json_rows 5 csv_rows 5
CSV_JSON_SUMMARY_ALIGNMENT_PASS
```

边界：

- 本轮未生成新的运行输出。
- 本轮未修改完整包大文件，未重新生成 `SHA256SUMS.txt`。
- 本轮只证明现有轻量摘要、完整包 `metrics.json` 和完整包 `per_sample_metrics.jsonl` 行数闭合，不替代后续 FP32 fixed-grid eval 或图件生成。

## 阶段 11K 论文表格质量指标验证

本轮新增并运行 `scripts/verify_paper_tables.py`，将阶段 11G 第二批人工/一次性结果资产对照固化为可重复执行的仓库脚本。

命令：

```bash
PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B \
  scripts/verify_paper_tables.py \
  --repo-root . \
  --output-json runs/repro_audit/test_repro/table_metrics/paper_table_metrics_report.json
```

输出摘要：

```text
status pass
dataset paper5_energy_filtered_perpatch_absmax_478
sample_count 11950
condition_count 25
metric_objects fp32,w4a32,w4a8-original,w4a4-original,ne007a-fixed
rows 21
statuses {'pass_paper_reported_note': 7, 'pass': 13, 'pass_rounded_note': 1}
```

带说明通过的行：

| 行 | 状态 | 原因 |
| --- | --- | --- |
| FP32 相关行 | `pass_paper_reported_note` | 论文使用 `paper_reported=0.9643`；raw fixed-grid SSIM 普通四舍五入为 `0.9644` |
| W4A4 重建后 | `pass_paper_reported_note` | 论文使用 `paper_reported=12.92`；raw SNR 普通四舍五入为 `12.91` |
| W4A4 重建变化 | `pass_rounded_note` | 论文变化量等于论文显示的重建前/后数值差分 |

测试：

```bash
PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B -m unittest tests.test_verify_paper_tables -v
```

结果：

```text
Ran 2 tests in 0.072s
OK
```

边界：

- 输出 JSON 位于 `runs/repro_audit/test_repro/table_metrics/`，受 `.gitignore` 的 `runs/` 规则保护。
- 本轮未修改完整包大文件，未重新生成 `SHA256SUMS.txt`。

## 阶段 11G 第三批 FP32 单样本测试复现

本轮使用完整包已有 FP32 `paper5` checkpoint 和默认 clean/degraded 输入，运行 `scrn_repro.cli.test_scrn`。该命令验证 FP32 单模型测试入口，不替代论文主表 fixed-grid eval。

命令：

```bash
MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 \
conda run -n test python -B -m scrn_repro.cli.test_scrn \
  --checkpoint bundles/scrn_brecq_repro_full/checkpoints/fp32/paper5/best.pth \
  --clean-path bundles/scrn_brecq_repro_full/data/intermediate/scrn_main_test/clear.npy \
  --input-path bundles/scrn_brecq_repro_full/data/intermediate/scrn_main_test/noise_and_miss.npy \
  --run-root runs/repro_audit/test_repro/fp32_single \
  --run-name fp32_paper5_default_sample_cpu \
  --device cpu
```

命令输出摘要：

```text
before_snr=3.9693 after_snr=13.8807 before_ssim=0.6053 after_ssim=0.9324 seconds=0.1079
```

输出目录：

```text
runs/repro_audit/test_repro/fp32_single/20260610_024936_fp32_paper5_default_sample_cpu/
```

| 指标 | 数值 |
| --- | --- |
| `before_snr_db` | 3.969324 |
| `after_snr_db` | 13.880677 |
| `before_ssim` | 0.605276 |
| `after_ssim` | 0.932394 |
| `inference_seconds` | 0.107889 |

输出边界：

- 输出目录包含 `config.json`、`metrics.json`、`prediction.npy` 和 `summary.md`。
- `git status --ignored --short runs/repro_audit/test_repro/fp32_single` 显示 `!! runs/`，确认输出受 `.gitignore` 保护。
- 本轮输出不进入 GitHub，也未纳入完整包 `SHA256SUMS.txt`。

## 阶段 11G 第四批 selected-patch 图件最小复现

本轮使用 ignored 软链接模拟正式完整包根目录模式，使图件脚本可直接读取 `checkpoints/...`、`data/full/...` 和 `results_reference/full_jsonl/...`。软链接和生成图件均受 `.gitignore` 保护，不进入 GitHub。

本轮统一输入：

- patch：`test_000376.npy`
- condition：`condition_index=12`
- degradation：`snr_setting_db=1.0`、`missing_rate=0.18`
- device：CPU

运行命令按 figure set 分三次执行，均使用：

```bash
MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 \
conda run -n test python -B \
  paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py \
  --figure-set <w4a32|w4a8|w4a4> \
  --patch-files test_000376.npy \
  --condition-index 12 \
  --snr-setting-db 1.0 \
  --missing-rate 0.18 \
  --device cpu
```

命令输出摘要：

| figure_set | elapsed | version | combined_png |
| --- | --- | --- | --- |
| W4A32 | 15.49s | `v001` | `candidates/w4a32_selected_patches/fig_ch4_selected_patches_w4a32_v001.png` |
| W4A8 original | 3.69s | `v001` | `candidates/w4a8_selected_patches/fig_ch4_selected_patches_w4a8_v001.png` |
| W4A4 original | 3.70s | `v001` | `candidates/w4a4_selected_patches/fig_ch4_selected_patches_w4a4_v001.png` |

manifest 指标抽查：

| figure_set | fp32_snr_db | pre_snr_db | final_snr_db | final_ssim |
| --- | --- | --- | --- | --- |
| W4A32 | 12.241252 | 11.742296 | 12.219497 | 0.898370 |
| W4A8 original | 12.241252 | 12.205172 | 12.193595 | 0.897408 |
| W4A4 original | 12.241252 | 10.930588 | 11.524003 | 0.883540 |

PNG 文件和像素检查：

| figure_set | PNG 尺寸 | pixel std |
| --- | --- | --- |
| W4A32 | `(795, 4260, 4)` | 0.152248 |
| W4A8 original | `(765, 5040, 4)` | 0.151353 |
| W4A4 original | `(765, 5040, 4)` | 0.149834 |

输出边界：

- 每个 figure set 生成 combined PNG/PDF、single-row PNG/PDF、`manifest_v001.json` 和 `selection_summary_v001.md`。
- `git status --ignored --short paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/candidates` 显示新生成文件均为 `!!`。
- 本轮图件候选输出不进入 GitHub，也未纳入完整包 `SHA256SUMS.txt`。

## 阶段 11G 第五批 selected-patch 三样本图件复现

本轮按 `experiment_info.json` 中记录的三个手选样本运行 `make_selected_patch_visual_recovery.py --figure-set all`，生成 W4A32、W4A8 original、W4A4 original 三组 `v002` 候选图。

后续更正：本轮 W4A8 original 使用的是 shared patch 组 `test_000376.npy`、`test_000388.npy`、`test_000397.npy`，只证明脚本链路可运行，不是最终论文 W4A8 图。最终论文 W4A8 图应使用 `test_000320.npy`、`test_000344.npy`、`test_000359.npy`；后续应使用 `make_selected_patch_visual_recovery.py` 默认 `--patch-preset paper-final` 复跑。

命令：

```bash
MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 \
conda run -n test python -B \
  paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py \
  --figure-set all \
  --patch-files test_000376.npy test_000388.npy test_000397.npy \
  --condition-index 12 \
  --snr-setting-db 1.0 \
  --missing-rate 0.18 \
  --device cpu
```

命令输出摘要：

```text
generated_sets=3 elapsed=32.96s
figure_set=w4a32 version=v002 patches=test_000376.npy,test_000388.npy,test_000397.npy
figure_set=w4a8 version=v002 patches=test_000376.npy,test_000388.npy,test_000397.npy
figure_set=w4a4 version=v002 patches=test_000376.npy,test_000388.npy,test_000397.npy
```

manifest 指标抽查：

| figure_set | patch | fp32_snr_db | pre_snr_db | final_snr_db | final_ssim |
| --- | --- | --- | --- | --- | --- |
| W4A32 | `test_000376.npy` | 12.241252 | 11.742296 | 12.219497 | 0.898370 |
| W4A32 | `test_000388.npy` | 11.526221 | 11.233659 | 11.499802 | 0.910593 |
| W4A32 | `test_000397.npy` | 14.106057 | 13.685415 | 14.064210 | 0.925092 |
| W4A8 original | `test_000376.npy` | 12.241252 | 12.205172 | 12.193595 | 0.897408 |
| W4A8 original | `test_000388.npy` | 11.526221 | 11.484790 | 11.467270 | 0.910114 |
| W4A8 original | `test_000397.npy` | 14.106057 | 14.056289 | 14.038921 | 0.923360 |
| W4A4 original | `test_000376.npy` | 12.241252 | 10.930588 | 11.524003 | 0.883540 |
| W4A4 original | `test_000388.npy` | 11.526221 | 10.865309 | 11.061918 | 0.898124 |
| W4A4 original | `test_000397.npy` | 14.106057 | 11.851012 | 13.133182 | 0.907444 |

PNG 文件检查：

| figure_set | combined PNG 尺寸 | pixel std |
| --- | --- | --- |
| W4A32 | `(2160, 4260, 4)` | 0.150813 |
| W4A8 original | `(2040, 5040, 4)` | 0.149406 |
| W4A4 original | `(2040, 5040, 4)` | 0.147829 |

输出边界：

- 每个 figure set 生成 combined PNG/PDF、3 张 single-row PNG/PDF、`manifest_v002.json` 和 `selection_summary_v002.md`。
- `git status --ignored --short paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/candidates` 显示新生成 `v002` 文件均为 `!!`。
- 本轮图件候选输出不进入 GitHub，也未纳入完整包 `SHA256SUMS.txt`。

## 阶段 11H 论文最终 selected-patch 图件复现

本轮使用修正后的 `paper-final` patch preset 复跑 selected-patch 图件脚本。W4A8 original 使用最终论文对应的 `test_000320.npy`、`test_000344.npy`、`test_000359.npy`。

命令：

```bash
MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 \
conda run -n test python -B \
  paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py \
  --figure-set all \
  --patch-preset paper-final \
  --condition-index 12 \
  --snr-setting-db 1.0 \
  --missing-rate 0.18 \
  --device cpu
```

命令输出摘要：

```text
generated_sets=3 elapsed=32.52s
figure_set=w4a32 version=v003 patches=test_000376.npy,test_000388.npy,test_000397.npy
figure_set=w4a8 version=v003 patches=test_000320.npy,test_000344.npy,test_000359.npy
figure_set=w4a4 version=v003 patches=test_000376.npy,test_000388.npy,test_000397.npy
```

PNG 与最终论文图件 SHA256 对照：

| figure_set | 生成版本 | 与 `paper/figures/` 最终 PNG 是否一致 |
| --- | --- | --- |
| W4A32 | `v003` | 是 |
| W4A8 original | `v003` | 是 |
| W4A4 original | `v003` | 是 |

结论：

- 当前仓库可使用完整包资产复现三张量化 selected-patch 论文图到字节一致。
- 新生成 `v003` PNG/PDF/manifest/summary 均为 ignored 本地审计产物，不进入 GitHub，也未纳入完整包 `SHA256SUMS.txt`。

## 阶段 11I FP32 示例图件复现

本轮定位并复现最终论文 `fp32_example.png`。该图与原仓库 `scrn_repro/runs/test/20260525_151109_paper5_energy_filtered_perpatch_absmax_10750_ddp3_seed20260425_nodecay_lr1e-3_best_eval_symmetric_axes_v4/comparison.png` 的 SHA256 一致。

命令：

```bash
MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 \
conda run -n test python -B -m scrn_repro.cli.test_scrn \
  --checkpoint bundles/scrn_brecq_repro_full/checkpoints/fp32/paper5/best.pth \
  --clean-path bundles/scrn_brecq_repro_full/data/intermediate/scrn_main_test/clear.npy \
  --input-path bundles/scrn_brecq_repro_full/data/intermediate/scrn_main_test/noise_and_miss.npy \
  --run-root runs/repro_audit/test_repro/fp32_single_figure \
  --run-name fp32_paper5_default_sample_figure_cpu \
  --device cpu \
  --save-figure
```

命令输出摘要：

```text
before_snr=3.9693 after_snr=13.8807 before_ssim=0.6053 after_ssim=0.9324 seconds=0.1387
```

结果：

| 输出 | 结果 |
| --- | --- |
| `comparison.png` 大小 | 276613 |
| `comparison.png` vs `paper/figures/fp32_example.png` | SHA256 一致 |
| metrics | before SNR 3.969324，after SNR 13.880677，before SSIM 0.605276，after SSIM 0.932394 |

新生成 `comparison.png`、`prediction.npy`、metrics 和 summary 均在 ignored `runs/` 下，不进入 GitHub，也未纳入完整包 `SHA256SUMS.txt`。

## 阶段 11G 第六批 common atlas 与 full-shot 图件复现

本轮继续运行三个 common 图件脚本：clean patch atlas、shot window atlas、W4A32 full-shot recovery。输出均位于 `paper_artifacts/experiments/*/candidates/`，受 `.gitignore` 保护。

### clean patch atlas

命令：

```bash
MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 \
conda run -n test python -B \
  paper_artifacts/experiments/ch4_common_exp01_testset_clean_patch_atlas/scripts/make_testset_clean_atlas.py
```

结果：

```text
atlas_version=v001 samples=478 pages=10
```

| 检查 | 数值 |
| --- | --- |
| sample_count | 478 |
| page_count | 10 |
| png_pages | 10 |
| page 001 pixel std | 0.154034 |
| page 010 pixel std | 0.172252 |

### shot window atlas

命令：

```bash
MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 \
conda run -n test python -B \
  paper_artifacts/experiments/ch4_common_exp02_shot_window_visualization/scripts/make_shot_window_atlas.py
```

结果：

```text
atlas_version=v001 source=Shots0001 shots=3,4,5,6,7 windows=175 pages=8
```

| 检查 | 数值 |
| --- | --- |
| shot_indices | `3,4,5,6,7` |
| window_count | 175 |
| page_count | 8 |
| png_pages | 8 |
| page 001 pixel std | 0.124188 |
| page 008 pixel std | 0.072197 |

### W4A32 full-shot recovery

执行前发现并修复 `TR-P1-002`：`make_full_shot_recovery.py` 在 `--device cpu` 下仍传默认 CUDA index，导致命令失败。已新增 `cuda_device_index_for_eval()`，并新增 `tests/test_paper_artifact_full_shot_recovery.py`。

正式命令：

```bash
MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 \
conda run -n test python -B \
  paper_artifacts/experiments/ch4_common_exp03_shots0001_full_shot_recovery/scripts/make_full_shot_recovery.py \
  --device cpu
```

结果：

```text
figure_set=w4a32 version=v001 source=Shots0001 shot_index=3 patches=432 tiny_scale=255 elapsed=158.80s
```

metrics 抽查：

| panel | snr_db | ssim |
| --- | --- | --- |
| degraded | 5.641513 | 0.999397 |
| fp32 | 1.899893 | 0.985890 |
| w4a32_pre | -0.796735 | 0.974306 |
| w4a32_final | 2.995478 | 0.989142 |

PNG 检查：

| PNG | 尺寸 | pixel std |
| --- | --- | --- |
| full-shot combined | `(1245, 5400, 4)` | 0.066969 |

输出边界：

- clean atlas、shot window atlas、full-shot recovery 的 PNG/PDF/manifest/metrics/CSV/summary 均为 ignored 本地审计产物。
- 新增 raw SEG-Y 软链接 `data/raw_segy/shots0001_0200.segy` 为 ignored，不进入 GitHub。
- 本轮未修改完整包大文件，也未重新生成 `SHA256SUMS.txt`。
