# 阶段 4A 验收：主线量化 CLI 与配置

## 基本信息

- 阶段编号：4A
- 阶段名称：主线量化 CLI 与配置
- 对应计划：`docs/MIGRATION_PLAN.md` 中“阶段 4：迁移命令入口、配置和轻量脚本”
- 审查日期：2026-06-08

## 阶段目标

本阶段目标是迁移论文复现主线需要的 BRECQ 命令入口、NE009 selector realization 配置、默认权重量化配置，以及这些入口直接依赖的轻量辅助源码。

本阶段不解决以下问题：

- 不迁移模型检查点。
- 不迁移校准数据集、测试数据集或原始 SEG-Y。
- 不迁移完整 JSONL、验证结果或历史 run。
- 不运行长时间权重量化、激活量化、网格评估或显存 profiling。
- 不整目录迁移所有历史 CLI，只迁移第一批主线入口和依赖闭包。

## 完成范围

已新增或迁移：

- `scrn_brecq/cli/__init__.py`
- `scrn_brecq/cli/quantize_scrn.py`
- `scrn_brecq/cli/activation_only_quantize_scrn.py`
- `scrn_brecq/cli/evaluate_quantized_scrn.py`
- `scrn_brecq/cli/evaluate_quantized_scrn_multi.py`
- `scrn_brecq/cli/evaluate_quantized_scrn_grid.py`
- `scrn_brecq/cli/verify_quantized_scrn.py`
- `scrn_brecq/cli/materialize_ne008h_activation_selectors.py`
- `scrn_brecq/cli/profile_quantized_scrn_memory.py`
- `scrn_brecq/cli/estimate_deployment_memory.py`
- `scrn_brecq/data/__init__.py`
- `scrn_brecq/data/calibration_loader.py`
- `configs/default_quant_config.json`
- `configs/activation_quantization/ne009/*.json`

已更新：

- `docs/MIGRATION_PLAN.md`
- `docs/STAGE_REVIEW_INDEX.md`
- `docs/MIGRATION_LOG.md`
- `docs/MIGRATION_MANIFEST.md`
- `MANIFEST_GITHUB.md`
- `MANIFEST_FULL_BUNDLE.md`

## 迁移后结构

```text
configs/
  default_quant_config.json
  activation_quantization/
    ne009/
      budget-500.json
      budget-640.json
      budget-680.json
      ne006r-fixed.json
      ne007a-fixed.json
      ne007b-fixed.json
      ne007c-fixed.json
      ne007g-fixed.json
      ne007i-fixed.json
      selector_manifest.json
      w4a4-fixed.json
      w4a8-fixed.json
scrn_brecq/
  cli/
    __init__.py
    activation_only_quantize_scrn.py
    estimate_deployment_memory.py
    evaluate_quantized_scrn.py
    evaluate_quantized_scrn_grid.py
    evaluate_quantized_scrn_multi.py
    materialize_ne008h_activation_selectors.py
    profile_quantized_scrn_memory.py
    quantize_scrn.py
    verify_quantized_scrn.py
  data/
    __init__.py
    calibration_loader.py
```

## 文件足够性判断

| 功能块 | 当前文件 | 是否足够 | 依据 | 后续依赖 |
| --- | --- | --- | --- | --- |
| 权重量化入口 | `quantize_scrn.py`、`default_quant_config.json` | 源码和配置入口层面足够 | 已迁移默认配置，旧包名和默认路径改为新仓库相对路径 | FP32 checkpoint、校准数据和阶段 9 README 命令 |
| 激活量化入口 | `activation_only_quantize_scrn.py`、`ne009/*.json` | 主线配置层面足够 | 已覆盖 W4A8、W4A4、NE006R、NE007、budget selector 配置 | W4A32 权重量化 checkpoint、校准数据、阶段 7 结果核对 |
| 评估与验证入口 | `evaluate_quantized_scrn.py`、`evaluate_quantized_scrn_multi.py`、`evaluate_quantized_scrn_grid.py`、`verify_quantized_scrn.py` | 入口层面足够 | 已通过帮助命令检查，默认测试数据路径改为相对路径 | 量化 checkpoint、测试数据和结果输出目录 |
| selector materialization | `materialize_ne008h_activation_selectors.py`、`selector_manifest.json` | 当前足够保留主线 provenance | 已保留 selector manifest 和配置闭包 | 若要重跑 materialization，需要 NE008H source run 结果进入完整包 |
| 显存与部署估计 | `profile_quantized_scrn_memory.py`、`estimate_deployment_memory.py` | 轻量脚本层面足够 | 满足论文显存分析链条的入口依赖 | 历史 profiling JSONL 或重新运行 profiling |
| 校准数据加载 | `scrn_brecq/data/calibration_loader.py` | 源码层面足够 | 仅保留轻量 loader，默认校准数据目录为相对路径 | 阶段 6 完整包数据 |

