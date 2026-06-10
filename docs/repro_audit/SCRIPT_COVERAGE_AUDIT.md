# 脚本覆盖审计报告

日期：2026-06-10

## 结论

阶段 11 脚本覆盖审计已完成 L0 到 L2，并补充完成 L4 最小 checkpoint verification、L3 第一批小样本 fixed-grid eval、阶段 11G 第二批结果资产对照、第三批 FP32 单样本测试复现、第四批 selected-patch 图件最小复现、第五批 selected-patch 三样本图件复现、第六批 common atlas/full-shot 图件复现和阶段 11K 论文表格质量指标验证：

- L0：脚本、配置、README/报告命令清单已核对。
- L1：包导入、核心 CLI、辅助 CLI 和图件脚本 `--help` 已通过。
- L2：配置和图件元信息的关键输入路径已闭合到 GitHub 仓库或完整包。
- L4：W4A32 single final、W4A8 original final、W4A4 original final 三个论文主线 checkpoint 的 CPU 最小 verification 已通过。
- L3：W4A32 single、W4A8 original、W4A4 original 三个论文主线量化对象的小样本 fixed-grid eval 已通过。
- 结果资产对照：`main_metrics_summary.json` / `.csv` 与完整包 full metrics/JSONL 对照通过。
- 论文表格验证：`scripts/verify_paper_tables.py` 已验证 21 行论文质量指标表格、5 个完整包 metrics 和 5 个 JSONL 行数。
- 论文图表闭合验证：`scripts/verify_paper_reproduction.py` 已统一调用表格验证，并校验四张最终实验图在完整包最终图、`paper/figures/` 参考图和本地生成输出中的 SHA256 一致。
- FP32 单样本测试：`scrn_repro.cli.test_scrn --save-figure` 使用完整包 FP32 checkpoint 和默认样本通过 CPU 实跑，生成 `comparison.png` 与最终论文 `fp32_example.png` 的 SHA256 一致。
- selected-patch 图件：`make_selected_patch_visual_recovery.py` 已补充 `paper-final` patch preset，并已使用完整包资产生成 W4A32、W4A8 original、W4A4 original 三张最终论文量化图；新生成 PNG 与 `paper/figures/` 最终 PNG 的 SHA256 一致。
- common 图件：`make_testset_clean_atlas.py`、`make_shot_window_atlas.py` 和 `make_full_shot_recovery.py` 使用完整包资产生成测试集图册、shot/window 图册和 W4A32 full-shot 候选图；这些结果只作为样本选择或诊断辅助，不作为最终论文图复现完成证据。

复现口径：

- 表格结果以完整 test set 固定退化协议为准，即 478 个 test patch 乘以 25 个退化条件，共 11950 条样本条件组合。阶段 11G 的 2 样本、1 条件 fixed-grid eval 只证明脚本链路可用，不替代论文表格结果。
- 图件结果以最终论文指定对象为准。最终量化图采用 selected-patch 口径：W4A32/W4A4 使用 `test_000376.npy`、`test_000388.npy`、`test_000397.npy`；W4A8 使用 `test_000320.npy`、`test_000344.npy`、`test_000359.npy`。clean atlas、shot window atlas 和 W4A32 full-shot 候选图已证明辅助脚本可运行，但不属于最终论文图清单。
- 阶段 12B-2D 后，当前公开图件主入口只展示 `ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py`。历史专用图件脚本和 common 辅助图件脚本的 `--help`/实跑结果保留为历史审计记录，不再作为当前公开复现入口。

本轮未执行 L5，也未执行 FP32 fixed-grid eval 或完整图件复现：

- 未做完整训练、量化或全量 fixed-grid eval。
- 未运行 FP32 fixed-grid eval。
- W4A32 专用视觉脚本和 W4A8/W4A4 activation 专用视觉脚本仍只做 `--help`，尚未生成候选图。

原因：L5 属于高成本完整复现；FP32 fixed-grid eval 仍存在路径/参数前置条件；专用视觉脚本需后续逐项确认输入资产、耗时和输出边界。

## 执行摘要

