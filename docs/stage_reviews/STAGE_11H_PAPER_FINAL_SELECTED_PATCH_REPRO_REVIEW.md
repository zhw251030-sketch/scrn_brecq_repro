# 阶段 11H 论文最终 selected-patch 图件复现验收

日期：2026-06-10

## 阶段定位

本阶段修正阶段 11G 中 selected-patch 图件的 patch 口径，并按最终论文图件目标复跑 W4A32、W4A8 original 和 W4A4 original 三张量化视觉图。

本阶段不训练、不量化、不重建，不把新生成 PNG/PDF/manifest/summary 纳入 GitHub 或完整包。

## 修正内容

最终论文量化图使用的 selected patch 不是三类图完全相同：

| figure_set | 最终论文 patch |
| --- | --- |
| W4A32 | `test_000376.npy`、`test_000388.npy`、`test_000397.npy` |
| W4A8 original | `test_000320.npy`、`test_000344.npy`、`test_000359.npy` |
| W4A4 original | `test_000376.npy`、`test_000388.npy`、`test_000397.npy` |

本阶段已修改 `make_selected_patch_visual_recovery.py`：

- 新增默认 `--patch-preset paper-final`。
- 保留 `--patch-preset shared` 兼容旧的三图共用 patch 候选链路。
- 保留 `--patch-files ...` 手工覆盖能力。
- 新增回归测试 `tests/test_paper_artifact_selected_patch_visual_recovery.py`。

## 运行命令

```bash
MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 \
conda run -n test python -B \
  paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py \
  --figure-set all \
  --patch-preset paper-final \
  --condition-index 12 \
  --snr-setting-db 1.0 \
  --missing-rate 0.18 \
  --device cpu
```

命令输出：

```text
generated_sets=3 elapsed=32.52s
figure_set=w4a32 version=v003 patches=test_000376.npy,test_000388.npy,test_000397.npy
figure_set=w4a8 version=v003 patches=test_000320.npy,test_000344.npy,test_000359.npy
figure_set=w4a4 version=v003 patches=test_000376.npy,test_000388.npy,test_000397.npy
```

## 复现结果

| figure_set | version | patches | PNG 尺寸 | pixel std |
| --- | --- | --- | --- | ---: |
| W4A32 | `v003` | `test_000376.npy`、`test_000388.npy`、`test_000397.npy` | `(2160, 4260, 4)` | 38.457256 |
| W4A8 original | `v003` | `test_000320.npy`、`test_000344.npy`、`test_000359.npy` | `(2040, 5040, 4)` | 45.804683 |
| W4A4 original | `v003` | `test_000376.npy`、`test_000388.npy`、`test_000397.npy` | `(2040, 5040, 4)` | 37.696407 |

manifest 指标抽查：

| figure_set | patch | patch_index | source | top | left | fp32_snr_db | final_snr_db | final_ssim |
| --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| W4A32 | `test_000376.npy` | 375 | Shots0001 | 672 | 960 | 12.241252 | 12.219497 | 0.898370 |
| W4A32 | `test_000388.npy` | 387 | Shots0001 | 720 | 1008 | 11.526221 | 11.499802 | 0.910593 |
| W4A32 | `test_000397.npy` | 396 | Shots0001 | 768 | 864 | 14.106057 | 14.064210 | 0.925092 |
| W4A8 original | `test_000320.npy` | 319 | Shots0001 | 768 | 912 | 13.069662 | 13.004752 | 0.917703 |
| W4A8 original | `test_000344.npy` | 343 | Shots0001 | 480 | 1056 | 12.334996 | 12.338211 | 0.867378 |
| W4A8 original | `test_000359.npy` | 358 | Shots0001 | 576 | 1056 | 11.973009 | 11.936009 | 0.873086 |
| W4A4 original | `test_000376.npy` | 375 | Shots0001 | 672 | 960 | 12.241252 | 11.524003 | 0.883540 |
| W4A4 original | `test_000388.npy` | 387 | Shots0001 | 720 | 1008 | 11.526221 | 11.061918 | 0.898124 |
| W4A4 original | `test_000397.npy` | 396 | Shots0001 | 768 | 864 | 14.106057 | 13.133182 | 0.907444 |

## 与最终论文图件一致性

新生成的 `v003` combined PNG 与 `paper/figures/` 中最终论文 PNG 的 SHA256 完全一致：

| figure_set | SHA256 是否一致 |
| --- | --- |
| W4A32 | 是 |
| W4A8 original | 是 |
| W4A4 original | 是 |

这说明当前新仓库可使用完整包资产复现论文三张量化视觉图到字节一致。

## 验证命令

```bash
python -m json.tool paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/experiment_info.json
PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B -m unittest tests.test_paper_artifact_selected_patch_visual_recovery -v
PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py --help
```

结果：

- `experiment_info.json` JSON 校验通过。
- 3 个 selected-patch patch preset 回归测试通过。
- 图件脚本 `--help` 正常展示 `--patch-preset {paper-final,shared}`。

## 边界

- 本阶段只覆盖 W4A32、W4A8 original、W4A4 original 三张 selected-patch 量化视觉图。
- `fp32_example.png` 的最终图件来源仍需单独闭合。
- 论文主表复现仍以完整 test set 固定退化协议的 full JSONL/metrics 对照为准；本阶段不运行全量 fixed-grid eval。
- 新生成 `v003` PNG/PDF/manifest/summary 均在 `.gitignore` 保护范围内，不进入 GitHub，也未纳入完整包 `SHA256SUMS.txt`。

## 结论

阶段 11H 已完成论文最终 selected-patch 量化图件复现修正与实跑验证。W4A32、W4A8 original、W4A4 original 三张最终论文量化图已可由当前新仓库和完整包资产复现到 SHA256 一致。
