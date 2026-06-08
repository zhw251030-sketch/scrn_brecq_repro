# 阶段 3B 验收：论文复现映射

## 基本信息

- 阶段编号：3B
- 阶段名称：论文复现映射
- 对应计划：`docs/MIGRATION_PLAN.md` 中“阶段 3B：论文复现映射”
- 审查日期：2026-06-08

## 阶段目标

本阶段目标是基于用户复制到 `paper/` 的论文正文和图件，整理论文表格、图件、方法描述与复现仓库资产之间的对应关系，为后续阶段筛选 CLI、配置、结果、checkpoint 和图件脚本提供依据。

本阶段不解决以下问题：

- 不迁移或提交 `paper/` 中的论文正文和图件。
- 不迁移原仓库 CLI、配置、测试、结果、checkpoint 或图件脚本。
- 不运行训练、量化、评估或图件生成。
- 不确定每个论文表格的最终 source run，阶段 7 仍需逐项核对。

## 完成范围

已新增：

- `docs/PAPER_REPRO_MAPPING.md`
- `docs/stage_reviews/STAGE_03B_PAPER_REPRO_MAPPING_REVIEW.md`

已更新：

- `.gitignore`
- `docs/MIGRATION_PLAN.md`
- `docs/STAGE_REVIEW_INDEX.md`
- `docs/MIGRATION_LOG.md`
- `docs/MIGRATION_MANIFEST.md`
- `MANIFEST_GITHUB.md`
- `MANIFEST_FULL_BUNDLE.md`

## 迁移后结构

```text
docs/
  PAPER_REPRO_MAPPING.md
  stage_reviews/
    STAGE_03B_PAPER_REPRO_MAPPING_REVIEW.md
```

`paper/` 当前作为本地忽略目录存在，不进入 Git 跟踪。

## 文件足够性判断

| 功能块 | 当前文件 | 是否足够 | 依据 | 后续依赖 |
| --- | --- | --- | --- | --- |
| 论文到复现资产映射 | `docs/PAPER_REPRO_MAPPING.md` | 足够指导后续筛选 | 已覆盖章节、表格、图件、CLI、配置、测试和指标口径待核对项 | 阶段 4/5/7/8 需要逐项执行 |
| 本地论文参考隔离 | `.gitignore` | 当前足够 | 已忽略 `paper/`，防止论文正文和图件误提交 | 若用户后续决定公开论文源文件，需要重新确认 |
| 阶段验收 | 本文件 | 足够 | 明确本阶段只做映射，不迁移实验资产 | 后续阶段继续按协议验收 |

阶段 3B 结论：

- 本阶段已把论文主表、图件和复现实验链条映射到后续迁移阶段。
- 当前仍不能说复现实验资产已经齐备，因为 CLI、配置、checkpoint、结果和图件脚本尚未迁移。
- 阶段 7 必须重点核对论文表格数值与 NE009/历史日志之间的口径差异。

## 当前可验证内容

已验证：

- `paper/` 已加入 `.gitignore`。
- `paper/` 中的正文和图件没有进入暂存区。
- 本阶段只提交文档和 `.gitignore` 修改。
- 源仓库没有被修改。

## 当前不可验证内容

当前不能验证：

- 论文每张表的最终 run source 是否已经完全确定。
- 每张图是否能由阶段 8 迁移脚本重新生成。
- 阶段 4 CLI/configs 是否足以覆盖全部论文表格。
- 阶段 7 checkpoint/results 是否能复现论文主表。

原因：

- 本阶段只做映射和候选筛选，不迁移可运行实验资产。

## 明确排除内容

| 来源 | 处理 | 原因 |
| --- | --- | --- |
| `paper/main.tex` | 不进入 Git | 论文正文只作本地参考 |
| `paper/figures/` | 不进入 Git | 图件后续从 `paper_artifacts` 筛选，最终图件进入完整包 |
| `paper/figures/scrn_network_structure.png` | 不处理 | 用户已说明模型结构图不用管 |
| 原仓库 CLI/configs/tests | 排除本阶段 | 留到阶段 4/5 迁移 |
| 原仓库 runs/checkpoints/results | 排除本阶段 | 留到阶段 7 迁移 |

## 风险与待确认问题

- `paper/main.tex` 中部分图件引用路径与当前 `paper/figures/` 目录不完全一致，阶段 8 不应直接复用论文路径。
- `empty-resolution.pdf` 当前未发现正文引用，阶段 8 需要确认是否排除。
- 论文 W4A8/W4A4 数值与阶段 3A 中 NE009 fixed 数值存在口径差异，阶段 7 必须核对 source run。
- `ne007g-fixed`、`ne007i-fixed`、`ne007c-fixed` 是否作为 checkpoint 保留仍需阶段 7 与论文主表需求一起确认。

## 进入下一阶段条件

阶段 3B 可以进入阶段 4，前提是用户认可当前判断：

- `paper/` 继续作为本地忽略参考材料，不进入 GitHub。
- 阶段 4 按 `docs/PAPER_REPRO_MAPPING.md` 中的 CLI/configs 优先级筛选，不整目录迁移历史入口。
- 阶段 7 必须逐表核对指标来源，而不是直接搬运最新日志数值。
