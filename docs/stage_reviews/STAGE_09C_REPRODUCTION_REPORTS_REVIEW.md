# 阶段 9C 复现实验报告验收

## 基本信息

- 阶段编号：9C
- 阶段名称：复现实验报告
- 对应计划：`docs/MIGRATION_PLAN.md` 阶段 9
- 对应提交：`文档：补充复现实验报告`
- 审查日期：2026-06-09

## 阶段目标

本阶段目标是补齐复现实验报告，使公开 GitHub 仓库和完整离线包的复现边界、主表指标、数据资产、checkpoint 资产、完整 JSONL、图件资产和阶段 10 待完成事项清晰可查。

本阶段不解决：

- 不复制原始 SEG-Y、NumPy 数据集、模型检查点、完整 JSONL、verification 原始输出或最终图件。
- 不运行 SCRN 训练、BRECQ 量化、固定网格评估、checkpoint verification 或图件生成。
- 不修改原仓库。

## 完成范围

本阶段新增：

- `docs/REPRODUCTION_REPORT.md`：GitHub 精简复现实验报告。
- `docs/REPRODUCTION_FULL_REPORT.md`：完整离线包复现实验报告。
- `docs/stage_reviews/STAGE_09C_REPRODUCTION_REPORTS_REVIEW.md`：本阶段验收报告。

本阶段更新：

- `README.md`
- `docs/MIGRATION_PLAN.md`
- `docs/STAGE_REVIEW_INDEX.md`
- `docs/MIGRATION_LOG.md`
- `docs/MIGRATION_MANIFEST.md`
- `MANIFEST_GITHUB.md`
- `MANIFEST_FULL_BUNDLE.md`

## 迁移后结构

```text
docs/
  REPRODUCTION_REPORT.md
  REPRODUCTION_FULL_REPORT.md
  stage_reviews/
    STAGE_09C_REPRODUCTION_REPORTS_REVIEW.md
```

## 文件足够性判断

| 功能块 | 当前文件 | 是否足够 | 依据 | 后续依赖 |
| --- | --- | --- | --- | --- |
| GitHub 精简复现说明 | `docs/REPRODUCTION_REPORT.md` | 足够 | 已说明公开仓库边界、轻量指标、数据生成命令、训练/量化/评估命令和完整包依赖 | 阶段 10 发布前最终检查 |
| 完整包复现说明 | `docs/REPRODUCTION_FULL_REPORT.md` | 文档层面足够 | 已列出数据、checkpoint、完整 JSONL、verification、图件和 SHA256 目标 | 阶段 10 实际复制资产并校验 |
| 论文主表复现追踪 | 两份报告、`results_reference/metrics/`、`results_reference/summaries/` | 足够 | 报告保留 source measured 与论文报告值差异说明 | 完整 JSONL 复制后可复核每个样本 |
| 数据复现追踪 | 两份报告、`data/manifests/DATA_PREPARATION.md` | 足够 | 已说明原始 SEG-Y、最终 split、样本数和生成命令 | 阶段 10 复制数据并生成 SHA256 |
| 图件复现追踪 | 两份报告、`paper_artifacts/FIGURE_SOURCE_MAP.md` | 文档层面足够 | 已说明脚本、最终图件目标和阶段 10 边界 | 阶段 10 复制或生成最终图件 |

## 当前可验证内容

本阶段可验证：

- 报告中不应出现本机绝对路径。
- 报告中不应引用无关项目。
- 报告命令应使用相对路径。
- 本阶段不应产生大文件。
- 既有短时间测试仍应通过。

已执行验证命令：

```bash
rg -n "<本机绝对路径或无关项目名称>" docs/REPRODUCTION_REPORT.md docs/REPRODUCTION_FULL_REPORT.md README.md
PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m unittest discover -s tests -p 'test_*.py'
```

验证结果：

- 本机绝对路径和无关项目引用扫描无匹配。
- 排除本地参考 `paper/` 后，大文件扫描无输出。
- `git diff --check` 无输出。
- 短时间测试运行 96 个测试，结果为 `OK`。

## 当前不可验证内容

本阶段暂不能验证：

- 完整包数据和 checkpoint 是否实际齐全。
- 完整 JSONL 是否已复制到目标目录。
- checkpoint verification 原始输出是否与目标 checkpoint 对应。
- 最终图件是否已复制或重新生成。
- `SHA256SUMS.txt` 是否覆盖所有完整包资产。

这些内容留到阶段 10。

## 明确排除内容

- 原始 SEG-Y/SGY。
- NumPy 数据集。
- `.pth`、`.pt`、`.ckpt`。
- 完整 JSONL。
- verification 原始输出。
- 最终 PNG/PDF 图件。
- 重复运行记录、失败运行记录、临时检查运行和缓存。

## 风险与待确认问题

- `docs/REPRODUCTION_FULL_REPORT.md` 是纯文本完整包报告，会随 GitHub 一起保留；完整包中也应保留同一文件。它不包含大文件或隐私路径。
- 补充 selector 候选 `budget-640`、`budget-680`、`ne007g-fixed`、`ne007i-fixed` 和 `ne007c-fixed` 是否复制到完整包，仍需阶段 10 再确认。
- W4A8 与 W4A4 的论文报告值和源 run measured 值存在口径差异，报告已分列，不应在后续整理中强行合并。

## 进入下一阶段条件

- 阶段 9C 文档、日志、清单和验收报告提交完成。
- 验证命令通过。
- 用户确认可以进入阶段 10：完整包资产复制、SHA256、最终验证、打包与发布准备。
