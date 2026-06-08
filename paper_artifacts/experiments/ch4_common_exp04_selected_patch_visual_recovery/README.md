# ch4_common_exp04_selected_patch_visual_recovery

本实验用于生成用户人工挑选 patch 的论文视觉恢复候选图。

第一版固定使用以下测试集样本：

- `test_000376.npy`
- `test_000388.npy`
- `test_000397.npy`

默认生成三组图包：

- W4A32：`Clean / Degraded input / FP32 / W4A32 pre / W4A32 final`
- W4A8：`Clean / Degraded input / FP32 / W4A32 final / W4A8 pre-act / W4A8 final`
- W4A4：`Clean / Degraded input / FP32 / W4A32 final / W4A4 pre-act / W4A4 final`

每组图包包含：

- 一张三行总图。
- 三张单行图，每张对应一个 `test_XXXXX.npy`。
- 每行图使用独立色标。

默认退化条件为中等退化：`snr_setting_db=1.0`，`missing_rate=0.18`，`condition_index=12`。

生成结果按 `.gitignore` 规则保留在本地，不提交到 git；脚本、测试、README 和日志纳入 git。
