# 文档一致性审计报告

日期：2026-06-10

## 结论

阶段 11E 文档一致性审计已完成。

本轮检查 README、复现报告、manifest、阶段计划、完整包资产计划和图件来源文档之间的口径一致性。审计发现 4 处当前-facing 文档中的过时表述，均已修正。

修正后：

- GitHub 边界与完整包边界一致。
- SHA256 状态统一为阶段 11D 后的 `12394` 条校验项。
- 最终图件状态统一为阶段 10D 已复制到完整包，GitHub 不跟踪 PNG/PDF 本体。
- 论文 W4A8/W4A4 主实验统一指向 NE000 original，不指向 NE009 `fixed`。
- 11E 之后的下一步统一表述为：可先做 L4 最小 checkpoint verification，或继续阶段 11F 环境与依赖复核。

## 检查对象

本轮重点检查：

- `README.md`
- `docs/REPRODUCTION_REPORT.md`
- `docs/REPRODUCTION_FULL_REPORT.md`
- `MANIFEST_GITHUB.md`
- `MANIFEST_FULL_BUNDLE.md`
- `docs/MIGRATION_PLAN.md`
- `docs/STAGE_REVIEW_INDEX.md`
- `docs/FULL_BUNDLE_ASSET_PLAN.md`
- `paper_artifacts/FIGURE_SOURCE_MAP.md`
- `paper_artifacts/final_figures/FIGURE_MANIFEST.md`
- `docs/repro_audit/*.md`

## 执行的扫描

使用 `rg` 扫描以下类别：

- 过时状态词：`待生成`、`待复制`、`未复制`、`未完成`、`待确认`、`TODO`、`TBD`。
- 路径边界：`/home/data1`、`/home/hanwen`、`SCRN_BRECQ_app`。
- W4A8/W4A4 口径：`w4a8-fixed`、`w4a4-fixed`、`w4a8-original`、`w4a4-original`、`NE009`、`NE000`。
- SHA 与图件状态：`SHA256SUMS`、`12329`、`12392`、`12394`、`final_figures`、`最终图件`。

## 已修正文档问题

| 编号 | 文件 | 问题 | 修正 |
| --- | --- | --- | --- |
| DOC-P2-001 | `docs/REPRODUCTION_REPORT.md` | 图件复现部分仍写“最终图件复制或重新生成留到阶段 10” | 改为阶段 10D 已复制四张最终图件，阶段 11 脚本覆盖审计已确认图件脚本 `--help` 可运行 |
| DOC-P2-002 | `paper_artifacts/final_figures/FIGURE_MANIFEST.md` | “后续完整包应在用户确认最终图件后”与已复制状态冲突 | 改为阶段 10D 已按用户确认复制到完整包目标目录 |
| DOC-P2-003 | `docs/FULL_BUNDLE_ASSET_PLAN.md` | 最终图件表仍有“复制前再次确认”和阶段 10 前置确认语气 | 改为“已复制必选最终图件”和“完整包阶段执行状态” |
| DOC-P2-004 | `docs/MIGRATION_PLAN.md` | 当前下一步仍写建议进入 11E | 改为 11E 已进入执行，完成后建议 L4 最小 verification 或 11F |

## 保留的历史记录

以下内容保留，不视为当前冲突：

- 阶段 8、10A、10B、10C 等历史阶段中的“本阶段不复制”“留到后续阶段”描述。
- 源仓库路径 `SCRN_BRECQ_app/...` 作为来源追踪保留在迁移计划、完整包资产计划和审计报告中。
- `w4a8-fixed` 与 `w4a4-fixed` 作为 NE009 selector/search realization 参考对象保留。
- `budget-640`、`budget-680`、`ne007g-fixed`、`ne007i-fixed`、`ne007c-fixed` 作为可选对象记录，但不进入当前必选完整包。

## 口径核对

### GitHub 与完整包边界

一致。

- GitHub 保留源码、配置、轻量结果、图件脚本、来源映射和文档。
- 完整包保留原始 SEG-Y、最终数据集、checkpoint、完整 JSONL、verification、资源分析 JSON、packed 文件、最终图件和 SHA256。
- `bundles/`、`data/full/`、`checkpoints/`、`results_reference/full_jsonl/`、`results_reference/verification/` 和最终图件本体仍受 `.gitignore` 保护。

### SHA256 状态

一致。

- 阶段 10E 已生成 SHA256。
- 阶段 11B 和 11C 后续补齐大文件后已重新生成。
- 阶段 11D 补齐默认评估样本后再次重新生成，当前条目数为 `12394`。

### 最终图件状态

一致。

- GitHub 不包含最终 PNG/PDF 本体。
- `paper_artifacts/final_figures/FIGURE_MANIFEST.md` 作为轻量 manifest 进入 GitHub。
- 完整包包含四张最终实验图件。
- `scrn_network_structure.png` 不处理，`empty-resolution.pdf` 未发现论文正文引用。

### W4A8/W4A4 口径

一致。

- 论文 W4A8/W4A4 主表和图件使用 NE000 original。
- `w4a8-fixed` 与 `w4a4-fixed` 仅作为 NE009 selector/search realization 参考对象。
- `w4a4-fixed` 不再被描述为纯 W4A4。

## 剩余风险

未发现 P0/P1 文档问题。

剩余低优先级风险：

- 部分早期阶段文档保留了阶段当时的“下一步”“未复制”“待确认”描述。它们位于历史阶段上下文中，当前不修，以避免破坏迁移过程可追溯性。
- L4/L5 仍未执行，因此文档中关于“下一步运行 verification 或小样本复现”的内容仍是计划，而不是已完成结果。

## 后续建议

阶段 11E 后建议优先级：

1. 执行 L4 最小 checkpoint verification：W4A32、W4A8 original、W4A4 original。
2. 或先执行阶段 11F 环境与依赖复核。
3. L3 小样本评估和图件生成放在 L4 后。
4. L5 完整复现默认不执行，除非用户明确确认。
