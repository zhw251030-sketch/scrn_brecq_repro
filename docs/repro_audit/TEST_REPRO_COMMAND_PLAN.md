# 阶段 11G-L3 测试复现命令计划

日期：2026-06-10

## 目标

本计划只关注“测试复现”，即使用完整包中已经保存的数据、checkpoint、完整 JSONL 和图件脚本，验证论文表格、指标和图件的测试链路是否可运行。

## 论文复现口径

本阶段所有测试复现都以论文目标为准，不能用泛化的“能跑通”替代论文结果：

- 表格复现：目标是论文主表指标，必须对应完整 test set 和固定退化协议。当前主表协议为 478 个 test patch 乘以 25 个退化条件，即 11950 条样本条件组合。阶段 11G 的 2 样本、1 条件 fixed-grid eval 只用于验证测试脚本链路，不替代论文表格复现结果；论文表格当前由完整包 full JSONL/metrics 与 GitHub 轻量摘要对照闭合。
- 图件复现：目标是最终论文中实际采用的图件，而不是任意抽样图或中间候选图。最终量化图使用 selected-patch 口径，但 W4A8 与 W4A32/W4A4 的 patch 组不同：W4A32/W4A4 使用 `test_000376.npy`、`test_000388.npy`、`test_000397.npy`；W4A8 使用 `test_000320.npy`、`test_000344.npy`、`test_000359.npy`。
- common atlas、shot/window atlas 和 full-shot recovery 可作为样本选择或诊断辅助；当前最终论文图清单没有采用单炮/全炮候选图，不能把这些脚本跑通当作最终论文图复现完成。
- 后续扩大复现时，若目标是“表”，优先补全量 fixed-grid eval 或核对 full JSONL；若目标是“图”，优先运行论文图件脚本中指定的图件对象。

阶段 11G 后续更正：此前第五批 selected-patch 三样本复现把 W4A8 也跑成了 `test_000376.npy`、`test_000388.npy`、`test_000397.npy`。该输出只能说明脚本链路可用，不等同于最终论文 W4A8 图。阶段 11H 已使用 `make_selected_patch_visual_recovery.py --patch-preset paper-final` 复跑，并确认三张量化图生成 PNG 与最终论文 PNG 的 SHA256 一致。

本阶段不做：

- 不训练 FP32 SCRN。
- 不重新运行 W4A32 权重量化。
- 不重新运行 W4A8/W4A4/NE006/NE007/NE009 激活量化或重建。
- 不运行全量 fixed-grid eval，除非用户后续单独确认。
- 不把新产生的 `.npy`、`.pth`、`.jsonl`、PNG/PDF 或运行目录加入 GitHub。

## 两种资产路径模式

### 正式完整包根目录模式

公开 README 和图件脚本默认假设完整包资产与仓库源码合并在同一个根目录下：

```text
data/full/
data/intermediate/
checkpoints/
results_reference/full_jsonl/
paper_artifacts/final_figures/
```

这种模式下，命令使用 `checkpoints/...`、`data/full/...`、`results_reference/...` 等相对路径。

### 当前本地嵌套完整包模式

当前整理工作区中，完整包资产位于：

```text
bundles/scrn_brecq_repro_full/
```

因此，量化评估 CLI 可直接使用 `bundles/scrn_brecq_repro_full/...` 路径运行。图件脚本目前读取 `experiment_info.json` 中的 `checkpoints/...`、`data/full/...`、`results_reference/...`，更适合在正式完整包根目录模式下运行；若要在当前本地嵌套模式下运行图件脚本，需先单独确认是否建立临时资产挂载或 staging 目录。

## 输出目录

所有本轮测试复现输出统一写入：

```text
runs/repro_audit/test_repro/
```

该目录受 `.gitignore` 的 `runs/` 规则保护，不进入 GitHub。若某次输出需要纳入完整包，必须先由用户确认，再重新生成完整包 `SHA256SUMS.txt`。

## 第一批：量化模型小样本 fixed-grid eval

第一批优先验证量化测试链路，因为 `evaluate_quantized_scrn_grid.py` 支持显式传入 checkpoint、pre checkpoint、test 数据和小样本参数。

执行状态：已完成。三条命令均使用 `test` 环境和 CPU 运行，输出写入 `runs/repro_audit/test_repro/grid_eval/` 并被 `.gitignore` 的 `runs/` 规则忽略。

执行中发现一个 CLI 参数问题：`evaluate_quantized_scrn_grid.py` 原先默认 `--cuda-device-index=1`，导致 `--device cpu` 运行仍向设备选择逻辑传入 CUDA index 并失败。已将默认值改为 `None`，并增加单元测试覆盖 CPU 参数解析。

