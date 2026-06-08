# ch4_common_exp03_shots0001_full_shot_recovery

本实验用于生成 `Shots0001` 测试炮的整炮滑窗恢复图，服务于论文第 4 章视觉结果展示。

当前默认版本先生成 W4A32 整炮恢复图：

- `Clean`
- `Degraded input`
- `FP32`
- `W4A32 pre`
- `W4A32 final`

注意：本实验不是模型直接端到端输入整炮，而是在整炮上按 `128 x 128` patch 滑窗、执行与主实验一致的
per-patch absmax 归一化和退化，再将各 patch 输出乘回局部尺度并用 Hann window 融合成整炮结果。
固定网格定量结论仍以 `478 x 25` patch-grid 指标为准。

默认输出：

- `candidates/w4a32_full_shot/fig_ch4_full_shot_shots0001_w4a32_v001.png`
- `candidates/w4a32_full_shot/fig_ch4_full_shot_shots0001_w4a32_v001.pdf`
- `candidates/w4a32_full_shot/metrics_v001.json`
- `candidates/w4a32_full_shot/manifest_v001.json`
- `candidates/w4a32_full_shot/selection_summary_v001.md`

生成结果按 `.gitignore` 规则保留在本地，不提交到 git；脚本、测试、README 和日志纳入 git。
