# 阶段 11D 核心复现支撑与完整包审计验收

日期：2026-06-10

## 阶段目标

阶段 11D 按用户确认的复现仓库核心要求，审计三项支撑：

- 数据链路。
- 环境链路。
- 结果映射。

本阶段重点回答：给定 GitHub 仓库和完整离线包，用户是否能找到所需数据、模型生成入口、模型测试入口和论文结果来源。

## 新增或修改

新增：

- `docs/repro_audit/FULL_BUNDLE_AUDIT.md`

修改：

- `configs/activation_quantization/ne009/*.json`
- `scrn_brecq/cli/activation_only_quantize_scrn.py`
- `scrn_brecq/cli/materialize_ne008h_activation_selectors.py`
- 完整包 `data/intermediate/scrn_main_test/{clear.npy,noise_and_miss.npy}`
- 完整包 `SHA256SUMS.txt`

## 发现并修复的问题

### P1：默认评估样本缺失

`default_quant_config.json` 和 CLI 默认配置引用：

```text
data/intermediate/scrn_main_test/clear.npy
data/intermediate/scrn_main_test/noise_and_miss.npy
```

阶段 10B 未复制该目录。本阶段已将两个默认评估 `.npy` 补入完整包，并重新生成 SHA256。

### P1：NE009 配置引用不存在的 W4A32 输入

NE009 配置和 CLI 默认常量仍指向：

```text
checkpoints/quantized/w4a32/e007_w4a32_nbitsa4_metadata_seed.pth
```

当前完整包不存在该文件。本阶段已统一改为：

```text
checkpoints/quantized/w4a32-single/weight_recon.pth
```

## 验证结果

- 原始 SEG-Y/SGY：5。
- train/cali/test `.npy`：10750 / 1024 / 478。
- 默认评估 `.npy`：2。
- checkpoint `.pth`：30。
- packed `.bin`：6。
- 完整 `metrics.json`：14。
- 完整 `per_sample_metrics.jsonl`：14。
- verification JSON：15。
- NE008 资源 JSON：3。
- 最终图件：4。
- 配置关键输入字段检查：30 个字段全部存在。
- 主包导入检查：通过。
- 短时间单元测试：96 个测试通过。
- 关键 CLI 和图件脚本 `--help`：通过。
- `SHA256SUMS.txt`：12394 条，`sha256sum -c --quiet` 通过。

## 边界

本阶段没有运行长时间训练、量化、全量 fixed-grid eval 或图件生成。

## 结论

阶段 11D 已完成。当前仓库和完整包在数据链路、环境链路、结果映射三个支撑上已经闭合。下一步可以进入阶段 11E 文档一致性审计，或进入阶段 11G 的低成本分层复现实跑。