统一设置：

- 环境：`test`
- 设备：先用 CPU，避免 GPU 调度影响命令可复核性。
- 样本数：2 个 test patch。
- 条件：`snr=1.0`、`missing_rate=0.18`，即 1 个固定退化条件。
- 输出：`runs/repro_audit/test_repro/grid_eval/`

### W4A32 single

```bash
MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 \
conda run -n test python -B -m scrn_brecq.cli.evaluate_quantized_scrn_grid \
  --checkpoint bundles/scrn_brecq_repro_full/checkpoints/quantized/w4a32-single/final.pth \
  --pre-recon-checkpoint bundles/scrn_brecq_repro_full/checkpoints/quantized/w4a32-single/pre_recon.pth \
  --eval-dataset-dir bundles/scrn_brecq_repro_full/data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478 \
  --testset-id paper5_energy_filtered_perpatch_absmax_478 \
  --num-eval-samples 2 \
  --snr-settings 1.0 \
  --missing-rates 0.18 \
  --batch-size 2 \
  --seed 20260507 \
  --run-root runs/repro_audit/test_repro/grid_eval \
  --run-name w4a32_single_n2_snr1_missing018 \
  --device cpu
```

预期输出：

- `metrics.json`
- `per_sample_metrics.jsonl`
- `config.json`
- `summary.md`

验收点：

- 命令退出码为 0。
- `metrics.json` 中 `sample_count=2`、`patch_count=2`、`condition_count=1`。
- 输出目录被 Git 忽略。

### W4A8 original

```bash
MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 \
conda run -n test python -B -m scrn_brecq.cli.evaluate_quantized_scrn_grid \
  --checkpoint bundles/scrn_brecq_repro_full/checkpoints/quantized/activation_baseline/w4a8-original/final.pth \
  --pre-recon-checkpoint bundles/scrn_brecq_repro_full/checkpoints/quantized/activation_baseline/w4a8-original/pre_act_recon.pth \
  --eval-dataset-dir bundles/scrn_brecq_repro_full/data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478 \
  --testset-id paper5_energy_filtered_perpatch_absmax_478 \
  --num-eval-samples 2 \
  --snr-settings 1.0 \
  --missing-rates 0.18 \
  --batch-size 2 \
  --seed 20260507 \
  --run-root runs/repro_audit/test_repro/grid_eval \
  --run-name w4a8_original_n2_snr1_missing018 \
  --device cpu
```

验收点同 W4A32。注意本命令验证的是 NE000 原始 W4A8 主实验，不是 NE009 `w4a8-fixed`。

### W4A4 original

```bash
MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 \
conda run -n test python -B -m scrn_brecq.cli.evaluate_quantized_scrn_grid \
  --checkpoint bundles/scrn_brecq_repro_full/checkpoints/quantized/activation_baseline/w4a4-original/final.pth \
  --pre-recon-checkpoint bundles/scrn_brecq_repro_full/checkpoints/quantized/activation_baseline/w4a4-original/pre_act_recon.pth \
  --eval-dataset-dir bundles/scrn_brecq_repro_full/data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478 \
  --testset-id paper5_energy_filtered_perpatch_absmax_478 \
  --num-eval-samples 2 \
  --snr-settings 1.0 \
  --missing-rates 0.18 \
  --batch-size 2 \
  --seed 20260507 \
  --run-root runs/repro_audit/test_repro/grid_eval \
  --run-name w4a4_original_n2_snr1_missing018 \
  --device cpu
```

验收点同 W4A32。注意本命令验证的是 NE000 原始 W4A4 主实验，不是 NE009 `w4a4-fixed`。

### 第一批执行结果

| 对象 | 输出目录 | sample_count | patch_count | condition_count | fp32_snr_mean | quant_post_snr_mean | quant_post_ssim_mean | post-fp32 SNR |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W4A32 single | `runs/repro_audit/test_repro/grid_eval/20260610_022619_w4a32_single_n2_snr1_missing018/` | 2 | 2 | 1 | 19.0125 | 18.9283 | 0.977021 | -0.0842 |
| W4A8 original | `runs/repro_audit/test_repro/grid_eval/20260610_022652_w4a8_original_n2_snr1_missing018/` | 2 | 2 | 1 | 19.0125 | 18.8498 | 0.975999 | -0.1627 |
| W4A4 original | `runs/repro_audit/test_repro/grid_eval/20260610_022713_w4a4_original_n2_snr1_missing018/` | 2 | 2 | 1 | 19.0125 | 14.6666 | 0.951451 | -4.3459 |

