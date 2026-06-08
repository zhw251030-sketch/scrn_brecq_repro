# 阶段 10A 完整包资产确认计划验收

## 基本信息

- 阶段编号：10A
- 阶段名称：完整包资产确认计划
- 对应计划：`docs/MIGRATION_PLAN.md` 阶段 10
- 对应提交：`文档：确认完整包资产计划`
- 审查日期：2026-06-09

## 阶段目标

本阶段目标是在复制任何大文件之前，明确完整离线复现包的必选、可选和排除资产。范围覆盖数据、checkpoint、完整 JSONL、verification、资源分析结果、最终图件和 SHA256 后续计划。

本阶段不复制大文件，不运行训练、量化、固定网格评估、checkpoint verification 或图件生成。

## 完成范围

本阶段新增：

- `docs/FULL_BUNDLE_ASSET_PLAN.md`
- `docs/stage_reviews/STAGE_10A_FULL_BUNDLE_ASSET_PLAN_REVIEW.md`

本阶段更新：

- `docs/MIGRATION_PLAN.md`
- `docs/STAGE_REVIEW_INDEX.md`
- `docs/MIGRATION_LOG.md`
- `docs/MIGRATION_MANIFEST.md`
- `MANIFEST_GITHUB.md`
- `MANIFEST_FULL_BUNDLE.md`

## 迁移后结构

```text
docs/
  FULL_BUNDLE_ASSET_PLAN.md
  stage_reviews/
    STAGE_10A_FULL_BUNDLE_ASSET_PLAN_REVIEW.md
```

## 文件足够性判断

| 功能块 | 当前文件 | 是否足够 | 依据 | 后续依赖 |
| --- | --- | --- | --- | --- |
| 数据资产清单 | `docs/FULL_BUNDLE_ASSET_PLAN.md` | 清单层面足够 | 已列五个原始 SEG-Y/SGY 与三份最终主线数据集 | 阶段 10B 复制并校验 |
| checkpoint 清单 | `docs/FULL_BUNDLE_ASSET_PLAN.md` | 清单层面足够 | 已区分必选、可选、排除 checkpoint | 阶段 10C 复制并校验 |
| 结果与 JSONL 清单 | `docs/FULL_BUNDLE_ASSET_PLAN.md` | 清单层面足够 | 已列主表和 selector 必选 JSONL 目标 | 阶段 10C 复制并校验 |
| 图件清单 | `docs/FULL_BUNDLE_ASSET_PLAN.md` | 清单层面足够 | 已列四张建议最终图件和排除项 | 阶段 10D 由用户确认后复制 |
| SHA256 计划 | `docs/FULL_BUNDLE_ASSET_PLAN.md` | 计划层面足够 | 已列至少需要覆盖的文件类别 | 阶段 10E 生成实际校验和 |

## 当前可验证内容

本阶段已验证：

- 源仓库状态不变，`git status --short -- SCRN_BRECQ_app` 无输出。
- 新仓库只新增/更新文档，不产生大文件。
- 新文档、阶段计划和 manifest 中本机绝对路径与无关项目引用扫描无匹配。
- 排除本地参考 `paper/` 后，大文件扫描无输出。
- `git diff --check` 无输出。
- `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m unittest discover -s tests -p 'test_*.py'` 运行 96 个测试，结果为 `OK`。

## 当前不可验证内容

本阶段暂不能验证：

- 完整包资产是否已复制。
- SHA256 是否已生成。
- checkpoint verification 是否已复核。
- 最终图件是否已进入完整包。

这些内容留到阶段 10B 到 10E。

## 明确排除内容

- 不复制原始 SEG-Y/SGY。
- 不复制 NumPy 数据集。
- 不复制 `.pth`、`.jsonl`、verification 原始输出或最终图件。
- 不复制整段 run 目录、重复 checkpoint、失败运行、临时检查运行或缓存。

## 风险与待确认问题

- 中间数据默认不复制，但用户可要求完整包额外保留。
- `w4a32-weight` 默认可选。
- `budget-640`、`budget-680`、`ne007g-fixed`、`ne007i-fixed` 和 `ne007c-fixed` 是否复制仍需确认。
- 最终图件建议直接使用 `paper/figures/` 中四张论文图，但进入 10D 前仍需确认。

## 进入下一阶段条件

- 用户确认阶段 10A 清单。
- 用户确认可进入阶段 10B 数据资产复制。