| 项目 | 结果 |
| --- | --- |
| 包导入检查 | 通过，`import scrn_repro, scrn_brecq` 成功 |
| SCRN CLI `--help` | 4 个通过 |
| BRECQ CLI `--help` | 12 个通过 |
| 图件脚本 `--help` | 历史 6 个通过；当前公开主入口 1 个 |
| JSON 配置/元信息文件 | 22 个 |
| 关键输入路径检查 | 56 个，缺失 0 个 |
| 本机绝对路径命中 | 0 |
| 旧包名依赖命中 | 0 |
| 完整包 checkpoint `.pth` | 30 个 |
| 完整包 packed `.bin` | 6 个 |
| 完整包 `metrics.json` + `per_sample_metrics.jsonl` | 28 个 |
| 完整包 verification JSON | 15 个 |
| L4 最小 checkpoint verification | 3 个 checkpoint，全部通过 |
| L3 第一批小样本 fixed-grid eval | 3 个量化对象，全部通过 |
| 结果资产对照 | 5 个主表对象，全部通过 |
| 论文表格质量指标验证 | 21 行表格指标通过；5 个完整包 metrics/JSONL 行数通过 |
| 论文图表闭合验证 | 21 行表格指标和 4 张最终实验图 SHA256 通过 |
| FP32 单样本测试复现 | 1 个 FP32 checkpoint，默认样本通过 |
| selected-patch 图件复现 | 3 个 figure set 已按 `paper-final` 复跑，生成 PNG 与最终论文 PNG 的 SHA256 一致 |
| common atlas/full-shot 图件复现 | 3 个辅助脚本通过；不作为最终论文图完成证据 |

## L0 脚本和配置清单

### SCRN 脚本

| 脚本 | 分类 | 作用 | 状态 |
| --- | --- | --- | --- |
| `scrn_repro/cli/prepare_patches.py` | 数据准备辅助 | 从 SEG-Y 准备基础 SCRN patch | L1 通过，辅助入口 |
| `scrn_repro/cli/train_scrn.py` | FP32 训练 | 训练 FP32 SCRN checkpoint | L1 通过，长时间训练未运行 |
| `scrn_repro/cli/evaluate_scrn_multi.py` | FP32 测试 | 多 checkpoint/测试集评估 | L1 通过，实跑未运行 |
| `scrn_repro/cli/test_scrn.py` | FP32 单模型测试 | 单 checkpoint 测试 | L1 通过；阶段 11G 第三批已完成默认样本 CPU 实跑 |

### BRECQ 脚本

| 脚本 | 分类 | 作用 | 状态 |
| --- | --- | --- | --- |
| `scrn_brecq/cli/prepare_scrn_paper_datasets.py` | 数据准备 | 生成论文主线数据集 | L1 通过 |
| `scrn_brecq/cli/prepare_per_patch_normalized_datasets.py` | 数据准备 | 生成 per-patch absmax 数据集 | L1 通过 |
| `scrn_brecq/cli/quantize_scrn.py` | 权重量化 | 生成 W4A32 pre/weight/final checkpoint | L1 通过，长时间量化未运行 |
| `scrn_brecq/cli/activation_only_quantize_scrn.py` | 激活量化 | 生成 W4A8/W4A4/NE006/NE007/NE009 激活量化 checkpoint | L1 通过，长时间量化未运行 |
| `scrn_brecq/cli/evaluate_quantized_scrn_grid.py` | 主评估 | 生成固定网格主表 metrics 和完整 JSONL | L1 通过；L3 已对 3 个主线量化对象做 2 样本、1 条件小样本实跑 |
| `scrn_brecq/cli/verify_quantized_scrn.py` | checkpoint 验证 | 检查量化 checkpoint 可加载和前向一致性 | L1 通过；L4 已对 3 个主线 checkpoint 实跑通过 |
| `scrn_brecq/cli/evaluate_quantized_scrn.py` | 辅助评估 | 单 checkpoint 默认样本评估 | L1 通过，辅助入口 |
| `scrn_brecq/cli/evaluate_quantized_scrn_multi.py` | 辅助评估 | 多样本量化评估 | L1 通过，辅助入口 |
| `scrn_brecq/cli/visualize_quantized_scrn_grid.py` | 可视化辅助 | 量化模型固定网格可视化 | L1 通过 |
| `scrn_brecq/cli/materialize_ne008h_activation_selectors.py` | selector 配置 | 从 NE008H selector 生成 NE009 configs | L1 通过 |
| `scrn_brecq/cli/estimate_deployment_memory.py` | 资源估计 | 生成 theoretical ideal_packed protocol-v1 估计 | L1 通过 |
| `scrn_brecq/cli/profile_quantized_scrn_memory.py` | 资源 profiling | PyTorch fake-quant memory profiling | L1 通过，辅助诊断 |

