# 阶段 11G-L3 第一批测试复现小样本 fixed-grid eval 验收

日期：2026-06-10

## 阶段定位

本阶段执行 `docs/repro_audit/TEST_REPRO_COMMAND_PLAN.md` 中的第一批测试复现命令，只验证“使用完整包已有模型和 test 数据进行量化模型测试”的链路。

本阶段不训练 FP32 SCRN，不重新量化 W4A32/W4A8/W4A4，不做激活重建，不运行全量 fixed-grid eval，也不生成论文图件。

## 已完成内容

- 使用 `test` 环境和 CPU 运行三个小样本 fixed-grid eval。
- 评估对象为 W4A32 single、W4A8 original、W4A4 original。
- 每个对象使用 2 个 test patch、1 个退化条件：`snr=1.0`、`missing_rate=0.18`。
- 输出目录统一为 `runs/repro_audit/test_repro/grid_eval/`。
- 确认输出目录被 `.gitignore` 的 `runs/` 规则忽略。
- 修复 `evaluate_quantized_scrn_grid.py` 的 CPU 参数默认值问题，并新增单元测试覆盖。

## 运行结果

| 对象 | run_dir | sample_count | condition_count | quant_post_recon_snr_db_mean | quant_post_recon_ssim_mean | 结论 |
| --- | --- | --- | --- | --- | --- | --- |
| W4A32 single | `20260610_022619_w4a32_single_n2_snr1_missing018` | 2 | 1 | 18.928293 | 0.977021 | 通过 |
| W4A8 original | `20260610_022652_w4a8_original_n2_snr1_missing018` | 2 | 1 | 18.849778 | 0.975999 | 通过 |
| W4A4 original | `20260610_022713_w4a4_original_n2_snr1_missing018` | 2 | 1 | 14.666599 | 0.951451 | 通过 |

每个输出目录均包含：

- `config.json`
- `metrics.json`
- `per_sample_metrics.jsonl`
- `summary.md`

## 修复的问题

编号：`TR-P1-001`

问题：`evaluate_quantized_scrn_grid.py` 原先默认 `--cuda-device-index=1`，导致 `--device cpu` 运行仍向设备选择逻辑传入 CUDA index，从而阻塞 CPU 小样本测试复现。

修复：

- `scrn_brecq/cli/evaluate_quantized_scrn_grid.py`：将 `--cuda-device-index` 默认值改为 `None`。
- `tests/test_brecq_evaluate_quantized_scrn_grid.py`：新增 `test_parser_allows_cpu_without_cuda_device_index`。

## 边界

- 本阶段结果只是小样本测试复现，不替代论文主表的完整 478 样本 fixed-grid eval。
- 本阶段输出不进入 GitHub，也未纳入完整包 `SHA256SUMS.txt`。
- 运行时 PyTorch 输出 `Can't initialize NVML` 警告；三条命令退出码均为 0，不影响 CPU 测试复现结论。
- FP32 单样本测试复现已在后续第三批完成；当前 `evaluate_scrn_multi.py` 的 preset 路径固定，FP32 fixed-grid eval 后续需要补显式参数或仅做结果资产对照。
- 图件脚本仍未生成候选图；执行前需要确认完整包根目录模式、staging 或 ignored 资产挂载方案。

## 结论

阶段 11G-L3 第一批测试复现已完成。三个论文主线量化对象在新仓库中均可使用完整包 checkpoint 和 test 数据完成小样本 fixed-grid eval。

阶段 11G 第二批结果资产对照和第三批 FP32 单样本测试复现已在后续完成。当前下一步应进入图件脚本 staging/根目录模式验证，或继续处理 FP32 fixed-grid eval。