每个输出目录均包含：

- `config.json`
- `metrics.json`
- `per_sample_metrics.jsonl`
- `summary.md`

边界：

- 本轮是小样本测试复现，不是论文主表全量 fixed-grid eval。
- 新生成的 `per_sample_metrics.jsonl` 与 `metrics.json` 只作为本地审计输出，不进入 GitHub，也未纳入完整包 `SHA256SUMS.txt`。
- W4A8/W4A4 继续保持 original 主实验口径，不与 NE009 `fixed` realization 混写。

## 第二批：结果资产对照

第二批不重新推理，只读取 GitHub 轻量摘要和完整包 full JSONL/metrics，确认论文主表对象的结果来源闭合。

执行状态：已完成。实际检查对象扩展为 `main_metrics_summary.json` 中的全部 5 个主表对象：`fp32`、`w4a32`、`w4a8-original`、`ne007a-fixed`、`w4a4-original`。

建议检查对象：

| 对象 | GitHub 轻量摘要 | 完整包 metrics |
| --- | --- | --- |
| FP32 | `results_reference/metrics/main_metrics_summary.json` | `bundles/scrn_brecq_repro_full/results_reference/full_jsonl/fp32/metrics.json` |
| W4A32 | `results_reference/metrics/main_metrics_summary.json` | `bundles/scrn_brecq_repro_full/results_reference/full_jsonl/w4a32-single/metrics.json` |
| W4A8 original | `results_reference/metrics/main_metrics_summary.json` | `bundles/scrn_brecq_repro_full/results_reference/full_jsonl/activation_baseline/w4a8-original/metrics.json` |
| W4A4 original | `results_reference/metrics/main_metrics_summary.json` | `bundles/scrn_brecq_repro_full/results_reference/full_jsonl/activation_baseline/w4a4-original/metrics.json` |

后续可新增一个轻量对照脚本或直接用一次性 Python 命令读取上述 JSON，检查 `final_snr_db_mean` / `final_ssim_mean` 与轻量摘要一致。

本轮检查结果：

| 对象 | sample_count | condition_count | JSONL 行数 | final_snr_db_mean | final_ssim_mean | 结论 |
| --- | --- | --- | --- | --- | --- | --- |
| `fp32` | 11950 | 25 | 11950 | 17.834603923155 | 0.964373455953 | 通过 |
| `w4a32` | 11950 | 25 | 11950 | 17.785581718901 | 0.964137083526 | 通过 |
| `w4a8-original` | 11950 | 25 | 11950 | 17.449507172027 | 0.962868417905 | 通过 |
| `ne007a-fixed` | 11950 | 25 | 11950 | 17.069269460288 | 0.962187948814 | 通过 |
| `w4a4-original` | 11950 | 25 | 11950 | 12.914963390392 | 0.939563063795 | 通过 |

同时已确认 `main_metrics_summary.csv` 与 `main_metrics_summary.json` 的 5 行轻量摘要一致。

## 第三批：FP32 测试复现

执行状态：已完成 FP32 单样本测试复现；FP32 fixed-grid eval 尚未运行。

本轮已使用 `scrn_repro.cli.test_scrn` 验证完整包 FP32 `paper5` checkpoint 可加载，并可对默认 clean/degraded 输入生成指标和预测结果。

运行命令：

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

运行结果：

| run_dir | before_snr_db | after_snr_db | before_ssim | after_ssim | inference_seconds |
| --- | --- | --- | --- | --- | --- |
| `runs/repro_audit/test_repro/fp32_single/20260610_024936_fp32_paper5_default_sample_cpu/` | 3.969324 | 13.880677 | 0.605276 | 0.932394 | 0.107889 |

输出目录包含 `config.json`、`metrics.json`、`prediction.npy` 和 `summary.md`，并受 `.gitignore` 的 `runs/` 规则忽略。

需要注意：上述命令只验证 FP32 单样本测试链路，不替代论文主表的 fixed-grid eval。

当前 `scrn_repro.cli.evaluate_scrn_multi` 支持 `--preset fp32-two-model-two-testset-478`，但模型和数据路径由脚本内 preset 固定：

```text
checkpoints/fp32/old10750_main/best.pth
checkpoints/fp32/paper5/best.pth
data/full/scrn_quant_test_478_legacy_logic
data/full/scrn_paper5_test_478
```

完整包当前主线 FP32 资产是：

