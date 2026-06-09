# 阶段 11G 第四批 selected-patch 图件最小复现验收

日期：2026-06-10

## 阶段定位

本阶段验证论文图件脚本能否使用完整包已有 checkpoint、test 数据和完整 JSONL，在新仓库中生成 selected-patch 候选图。

本阶段不训练、不量化、不重建，不把新生成 PNG/PDF/manifest 纳入 GitHub 或完整包。

## 后续更正

2026-06-10 复核最终论文图件后确认：本阶段使用 `test_000376.npy` 对 W4A8 original 的单 patch 复现只证明脚本链路可运行，不是最终论文 W4A8 图采用的 patch。最终论文 W4A8 图应使用 `test_000320.npy`、`test_000344.npy`、`test_000359.npy`。

## 资产挂载方式

图件脚本读取仓库根目录下的相对路径：

```text
checkpoints/...
data/full/...
results_reference/full_jsonl/...
```

当前本地工作区的完整包资产位于 `bundles/scrn_brecq_repro_full/`。因此本阶段在 Git 忽略范围内建立本地软链接，使脚本按正式完整包根目录模式运行：

| 链接路径 | 指向 |
| --- | --- |
| `data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478` | `bundles/scrn_brecq_repro_full/data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478` |
| `checkpoints/fp32/paper5` | `bundles/scrn_brecq_repro_full/checkpoints/fp32/paper5` |
| `checkpoints/quantized/w4a32-single` | `bundles/scrn_brecq_repro_full/checkpoints/quantized/w4a32-single` |
| `checkpoints/quantized/activation_baseline` | `bundles/scrn_brecq_repro_full/checkpoints/quantized/activation_baseline` |
| `results_reference/full_jsonl/w4a32-single` | `bundles/scrn_brecq_repro_full/results_reference/full_jsonl/w4a32-single` |
| `results_reference/full_jsonl/activation_baseline` | `bundles/scrn_brecq_repro_full/results_reference/full_jsonl/activation_baseline` |

`git status --ignored --short` 显示上述链接均为 `!!`，不会进入 GitHub。

## 运行命令

三个命令均使用：

- patch：`test_000376.npy`
- condition：`condition_index=12`
- degradation：`snr_setting_db=1.0`、`missing_rate=0.18`
- device：CPU

### W4A32

```bash
MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 \
conda run -n test python -B \
  paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py \
  --figure-set w4a32 \
  --patch-files test_000376.npy \
  --condition-index 12 \
  --snr-setting-db 1.0 \
  --missing-rate 0.18 \
  --device cpu
```

输出摘要：

```text
generated_sets=1 elapsed=15.49s
figure_set=w4a32 version=v001 patches=test_000376.npy
```

### W4A8 original

```bash
MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 \
conda run -n test python -B \
  paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py \
  --figure-set w4a8 \
  --patch-files test_000376.npy \
  --condition-index 12 \
  --snr-setting-db 1.0 \
  --missing-rate 0.18 \
  --device cpu
```

输出摘要：

```text
generated_sets=1 elapsed=3.69s
figure_set=w4a8 version=v001 patches=test_000376.npy
```

### W4A4 original

```bash
MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 \
conda run -n test python -B \
  paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py \
  --figure-set w4a4 \
  --patch-files test_000376.npy \
  --condition-index 12 \
  --snr-setting-db 1.0 \
  --missing-rate 0.18 \
  --device cpu
```

输出摘要：

```text
generated_sets=1 elapsed=3.70s
figure_set=w4a4 version=v001 patches=test_000376.npy
```

## 输出结果

每个 figure set 均生成：

- combined PNG
- combined PDF
- single-row PNG
- single-row PDF
- `manifest_v001.json`
- `selection_summary_v001.md`

输出目录：

| figure_set | 输出目录 |
| --- | --- |
| W4A32 | `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/candidates/w4a32_selected_patches/` |
| W4A8 original | `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/candidates/w4a8_selected_patches/` |
| W4A4 original | `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/candidates/w4a4_selected_patches/` |

`git status --ignored --short paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/candidates` 显示新生成 PNG/PDF/manifest/summary 均为 `!!`，确认不进入 GitHub。

## 指标抽查

| figure_set | version | patch | fp32_snr_db | pre_snr_db | final_snr_db | final_ssim |
| --- | --- | --- | --- | --- | --- | --- |
| W4A32 | `v001` | `test_000376.npy` | 12.241252 | 11.742296 | 12.219497 | 0.898370 |
| W4A8 original | `v001` | `test_000376.npy` | 12.241252 | 12.205172 | 12.193595 | 0.897408 |
| W4A4 original | `v001` | `test_000376.npy` | 12.241252 | 10.930588 | 11.524003 | 0.883540 |

PNG 文件检查：

| figure_set | PNG 尺寸 | pixel std |
| --- | --- | --- |
| W4A32 | `(795, 4260, 4)` | 0.152248 |
| W4A8 original | `(765, 5040, 4)` | 0.151353 |
| W4A4 original | `(765, 5040, 4)` | 0.149834 |

三张 combined PNG 均不是空白图。

## 边界

- 本阶段只生成 selected patch `test_000376.npy`、一个退化条件下的候选图，不等同于论文全部图件复现。
- 新生成 PNG/PDF/manifest/summary 不进入 GitHub，也未纳入完整包 `SHA256SUMS.txt`。
- 本阶段使用的是本地 ignored 软链接模拟完整包根目录模式；正式完整包解压后应直接具备这些相对路径，不需要额外软链接。
- W4A8/W4A4 仍使用 original 主实验对象，不使用 NE009 `w4a8-fixed` 或 `w4a4-fixed`。

## 结论

阶段 11G 第四批 selected-patch 图件最小复现已完成。新仓库可使用完整包资产运行图件脚本，并生成 W4A32、W4A8 original、W4A4 original 的候选 PNG/PDF 和 manifest。

下一步应决定是否扩大到完整 selected-patch 三个样本、其他图件脚本，或先整理当前图件链路命令到 README/复现报告。
