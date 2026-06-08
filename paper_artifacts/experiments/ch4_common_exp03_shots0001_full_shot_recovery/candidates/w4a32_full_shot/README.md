# w4a32_full_shot

本目录存放 `Shots0001 / shot_index=3` 的 W4A32 整炮滑窗恢复候选图。

默认版式：

- 一行五图：`Clean / Degraded input / FP32 / W4A32 pre / W4A32 final`
- source：`Shots0001`
- shot index：`3`
- patch size：`128 x 128`
- stride：`48 x 48`
- degradation：`snr_setting_db=1.0`，`missing_rate=0.18`
- fusion：带正下限的 Hann window 加权融合

生成的 PNG、PDF、`manifest_vXXX.json`、`metrics_vXXX.json` 和
`selection_summary_vXXX.md` 不纳入 git。