### packed 模块

| 模块 | 分类 | 作用 | 状态 |
| --- | --- | --- | --- |
| `scrn_brecq/utils/packed_export.py` | packed 导出 | 导出 `weights.bin`、`aux_fp32.bin`、`manifest.json`、`summary.json` | 模块存在；无独立 CLI |
| `scrn_brecq/utils/packed_deployment.py` | packed 恢复 | 从 packed 目录恢复部署权重 | 模块存在；无独立 CLI |

### 图件脚本

| 脚本 | 对应图件/任务 | 状态 |
| --- | --- | --- |
| `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py` | 指定 patch 视觉恢复 | 当前公开图件主入口；L1 通过；阶段 11G 第四批已完成 W4A32/W4A8/W4A4 单 patch CPU 实跑，第五批已完成三样本 CPU 实跑 |
| `paper_artifacts/experiments/ch4_2_exp01_w4a32_visual_recovery/scripts/make_w4a32_visual_recovery.py` | W4A32 历史候选视觉恢复 | 历史 L1 通过；阶段 12B-2D 后不作为当前公开入口 |
| `paper_artifacts/experiments/ch4_3_exp01_w4a8_visual_recovery/scripts/make_activation_visual_recovery.py` | W4A8/W4A4 历史候选激活量化视觉恢复 | 历史 L1 通过；阶段 12B-2D 后不作为当前公开入口 |
| `paper_artifacts/experiments/ch4_common_exp01_testset_clean_patch_atlas/scripts/make_testset_clean_atlas.py` | 测试集 clean patch atlas | 历史 L1 通过；阶段 11G 第六批已完成 478 样本、10 页图册 CPU 实跑；阶段 12B-2D 后不作为当前公开入口 |
| `paper_artifacts/experiments/ch4_common_exp02_shot_window_visualization/scripts/make_shot_window_atlas.py` | shot/window atlas | 历史 L1 通过；阶段 11G 第六批已完成 Shots0001 五炮、175 个窗口、8 页图册 CPU 实跑；阶段 12B-2D 后不作为当前公开入口 |
| `paper_artifacts/experiments/ch4_common_exp03_shots0001_full_shot_recovery/scripts/make_full_shot_recovery.py` | 整炮恢复图 | 历史 L1 通过；阶段 11G 第六批已完成 W4A32 full-shot CPU 实跑；阶段 12B-2D 后不作为当前公开入口 |

### 仓库级辅助脚本

| 脚本 | 任务 | 状态 |
| --- | --- | --- |
| `scripts/verify_paper_tables.py` | 论文固定退化质量表验证 | 阶段 11K 已完成 CLI 实跑和 2 个单元测试 |

## 配置覆盖

| 配置类别 | 文件数量 | 状态 |
| --- | --- | --- |
| `configs/default_quant_config.json` | 1 | L2 通过 |
| `configs/activation_quantization/baseline/*.json` | 2 | W4A8/W4A4 original 主实验配置，L2 通过 |
| `configs/activation_quantization/ne009/*.json` | 12 | NE009 fixed/budget 配置与 selector manifest，L2 通过 |
| `paper_artifacts/experiments/*/experiment_info.json` | 7 | 图件元信息，L2 通过 |

## 论文任务覆盖矩阵

