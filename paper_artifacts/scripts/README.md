# 图件脚本说明

本目录放置图件脚本的统一说明。公开复现主入口只保留最终论文图件所需脚本；历史候选图、样本选择和 full-shot 诊断脚本不再作为当前主要命令展示。

## 主要命令

以下命令默认依赖完整包中的数据、checkpoint 和完整 JSONL。

```bash
conda run -n quant python paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py --help
conda run -n quant python -m scrn_brecq.cli.visualize_quantized_scrn_grid --help
```

生成最终三张量化视觉图时使用：

```bash
conda run -n quant python paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py \
  --patch-preset paper-final \
  --device cpu
```

阶段 12B-2A 后，最终 selected-patch 图脚本已不再依赖历史 W4A32/W4A8/W4A4 专用图件目录。`ch4_2_exp01_w4a32_visual_recovery/`、`ch4_3_exp01_w4a8_visual_recovery/`、`ch4_3_exp02_w4a4_visual_recovery/`、`ch4_common_exp01_testset_clean_patch_atlas/`、`ch4_common_exp02_shot_window_visualization/` 和 `ch4_common_exp03_shots0001_full_shot_recovery/` 已列入删除候选，不再作为当前公开图件命令入口。

## 输出边界

脚本生成的 PNG/PDF、候选 manifest 和最终图件默认不进入 GitHub。阶段 10D 已将用户确认的最终实验图件复制到完整包，阶段 10E 已记录 SHA256。

表格复现验证脚本不放在本目录，而位于仓库根目录 `scripts/verify_paper_tables.py`。该脚本用于验证论文固定退化质量表的 SNR/SSIM 结果，不生成图件。
