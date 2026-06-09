# 问题与修复记录

日期：2026-06-10

## 当前结论

阶段 11 脚本覆盖审计未发现 P0/P1 问题。

当前仅记录两个非阻塞问题，均不影响已有完整包资产的使用，也不影响 L0-L2 脚本覆盖结论。

## 问题分级

| 等级 | 含义 |
| --- | --- |
| P0 | 导致仓库不能安装、不能导入、完整包不能校验或主流程无法运行 |
| P1 | 导致关键复现命令失败、结果无法追踪或论文主表/图件无法对应 |
| P2 | 文档或配置组织不够清楚，可能影响复现者理解 |
| P3 | 可选优化或辅助体验改进 |

## 问题清单

| 编号 | 等级 | 状态 | 问题 | 影响 | 建议处理 |
| --- | --- | --- | --- | --- | --- |
| SC-P2-001 | P2 | 待确认 | NE006r 与 NE007a/b/c original 的精确配置目前保存在完整包 checkpoint 目录的 `quant_config.json`，GitHub `configs/` 下没有单独公开配置 | 完整包复现链路可追踪；GitHub-only 查看时不够直观 | 后续可考虑从完整包 `quant_config.json` 提炼轻量配置到 `configs/activation_quantization/activation_granularity/` 和 `configs/activation_quantization/mixed_precision/` |
| SC-P3-001 | P3 | 记录 | packed 导出和恢复目前是 `scrn_brecq/utils/packed_export.py`、`scrn_brecq/utils/packed_deployment.py` 模块级工具，没有独立 CLI | 不影响已有 packed 资产和论文结果；若复现者要重新导出 packed，需要读模块接口 | 后续可考虑增加 README 示例或新增 packed export/restore CLI |

## 已完成修复

暂无。本轮只记录问题，不修改代码逻辑。