```text
bundles/scrn_brecq_repro_full/checkpoints/fp32/paper5/best.pth
bundles/scrn_brecq_repro_full/data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478
```

因此，FP32 fixed-grid eval 仍未作为当前批次直接实跑对象。后续有两种处理方式：

1. 在正式完整包根目录模式下补齐 preset 所需路径，直接运行现有 preset。
2. 修改 `evaluate_scrn_multi.py`，增加显式 `--checkpoint`、`--eval-dataset-dir`、`--num-eval-samples`、`--snr-settings`、`--missing-rates` 参数，使其和量化 grid eval 一样支持小样本测试复现。

在未做上述处理前，FP32 主表先通过完整包已有 `fp32/metrics.json` 和 GitHub 轻量摘要做结果资产对照。

## 第四批：图件脚本小范围复现

执行状态：已完成 selected-patch 单 patch 最小图件复现，并进一步完成计划中的三样本图件复现。

图件脚本使用 `experiment_info.json`，其中资产路径是完整包根目录模式下的相对路径：

```text
checkpoints/...
data/full/...
results_reference/full_jsonl/...
```

当前本地工作区的完整包资产位于 `bundles/scrn_brecq_repro_full/`，因此本轮采用第 3 种方式：在仓库根目录建立被 Git 忽略的资产软链接，模拟正式完整包根目录模式。

已建立的本地 ignored 软链接：

```text
data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478
checkpoints/fp32/paper5
checkpoints/quantized/w4a32-single
checkpoints/quantized/activation_baseline
results_reference/full_jsonl/w4a32-single
results_reference/full_jsonl/activation_baseline
```

已完成三个最小图件命令，统一使用 patch `test_000376.npy`、`condition_index=12`、`snr_setting_db=1.0`、`missing_rate=0.18` 和 CPU：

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

执行结果：

| figure_set | elapsed | version | final_snr_db | final_ssim | 结论 |
| --- | --- | --- | --- | --- | --- |
| W4A32 | 15.49s | `v001` | 12.219497 | 0.898370 | 通过 |
| W4A8 original | 3.69s | `v001` | 12.193595 | 0.897408 | 通过 |
| W4A4 original | 3.70s | `v001` | 11.524003 | 0.883540 | 通过 |

输出位于：

```text
paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/candidates/
```

每个 figure set 均生成 combined PNG/PDF、single-row PNG/PDF、`manifest_v001.json` 和 `selection_summary_v001.md`。`git status --ignored --short` 确认这些输出均为 `!!`，不进入 GitHub。

边界：

- 本轮只验证 selected patch 一个样本和一个退化条件，不替代全部论文图件复现。
- 本轮图件候选输出不进入 GitHub，也未纳入完整包 `SHA256SUMS.txt`。
- 正式完整包解压后应直接具备这些相对路径；当前软链接只是本地嵌套完整包模式下的审计辅助。

第五批已继续运行三样本完整 selected-patch 候选图命令：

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

执行结果：

| figure_set | elapsed | version | patches | 结论 |
| --- | --- | --- | --- | --- |
| W4A32 | 32.96s 内整体完成 | `v002` | `test_000376.npy,test_000388.npy,test_000397.npy` | 通过 |
| W4A8 original | 32.96s 内整体完成 | `v002` | `test_000376.npy,test_000388.npy,test_000397.npy` | 链路通过，但不是最终论文 W4A8 patch 组 |
| W4A4 original | 32.96s 内整体完成 | `v002` | `test_000376.npy,test_000388.npy,test_000397.npy` | 通过 |

每个 figure set 均生成 combined PNG/PDF、3 张 single-row PNG/PDF、`manifest_v002.json` 和 `selection_summary_v002.md`。输出均被 `.gitignore` 忽略，不进入 GitHub。阶段 11H 已使用 `paper-final` patch preset 复跑最终论文 patch 组，并确认三张量化图生成 PNG 与最终论文 PNG 的 SHA256 一致。

第六批已继续运行 common atlas 与 full-shot 图件脚本：

```bash
MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 \
conda run -n test python -B \
  paper_artifacts/experiments/ch4_common_exp01_testset_clean_patch_atlas/scripts/make_testset_clean_atlas.py

MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 \
conda run -n test python -B \
  paper_artifacts/experiments/ch4_common_exp02_shot_window_visualization/scripts/make_shot_window_atlas.py

MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 \
conda run -n test python -B \
  paper_artifacts/experiments/ch4_common_exp03_shots0001_full_shot_recovery/scripts/make_full_shot_recovery.py \
  --device cpu
```

执行结果：

