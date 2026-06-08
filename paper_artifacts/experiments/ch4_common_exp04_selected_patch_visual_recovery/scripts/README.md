# scripts

本目录存放人工挑选 patch 视觉恢复图的本地生成脚本。

- `make_selected_patch_visual_recovery.py`：根据指定 `test_XXXXX.npy` 列表生成 W4A32、W4A8、W4A4 视觉恢复候选图包。

每个图包包含一张三行总图和三张单行图；脚本生成的 PNG、PDF、manifest 和 selection summary 保留在本地，不纳入 git。