| paper_item | script | config | input_assets | output_assets | verification_level | status | notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 原始 SEG-Y 到论文数据集 | `scrn_brecq/cli/prepare_scrn_paper_datasets.py` | 命令参数 | 完整包 `data/raw_segy/` | train/cali/test clean patch 数据 | L2 | 通过 | 已有完整包数据；未重新生成 |
| per-patch absmax 数据集 | `scrn_brecq/cli/prepare_per_patch_normalized_datasets.py` | 命令参数 | paper5 数据集 | per-patch normalized train/cali/test 数据 | L2 | 通过 | 完整包已有 10750/1024/478 |
| FP32 SCRN 训练 | `scrn_repro/cli/train_scrn.py` | 命令参数 | train 数据集 | `checkpoints/fp32/paper5/best.pth` | L2 | 通过 | 全量训练未运行 |
| FP32 SCRN 测试 | `scrn_repro/cli/test_scrn.py`、`scrn_repro/cli/evaluate_scrn_multi.py` | 命令参数 | FP32 checkpoint、test 数据 | FP32 metrics/figures | L3 单样本图件 | 部分通过 | `test_scrn --save-figure` 已复现最终 `fp32_example.png` 到 SHA256 一致；`evaluate_scrn_multi.py` fixed-grid eval 仍未运行 |
| W4A32 权重量化 | `scrn_brecq/cli/quantize_scrn.py` | `configs/default_quant_config.json` | FP32 checkpoint、cali 数据、默认评估样本 | W4A32 pre/weight/final checkpoint | L2 | 通过 | 长时间量化未运行；完整包已有单卡主 run |
| W4A32 固定网格评估 | `scrn_brecq/cli/evaluate_quantized_scrn_grid.py` | 命令参数 | W4A32 checkpoint、test 数据 | metrics、per-sample JSONL | L3 | 通过 | 完整包已有 full JSONL；本轮完成 2 样本、1 条件小样本实跑 |
| W4A8 original 激活量化 | `scrn_brecq/cli/activation_only_quantize_scrn.py` | `configs/activation_quantization/baseline/w4a8-original.json` | W4A32 input checkpoint、cali 数据 | W4A8 original pre/final checkpoint | L2 | 通过 | 明确不使用 `w4a8-fixed` 作为论文主实验 |
| W4A4 original 激活量化 | `scrn_brecq/cli/activation_only_quantize_scrn.py` | `configs/activation_quantization/baseline/w4a4-original.json` | W4A32 input checkpoint、cali 数据 | W4A4 original pre/final checkpoint | L2 | 通过 | 明确不使用 `w4a4-fixed` 作为论文主实验 |
| W4A8/W4A4 固定网格评估 | `scrn_brecq/cli/evaluate_quantized_scrn_grid.py` | 命令参数 | original checkpoint、test 数据 | metrics、per-sample JSONL | L3 | 通过 | 完整包已有 full JSONL；本轮完成 W4A8 original 与 W4A4 original 2 样本、1 条件小样本实跑 |
| NE006r A4-G4 低显存参考 | `scrn_brecq/cli/activation_only_quantize_scrn.py` | 完整包 `quant_config.json` | W4A32 input checkpoint、cali 数据 | NE006r pre/final checkpoint | L2 | 可复现链路闭合，但需确认 | GitHub `configs/` 下无单独 NE006r original 配置；完整包已保留 `quant_config.json` |
| NE007a/b/c 人工 mixed precision | `scrn_brecq/cli/activation_only_quantize_scrn.py` | 完整包 `quant_config.json` | W4A32 input checkpoint、cali 数据 | NE007a/b/c pre/final checkpoint | L2 | 可复现链路闭合，但需确认 | GitHub `configs/` 下无单独 NE007 original 配置；完整包已保留 `quant_config.json` |
| NE009 selector/search realization | `scrn_brecq/cli/materialize_ne008h_activation_selectors.py`、`scrn_brecq/cli/activation_only_quantize_scrn.py` | `configs/activation_quantization/ne009/*.json` | NE008H selector、W4A32 checkpoint、cali 数据 | fixed/budget realization checkpoint | L2 | 通过 | `w4a8-fixed`/`w4a4-fixed` 只作为 NE009 参考 |
| checkpoint verification | `scrn_brecq/cli/verify_quantized_scrn.py` | 命令参数 | 已有 checkpoint、默认评估样本 | verification JSON | L4 | 通过 | W4A32 single final、W4A8 original final、W4A4 original final 已做 CPU 最小 verification |
| packed 部署格式 | `scrn_brecq/utils/packed_export.py`、`scrn_brecq/utils/packed_deployment.py` | 模块调用 | W4A32/W4A8/W4A4 checkpoint 或 packed 目录 | packed 四件套 | L0 | 非主线辅助 | 完整包已有 packed 资产；当前无独立 packed CLI |
| W4A32 图件 | `make_selected_patch_visual_recovery.py` | `experiment_info.json` | W4A32 checkpoint、FP32 checkpoint、test 数据、JSONL | 候选图/最终图 | L3 paper-final 三样本 | 通过 | `paper-final` 复跑 PNG 与最终论文 PNG 的 SHA256 一致；历史专用 W4A32 脚本不再作为当前入口 |
| W4A8/W4A4 图件 | `make_selected_patch_visual_recovery.py` | `experiment_info.json` | original checkpoint、test 数据、JSONL | 候选图/最终图 | L3 paper-final 三样本 | 通过 | W4A8 使用最终论文 patch 组 `test_000320/344/359`；三张量化图已 SHA256 一致，original/fixed 口径保持分离；历史 activation 图脚本不再作为当前入口 |
| 论文图表总验证 | `scripts/verify_paper_reproduction.py` | 内置论文最终图 SHA256、`table_metric_mapping.csv` | GitHub 轻量摘要、完整包 metrics/JSONL、最终图件 | 本地验证 JSON | L3/L4 汇总 | 通过 | 统一验证表格和四张最终图；不替代训练、量化或重新生成 full JSONL |
| 测试样本和 shot 辅助图件 | atlas/full-shot 历史辅助脚本 | `experiment_info.json` 或命令参数 | 原始 SEG-Y、test 数据、checkpoint | 候选/诊断图 | L3 common 辅助 | 历史通过 | clean patch atlas、shot window atlas 和 W4A32 full-shot 已实跑；不作为最终论文图完成证据，阶段 12B-2D 后不作为当前公开入口 |

