# 阶段 11B 验收：论文激活量化结果口径修正

日期：2026-06-09

## 阶段目标

修正论文 W4A8/W4A4 主实验来源，确保 README、复现报告、结果摘要、图件映射、checkpoint 映射和完整包资产统一指向 NE000 原始激活量化结果。

## 已完成内容

- 新增 `w4a8-original` 与 `w4a4-original` 两份 baseline activation 配置。
- 将主表轻量 metrics 中的 W4A8/W4A4 行从 NE009 `fixed` 改为 NE000 `original`。
- 更新论文表格映射、结果来源映射、checkpoint 来源映射和图件来源映射。
- 将 NE000 原始 W4A8/W4A4 checkpoint、完整 JSONL 和 verification 输出复制到完整包目录。
- 更新 README、GitHub 精简报告和完整包报告中的复现命令与指标说明。
- 新增 `docs/repro_audit/PAPER_ACTIVATION_RESULT_ALIGNMENT.md`，记录本轮纠偏依据和边界。

## 当前足够性判断

本阶段足以支撑论文 W4A8/W4A4 主表和图件结果的来源追踪：

- GitHub 轻量指标已经与论文报告值一致。
- 完整包已经具备重新核对 W4A8/W4A4 原始结果所需 checkpoint、metrics、JSONL 和 verification。
- NE009 `w4a8-fixed` / `w4a4-fixed` 没有被删除，只是从论文原始主实验位置调整为 selector/search realization 参考对象。

## 未完成或未验证内容

- 未重跑 W4A8/W4A4 激活量化。
- 未重跑全量 fixed-grid eval。
- 未重新生成 W4A8/W4A4 最终图件。
- 完整包 `SHA256SUMS.txt` 已在本阶段末尾重新生成并验证，当时条目数为 12329；阶段 11C 后续补齐大文件后重新生成，条目数为 12392；阶段 11D 补齐默认评估样本后，当前条目数为 12394。

## 验证结果

- JSON 校验通过：baseline config、主表 metrics JSON、W4A8/W4A4 图件 `experiment_info.json`。
- CSV 列数校验通过：主表 metrics、NE009 selector summary、paper table mapping。
- 完整包 `sha256sum -c SHA256SUMS.txt` 全部通过。
- 完整包数量复核通过：checkpoint `.pth` 19 个，完整 `per_sample_metrics.jsonl` 9 个，评测 `metrics.json` 9 个，verification JSON 10 个。
- 短时间单元测试通过：96 个测试，结果为 `OK`。
- 公开区边界扫描通过：无受禁大文件、无 Git 跟踪受禁扩展、无公开可运行文件中的本机绝对路径或旧包名运行依赖。

## 验收边界

本阶段是结果口径和资产清单修正，不是完整复现实跑阶段。阶段 11C 已调整为论文模型资产补齐审计，用于先确认 W4A32 单卡来源、原始 NE006r、原始 NE007a/b/c 和 packed 资产取舍；完整包数量、SHA256 和目录结构审计顺延到阶段 11D。
