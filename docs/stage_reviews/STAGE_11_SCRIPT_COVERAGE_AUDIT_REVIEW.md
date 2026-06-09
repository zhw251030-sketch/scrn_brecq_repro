# 阶段 11 脚本覆盖审计验收

日期：2026-06-10

## 范围

本次验收覆盖阶段 11 脚本覆盖审计的 L0、L1、L2：

- L0：脚本、配置、README/报告命令清单。
- L1：包导入和 `--help`。
- L2：配置与图件元信息路径闭合。

后续阶段 11 L4 已完成最小 checkpoint verification，详见 `docs/stage_reviews/STAGE_11_L4_CHECKPOINT_VERIFICATION_REVIEW.md`。

## 结论

- L0 通过：主线 SCRN、BRECQ、图件和 packed 模块均已定位。
- L1 通过：包导入、4 个 SCRN CLI、12 个 BRECQ CLI 和 6 个图件脚本帮助入口通过。
- L2 通过：22 个 JSON 文件中的 56 个关键输入路径均可在 GitHub 仓库或完整包中找到。
- 未发现 P0/P1 问题。
- 记录 P2/P3 非阻塞问题各 1 个。

## 未执行内容

- 未运行全量训练。
- 未运行长时间量化。
- 本次 L0-L2 验收时未运行 checkpoint verification；后续 L4 已补充完成 W4A32/W4A8 original/W4A4 original 三个 checkpoint 的最小 verification。
- 未运行 fixed-grid eval。
- 未运行图件生成。

原因：除已补充完成的 L4 外，其余 L3/L5 内容仍需要用户确认设备、预计耗时、输出目录和是否保留结果。

## 相关文档

- `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md`
- `docs/repro_audit/REPRO_COMMAND_RESULTS.md`
- `docs/repro_audit/ISSUES_AND_FIXES.md`