## L2 路径闭合结果

结构化 JSON 检查范围：

- `configs/default_quant_config.json`
- `configs/activation_quantization/baseline/*.json`
- `configs/activation_quantization/ne009/*.json`
- `paper_artifacts/experiments/*/experiment_info.json`

结果：

- JSON 文件：22 个。
- 关键输入路径：56 个。
- 缺失路径：0 个。
- `/home/data1` 或 `/home/hanwen`：0 个。
- `SCRN_BRECQ_app`：0 个。

文本扫描范围：

- `README.md`
- `docs/REPRODUCTION_REPORT.md`
- `docs/REPRODUCTION_FULL_REPORT.md`
- `configs/`
- `scrn_repro/`
- `scrn_brecq/`

结果：

- 公开 README、报告、配置和源码中没有本机绝对路径。
- 公开 README、报告、配置和源码中没有旧包名依赖。
- W4A8/W4A4 original 与 NE009 `fixed` realization 在 README、报告和图件元信息中保持分离。

## L4 最小 checkpoint verification

本轮只做最小 verification，不运行训练、量化、全量 fixed-grid eval 或图件生成。运行输出写入 `runs/repro_audit/script_coverage/l4_verification/`，该目录由 `.gitignore` 的 `runs/` 规则忽略，不进入 GitHub。

统一评估输入：

- clean：`bundles/scrn_brecq_repro_full/data/intermediate/scrn_main_test/clear.npy`
- degraded：`bundles/scrn_brecq_repro_full/data/intermediate/scrn_main_test/noise_and_miss.npy`

| checkpoint | device | passed | final_quant_state | weight_bit_counts | activation_bit_counts | level_offender_count | missing_activation_state_count | quant_snr_db | quant_ssim | fp32_quant_max_abs_diff |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `checkpoints/quantized/w4a32-single/final.pth` | CPU | 是 | W4A32：`weight_quant=true`，`act_quant=false` | 4bit: 50；8bit: 2 | 8bit: 52 | 0 | 0 | 13.891336 | 0.928876 | 0.011586 |
| `checkpoints/quantized/activation_baseline/w4a8-original/final.pth` | CPU | 是 | W4A8 original：`weight_quant=true`，`act_quant=true` | 4bit: 50；8bit: 2 | 8bit: 52 | 0 | 0 | 13.868962 | 0.928425 | 0.014515 |
| `checkpoints/quantized/activation_baseline/w4a4-original/final.pth` | CPU | 是 | W4A4 original：`weight_quant=true`，`act_quant=true` | 4bit: 50；8bit: 2 | 4bit: 50；8bit: 2 | 0 | 0 | 13.269950 | 0.903083 | 0.123434 |

