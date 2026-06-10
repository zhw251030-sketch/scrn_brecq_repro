# 论文图复现脚本

本目录存放最终 selected-patch 量化视觉图生成脚本和对应元数据。

- `make_selected_patch_visual_recovery.py`：按论文固定 patch 组生成 W4A32、W4A8、W4A4 三张最终视觉恢复 PNG。

默认输出到 `results/new/figures/`。脚本不生成 PDF、单 patch 图、manifest 或 selection summary。

脚本依赖完整包中的 checkpoint、测试数据和逐样本 JSONL：

- `checkpoints/`
- `data/full/`
- `bundles/results_reference/full_jsonl/`
