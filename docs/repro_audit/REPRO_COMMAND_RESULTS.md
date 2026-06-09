# 复现命令结果记录

日期：2026-06-10

## 阶段 11 脚本覆盖审计

已运行导入、`--help`、路径闭合、边界检查命令，并补充完成 L4 最小 checkpoint verification 和阶段 11G-L3 第一批小样本 fixed-grid eval；未运行训练、量化、全量 fixed-grid eval 或图件生成。

## L1 导入与帮助入口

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
| `MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B -m unittest discover -s tests -p "test_*.py"` | 阶段 11F 通过，96 个测试；阶段 11G 新增回归测试后复跑通过，97 个测试 |
| 16 个 SCRN/BRECQ CLI `--help` | 全部通过 |
| 6 个图件脚本 `--help` | 全部通过 |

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
- `MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B -m unittest discover -s tests -p "test_*.py"`：通过，97 个测试。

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
