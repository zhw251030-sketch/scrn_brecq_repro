# 复现命令结果记录

日期：2026-06-10

## 阶段 11 脚本覆盖审计

本轮只运行导入、`--help`、路径闭合和边界检查命令；未运行训练、量化、checkpoint verification、fixed-grid eval 或图件生成。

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

## 未运行命令

以下命令类别本轮未运行：

- SCRN FP32 全量训练。
- BRECQ W4A32 权重量化。
- W4A8/W4A4/NE006/NE007/NE009 激活量化。
- checkpoint verification 实跑。
- fixed-grid eval 实跑。
- 图件生成实跑。

原因：这些属于 L3 到 L5，需要用户确认设备、预计耗时、输出目录和是否保留结果。
