# 论文图件产物

本目录保存论文最终实验图件的复现入口、来源映射和完整包清单。

GitHub 跟踪：

- `FIGURE_SOURCE_MAP.md`：论文图件到脚本、数据、checkpoint 和完整包资产的映射。
- `scripts/README.md`：图件脚本入口说明。
- `experiments/ch4_common_exp04_selected_patch_visual_recovery/`：最终 selected-patch 量化图脚本和轻量元信息。
- `final_figures/FIGURE_MANIFEST.md`：完整包最终图件清单和 SHA256。

完整包提供：

- `paper_artifacts/final_figures/fp32_example.png`
- `paper_artifacts/final_figures/w4a32_visual_results.png`
- `paper_artifacts/final_figures/w4a8_visual_results.png`
- `paper_artifacts/final_figures/w4a4_visual_results.png`

脚本生成的 PNG/PDF、manifest、summary 和候选目录由 Git 忽略。当前论文最终图不使用 single-shot/full-shot 图件。