结论：

- 三个 checkpoint 均可由新仓库 `scrn_brecq.cli.verify_quantized_scrn` 直接加载并完成前向验证。
- W4A8/W4A4 original 与 NE009 `fixed` realization 的口径继续保持分离；本轮验证的是论文主实验 original checkpoint。
- L4 输出 JSON 只作为本地运行记录，不进入 GitHub；如后续需要进入完整包，应先确认是否重新生成完整包 SHA256。

## L3 第一批小样本 fixed-grid eval

本轮使用完整包已有 checkpoint 和 test 数据做小样本测试复现，不运行训练、量化、重建或全量 fixed-grid eval。运行输出写入 `runs/repro_audit/test_repro/grid_eval/`，该目录由 `.gitignore` 的 `runs/` 规则忽略，不进入 GitHub。

统一设置：

- 环境：`test`
- 设备：CPU
- test 数据：`bundles/scrn_brecq_repro_full/data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478`
- 样本数：2
- 退化条件：`snr=1.0`、`missing_rate=0.18`
- batch size：2
- seed：20260507

| 对象 | checkpoint | pre checkpoint | run_dir | sample_count | condition_count | quant_post_recon_snr_db_mean | quant_post_recon_ssim_mean | 结论 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W4A32 single | `checkpoints/quantized/w4a32-single/final.pth` | `checkpoints/quantized/w4a32-single/pre_recon.pth` | `20260610_022619_w4a32_single_n2_snr1_missing018` | 2 | 1 | 18.928293 | 0.977021 | 测试链路通过 |
| W4A8 original | `checkpoints/quantized/activation_baseline/w4a8-original/final.pth` | `checkpoints/quantized/activation_baseline/w4a8-original/pre_act_recon.pth` | `20260610_022652_w4a8_original_n2_snr1_missing018` | 2 | 1 | 18.849778 | 0.975999 | 测试链路通过 |
| W4A4 original | `checkpoints/quantized/activation_baseline/w4a4-original/final.pth` | `checkpoints/quantized/activation_baseline/w4a4-original/pre_act_recon.pth` | `20260610_022713_w4a4_original_n2_snr1_missing018` | 2 | 1 | 14.666599 | 0.951451 | 测试链路通过 |

执行中修复的问题：

- `evaluate_quantized_scrn_grid.py` 原先默认 `--cuda-device-index=1`，导致 `--device cpu` 运行仍传入 CUDA index 并失败。
- 修复为默认 `None`，并新增 `test_parser_allows_cpu_without_cuda_device_index` 覆盖该参数解析。

边界：

- 本轮输出只是审计试运行结果，不替代论文主表的完整 478 样本 fixed-grid eval。
- 三个输出目录均包含 `config.json`、`metrics.json`、`per_sample_metrics.jsonl` 和 `summary.md`，但不进入 GitHub，也未纳入完整包 `SHA256SUMS.txt`。
- 运行时 PyTorch 输出 `Can't initialize NVML` 警告；命令退出码均为 0，CPU 测试复现结论不受影响。

## 结果资产对照

本轮不重新推理，只读取 GitHub 轻量摘要和完整包 full JSONL/metrics，确认论文主表 5 个对象的结果来源闭合。

| object_id | GitHub 轻量摘要 | 完整包 metrics | JSONL 行数 | final_snr_db_mean | final_ssim_mean | 结论 |
| --- | --- | --- | --- | --- | --- | --- |
| `fp32` | `results_reference/metrics/main_metrics_summary.*` | `results_reference/full_jsonl/fp32/metrics.json` | 11950 | 17.834603923155 | 0.964373455953 | 通过 |
| `w4a32` | `results_reference/metrics/main_metrics_summary.*` | `results_reference/full_jsonl/w4a32-single/metrics.json` | 11950 | 17.785581718901 | 0.964137083526 | 通过 |
| `w4a8-original` | `results_reference/metrics/main_metrics_summary.*` | `results_reference/full_jsonl/activation_baseline/w4a8-original/metrics.json` | 11950 | 17.449507172027 | 0.962868417905 | 通过 |
| `ne007a-fixed` | `results_reference/metrics/main_metrics_summary.*` | `results_reference/full_jsonl/ne009/ne007a-fixed/metrics.json` | 11950 | 17.069269460288 | 0.962187948814 | 通过 |
| `w4a4-original` | `results_reference/metrics/main_metrics_summary.*` | `results_reference/full_jsonl/activation_baseline/w4a4-original/metrics.json` | 11950 | 12.914963390392 | 0.939563063795 | 通过 |

