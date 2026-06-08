# 阶段 10C 验收：完整包模型与结果资产复制

日期：2026-06-09

## 本阶段目标

- 将论文复现必选的 FP32、W4A32 和 NE009 主线模型检查点复制到完整包目录。
- 将论文主表和验证所需的完整 `metrics.json`、`per_sample_metrics.jsonl`、checkpoint verification 原始输出和 NE008 资源分析 JSON 复制到完整包目录。
- 保持 GitHub 仓库只包含轻量源码、配置、文档和摘要，不跟踪 `.pth`、完整 JSONL 或 verification 原始输出。

## 已复制资产

完整包根目录为：

```text
bundles/scrn_brecq_repro_full/
```

已复制 checkpoint：

- `checkpoints/fp32/paper5/best.pth`
- `checkpoints/quantized/w4a32/pre_recon.pth`
- `checkpoints/quantized/w4a32/final.pth`
- `checkpoints/quantized/ne009/w4a4-fixed/`
- `checkpoints/quantized/ne009/w4a8-fixed/`
- `checkpoints/quantized/ne009/ne007a-fixed/`
- `checkpoints/quantized/ne009/ne006r-fixed/`
- `checkpoints/quantized/ne009/budget-500/`

NE009 每个对象只复制：

```text
quantized_scrn_brecq_pre_act_recon.pth
quantized_scrn_brecq.pth
```

已复制完整结果：

- `results_reference/full_jsonl/fp32/`
- `results_reference/full_jsonl/w4a32/`
- `results_reference/full_jsonl/ne009/w4a4-fixed/`
- `results_reference/full_jsonl/ne009/w4a8-fixed/`
- `results_reference/full_jsonl/ne009/ne007a-fixed/`
- `results_reference/full_jsonl/ne009/ne006r-fixed/`
- `results_reference/full_jsonl/ne009/budget-500/`

已复制验证与资源分析：

- `results_reference/verification/w4a32/verification.json`
- `results_reference/verification/ne009/<object_id>/verification_final.json`
- `results_reference/resource_analysis/ne008/model_deployment_estimates.json`
- `results_reference/resource_analysis/ne008/bitwidth_inventory.json`
- `results_reference/resource_analysis/ne008/combined_policy_summary.json`
- `results_reference/full_jsonl/w4a32/summary.md`
- `results_reference/full_jsonl/w4a32/quant_metrics.json`

## 验证结果

- checkpoint `.pth` 数量：13。
- 完整 `per_sample_metrics.jsonl` 数量：7。
- 完整评测 `metrics.json` 数量：7。
- checkpoint verification JSON 数量：6。
- NE008 资源分析 JSON 数量：3。
- checkpoint 目录大小约 `66M`。
- 完整 JSONL 目录大小约 `68M`。
- verification 目录大小约 `120K`。
- resource analysis 目录大小约 `44K`。
- `git status --ignored --short bundles/scrn_brecq_repro_full` 显示完整包目录为忽略状态。

## 明确未复制内容

- 未复制 `w4a32-weight`，因为当前论文主线不需要展示权重重建过程 checkpoint。
- 未复制 `budget-640`、`budget-680`、`ne007g-fixed`、`ne007i-fixed`、`ne007c-fixed`，因为这些是补充 selector 候选，未被确认为完整包必选资产。
- 未复制 `ne007b-fixed` checkpoint 或完整 JSONL，因为当前只保留其轻量负结果摘要。
- 未复制任何完整 run 目录、重复 run、失败 run、临时 probe run、smoke run、预测 `.npy` 或缓存。

## 边界

- 本阶段复制的大文件只进入 `bundles/scrn_brecq_repro_full/`，不进入 GitHub。
- 本阶段不生成 `SHA256SUMS.txt`，校验和留到阶段 10E。
- 本阶段不复制最终图件，留到阶段 10D。
- 本阶段不重新运行训练、量化、固定网格评估或 checkpoint verification。

## 结论

阶段 10C 已完成完整包模型与结果资产复制。当前完整包已包含数据、主线 checkpoint、完整 JSONL、checkpoint verification 和资源分析文件；后续应进入阶段 10D，复制或确认最终论文图件。
