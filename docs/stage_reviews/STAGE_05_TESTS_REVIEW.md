# 阶段 5 验收：非冒烟测试

## 基本信息

- 阶段编号：5
- 阶段名称：非冒烟测试
- 对应计划：`docs/MIGRATION_PLAN.md` 中“阶段 5：迁移非冒烟测试”
- 审查日期：2026-06-08

## 阶段目标

本阶段目标是迁移或补齐新仓库中可以短时间运行的非冒烟测试，用于验证 SCRN FP32 评估工具、BRECQ 核心量化逻辑、阶段 4A 主线 CLI/configs 和轻量 packed/memory 工具。

本阶段不解决以下问题：

- 不迁移 smoke test。
- 不迁移需要真实数据集、模型检查点、完整 JSONL 或历史 source run 的测试。
- 不迁移未进入新仓库的 paper_artifacts 图件脚本测试。
- 不运行训练、量化、checkpoint verification、grid eval 或 profiling 长任务。

## 完成范围

已保留阶段二测试：

- `tests/test_evaluate_scrn_multi.py`

已迁移并适配：

- `tests/test_brecq_activation_precision.py`
- `tests/test_brecq_activation_range.py`
- `tests/test_brecq_activation_scale_constraints.py`
- `tests/test_brecq_packed_export.py`
- `tests/test_brecq_packed_deployment.py`
- `tests/test_brecq_evaluate_quantized_scrn_grid.py`
- `tests/test_brecq_evaluate_quantized_scrn_multi.py`
- `tests/test_brecq_verify_quantized_scrn.py`
- `tests/test_brecq_estimate_deployment_memory.py`
- `tests/test_brecq_profile_quantized_scrn_memory.py`

已新建：

- `tests/test_brecq_activation_only_config.py`
- `tests/test_brecq_ne009_selector_manifest.py`

## 迁移后结构

```text
tests/
  README.md
  test_evaluate_scrn_multi.py
  test_brecq_activation_only_config.py
  test_brecq_activation_precision.py
  test_brecq_activation_range.py
  test_brecq_activation_scale_constraints.py
  test_brecq_estimate_deployment_memory.py
  test_brecq_evaluate_quantized_scrn_grid.py
  test_brecq_evaluate_quantized_scrn_multi.py
  test_brecq_ne009_selector_manifest.py
  test_brecq_packed_deployment.py
  test_brecq_packed_export.py
  test_brecq_profile_quantized_scrn_memory.py
  test_brecq_verify_quantized_scrn.py
```

## 文件足够性判断

| 功能块 | 当前文件 | 是否足够 | 依据 | 后续依赖 |
| --- | --- | --- | --- | --- |
| SCRN FP32 评估聚合 | `test_evaluate_scrn_multi.py` | 当前足够 | 已覆盖多模型评估配置、条件网格、聚合指标和 source 映射 | 阶段 6/7 才能验证真实数据和 checkpoint |
| 激活量化核心 | `test_brecq_activation_precision.py`、`test_brecq_activation_range.py`、`test_brecq_activation_scale_constraints.py` | 当前足够 | 覆盖 bitwidth override、range clipping、per-channel/group-wise 和 delta 约束 | 完整量化重跑仍依赖数据和 checkpoint |
| activation-only 配置 | `test_brecq_activation_only_config.py`、`test_brecq_ne009_selector_manifest.py` | 当前足够 | 覆盖 NE009 configs 可解析、selector manifest 与迁移配置一致 | 若阶段 4B 新增配置，需补充测试 |
| 评估与验证 CLI 工具 | `test_brecq_evaluate_quantized_scrn_grid.py`、`test_brecq_evaluate_quantized_scrn_multi.py`、`test_brecq_verify_quantized_scrn.py` | 入口逻辑层面足够 | 覆盖网格条件、指标聚合、CUDA index 解析和 activation bit summary | 真实 checkpoint verification 留到阶段 7 |
| packed 工具 | `test_brecq_packed_export.py`、`test_brecq_packed_deployment.py` | 当前足够 | 覆盖 uint4 pack/unpack、packed export 和 restore | packed checkpoint 和部署结果留到完整包 |
| 显存估计工具 | `test_brecq_profile_quantized_scrn_memory.py`、`test_brecq_estimate_deployment_memory.py` | 轻量逻辑层面足够 | 覆盖模型标签、stage/module role、summary 输出和部署估计公式 | 实测 profiling 仍依赖 GPU 和 checkpoint |

阶段 5 结论：

- 新仓库已具备一组可以短时间运行的非冒烟测试。
- 测试覆盖迁移风险最高的 import、路径适配、配置解析、指标聚合和核心量化辅助逻辑。
- 当前仍不能验证完整论文实验，因为真实数据、checkpoint、结果和图件资产尚未进入对应阶段。

## 当前可验证内容

已验证：

- `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m unittest discover -s tests -p 'test_*.py'`
- 结果：`Ran 77 tests in 0.139s`，`OK`。
- 新测试文件中旧包名、本机绝对路径、`SCRN-main` 和 `smoke_check` 扫描无匹配。
- 测试运行后未生成 `__pycache__`。
- 源仓库状态检查无输出，源仓库未被修改。

## 当前不可验证内容

当前不能验证：

- SCRN 训练是否可从原始 SEG-Y 完整复现。
- BRECQ 权重量化和激活量化长任务是否可完整复现。
- 论文主表指标是否与最终结果文件一致。
- checkpoint verification 是否通过。
- 图件脚本是否能重新生成论文图件。

原因：

- 阶段 5 只负责短时间、确定性的非冒烟测试，不复制或运行大资产。

## 明确排除内容

| 来源 | 处理 | 原因 |
| --- | --- | --- |
| `SCRN_BRECQ_app/scrn_repro/cli/smoke_check.py` | 不迁移 | 用户明确不需要 smoke test |
| `SCRN_BRECQ_app/scrn_brecq/cli/smoke_check.py` | 不迁移 | 用户明确不需要 smoke test |
| `SCRN_BRECQ_app/scrn_brecq/paper_artifacts/tests/` | 不迁移本阶段 | 对应图件脚本尚未迁移，阶段 8 再处理 |
| `test_stratified_scrn_datasets.py`、`test_paper_scrn_datasets.py` | 不迁移本阶段 | 对应数据集生成源码和完整数据尚未迁移，阶段 6 再判断 |
| `test_evaluate_packed_scrn.py`、`test_evaluate_packed_scrn_grid.py` | 不迁移本阶段 | packed eval CLI 未进入阶段 4A |
| 原 `test_materialize_ne008h_activation_selectors.py` | 不整文件迁移 | 会重跑依赖完整历史 NE008H source run 的流程；本阶段改为测试已迁移 manifest/config 一致性 |
| 原 `test_activation_only_quantize_scrn.py` | 不整文件迁移 | 大量引用未迁移旧 E006/E007 配置；本阶段改为测试新仓库 NE009 配置解析 |

## 风险与待确认问题

- 若阶段 4B 继续迁移诊断、消融或图件辅助脚本，需要同步补充对应测试。
- 若阶段 6 迁移数据集生成脚本，可重新评估是否迁移数据集相关测试。
- 阶段 7 需要新增 checkpoint verification 类测试或命令记录，不能用当前轻量测试代替。

## 进入下一阶段条件

阶段 5 可以进入阶段 6，前提是用户认可当前测试边界：

- GitHub 仓库只保留可短时间运行的非冒烟测试。
- 数据、checkpoint、结果、图件脚本相关验证留到后续阶段。
- 不为了测试覆盖率迁移尚未纳入复现主线的历史脚本。