结论：

- GitHub JSON/CSV 轻量摘要一致。
- 轻量摘要中的 pre/final 指标与完整包 `metrics.json` 的 `groups.overall[0]` 一致。
- 每个对象的 `per_sample_metrics.jsonl` 行数均为 11950，与 478 个 test patch 乘以 25 个退化条件一致。

## FP32 单样本测试复现

本轮使用完整包已有 FP32 `paper5` checkpoint 和默认评估样本执行 `scrn_repro.cli.test_scrn`。输出写入 `runs/repro_audit/test_repro/fp32_single/`，受 `.gitignore` 的 `runs/` 规则忽略，不进入 GitHub。

| checkpoint | clean/degraded 输入 | run_dir | before_snr_db | after_snr_db | before_ssim | after_ssim | 结论 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `checkpoints/fp32/paper5/best.pth` | `data/intermediate/scrn_main_test/{clear.npy,noise_and_miss.npy}` | `20260610_041339_fp32_paper5_default_sample_figure_cpu` | 3.969324 | 13.880677 | 0.605276 | 0.932394 | FP32 示例图 `comparison.png` 与最终论文 `fp32_example.png` SHA256 一致 |

边界：

- 本轮只验证 FP32 单样本推理，不替代论文主表 full metrics。
- FP32 主表 full metrics 仍由结果资产对照确认来源闭合。
- 若后续需要 FP32 fixed-grid 小样本实跑，应先处理 `evaluate_scrn_multi.py` preset 路径与当前完整包主线路径不一致的问题。

## selected-patch 图件复现

本轮在 Git 忽略范围内建立本地软链接，将当前嵌套完整包资产挂载到图件脚本期望的根目录相对路径。第四批先运行 `make_selected_patch_visual_recovery.py` 单 patch 最小复现，第五批继续按 `experiment_info.json` 记录的三个手选样本生成 W4A32、W4A8 original、W4A4 original 三组 `v002` 候选图。

阶段 11H 已按最终论文 patch 口径复跑 `--patch-preset paper-final`，生成 `v003` 候选图，并确认三张 combined PNG 与 `paper/figures/` 中最终论文 PNG 的 SHA256 一致。

| figure_set | version | rows | selected patches | PNG 尺寸 | pixel std | 结论 |
| --- | --- | --- | --- | --- | --- | --- |
| W4A32 | `v003` | 3 | `test_000376.npy`、`test_000388.npy`、`test_000397.npy` | `(2160, 4260, 4)` | 38.457256 | 与最终论文 PNG 的 SHA256 一致 |
| W4A8 original | `v003` | 3 | `test_000320.npy`、`test_000344.npy`、`test_000359.npy` | `(2040, 5040, 4)` | 45.804683 | 与最终论文 PNG 的 SHA256 一致 |
| W4A4 original | `v003` | 3 | `test_000376.npy`、`test_000388.npy`、`test_000397.npy` | `(2040, 5040, 4)` | 37.696407 | 与最终论文 PNG 的 SHA256 一致 |

边界：

- 本轮已验证 selected-patch `paper-final` 三样本、一个退化条件的图件链路，可复现三张最终论文量化图。
- 新生成 PNG/PDF/manifest/summary 位于 `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/candidates/`，均被 `.gitignore` 忽略。
- 本轮图件候选输出未纳入完整包 `SHA256SUMS.txt`。

## common atlas 与 full-shot 图件复现

本轮继续运行三个 common 图件脚本，输出均写入 `paper_artifacts/experiments/*/candidates/`，受 `.gitignore` 保护，不进入 GitHub，也未纳入完整包 `SHA256SUMS.txt`。

