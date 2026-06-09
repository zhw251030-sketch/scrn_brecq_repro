# 阶段 12B 文件职责总表与瘦身执行计划验收

日期：2026-06-10

## 阶段定位

本阶段继续第二部分“整理”。阶段 12A 已经审计了仓库结构和瘦身候选；阶段 12B 将其转化为两个更可执行的文档：

- 每个目录和关键文件的职责说明。
- 后续实际删除、归档、压缩和论文源码格式整理的批次计划。

本阶段不删除文件，不移动文件，不修改源码。

## 新增文档

- `docs/repro_audit/REPO_FILE_RESPONSIBILITY_MAP.md`
- `docs/repro_audit/SLIMMING_EXECUTION_PLAN.md`

## 主要内容

### 文件职责总表

`REPO_FILE_RESPONSIBILITY_MAP.md` 覆盖：

- 顶层文件。
- 数据、checkpoint 和结果挂载目录。
- `scrn_repro/` 各源码文件职责。
- `scrn_brecq/` 各源码文件职责。
- `configs/` 配置文件职责。
- `results_reference/` 轻量结果职责。
- `paper_artifacts/` 图件脚本和候选目录职责。
- `scripts/` 和 `tests/` 职责。
- `docs/` 文档职责。
- 当前 ignored 的本地内容。

### 瘦身执行计划

`SLIMMING_EXECUTION_PLAN.md` 将后续整理分成：

1. `12B-1`：低风险 `.gitkeep` 清理。
2. `12B-2`：非最终图件脚本删除或归档。
3. `12B-3`：历史迁移文档归档。
4. `12B-4`：结果与配置压缩。
5. `12C`：论文源码格式整理。

每批都列出目标、候选文件、需要同步更新的文档或测试、风险和执行前确认项。

## 当前关键结论

- 当前仍不直接删除任何文件，因为前期协议要求删除前先列候选并确认。
- 低风险首批删除候选是 8 个已有实际文件目录中的 `.gitkeep`。
- 非最终图件脚本需要用户确认“删除”还是“归档”。
- 历史迁移文档需要用户确认“移入 `docs/archive/`”还是“完整包保留、GitHub 删除”。
- `paper/` 是否纳入 GitHub 是第三阶段论文源码格式整理的关键决策。

## 验证

本阶段只新增文档，未修改源码。提交前仍需检查：

```bash
git diff --check
PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B -m unittest discover -s tests -v
```

## 结论

阶段 12B 已把“仓库结构过于臃肿”的问题转化为可执行整理批次。下一步可以先确认并执行 `12B-1`，清理低风险冗余 `.gitkeep` 文件。