阶段 4A 结论：

- 主线量化 CLI、论文必要 NE009 配置和直接依赖的轻量 loader 已经整理完成。
- 当前还不能说“量化实验全部整理完成”，因为 checkpoint、校准数据、评估数据、结果 JSONL 和最终表格指标仍未迁移。
- 阶段 4 是否还需要第二批，取决于用户是否希望额外保留历史消融、诊断或图件辅助脚本。

## 当前可验证内容

已验证：

- `rg -n "SCRN_BRECQ_app|/home/data1|SCRN_Quant|SCRN-main|smoke_check|__pycache__" scrn_brecq/cli scrn_brecq/data configs` 无匹配。
- `python -B -m py_compile scrn_brecq/cli/*.py scrn_brecq/data/*.py` 通过。
- 所有 `configs/**/*.json` 可被 `json.loads` 解析。
- `conda run -n quant python -B -c ...` 可导入阶段 4A 主要 CLI 与 `scrn_brecq.data`。
- 已检查主线 CLI 的 `--help`，命令参数可正常解析。
- `.npy`、`.pth`、`.pt`、`.ckpt`、`.segy`、`.sgy`、`.jsonl` 未进入本阶段迁移目录。
- 源仓库状态检查无输出，源仓库未被修改。

## 当前不可验证内容

当前不能验证：

- W4A32 权重量化是否能完整重跑。
- W4A8、W4A4、NE007、budget selector 配置是否能产生论文表格数值。
- checkpoint verification 是否与论文最终口径一致。
- deployment memory 估计是否能复现论文表格。

原因：

- 本阶段只迁移轻量源码和配置，没有迁移完整包中的数据、checkpoint、JSONL 和 profiling 结果。
- 阶段 7 仍需核对论文指标口径，不能直接用配置文件存在来判断结果可复现。

## 明确排除内容

| 来源 | 处理 | 原因 |
| --- | --- | --- |
| `SCRN_BRECQ_app/scrn_brecq/runs/` | 不迁移 | 大型运行输出后续阶段只选论文必要结果 |
| `SCRN_BRECQ_app/scrn_brecq/configs/activation_quantization/` 中非 NE009 配置 | 不迁移本批 | 本批优先保留论文主线 selector realization 配置 |
| 历史临时 probe 或失败运行脚本 | 不迁移本批 | 避免把开发噪音带入公开复现仓库 |
| 校准和测试 NumPy 数据 | 不迁移本批 | 大文件只进入完整包，阶段 6 处理 |
| 模型检查点 | 不迁移本批 | 大文件只进入完整包，阶段 7 处理 |
| 冒烟测试入口和冒烟 run | 不迁移 | 符合用户约束和迁移协议 |

## 风险与待确认问题

- `selector_manifest.json` 保留了历史 source run 的相对路径，GitHub 中只有 provenance，不包含这些运行输出；阶段 7 需要决定是否把其中必要 source run 结果放入完整包。
- `profile_quantized_scrn_memory.py` 和 `estimate_deployment_memory.py` 依赖结果或 checkpoint 才能产生论文级验证，当前只能验证入口可用。
- 论文 W4A8/W4A4 指标与部分历史日志存在口径差异，阶段 7 必须逐表确认最终指标来源。
- 还需要决定是否执行阶段 4B，补充诊断、消融或图件辅助脚本。

## 进入下一阶段条件

阶段 4A 可以提交并进入审查，前提是用户认可当前边界：

- 主线 CLI/configs 已经作为第一批完成。
- 数据、checkpoint 和结果继续留到阶段 6/7。
- 若需要补充更多历史脚本，应作为阶段 4B 单独列清单、确认后再迁移。