| 图件脚本 | version | 输出摘要 | 结论 |
| --- | --- | --- | --- |
| clean patch atlas | `v001` | 478 个 test patch，10 页 PNG/PDF 图册 | 通过 |
| shot window atlas | `v001` | Shots0001 shot 3-7，175 个窗口，8 页 PNG/PDF 图册 | 通过 |
| W4A32 full-shot recovery | `v001` | Shots0001 shot 3，432 个 patch，combined PNG/PDF 和 metrics | 通过 |

执行中发现 `make_full_shot_recovery.py` 与第一批量化 grid eval 类似的 CPU 参数问题：默认 `--cuda-device-index=1` 会阻塞 `--device cpu`。已新增 `cuda_device_index_for_eval()`，并新增 2 个单元测试覆盖 CPU/auto 不转发 CUDA index、CUDA 保留 index。

## 建议执行顺序

1. 第一批三个量化模型小样本 fixed-grid eval 已完成。
2. 三个 `metrics.json` 已解析，并记录 `sample_count`、`patch_count`、`condition_count`、`quant_post_recon_snr_db_mean`、`quant_post_recon_ssim_mean`。
3. 第二批结果资产对照已完成，5 个主表对象的 GitHub 轻量摘要、完整包 metrics 和完整 JSONL 行数闭合。
4. 第三批 FP32 单样本测试复现已完成，`scrn_repro.cli.test_scrn` 可使用完整包 FP32 checkpoint 和默认样本生成指标。
5. 第四批 selected-patch 单 patch 最小图件复现已完成，W4A32、W4A8 original、W4A4 original 均可生成候选 PNG/PDF 和 manifest。
6. 第五批 selected-patch 三样本图件复现已完成，三个 figure set 均生成 `v002` combined 图、single-row 图和 manifest。
7. 第六批 common atlas 与 W4A32 full-shot 图件复现已完成，clean patch atlas、shot window atlas 和 full-shot recovery 均生成 `v001` 候选输出。
8. 阶段 11H 已使用 `paper-final` patch preset 复跑最终论文三张量化图，且 PNG 与最终论文图 SHA256 一致。
9. 阶段 11I 已用 `scrn_repro.cli.test_scrn --save-figure` 复跑 FP32 示例图，且 PNG 与最终论文图 SHA256 一致。
10. 阶段 11K 已用 `scripts/verify_paper_tables.py` 验证论文固定退化质量表和主汇总表的 21 行 SNR/SSIM 指标。
11. 后续可进入目录瘦身审计、发布前总审计，或单独处理 FP32 fixed-grid eval 与专用候选视觉脚本。

## 成功标准

- 第一批三个量化小样本 fixed-grid eval 命令退出码为 0，已完成。
- 第一批三个输出目录均在 `runs/repro_audit/test_repro/` 下，并被 Git 忽略，已确认。
- 第一批输出 `metrics.json` 结构完整，且 sample/patch/condition 数量符合计划，已确认。
- 第三批 FP32 单样本测试命令退出码为 0，已完成。
- 第四批三个 selected-patch 图件命令退出码为 0，已完成。
- 第五批 selected-patch 三样本图件命令退出码为 0，已完成。
- 第六批 common atlas 和 full-shot 图件命令退出码为 0，已完成。
- 图件候选输出均被 Git 忽略，已确认。
- W4A8/W4A4 original 口径不与 NE009 fixed 混写。
- FP32 fixed-grid eval、W4A32 专用视觉脚本、W4A8/W4A4 activation 专用视觉脚本和 L5 从头完整复现的现有限制被清楚记录，不伪装成已完成全量复现。
- 最终论文图件复现已按论文真实对象闭合：单炮/full-shot 不作为最终论文图，W4A8 使用不同于 W4A32/W4A4 的 selected patch 组。
- 论文主质量表复现已按完整 test set 固定退化协议闭合：5 个主对象均为 11950 条结果，21 行表格指标通过程序化验证。
- 阶段 13A 已新增 `scripts/verify_paper_reproduction.py`，可一次性检查论文主表和四张最终实验图 SHA256；该脚本用于整理验收，不重新训练、量化或生成 full JSONL。

## 需用户确认的执行点

后续扩大执行范围前，需要确认：

- 是否继续使用 `test` 环境和 CPU，或切换到指定 GPU。
- 是否继续运行 W4A32 专用视觉脚本和 W4A8/W4A4 activation 专用视觉脚本。
- 是否为 FP32 fixed-grid eval 修改 `evaluate_scrn_multi.py`，补显式路径和小样本参数。
