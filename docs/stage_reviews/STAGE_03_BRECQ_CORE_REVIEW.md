# 阶段三验收：BRECQ 核心源码

## 基本信息

- 阶段编号：3
- 阶段名称：BRECQ 核心源码
- 对应计划：`docs/MIGRATION_PLAN.md` 中“阶段 3：迁移 BRECQ 核心源码”
- 对应提交：本文件所在的阶段三迁移提交
- 审查日期：2026-06-08

## 阶段目标

本阶段目标是迁移 BRECQ 权重量化、激活量化、重构、SCRN 模型加载和部署辅助所需的核心源码，并使这些源码在新仓库包结构下可以导入。

本阶段不解决以下问题：

- 不迁移 BRECQ CLI 命令入口。
- 不迁移量化配置。
- 不迁移校准数据。
- 不迁移 FP32 或量化模型检查点。
- 不迁移 runs、metrics、JSONL 或验证输出。
- 不运行 BRECQ 权重量化、激活量化或大型评估。

## 完成范围

已迁移并适配：

- `scrn_brecq/__init__.py`
- `scrn_brecq/quant/`
- `scrn_brecq/model/`
- `scrn_brecq/utils/`

已更新：

- `MANIFEST_GITHUB.md`
- `docs/MIGRATION_LOG.md`
- `docs/MIGRATION_MANIFEST.md`
- `docs/STAGE_REVIEW_INDEX.md`

## 迁移后结构

```text
scrn_brecq/
  __init__.py
  model/
    __init__.py
    scrn_loader.py
  quant/
    __init__.py
    activation_diagnostics.py
    activation_precision.py
    activation_range.py
    activation_sensitivity.py
    adaptive_rounding.py
    block_recon.py
    data_utils.py
    fold_bn.py
    layer_recon.py
    quant_block.py
    quant_layer.py
    quant_model.py
  utils/
    __init__.py
    io.py
    model_size.py
    packed_deployment.py
    packed_export.py
```

## 文件足够性判断

| 功能块 | 当前文件 | 是否足够 | 依据 | 后续依赖 |
| --- | --- | --- | --- | --- |
| 量化层与量化模块 | `quant/quant_layer.py` | 源码层面足够 | 提供均匀仿射量化、量化模块和直通估计器 | 后续 CLI/config 决定 bitwidth 和粒度 |
| AdaRound | `quant/adaptive_rounding.py` | 源码层面足够 | 提供可学习取整量化器 | 需要校准数据和重构流程调用 |
| 量化块与量化模型 | `quant/quant_block.py`、`quant/quant_model.py` | 源码层面足够 | 提供 SCRN FeatureFusionBlock 包装和整体模型包装 | 依赖阶段二已迁移的 `scrn_repro.model.scrn` |
| BN 折叠 | `quant/fold_bn.py` | 源码层面足够 | 提供 Conv-BN 折叠与替换逻辑 | 后续量化入口决定是否启用 |
| layer/block reconstruction | `quant/layer_recon.py`、`quant/block_recon.py`、`quant/data_utils.py` | 源码层面足够 | 提供输入输出缓存、梯度缓存和重构优化 | 需要校准数据、配置和 CLI 调用 |
| 激活量化分析与混合精度 | `activation_*.py` | 源码层面足够 | 提供激活诊断、范围收集、敏感性和 bitwidth 覆盖逻辑 | 后续配置和结果阶段确认论文实验入口 |
| SCRN checkpoint 加载 | `model/scrn_loader.py` | 源码层面足够 | 可从 FP32 checkpoint 恢复 SCRN 模型和配置 | 阶段 7 需要最终 FP32 checkpoint |
| 模型大小和 packed 部署 | `utils/model_size.py`、`utils/packed_export.py`、`utils/packed_deployment.py` | 源码层面足够 | 提供大小统计、4-bit 打包和 packed 权重恢复逻辑 | 阶段 4/7 需要导出入口和 checkpoint |

阶段三结论：

