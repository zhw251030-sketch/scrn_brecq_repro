# scripts

本目录存放最终 selected-patch 量化视觉图生成脚本。

- `make_selected_patch_visual_recovery.py`：按论文固定 patch 组生成 W4A32、W4A8、W4A4 三张最终视觉恢复 PNG。

输出固定在 `paper_artifacts/final_figures/`。脚本不生成 PDF、单 patch 图、manifest 或 selection summary。
