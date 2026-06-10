# 阶段 14A 复现闭合后的仓库瘦身执行基线验收

日期：2026-06-10

## 阶段定位

阶段 13A 已经证明当前仓库加完整包资产可以闭合论文质量主表和四张最终实验图。阶段 14A 进入第二目标“整理”，但本轮不删除文件，只把后续瘦身的执行基线、保留门槛和推荐批次固定下来。

## 本轮检查

| 检查项 | 结果 |
| --- | --- |
| Git 工作区 | 开始时干净 |
| Git 跟踪文件总数 | 259 |
| `docs/` 跟踪文件数 | 81 |
| `paper_artifacts/experiments/` 跟踪文件数 | 53 |
| `tests/` 跟踪文件数 | 20 |
| `paper/` | 本地 ignored，当前不进入 GitHub |
| `bundles/` | 本地 ignored，完整包本体不进入 GitHub |
| `runs/` | 本地 ignored，本地审计输出不进入 GitHub |

## 新增文档

| 文件 | 作用 |
| --- | --- |
| `docs/repro_audit/REPO_SLIMMING_BASELINE_AFTER_REPRO.md` | 在阶段 13A 复现闭合后，定义后续仓库瘦身必须守住的验证门槛和推荐执行批次 |

## 关键结论

1. 后续整理的硬门槛是 `scripts/verify_paper_reproduction.py` 仍通过。
2. 表格复现必须保持完整 test set 固定退化协议，即 `478 x 25 = 11950`。
3. 图件复现只保留四张最终论文图目标；single-shot/full-shot、clean atlas、shot/window atlas 和旧专用候选图脚本不是最终论文图完成证据。
4. `paper_artifacts/experiments/` 中 6 个非最终图件目录仍是主要代码层面的瘦身对象。
5. `docs/` 中 81 个跟踪文件是主要文档层面的臃肿来源，后续需要决定归档到 GitHub 的 `docs/archive/`，还是只放完整包。
6. `paper/` 当前被忽略；第三阶段“论文源码仓库格式”需要单独决定是否纳入 `main.tex`、最终图件、模型结构图和编译所需文件。

## 推荐下一步

阶段 14B 预检前的建议是优先执行批次 14B-1：

```text
paper_artifacts/experiments/ch4_2_exp01_w4a32_visual_recovery/
paper_artifacts/experiments/ch4_3_exp01_w4a8_visual_recovery/
paper_artifacts/experiments/ch4_3_exp02_w4a4_visual_recovery/
```

这三个目录共 23 个 Git 跟踪文件，已经不再被最终 selected-patch 图脚本依赖。该批次不删除测试文件，预期完整测试数仍为 108。

阶段 14B 预检后更正：`ch4_common_exp03_shots0001_full_shot_recovery` 仍引用 `ch4_2_exp01_w4a32_visual_recovery/experiment_info.json`。因此不应单独删除上述三个目录。后续推荐合并删除全部 6 个非最终图件目录和 `tests/test_paper_artifact_full_shot_recovery.py`，执行后预期测试数从 108 降为 106。

## 验证命令

```bash
git diff --check
PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B -m unittest discover -s tests -p "test_*.py"
PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B scripts/verify_paper_reproduction.py \
  --repo-root . \
  --require-paper-reference \
  --require-generated-figures
```

验证结果：

- `git diff --check` 通过。
- 完整测试集合：`Ran 108 tests`，`OK`。
- 论文图表总验证：退出码 0，总状态 `pass`；表格仍为 11950 条样本条件组合和 25 个退化条件，四张最终图件三类来源均为 `pass`。

## 边界

- 本轮未修改原仓库。
- 本轮未删除、移动或重命名任何文件。
- 本轮未修改运行代码或完整包大文件。
- 实际删除仍需用户确认后执行。
