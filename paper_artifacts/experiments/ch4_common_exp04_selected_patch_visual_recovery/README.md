# ch4_common_exp04_selected_patch_visual_recovery

本目录保留最终 selected-patch 量化视觉图的复现脚本和轻量元信息。

## 作用

- 生成 `w4a32_visual_results.png`。
- 生成 `w4a8_visual_results.png`。
- 生成 `w4a4_visual_results.png`。

图件使用测试集 selected patch，而不是 single-shot/full-shot。

## 命令

```bash
python scripts/make_selected_patch_visual_recovery.py \
  --patch-preset paper-final \
  --device cpu
```

从仓库根目录运行时使用：

```bash
python paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py \
  --patch-preset paper-final \
  --device cpu
```

## 输出

脚本输出到 `candidates/<figure_set>_selected_patches/`，目录会自动创建并由 Git 忽略。最终论文 PNG 由完整包 `paper_artifacts/final_figures/` 提供。
