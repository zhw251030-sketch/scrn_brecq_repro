# 阶段 8 验收：论文图件脚本与最终图件边界

## 结论

阶段 8 已完成论文图件脚本和图件来源映射的整理。当前 GitHub 仓库具备复现图件所需的脚本、轻量元信息和路径映射，但不包含候选图、最终图件、完整 JSONL、数据集或 checkpoint。

本阶段不能视为“最终图件已完整迁入”。原仓库 `final/` 目录没有最终 PNG/PDF 本体，完整包阶段仍需用户确认最终采用哪些图件。

## 已纳入 GitHub 的内容

- `scrn_brecq/cli/visualize_quantized_scrn_grid.py`
- `paper_artifacts/FIGURE_SOURCE_MAP.md`
- `paper_artifacts/scripts/README.md`
- `paper_artifacts/final_figures/FIGURE_MANIFEST.md`
- `paper_artifacts/experiments/ch4_2_exp01_w4a32_visual_recovery/`
- `paper_artifacts/experiments/ch4_3_exp01_w4a8_visual_recovery/`
- `paper_artifacts/experiments/ch4_3_exp02_w4a4_visual_recovery/`
- `paper_artifacts/experiments/ch4_common_exp01_testset_clean_patch_atlas/`
- `paper_artifacts/experiments/ch4_common_exp02_shot_window_visualization/`
- `paper_artifacts/experiments/ch4_common_exp03_shots0001_full_shot_recovery/`
- `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/`

其中 `experiments/` 只包含脚本、README 和 `experiment_info.json` 这类轻量文本文件，不包含图件本体。

## 路径修改

- 旧包名导入已改为 `scrn_brecq...` 和 `scrn_repro...`。
- 图件脚本的 `REPO_ROOT` 层级已适配新仓库结构。
- 数据、checkpoint、完整 JSONL 和原始 SEG-Y 默认路径已改为新仓库相对路径。
- Matplotlib cache 改为 `runs/paper_artifacts/matplotlib_cache`。

## 明确未纳入

- 原仓库候选 PNG/PDF。
- 原仓库候选 manifest。
- 原仓库 `shortlisted/` 图件。
- 最终论文图件本体。
- 本地 `paper/figures/` 中的图件。
- `empty-resolution.pdf`。
- `scrn_network_structure.png`，用户已说明本轮不用处理。
- 图件脚本测试目录，因其依赖未迁移候选图和完整资产，本阶段不纳入。

## 足够性判断

对 GitHub 发布而言，本阶段足够：读者可以看到论文图件由哪些脚本生成、需要哪些完整包资产、哪些结果不进入公开仓库。

对完整离线复现而言，本阶段仍不够：阶段 10 需要复制或重新生成最终图件，记录来源，生成 SHA256，并确认最终图件不进入 GitHub。

## 验证

- 已确认原仓库 `paper_artifacts/experiments/*/final/` 只有 README，没有最终 PNG/PDF。
- 已确认新仓库 `paper_artifacts/experiments/` 没有 `.png`、`.pdf`、`.pyc`、`.npy`、`.pth`、`.jsonl`、`.segy` 或 `.sgy`。
- 已扫描阶段 8 可运行脚本中的旧包名、本机绝对路径和旧仓库根目录推断。
- 已进行脚本语法检查和帮助命令检查。
- 本阶段未运行长时间图件生成。
