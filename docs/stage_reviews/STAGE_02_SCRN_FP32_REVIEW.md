# 阶段二验收：SCRN FP32 复现源码

## 基本信息

- 阶段编号：2
- 阶段名称：SCRN FP32 复现源码
- 对应计划：`docs/MIGRATION_PLAN.md` 中“阶段 2：迁移 SCRN 复现源码”
- 对应提交：`1462bb9 源码：迁移 SCRN FP32 复现源码`
- 审查日期：2026-06-08

## 阶段目标

本阶段目标是迁移 SCRN FP32 训练、数据准备、单模型测试和多模型评估所需的最小源码集合，并使这些源码在新仓库包结构下可以导入和通过轻量测试。

本阶段不解决以下问题：

- 不迁移原始 SEG-Y。
- 不迁移 NumPy 预处理数据集。
- 不迁移 FP32 模型检查点。
- 不迁移训练或评估 run 输出。
- 不验证完整 SCRN 训练。
- 不验证完整论文 FP32 表格复现。
- 不写最终 README 复现命令。

## 完成范围

已迁移并适配：

- `scrn_repro/model/`
- `scrn_repro/data/`
- `scrn_repro/training/`
- `scrn_repro/utils/`
- `scrn_repro/cli/prepare_patches.py`
- `scrn_repro/cli/train_scrn.py`
- `scrn_repro/cli/test_scrn.py`
- `scrn_repro/cli/evaluate_scrn_multi.py`
- `tests/test_evaluate_scrn_multi.py`

已更新：

- `.gitignore`
- `MANIFEST_GITHUB.md`
- `docs/MIGRATION_LOG.md`
- `docs/MIGRATION_MANIFEST.md`

## 迁移后结构

```text
scrn_repro/
  __init__.py
  cli/
    __init__.py
    evaluate_scrn_multi.py
    prepare_patches.py
    test_scrn.py
    train_scrn.py
  data/
    __init__.py
    dataset.py
    degradation.py
    patches.py
  model/
    __init__.py
    scrn.py
  training/
    __init__.py
    checkpoint.py
    run_manager.py
  utils/
    __init__.py
    metrics.py
    misc.py
tests/
  test_evaluate_scrn_multi.py
```

## 文件足够性判断

| 功能块 | 当前文件 | 是否足够 | 依据 | 后续依赖 |
| --- | --- | --- | --- | --- |
| SCRN 模型定义 | `scrn_repro/model/scrn.py` | 源码层面足够 | 包含 SCRN 网络结构和配置构建入口 | 后续 BRECQ 阶段需检查量化加载兼容性 |
| SEG-Y 到 patch 准备 | `scrn_repro/data/patches.py`、`scrn_repro/cli/prepare_patches.py` | 源码层面足够 | 包含 SEG-Y 读取、切分、增强和保存入口 | 阶段 6 需要原始 SEG-Y、数据说明和完整包清单 |
| 在线退化训练数据集 | `scrn_repro/data/dataset.py`、`scrn_repro/data/degradation.py` | 源码层面足够 | 包含缺失道、噪声退化和训练 DataLoader | 阶段 6 需要最终训练集 |
| FP32 训练入口 | `scrn_repro/cli/train_scrn.py`、`scrn_repro/training/` | 源码层面足够 | 训练循环、checkpoint 保存、run 记录工具齐全 | 阶段 6 需要数据，阶段 9 需要环境说明 |
| 单模型测试入口 | `scrn_repro/cli/test_scrn.py`、`scrn_repro/utils/metrics.py` | 源码层面足够 | 可加载 checkpoint 并计算 SNR、SSIM | 阶段 7 需要 FP32 checkpoint，阶段 6 需要测试输入 |
| 多模型评估入口 | `scrn_repro/cli/evaluate_scrn_multi.py` | 源码层面基本足够 | 单元测试覆盖 preset 展开、退化网格、聚合和配对比较 | 默认 preset 仍需在结果阶段确认是否对应最终论文主表 |
| 非冒烟测试 | `tests/test_evaluate_scrn_multi.py` | 当前阶段足够 | 6 个单元测试已通过 | 阶段 5 需要继续补齐其他非冒烟测试 |

阶段二结论：

- 对“SCRN FP32 源码迁移”而言，当前文件集合是最小可用闭包。
- 对“论文实验完整复现”而言，当前还不够，需要后续数据、模型检查点、配置、结果和 README 阶段补齐。

## 当前可验证内容

已验证：

- 新包路径下 SCRN 包和 CLI 可导入。
- 多模型评估的纯逻辑单元测试可运行。
- 迁移源码中没有旧包名 `SCRN_BRECQ_app`。
- 迁移源码中没有本机绝对路径。
- 未迁入 `smoke_check.py`。
- 未迁入 `.npy`、`.pth`、`.jsonl`、`.pyc`。

验证命令：

```bash
conda run -n quant python -B -m unittest discover -s tests -p 'test_evaluate_scrn_multi.py'
```

结果：

```text
Ran 6 tests
OK
```

导入检查：

```bash
conda run -n quant python -B -c "import scrn_repro; import scrn_repro.data; import scrn_repro.model; import scrn_repro.training; import scrn_repro.utils; import scrn_repro.cli.prepare_patches; import scrn_repro.cli.train_scrn; import scrn_repro.cli.test_scrn; import scrn_repro.cli.evaluate_scrn_multi"
```

结果：无输出，退出码为 0。

## 当前不可验证内容

当前不能验证：

- 从原始 SEG-Y 生成最终论文数据集。
- 完整 SCRN 训练收敛。
- FP32 checkpoint 加载后的论文指标。
- FP32 多模型评估是否对应最终论文主表。
- README 中的最终复现命令。

原因：

- 阶段二没有迁移数据。
- 阶段二没有迁移 checkpoint。
- 阶段二没有迁移论文结果。
- 环境文件还未整理。
- 最终评估配置和结果边界需要阶段 6、7、9 确认。

## 明确排除内容

| 来源 | 处理 | 原因 |
| --- | --- | --- |
| `scrn_repro/cli/smoke_check.py` | 排除 | 冒烟测试不进入新仓库 |
| `scrn_repro/datasets/` | 本阶段排除 | 大型数据不进入 GitHub，阶段 6 再列完整包清单 |
| `scrn_repro/runs/` | 本阶段排除 | 运行输出不整目录迁移，阶段 7 只筛选论文必要结果 |
| `scrn_repro/__pycache__/` | 排除 | 缓存不进入仓库 |
| `scrn_repro/runs/test_multi/manual_*.py` | 排除 | 手动历史评估脚本，是否必要待结果阶段确认 |

## 风险与待确认问题

- `evaluate_scrn_multi.py` 当前默认 preset 继承源仓库的两模型两测试集逻辑，是否就是最终论文 FP32 主表入口需要阶段 7 再确认。
- 默认 checkpoint 相对路径已经改为 `checkpoints/fp32/...`，但具体 checkpoint 选择尚未完成。
- 默认数据路径已经改为 `data/full/...`，但完整包数据目录和 manifest 尚未生成。
- 基础 Python 环境缺少 `torch`，后续阶段 9 必须明确环境文件和运行环境。

## 进入下一阶段条件

阶段二可以进入阶段三，前提是用户认可当前判断：

- SCRN 源码迁移范围足够作为后续 BRECQ 依赖基础。
- 数据、checkpoint 和完整评估不要求在阶段二解决。
- `evaluate_scrn_multi.py` 的最终论文表格适配可以留到结果和 README 阶段再收敛。
