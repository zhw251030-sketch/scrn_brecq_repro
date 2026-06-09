# 阶段 11C 论文模型资产补齐审计验收

日期：2026-06-09

## 阶段目标

阶段 11C 目标是根据论文复现真实需要，重新检查模型资产闭包是否足够，尤其区分原始 W4A8/W4A4、NE009 fixed realization、原始 NE006r、原始 NE007a/b/c、W4A32 单卡/分布式来源和 packed 部署格式。

本阶段不复制大文件、不删除大文件、不修改原仓库。

## 本阶段新增文件

- `docs/repro_audit/PAPER_MODEL_ASSET_ALIGNMENT_AUDIT.md`

## 已完成检查

- 原仓库只读状态检查通过。
- 新仓库阶段开始前 `git status --short` 为干净。
- 用户列出的 FP32、W4A32、原始 W4A8、原始 W4A4、原始 NE006r、原始 NE007a/b/c、NE009 主线与可选对象 checkpoint 均已确认存在。
- 原始 NE006r、原始 NE007a/b/c、NE009 各对象均已确认存在 verification 和 grid478 eval 旁证。
- W4A32/W4A8/W4A4 packed 部署格式目录已确认存在，且均包含 `weights.bin`、`aux_fp32.bin`、`manifest.json`、`summary.json`。
- 当前完整包已确认没有 packed 部署格式目录。
- 当前完整包已确认未独立保留原始 NE006r rerun2 与原始 NE007a/b/c。
- 当前完整包已确认 W4A32 使用分布式 run 资产，且未包含 `quantized_scrn_brecq_weight_recon.pth`。

## 当前结论

当前完整包仍需补齐确认，不能直接进入最终发布。

重点原因：

- 论文图件和源日志反复引用 W4A32 单卡 run `20260509_144941_normalized_w4a32_1024cali_w20000_single_gpu1`，而当前完整包 W4A32 来自分布式 run `20260509_182611_normalized_w4a32_1024cali_w20000_dist4_bsz32_global128`。
- 原始 NE006r rerun2 是 A4-G4 低显存参考，不等同于 NE009 `ne006r-fixed`。
- 原始 NE007a/b/c 是人工 mixed precision 结构组合实验，不等同于 NE009 fixed realization。
- `w4a4-fixed` 与 `w4a8-fixed` 不应作为原始 W4A4/W4A8 主实验来源；它们只能作为 NE009 selector/search realization 参考或诊断对象。
- 如果论文保留 packed 存储组成、导出或恢复一致性，完整包还应补入 W4A32/W4A8/W4A4 packed 目录。

## 未执行内容

- 未复制新的 checkpoint、JSONL、packed `.bin` 或图件。
- 未删除当前完整包中的 NE009 `w4a4-fixed` 或 `w4a8-fixed`。
- 未重新生成 `SHA256SUMS.txt`。
- 未启动训练、量化或 grid eval。

## 后续建议

进入下一轮前应由用户确认：

- W4A32 是否切换为单卡 run，分布式 run 是否保留为旁证。
- 原始 NE006r rerun2 是否进入完整包。
- 原始 NE007a、NE007b、NE007c 是否全部进入完整包。
- packed 三类目录是否进入完整包。
- NE009 `w4a4-fixed`、`w4a8-fixed`、`ne007c-fixed` 的完整大文件保留级别。

确认后再执行大文件补复制，并在复制后重新生成 SHA256。

## 后续更新

用户确认补齐清单后，阶段 11C 后续已执行大文件补复制：

- W4A32 主来源已补齐为单卡 run，并保留分布式 run 为旁证。
- 原始 NE006r rerun2、原始 NE007a/b/c 和 W4A32/W4A8/W4A4 packed 目录已进入完整包。
- 完整包 `SHA256SUMS.txt` 已重新生成并校验通过，阶段 11C 后续完成时条目数为 12392；阶段 11D 补齐默认评估样本后，当前条目数为 12394。

执行详情见 `docs/stage_reviews/STAGE_11C_FULL_BUNDLE_MODEL_ASSET_COMPLETION_REVIEW.md`。
