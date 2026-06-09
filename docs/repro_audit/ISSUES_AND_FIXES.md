# 问题与修复记录

日期：2026-06-10

## 当前结论

阶段 11 脚本覆盖审计和阶段 11E 文档一致性审计未保留未修复的 P0/P1 问题。

阶段 11G-L3 第一批小样本 fixed-grid eval 发现一个 P1 级 CLI 参数问题，已修复并补充单元测试。阶段 11G 第六批 full-shot 图件复现又发现一个同类 P1 级 CPU 参数问题，已修复并补充单元测试。当前保留两个脚本覆盖非阻塞问题；阶段 11E 发现的文档一致性问题已修正。

## 问题分级

| 等级 | 含义 |
| --- | --- |
| P0 | 导致仓库不能安装、不能导入、完整包不能校验或主流程无法运行 |
| P1 | 导致关键复现命令失败、结果无法追踪或论文主表/图件无法对应 |
| P2 | 文档或配置组织不够清楚，可能影响复现者理解 |
| P3 | 可选优化或辅助体验改进 |

## 问题清单

| 编号 | 等级 | 状态 | 问题 | 影响 | 建议处理 |
| --- | --- | --- | --- | --- | --- |
| SC-P2-001 | P2 | 待确认 | NE006r 与 NE007a/b/c original 的精确配置目前保存在完整包 checkpoint 目录的 `quant_config.json`，GitHub `configs/` 下没有单独公开配置 | 完整包复现链路可追踪；GitHub-only 查看时不够直观 | 后续可考虑从完整包 `quant_config.json` 提炼轻量配置到 `configs/activation_quantization/activation_granularity/` 和 `configs/activation_quantization/mixed_precision/` |
| SC-P3-001 | P3 | 记录 | packed 导出和恢复目前是 `scrn_brecq/utils/packed_export.py`、`scrn_brecq/utils/packed_deployment.py` 模块级工具，没有独立 CLI | 不影响已有 packed 资产和论文结果；若复现者要重新导出 packed，需要读模块接口 | 后续可考虑增加 README 示例或新增 packed export/restore CLI |
| TR-P1-001 | P1 | 已修复 | `evaluate_quantized_scrn_grid.py` 默认 `--cuda-device-index=1`，导致 `--device cpu` 小样本 fixed-grid eval 仍传入 CUDA index 并失败 | 阻塞 CPU 模式测试复现命令，影响阶段 11G-L3 第一批小样本评估 | 已将默认值改为 `None`，并新增 `test_parser_allows_cpu_without_cuda_device_index`；三组 CPU 小样本 fixed-grid eval 已通过 |
| TR-P1-002 | P1 | 已修复 | `make_full_shot_recovery.py` 默认 `--cuda-device-index=1`，导致 `--device cpu` full-shot 图件复现仍传入 CUDA index 并失败 | 阻塞 CPU 模式 W4A32 full-shot 图件复现，影响论文图件测试链路 | 已新增 `cuda_device_index_for_eval()`，非 CUDA 设备返回 `None`；新增 `tests/test_paper_artifact_full_shot_recovery.py`；W4A32 full-shot CPU 复现已通过 |
| DOC-P2-001 | P2 | 已修复 | 精简复现报告仍写最终图件复制留到阶段 10 | 可能误导读者认为最终图件尚未复制 | 已改为阶段 10D 已复制，阶段 11 脚本覆盖审计已确认图件脚本 `--help` |
| DOC-P2-002 | P2 | 已修复 | 最终图件 manifest 中“后续完整包应放入”与已复制状态冲突 | 可能误导读者认为完整包图件仍未闭合 | 已改为阶段 10D 已按用户确认复制 |
| DOC-P2-003 | P2 | 已修复 | 完整包资产计划仍有“复制前再次确认”和阶段 10 前置确认语气 | 当前状态与历史计划混杂 | 已改为已复制最终图件和完整包阶段执行状态 |
| DOC-P2-004 | P2 | 已修复 | 迁移计划当前下一步仍写建议进入 11E | 与当前 11E 执行状态不一致 | 已改为 11E 执行后建议 L4 或 11F |

## 已完成修复

- `DOC-P2-001` 至 `DOC-P2-004` 已在阶段 11E 文档一致性审计中修复。
- `TR-P1-001` 已在阶段 11G-L3 第一批测试复现实跑中修复，验证命令包括：
  - `MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B -m unittest tests.test_brecq_evaluate_quantized_scrn_grid`
  - W4A32 single、W4A8 original、W4A4 original 三个 CPU 小样本 fixed-grid eval 命令。
- `TR-P1-002` 已在阶段 11G 第六批 common atlas 与 full-shot 图件复现中修复，验证命令包括：
  - `MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B -m unittest tests.test_paper_artifact_full_shot_recovery`
  - `MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B paper_artifacts/experiments/ch4_common_exp03_shots0001_full_shot_recovery/scripts/make_full_shot_recovery.py --device cpu`
