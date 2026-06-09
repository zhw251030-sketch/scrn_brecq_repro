# 阶段 11G 第五批 selected-patch 三样本图件复现验收

日期：2026-06-10

## 阶段定位

本阶段在第四批单 patch 图件最小复现通过后，继续按 `experiment_info.json` 中的计划样本，生成 selected-patch 三样本候选图。

本阶段不训练、不量化、不重建，不运行其他图件脚本，不把新生成 PNG/PDF/manifest 纳入 GitHub 或完整包。

## 后续更正

2026-06-10 复核最终论文图件后确认：本阶段 W4A8 original 使用的 `test_000376.npy`、`test_000388.npy`、`test_000397.npy` 只证明 shared patch 图件链路可运行，不是最终论文 W4A8 图所采用的 patch 组。

最终论文 selected-patch 图件应使用：

| figure_set | 最终论文 patch |
| --- | --- |
| W4A32 | `test_000376.npy`、`test_000388.npy`、`test_000397.npy` |
| W4A8 original | `test_000320.npy`、`test_000344.npy`、`test_000359.npy` |
| W4A4 original | `test_000376.npy`、`test_000388.npy`、`test_000397.npy` |

`make_selected_patch_visual_recovery.py` 已补充默认 `--patch-preset paper-final`，后续应按该 preset 复跑，才能作为最终论文量化图复现证据。

## 输入范围

本轮使用 `ch4_common_exp04_selected_patch_visual_recovery/experiment_info.json` 中记录的三个手选样本：

| patch | zero-based index | source |
| --- | --- | --- |
| `test_000376.npy` | 375 | `Shots0001` |
| `test_000388.npy` | 387 | `Shots0001` |
| `test_000397.npy` | 396 | `Shots0001` |

统一退化条件：

- `condition_index=12`
- `snr_setting_db=1.0`
- `missing_rate=0.18`
- `seed=20260507`
- device：CPU

## 运行命令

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

命令输出：

```text
generated_sets=3 elapsed=32.96s
figure_set=w4a32 version=v002 patches=test_000376.npy,test_000388.npy,test_000397.npy
figure_set=w4a8 version=v002 patches=test_000376.npy,test_000388.npy,test_000397.npy
figure_set=w4a4 version=v002 patches=test_000376.npy,test_000388.npy,test_000397.npy
```

## 输出结果

每个 figure set 均生成：

- combined PNG
- combined PDF
- 3 张 single-row PNG
- 3 张 single-row PDF
- `manifest_v002.json`
- `selection_summary_v002.md`

输出目录：

| figure_set | 输出目录 |
| --- | --- |
| W4A32 | `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/candidates/w4a32_selected_patches/` |
| W4A8 original | `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/candidates/w4a8_selected_patches/` |
| W4A4 original | `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/candidates/w4a4_selected_patches/` |

`git status --ignored --short paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/candidates` 显示新生成 `v002` 文件均为 `!!`，确认不进入 GitHub。

## manifest 指标抽查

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

## PNG 检查

| figure_set | combined PNG 尺寸 | pixel std |
| --- | --- | --- |
| W4A32 | `(2160, 4260, 4)` | 0.150813 |
| W4A8 original | `(2040, 5040, 4)` | 0.149406 |
| W4A4 original | `(2040, 5040, 4)` | 0.147829 |

三张 combined PNG 均不是空白图。

## 边界

- 本阶段只覆盖 selected-patch 图件脚本的三样本候选图，不等同于全部论文图件复现。
- 新生成 PNG/PDF/manifest/summary 不进入 GitHub，也未纳入完整包 `SHA256SUMS.txt`。
- 本阶段仍使用本地 ignored 软链接模拟完整包根目录模式；正式完整包根目录模式不需要额外软链接。
- W4A8/W4A4 仍使用 original 主实验对象，不使用 NE009 `w4a8-fixed` 或 `w4a4-fixed`。

## 结论

阶段 11G 第五批 selected-patch 三样本图件复现已完成。新仓库可使用完整包资产生成 W4A32、W4A8 original、W4A4 original 三类 selected-patch 三样本候选图，并能输出对应 manifest 与 single-row 图件。

下一步应继续检查其他论文图件脚本，例如 clean patch atlas、shot/window atlas 或 full-shot recovery，或处理 FP32 fixed-grid eval。
