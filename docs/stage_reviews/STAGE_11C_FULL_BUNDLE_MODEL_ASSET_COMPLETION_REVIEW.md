# 阶段 11C 后续完整包模型资产补齐验收

日期：2026-06-09

## 阶段目标

根据用户确认的推荐清单，将论文复现真正需要但阶段 10C/11B 尚未进入完整包的模型、结果、verification 和 packed 部署格式补入 `bundles/scrn_brecq_repro_full/`。

本阶段只写入新仓库完整包目录和公开文档；原仓库继续只读。

## 新增完整包资产

W4A32 单卡主来源：

- `checkpoints/quantized/w4a32-single/`
- `results_reference/full_jsonl/w4a32-single/`
- `results_reference/verification/w4a32-single/`

原始 A4-G4 低显存参考：

- `checkpoints/quantized/activation_granularity/ne006r-rerun2/`
- `results_reference/full_jsonl/activation_granularity/ne006r-rerun2/`
- `results_reference/verification/activation_granularity/ne006r-rerun2/`

原始人工 mixed precision：

- `checkpoints/quantized/mixed_precision/ne007a-original/`
- `checkpoints/quantized/mixed_precision/ne007b-original/`
- `checkpoints/quantized/mixed_precision/ne007c-original/`
- `results_reference/full_jsonl/mixed_precision/ne007a-original/`
- `results_reference/full_jsonl/mixed_precision/ne007b-original/`
- `results_reference/full_jsonl/mixed_precision/ne007c-original/`
- `results_reference/verification/mixed_precision/ne007a-original/`
- `results_reference/verification/mixed_precision/ne007b-original/`
- `results_reference/verification/mixed_precision/ne007c-original/`

packed 部署格式：

- `checkpoints/packed/w4a32/`
- `checkpoints/packed/w4a8/`
- `checkpoints/packed/w4a4/`

## 数量复核

补齐后完整包数量为：

| 类型 | 数量 |
| --- | ---: |
| 原始 SEG-Y/SGY | 5 |
| train `.npy` | 10750 |
| calibration `.npy` | 1024 |
| test `.npy` | 478 |
| checkpoint `.pth` | 30 |
| packed `.bin` | 6 |
| 完整 `per_sample_metrics.jsonl` | 14 |
| 完整 `metrics.json` | 14 |
| verification JSON | 15 |
| NE008 资源 JSON | 3 |
| 最终实验图件 | 4 |

## SHA256

已重新生成：

```text
bundles/scrn_brecq_repro_full/SHA256SUMS.txt
```

阶段 11C 后续完成时条目数：12392。阶段 11D 补齐默认评估样本后，当前条目数为 12394。

校验命令：

```bash
sha256sum -c --quiet SHA256SUMS.txt
```

校验结果：通过，命令退出码为 0。

## 公开说明同步

- W4A32 图件实验元信息已切换到 `checkpoints/quantized/w4a32-single/` 和 `results_reference/full_jsonl/w4a32-single/`。
- W4A8/W4A4 图件实验中的 W4A32 final 对照 checkpoint 已切换到 `checkpoints/quantized/w4a32-single/final.pth`。
- `paper_artifacts/FIGURE_SOURCE_MAP.md` 已同步 W4A32 单卡主来源。

## 保留与未复制

- 原 `checkpoints/quantized/w4a32/` 和 `results_reference/full_jsonl/w4a32/` 未删除，保留为 W4A32 分布式重跑旁证。
- NE009 `w4a4-fixed` 与 `w4a8-fixed` 未删除，继续作为 selector/search realization 参考或诊断 anchor。
- NE009 `ne007c-fixed` checkpoint 与完整 JSONL 本轮未复制，仍作为可选高质量 anchor。
- `budget-640`、`budget-680`、`ne007g-fixed`、`ne007i-fixed`、`ne007b-fixed` checkpoint 和完整 JSONL 未复制。
- 未复制任何完整 run 目录、预测 `.npy`、失败 run、临时 probe run、smoke run 或缓存。

## 结论

阶段 11C 后续模型资产补齐已完成。当前完整包已包含 W4A32 单卡主来源、原始 NE006r、原始 NE007a/b/c 和 packed 三类目录；SHA256 已重新生成并校验通过。下一步可以进入阶段 11D 完整包审计，检查目录结构、数量、文档口径和发布边界。
