# 图件脚本说明

本目录放置图件脚本的统一说明。具体脚本保留在 `paper_artifacts/experiments/*/scripts/` 下，这样可以保留原图件实验与候选目录的对应关系。

## 主要命令

以下命令默认依赖完整包中的数据、checkpoint 和完整 JSONL。阶段 8 只验证脚本语法和帮助信息，不批量生成图件。

```bash
conda run -n quant python paper_artifacts/experiments/ch4_2_exp01_w4a32_visual_recovery/scripts/make_w4a32_visual_recovery.py --help
conda run -n quant python paper_artifacts/experiments/ch4_3_exp01_w4a8_visual_recovery/scripts/make_activation_visual_recovery.py --help
conda run -n quant python paper_artifacts/experiments/ch4_common_exp01_testset_clean_patch_atlas/scripts/make_testset_clean_atlas.py --help
conda run -n quant python paper_artifacts/experiments/ch4_common_exp02_shot_window_visualization/scripts/make_shot_window_atlas.py --help
conda run -n quant python paper_artifacts/experiments/ch4_common_exp03_shots0001_full_shot_recovery/scripts/make_full_shot_recovery.py --help
conda run -n quant python paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py --help
conda run -n quant python -m scrn_brecq.cli.visualize_quantized_scrn_grid --help
```

## 输出边界

脚本生成的 PNG/PDF、候选 manifest 和最终图件默认不进入 GitHub。阶段 10D 已将用户确认的最终实验图件复制到完整包，阶段 10E 已记录 SHA256。

表格复现验证脚本不放在本目录，而位于仓库根目录 `scripts/verify_paper_tables.py`。该脚本用于验证论文固定退化质量表的 SNR/SSIM 结果，不生成图件。
