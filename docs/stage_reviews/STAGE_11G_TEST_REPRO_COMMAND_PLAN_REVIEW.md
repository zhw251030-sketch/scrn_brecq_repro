# 阶段 11G-L3 测试复现命令计划验收

日期：2026-06-10

## 阶段定位

本阶段只生成测试复现命令计划，不直接运行评估、图件生成、训练、量化或重建。

计划目标是把“给定完整包中的模型和数据后如何复现测试结果”从训练/量化复现中拆出来，优先验证论文表格、指标和图件的测试链路。

## 已完成内容

- 新增 `docs/repro_audit/TEST_REPRO_COMMAND_PLAN.md`。
- 明确测试复现边界：不训练、不量化、不重建、不跑全量 fixed-grid eval。
- 明确当前本地嵌套完整包路径与正式完整包根目录路径的差异。
- 列出第一批 W4A32、W4A8 original、W4A4 original 小样本 fixed-grid eval 命令。
- 记录 FP32 测试复现的现有限制：`evaluate_scrn_multi.py` 当前 preset 路径固定，暂不作为第一批直接实跑对象。
- 记录图件脚本小范围复现的前置条件：需要完整包根目录模式、临时 staging，或用户确认的 ignored 资产软链接方案。

## 结论

- 测试复现第一批建议从三个量化模型小样本 fixed-grid eval 开始。
- 第一批命令输出统一写入 `runs/repro_audit/test_repro/grid_eval/`，不进入 GitHub。
- FP32 与图件脚本暂不伪装成已完成测试复现，后续需要按计划单独处理。

## 未执行内容

- 未运行 W4A32/W4A8/W4A4 小样本 fixed-grid eval。
- 未解析新的 `metrics.json`。
- 未运行 FP32 eval。
- 未运行图件脚本。
- 未修改完整包大文件，未重新生成 `SHA256SUMS.txt`。

## 下一步

经用户确认后，执行第一批三个量化模型小样本 fixed-grid eval，并将结果写入 `docs/repro_audit/REPRO_COMMAND_RESULTS.md` 和新的阶段验收文档。
