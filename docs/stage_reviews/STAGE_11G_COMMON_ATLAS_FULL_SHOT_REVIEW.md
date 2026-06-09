# 阶段 11G 第六批 common atlas 与 full-shot 图件复现验收

日期：2026-06-10

## 阶段定位

本阶段继续推进论文相关辅助图件脚本验证，覆盖三个 common 图件脚本：

- `make_testset_clean_atlas.py`
- `make_shot_window_atlas.py`
- `make_full_shot_recovery.py`

本阶段不训练、不量化、不重建，不把新生成 PNG/PDF/manifest/metrics 纳入 GitHub 或完整包。

## 后续更正后的复现口径

2026-06-10 复核最终论文图件后确认：最终论文图清单没有采用本阶段生成的单炮/全炮 full-shot recovery 图。本阶段输出只证明 common atlas 与 full-shot 候选/诊断脚本可运行，可用于样本选择、窗口定位或辅助检查，不能作为最终论文图复现完成证据。

本阶段覆盖的对象为：

- clean patch atlas 使用完整 test set 的 478 个 clean patch。
- shot window atlas 使用脚本和元信息指定的 Shots0001、shot 3-7 与窗口协议。
- full-shot recovery 使用 Shots0001、shot index 3、condition index 12、`snr_setting_db=1.0`、`missing_rate=0.18` 和 W4A32 模型组合。

表格复现另按完整 test set 固定退化协议处理，即 478 个 test patch 乘以 25 个退化条件；本阶段不把图件输出误写为论文表格指标。

## 资产挂载

本阶段继续使用本地 ignored 软链接模拟完整包根目录模式。新增 raw SEG-Y 软链接：

```text
data/raw_segy/shots0001_0200.segy -> bundles/scrn_brecq_repro_full/data/raw_segy/shots0001_0200.segy
```

`git status --ignored --short data/raw_segy` 显示该软链接为 `!!`，不会进入 GitHub。

## clean patch atlas

命令：

```bash
MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 \
conda run -n test python -B \
  paper_artifacts/experiments/ch4_common_exp01_testset_clean_patch_atlas/scripts/make_testset_clean_atlas.py
```

输出摘要：

```text
atlas_version=v001 samples=478 pages=10
```

输出目录：

```text
paper_artifacts/experiments/ch4_common_exp01_testset_clean_patch_atlas/candidates/clean_patch_atlas/
```

生成文件：

- `atlas_clean_test478_v001.pdf`
- `atlas_clean_test478_v001_page_001.png` 至 `atlas_clean_test478_v001_page_010.png`
- `manifest_v001.json`
- `selection_index_v001.csv`

manifest 抽查：

| 字段 | 数值 |
| --- | --- |
| version | `v001` |
| sample_count | 478 |
| page_count | 10 |
| png_pages | 10 |
| samples_len | 478 |

PNG 检查：

| 页面 | PNG 尺寸 | pixel std |
| --- | --- | --- |
| page 001 | `(3784, 2640, 4)` | 0.154034 |
| page 010 | `(3784, 2640, 4)` | 0.172252 |

## shot window atlas

命令：

```bash
MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 \
conda run -n test python -B \
  paper_artifacts/experiments/ch4_common_exp02_shot_window_visualization/scripts/make_shot_window_atlas.py
```

输出摘要：

```text
atlas_version=v001 source=Shots0001 shots=3,4,5,6,7 windows=175 pages=8
```

输出目录：

```text
paper_artifacts/experiments/ch4_common_exp02_shot_window_visualization/candidates/shot_window_atlas/
```

生成文件：

- `atlas_shots0001_windows_v001.pdf`
- `atlas_shots0001_windows_v001_page_001.png` 至 `atlas_shots0001_windows_v001_page_008.png`
- `manifest_v001.json`
- `selection_index_v001.csv`

manifest 抽查：

| 字段 | 数值 |
| --- | --- |
| version | `v001` |
| source | `Shots0001` |
| shot_indices | `3,4,5,6,7` |
| window_count | 175 |
| page_count | 8 |
| png_pages | 8 |
| windows_len | 175 |

PNG 检查：

| 页面 | PNG 尺寸 | pixel std |
| --- | --- | --- |
| page 001 | `(1980, 2970, 4)` | 0.124188 |
| page 008 | `(1980, 2970, 4)` | 0.072197 |

## full-shot W4A32 recovery

执行前发现并修复一个 CPU 参数问题：

- 问题：`make_full_shot_recovery.py` 默认 `--cuda-device-index=1`，即使用 `--device cpu` 也会传给 `select_eval_device` 并失败。
- 修复：新增 `cuda_device_index_for_eval()`，非 CUDA 设备返回 `None`。
- 测试：新增 `tests/test_paper_artifact_full_shot_recovery.py`，覆盖 CPU/auto 不转发 CUDA index，CUDA 保留 index。

验证命令：

```bash
MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 \
conda run -n test python -B -m unittest tests.test_paper_artifact_full_shot_recovery
```

结果：2 个测试通过。

正式复现命令：

```bash
MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 \
conda run -n test python -B \
  paper_artifacts/experiments/ch4_common_exp03_shots0001_full_shot_recovery/scripts/make_full_shot_recovery.py \
  --device cpu
```

输出摘要：

```text
figure_set=w4a32 version=v001 source=Shots0001 shot_index=3 patches=432 tiny_scale=255 elapsed=158.80s
```

输出目录：

```text
paper_artifacts/experiments/ch4_common_exp03_shots0001_full_shot_recovery/candidates/w4a32_full_shot/
```

生成文件：

- `fig_ch4_full_shot_shots0001_w4a32_v001.png`
- `fig_ch4_full_shot_shots0001_w4a32_v001.pdf`
- `manifest_v001.json`
- `metrics_v001.json`
- `selection_summary_v001.md`

manifest 抽查：

| 字段 | 数值 |
| --- | --- |
| version | `v001` |
| figure_set | `w4a32` |
| source | `Shots0001` |
| shot_index | 3 |
| patch_count | 432 |
| tiny_scale_count | 255 |
| condition_index | 12 |
| snr_setting_db | 1.0 |
| missing_rate | 0.18 |

metrics 抽查：

| panel | snr_db | ssim |
| --- | --- | --- |
| degraded | 5.641513 | 0.999397 |
| fp32 | 1.899893 | 0.985890 |
| w4a32_pre | -0.796735 | 0.974306 |
| w4a32_final | 2.995478 | 0.989142 |

PNG 检查：

| PNG | 尺寸 | pixel std |
| --- | --- | --- |
| full-shot combined | `(1245, 5400, 4)` | 0.066969 |

## 边界

- 本阶段生成的 atlas、full-shot PNG/PDF/manifest/metrics/CSV/summary 均为 ignored 本地审计产物，不进入 GitHub。
- 本阶段未修改完整包大文件，未重新生成 `SHA256SUMS.txt`。
- full-shot CPU 参数修复属于源码修复，会进入 GitHub；生成图件不进入 GitHub。
- 一次粗 stride 探测命令曾因 `stride=512` 造成融合未覆盖像素而失败，该失败用于确认 CPU 参数已越过设备选择；正式论文协议命令使用默认 `stride=48` 并已通过。

## 结论

阶段 11G 第六批 common atlas 与 full-shot 辅助图件脚本验证已完成。新仓库可使用完整包资产生成 clean patch atlas、shot window atlas 和 W4A32 full-shot recovery 候选/诊断图，但这些输出不属于最终论文图清单。

下一步应继续检查 W4A32 专用视觉脚本和 W4A8/W4A4 activation 专用视觉脚本，或处理 FP32 fixed-grid eval。
