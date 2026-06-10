# 图件脚本说明

本目录说明论文图件相关脚本入口。当前公开复现主入口只保留最终论文图件所需脚本。

## 最终量化视觉图

```bash
python paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py \
  --patch-preset paper-final \
  --device cpu
```

该命令依赖完整包中的测试集、checkpoint 和 full JSONL，生成 W4A32、W4A8 original、W4A4 original 三张 selected-patch 图。

## 辅助可视化入口

```bash
python -m scrn_brecq.cli.visualize_quantized_scrn_grid --help
```

该入口用于按固定退化网格做通用可视化，不是最终论文三张量化图的主入口。

## 输出边界

脚本生成的 PNG/PDF、manifest、summary 和候选目录不进入 GitHub。最终论文 PNG 本体由完整包的 `paper_artifacts/final_figures/` 提供。
