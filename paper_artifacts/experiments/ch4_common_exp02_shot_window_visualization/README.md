# ch4_common_exp02_shot_window_visualization

本实验用于生成炮集局部窗口浏览图册，服务于第 4 章视觉恢复图的样本选择。

第一阶段只读取 `Shots0001` 测试协议对应的 clean shot window，不运行 FP32、W4A32、
W4A8 或 W4A4 模型。图册用于人工挑选结构清楚、适合后续正式恢复对比图的窗口，
不作为论文最终正文图。

默认输出：

- `candidates/shot_window_atlas/atlas_shots0001_windows_v001.pdf`
- `candidates/shot_window_atlas/atlas_shots0001_windows_v001_page_001.png` 等分页图
- `candidates/shot_window_atlas/selection_index_v001.csv`
- `candidates/shot_window_atlas/manifest_v001.json`

生成结果按 `.gitignore` 规则保留在本地，不提交到 git；脚本、测试、README 和日志纳入 git。
