# 阶段 11 L4 最小 checkpoint verification 验收

日期：2026-06-10

## 阶段定位

本阶段属于阶段 11 脚本覆盖审计的 L4 最小 checkpoint verification。目标不是重新训练、重新量化或重新跑全量 fixed-grid eval，而是确认完整包中的论文主线 checkpoint 能被新仓库脚本直接加载，并能完成一次带量化状态检查的前向验证。

## 执行范围

本轮验证三个对象：

- W4A32 single final：`bundles/scrn_brecq_repro_full/checkpoints/quantized/w4a32-single/final.pth`
- W4A8 original final：`bundles/scrn_brecq_repro_full/checkpoints/quantized/activation_baseline/w4a8-original/final.pth`
- W4A4 original final：`bundles/scrn_brecq_repro_full/checkpoints/quantized/activation_baseline/w4a4-original/final.pth`

统一评估输入：

- `bundles/scrn_brecq_repro_full/data/intermediate/scrn_main_test/clear.npy`
- `bundles/scrn_brecq_repro_full/data/intermediate/scrn_main_test/noise_and_miss.npy`

运行输出：

- `runs/repro_audit/script_coverage/l4_verification/w4a32_single_final.json`
- `runs/repro_audit/script_coverage/l4_verification/w4a8_original_final.json`
- `runs/repro_audit/script_coverage/l4_verification/w4a4_original_final.json`

上述输出位于 `runs/` 下，已确认被 `.gitignore` 忽略，不进入 GitHub。

## 验证结果

| checkpoint | device | passed | final_quant_state | activation_bit_counts | quant_snr_db | quant_ssim |
| --- | --- | --- | --- | --- | --- | --- |
| W4A32 single final | CPU | 是 | `weight_quant=true`，`act_quant=false` | 8bit: 52 | 13.891336 | 0.928876 |
| W4A8 original final | CPU | 是 | `weight_quant=true`，`act_quant=true` | 8bit: 52 | 13.868962 | 0.928425 |
| W4A4 original final | CPU | 是 | `weight_quant=true`，`act_quant=true` | 4bit: 50；8bit: 2 | 13.269950 | 0.903083 |

共同检查结果：

- `has_quant_modules=true`
- `no_level_offenders=true`
- `output_changed_after_quantization=true`
- `activation_quantizers_restored=true`
- `level_offender_count=0`
- `missing_activation_state_count=0`

## 结论

- 新仓库的 `scrn_brecq.cli.verify_quantized_scrn` 能直接验证完整包内三类主线量化 checkpoint。
- W4A32、W4A8 original、W4A4 original 的量化状态与论文口径一致。
- 本轮继续保持 W4A8/W4A4 original 与 NE009 `fixed` realization 的结果边界；没有把 `w4a8-fixed` 或 `w4a4-fixed` 当作论文原始主实验验证对象。

## 未执行内容

- 未运行 SCRN FP32 全量训练。
- 未运行 BRECQ W4A32 权重量化。
- 未运行 W4A8/W4A4/NE006/NE007/NE009 激活量化。
- 未运行 fixed-grid eval。
- 未生成图件。
- 未把本地 verification 输出 JSON 加入 GitHub 或完整包。

## 后续建议

下一步可以进入阶段 11F 环境与依赖复核，或在用户确认设备、耗时和输出边界后继续执行 L3 小样本 fixed-grid eval / 图件小范围生成。
