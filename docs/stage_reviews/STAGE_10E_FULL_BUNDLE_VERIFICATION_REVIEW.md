# 阶段 10E 验收：完整包 SHA256 与一致性验证

日期：2026-06-09

## 本阶段目标

- 在完整包根目录生成 `SHA256SUMS.txt`。
- 校验完整包内数据、checkpoint、完整 JSONL、verification、资源分析和最终图件的一致性。
- 确认完整包仍被 Git 忽略，公开 GitHub 区域没有误加入大文件。

## 生成结果

完整包根目录：

```text
bundles/scrn_brecq_repro_full/
```

已生成：

```text
bundles/scrn_brecq_repro_full/SHA256SUMS.txt
```

校验清单统计：

- `SHA256SUMS.txt` 行数：12305。
- 完整包内被校验文件数：12305。
- `SHA256SUMS.txt` 大小：约 `1.8M`。
- 完整包目录大小：约 `6.7G`。
- 校验路径格式：相对完整包根目录的 `./...` 路径。

阶段 11B 后续更新：新增论文原始 W4A8/W4A4 完整包资产后，`SHA256SUMS.txt` 已重新生成并验证通过，当前条目数为 12329。阶段 10E 的 12305 是本阶段完成时的历史记录。

## 一致性验证

执行完整校验：

```bash
sha256sum -c SHA256SUMS.txt
```

结果：

- 命令退出码为 0。
- 所有 12305 个条目均校验成功。

结构数量复核：

| 类别 | 数量 |
| --- | ---: |
| 原始 SEG-Y/SGY | 5 |
| train `.npy` | 10750 |
| calibration `.npy` | 1024 |
| test `.npy` | 478 |
| checkpoint `.pth` | 13 |
| 完整 `per_sample_metrics.jsonl` | 7 |
| 完整评测 `metrics.json` | 7 |
| verification JSON | 6 |
| NE008 资源分析 JSON | 3 |
| 最终实验图件 | 4 |

## 边界检查

- `git status --ignored --short bundles/scrn_brecq_repro_full` 显示完整包目录被忽略。
- 排除 `paper/` 和 `bundles/` 后，公开仓库区域未发现超过 5MB 的文件。
- 源仓库 `SCRN_BRECQ_app` 状态检查无输出。
- 本阶段不生成压缩包，不推送 GitHub，不运行长时间训练、量化或固定网格评估。

## 结论

阶段 10E 已完成完整包 SHA256 生成与一致性验证。当前完整包已具备离线校验能力；后续应进入阶段 10F，生成压缩包、执行发布前最终检查，并处理远端发布准备。