- 对“BRECQ 核心源码迁移”而言，当前文件集合是核心量化逻辑的最小闭包。
- 对“可重新跑论文量化实验”而言，当前还不够，需要后续 CLI、configs、校准数据、checkpoint 和结果阶段补齐。
- 量化实验谱系不属于阶段三已完成内容，已在阶段 3A 的 `docs/QUANT_EXPERIMENT_OVERVIEW.md` 中单独整理。

## 当前可验证内容

已验证：

- 新包路径下 `scrn_brecq`、`scrn_brecq.quant`、`scrn_brecq.model`、`scrn_brecq.utils` 可导入。
- 核心类 `QuantModule`、`QuantModel`、`AdaRoundQuantizer` 可导入。
- `DEFAULT_RECOMMENDED_SCRN_CHECKPOINT` 已改为新仓库相对路径。
- 迁移源码中没有旧包名 `SCRN_BRECQ_app`。
- 迁移源码中没有本机绝对路径。
- 未迁入 `smoke_check.py`。
- 未迁入 `.npy`、`.pth`、`.jsonl`、`.pyc`。

验证命令：

```bash
python -B -c "import ast, pathlib; [ast.parse(path.read_text(encoding='utf-8'), filename=str(path)) for path in pathlib.Path('scrn_brecq').rglob('*.py')]"
```

结果：无输出，退出码为 0。

导入检查：

```bash
conda run -n quant python -B -c "import scrn_brecq; import scrn_brecq.quant; import scrn_brecq.model; import scrn_brecq.utils"
```

结果：无输出，退出码为 0。

```bash
conda run -n quant python -B -c "from scrn_brecq.quant import QuantModule, QuantModel, AdaRoundQuantizer; from scrn_brecq.utils import build_model_size_report"
```

结果：无输出，退出码为 0。

## 当前不可验证内容

当前不能验证：

- FP32 checkpoint 实际加载。
- BRECQ 权重量化完整流程。
- 激活量化完整流程。
- 混合精度配置是否覆盖论文最终实验。
- packed 导出产物是否能对应论文表格。
- 量化 checkpoint 的验证指标。

原因：

- 阶段三没有迁移 CLI。
- 阶段三没有迁移 configs。
- 阶段三没有迁移校准数据。
- 阶段三没有迁移 FP32 或量化 checkpoint。
- 阶段三没有迁移结果文件。

## 明确排除内容

| 来源 | 处理 | 原因 |
| --- | --- | --- |
| `scrn_brecq/cli/` | 排除本阶段 | 命令入口留到阶段 4 与配置一起迁移 |
| `scrn_brecq/configs/` | 排除本阶段 | 配置需要按论文实验筛选，留到阶段 4 |
| `scrn_brecq/data/` | 排除本阶段 | 核心源码导入不依赖该目录，数据说明和数据清单留到阶段 6 |
| `scrn_brecq/tests/` | 排除本阶段 | 非冒烟测试留到阶段 5 统一处理 |
| `scrn_brecq/runs/` | 排除 | 运行输出不整目录迁移 |
| `scrn_brecq/paper_artifacts/` | 排除本阶段 | 图件脚本和最终图件留到阶段 8 |
| `__pycache__/` | 排除 | 缓存不进入仓库 |

## 风险与待确认问题

- `scrn_loader.py` 默认 checkpoint 现在指向 `checkpoints/fp32/paper5/best.pth`，具体主线 FP32 checkpoint 仍需阶段 7 最终确认。
- `quant/__init__.py` 当前导出较多模块，导入检查已通过，但后续测试阶段仍需针对核心类补更细粒度单元测试。
- 激活量化和 mixed precision 的最终配置边界需要阶段 4 与阶段 7 结合论文结果确认。

## 进入下一阶段条件

阶段三可以进入阶段四，前提是用户认可当前判断：

- BRECQ 核心源码迁移范围足够作为后续 CLI 和配置迁移的基础。
- 不要求在阶段三验证完整量化实验。
- CLI、configs、校准数据、checkpoint 和结果文件留到后续阶段处理。
