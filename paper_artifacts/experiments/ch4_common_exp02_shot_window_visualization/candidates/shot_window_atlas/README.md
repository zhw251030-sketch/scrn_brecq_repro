# shot_window_atlas

本目录存放 `Shots0001` clean shot window 浏览图册候选结果。

默认版式：

- source：`Shots0001`
- shot index：`3, 4, 5, 6, 7`
- 窗口大小：`512 x 512`
- 窗口步长：`128 x 128`
- 每页 `4 x 6 = 24` 个窗口
- 每张小图显示 `shot_index`、`top`、`left` 和 `visual_score`
- 图像使用 shot-normalized clean window，色图为 `seismic`，振幅范围固定为 `[-1, 1]`

生成的 PNG、PDF、`manifest_vXXX.json` 和 `selection_index_vXXX.csv` 不纳入 git。
