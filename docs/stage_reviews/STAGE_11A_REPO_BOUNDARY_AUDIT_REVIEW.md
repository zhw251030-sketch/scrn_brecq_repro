# 阶段 11A 公开仓库边界审计验收

日期：2026-06-09

## 本阶段目标

确认当前 `scrn_brecq_repro` 公开仓库边界是否适合发布到 GitHub，重点检查大文件、受禁扩展、本机绝对路径、旧包名运行依赖、smoke/失败/临时运行痕迹、缓存和 `.gitignore` 保护。

## 完成内容

- 新增 `docs/repro_audit/REPO_BOUNDARY_AUDIT.md`。
- 扫描 Git 跟踪文件和公开仓库工作区。
- 检查 `.npy`、`.pth`、`.pt`、`.ckpt`、`.segy`、`.sgy`、`.jsonl`、`.png`、`.pdf`、`.log` 等受禁文件类型。
- 检查 `/home/data1/...` 本机绝对路径。
- 检查旧包名 `SCRN_BRECQ_app` 的出现位置和用途。
- 检查 smoke、失败运行、临时运行和缓存痕迹。
- 验证 `.gitignore` 对 `paper/`、`bundles/`、大文件扩展、checkpoint 和完整 JSONL 的保护。

## 验收结论

阶段 11A 通过。

当前公开仓库没有发现 P0/P1 边界问题：

- Git 跟踪文件中没有大文件或受禁扩展。
- `paper/`、`bundles/` 和 `runs/` 没有进入 Git 跟踪。
- 公开 README、配置、源码、测试和复现实验报告未发现本机绝对路径依赖。
- 旧包名 `SCRN_BRECQ_app` 仅用于来源追踪或迁移说明，不是运行依赖。
- 未迁移 smoke test、smoke run、失败 run、临时 run 或缓存到 Git。
- `.gitignore` 覆盖完整包、论文参考目录、数据、checkpoint 和完整 JSONL。

## 待确认项

- 工作区存在 ignored 的 `runs/paper_artifacts/matplotlib_cache/fontlist-v390.json`，不影响 GitHub 发布边界。是否清理需要用户确认后再执行。
- 若公开仓库目标调整为完全不出现 `smoke` 字符串，可在后续文本清理阶段改写少量边界说明和 debug 注释；当前“不迁移 smoke 测试和 smoke run”的目标已经满足。

## 后续阶段

下一步进入阶段 11B：完整包审计。

阶段 11B 需要检查：

- `bundles/scrn_brecq_repro_full/SHA256SUMS.txt` 是否仍能完整通过。
- 原始 SEG-Y/SGY、最终数据集、checkpoint、完整 JSONL、verification、NE008 资源分析和最终图件数量是否与阶段 10E 一致。
- 完整包目录是否仍被 Git 忽略。
