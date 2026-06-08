# 阶段 3A 验收：量化实验谱系总览

## 基本信息

- 阶段编号：3A
- 阶段名称：量化实验谱系总览
- 对应计划：`docs/MIGRATION_PLAN.md` 中“阶段 3A：量化实验谱系总览”
- 审查日期：2026-06-08

## 阶段目标

本阶段目标是在进入 CLI/configs、checkpoint、结果和图件迁移之前，先整理原仓库量化实验谱系，明确哪些实验是论文主线、哪些是诊断探索、哪些是负结果或历史运行噪音。

本阶段不解决以下问题：

- 不迁移 BRECQ CLI 命令入口。
- 不迁移量化配置文件。
- 不迁移模型检查点。
- 不迁移 metrics、JSONL、verification 输出或图件。
- 不运行训练、量化、checkpoint verification 或 grid evaluation。

## 完成范围

已新增：

- `docs/QUANT_EXPERIMENT_OVERVIEW.md`
- `docs/stage_reviews/STAGE_03A_QUANT_EXPERIMENT_OVERVIEW_REVIEW.md`

已更新：

- `docs/MIGRATION_PLAN.md`
- `docs/STAGE_REVIEW_INDEX.md`
- `docs/MIGRATION_LOG.md`
- `docs/MIGRATION_MANIFEST.md`
- `MANIFEST_GITHUB.md`

## 迁移后结构

```text
docs/
  QUANT_EXPERIMENT_OVERVIEW.md
  MIGRATION_PLAN.md
  MIGRATION_LOG.md
  MIGRATION_MANIFEST.md
  STAGE_REVIEW_INDEX.md
  stage_reviews/
    STAGE_03A_QUANT_EXPERIMENT_OVERVIEW_REVIEW.md
```

## 文件足够性判断

| 功能块 | 当前文件 | 是否足够 | 依据 | 后续依赖 |
| --- | --- | --- | --- | --- |
| 阶段边界校准 | `docs/MIGRATION_PLAN.md`、`docs/STAGE_REVIEW_INDEX.md` | 足够 | 已新增阶段 3A，明确其为补充审计阶段 | 后续阶段仍需按协议逐阶段确认 |
| 量化实验谱系 | `docs/QUANT_EXPERIMENT_OVERVIEW.md` | 足够作为筛选依据 | 覆盖权重量化、E001-E006、NE000-NE009、图件资产和后续迁移边界 | 阶段 4/7/8 需要据此逐文件筛选 |
| 阶段验收 | 本文件 | 足够 | 明确本阶段只完成文档审计，不完成量化复现实验 | 后续阶段验收继续细化 |

阶段 3A 结论：

- 本阶段已经把“量化核心源码已迁移”和“量化实验体系尚未迁移”区分开。
- 对后续阶段而言，当前文档足够作为 CLI/configs/results/checkpoints 的筛选依据。
- 对完整量化复现而言，本阶段仍不够，因为没有迁移任何可运行入口、配置、模型检查点或结果文件。

## 当前可验证内容

已验证：

- 本阶段只新增和修改 Markdown 文档。
- 未迁入 `.npy`、`.pth`、`.pt`、`.ckpt`、`.jsonl`、`.segy`、`.sgy`。
- 未迁入 generated runs、checkpoint、图件或缓存。
- 量化实验总览明确记录 NE008H memory 是 theoretical `ideal_packed protocol-v1`，不是 packed backend 实测。

验证命令：

```bash
find . -path './.git' -prune -o -type f \( -name '*.npy' -o -name '*.npz' -o -name '*.pth' -o -name '*.pt' -o -name '*.ckpt' -o -name '*.jsonl' -o -name '*.segy' -o -name '*.sgy' \) -print
```

结果：无输出。

```bash
find . -path './.git' -prune -o -type d \( -name '__pycache__' -o -name 'matplotlib_cache' \) -print
```

结果：无输出。

## 当前不可验证内容

当前不能验证：

- 阶段 4 的 CLI 是否已经覆盖所有主线实验。
- 阶段 4 的 configs 是否足以复现 NE009 最终对象。
- 阶段 7 的 checkpoint 和结果是否足以复现论文表格。
- 阶段 8 的图件脚本是否足以复现论文图件。

原因：

- 本阶段只是文档审计，没有迁移可运行实验入口、配置、模型检查点、结果或图件。

## 明确排除内容

| 来源 | 处理 | 原因 |
| --- | --- | --- |
| `scrn_brecq/cli/` | 排除本阶段 | 阶段 4 统一筛选迁移 |
| `scrn_brecq/configs/` | 排除本阶段 | 阶段 4 按实验谱系筛选迁移 |
| `scrn_brecq/runs/` | 排除本阶段 | 阶段 7 只迁移必要结果 |
| `scrn_brecq/paper_artifacts/` | 排除本阶段 | 阶段 8 统一筛选脚本和图件 |
| generated checkpoints / JSONL / figures | 排除本阶段 | 大文件和结果需先列清单并确认 |

## 风险与待确认问题

- `budget-640`、`budget-680`、`ne007b-fixed` 是否需要保留 checkpoint，需阶段 7 结合论文表格确认。
- `ne007g-fixed` 和 `ne007i-fixed` realization 后指标等价，阶段 7 可能只需保留一个 checkpoint，但需要用户确认。
- `w4a8-fixed` 与 `ne007c-fixed` 在特定配置下结果相同，但仍可能作为诊断上界保留。
- 图件脚本和最终图件的版本需要阶段 8 单独审查，不能只按目录名判断。

## 进入下一阶段条件

阶段 3A 可以进入阶段 4，前提是用户认可当前判断：

- 阶段 4 不整目录迁移所有历史 CLI/configs，而是按量化实验谱系筛选。
- NE009 最终对象是后续 checkpoint/results 整理的优先依据。
- NE008 的 memory 结论必须保持 theoretical `ideal_packed protocol-v1` 与真实 packed backend 实测的边界。