| 脚本 | version | 输出摘要 | PNG 检查 | 结论 |
| --- | --- | --- | --- | --- |
| `make_testset_clean_atlas.py` | `v001` | 478 个 test patch，10 页 clean atlas | page 001 `(3784, 2640, 4)`，pixel std 0.154034；page 010 `(3784, 2640, 4)`，pixel std 0.172252 | 通过 |
| `make_shot_window_atlas.py` | `v001` | Shots0001 的 shot 3-7，175 个窗口，8 页 atlas | page 001 `(1980, 2970, 4)`，pixel std 0.124188；page 008 `(1980, 2970, 4)`，pixel std 0.072197 | 通过 |
| `make_full_shot_recovery.py` | `v001` | Shots0001 shot 3，432 个 patch，W4A32 full-shot 图 | combined PNG `(1245, 5400, 4)`，pixel std 0.066969 | 通过 |

执行中修复的问题：

- `make_full_shot_recovery.py` 原先默认 `--cuda-device-index=1`，导致 `--device cpu` 运行仍传入 CUDA index 并失败。
- 新增 `cuda_device_index_for_eval()`，非 CUDA 设备返回 `None`；新增 `tests/test_paper_artifact_full_shot_recovery.py` 覆盖 CPU/auto/CUDA 参数转发。

边界：

- full-shot `v001` 本轮只覆盖 W4A32 full-shot 候选/诊断图，不代表最终论文图复现完成，也不代表 W4A8/W4A4 专用视觉脚本已完成。
- 本轮生成的 PNG/PDF/manifest/metrics/CSV/summary 都是 ignored 本地审计产物。

## 论文表格质量指标验证

阶段 11K 新增 `scripts/verify_paper_tables.py`，用于验证论文固定退化质量指标表和主汇总表。该脚本读取 GitHub 轻量摘要和完整包 full JSONL metrics，不重新运行全量 fixed-grid eval。

命令：

```bash
PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B \
  scripts/verify_paper_tables.py \
  --repo-root . \
  --output-json runs/repro_audit/test_repro/table_metrics/paper_table_metrics_report.json
```

结果：

| 检查项 | 结果 |
| --- | --- |
| report status | `pass` |
| dataset | `paper5_energy_filtered_perpatch_absmax_478` |
| sample_count | 11950 |
| condition_count | 25 |
| metric objects | `fp32`、`w4a32`、`w4a8-original`、`w4a4-original`、`ne007a-fixed` |
| paper table rows | 21 |
| row status summary | `pass`: 13；`pass_paper_reported_note`: 7；`pass_rounded_note`: 1 |

边界：

- `pass_paper_reported_note` 和 `pass_rounded_note` 是明确记录的论文显示/报告值口径，不作为失败处理。
- 输出 JSON 位于 ignored `runs/`，不进入 GitHub，也未纳入完整包 SHA256。

## 问题与后续处理

本轮未保留未修复的 P0/P1 问题。阶段 11G-L3 第一批小样本 fixed-grid eval 发现一个 P1 级 CPU 参数问题，已修复并补充测试；阶段 11G 第六批 full-shot 图件复现又发现一个同类 P1 级 CPU 参数问题，也已修复并补充测试。

已记录两个非阻塞问题：

- `SC-P2-001`：NE006r 与 NE007a/b/c original 的精确配置目前保存在完整包 checkpoint 目录 `quant_config.json`，但 GitHub `configs/` 下没有单独公开配置。
- `SC-P3-001`：packed 导出/恢复当前是模块级工具，无独立 CLI。

详见 `docs/repro_audit/ISSUES_AND_FIXES.md`。

## 下一步

建议下一步按成本选择：

1. 决定 FP32 测试复现采用补 CLI 参数还是仅做结果资产对照。
2. 如果要进一步确认 FP32 fixed-grid eval，先为 `evaluate_scrn_multi.py` 补显式路径/样本参数，或在正式完整包根目录模式下补齐 preset 路径。
3. 如果要进一步确认图件链路，可继续运行 W4A32 专用视觉脚本和 W4A8/W4A4 activation 专用视觉脚本。
4. 表格和最终图件复现证据已闭合后，可以进入仓库瘦身整理审计。

FP32 fixed-grid eval、完整图件复现和 L5 完整复现执行前，仍需确认设备、预计耗时、输出目录和是否保留结果。
