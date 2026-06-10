# 量化实验总览

本文档概括原项目中与论文复现相关的量化实验谱系，并说明当前仓库保留哪些对象。

## 主线实验

| 主线 | 代表对象 | 当前保留内容 |
| --- | --- | --- |
| FP32 基准 | SCRN FP32 | 训练/测试源码、FP32 checkpoint、FP32 指标和图件复现入口 |
| 权重量化 | W4A32 | `quantize_scrn.py`、默认配置、pre/final checkpoint、固定网格 JSONL |
| 原始激活量化 | W4A8 original | baseline 配置、pre/final checkpoint、固定网格 JSONL、视觉图件 |
| 原始激活量化 | W4A4 original | baseline 配置、pre/final checkpoint、固定网格 JSONL、视觉图件 |
| 激活量化诊断 | effective levels、outlier、sensitivity | 轻量摘要和说明，不整目录保留历史 run |
| 粒度优化 | NE006r A4-G4 | 低显存参考 checkpoint、metrics、JSONL |
| 人工 mixed precision | NE007a/b/c original | 结构组合结果、checkpoint、metrics、JSONL |
| 显存约束搜索 | NE009 | selector realization 配置、NE006r-fixed、budget-500、ne007a-fixed 和必要 fixed anchor |
| packed 部署 | W4A32/W4A8/W4A4 packed | packed 文件和恢复一致性相关工具 |

## W4A8/W4A4 与 fixed 后缀

论文主实验中的 `W4A8` 和 `W4A4` 指原始统一激活量化配置：

- `activation_baseline/w4a8-original`
- `activation_baseline/w4a4-original`

NE009 中的 `w4a8-fixed` 和 `w4a4-fixed` 是 selector/search realization 结果：

- `w4a8-fixed`：在 NE009 协议下重新 materialize 的参考对象。
- `w4a4-fixed`：在 W4A4 峰值显存约束下加入局部 A8 的 mixed precision 方案，不应称为纯 W4A4。

## 论文主要数值

| 对象 | final SNR | final SSIM | 角色 |
| --- | ---: | ---: | --- |
| FP32 | 17.8346 | 0.964373 | 全精度基准 |
| W4A32 | 17.7856 | 0.964137 | 权重量化基线 |
| W4A8 original | 17.4495 | 0.962868 | 原始 A8 激活量化 |
| W4A4 original | 12.9150 | 0.939563 | 原始 A4 激活量化 |
| NE006r fixed | 13.8718 | 0.946828 | 低显存参考 |
| budget-500 | 14.4219 | 0.950700 | 500 MiB 预算方案 |
| NE007A fixed | 17.0693 | 0.962188 | W4A4 + 选择性 A8 主方案 |

保留的 selector 结果由完整包 JSONL 和 `results/already/evidence/paper_reproduction_report.json` 中的复现行支撑。其它 NE009 历史候选不进入当前 GitHub 清单或完整包清单。

## 保留边界

GitHub 保留：

- 核心量化源码。
- 主线配置。
- 轻量指标摘要。
- 论文验证脚本。
- 必要说明文档。

完整包保留：

- 必要 checkpoint。
- 完整 JSONL。
- verification 输出。
- packed 部署文件。
- 最终图件。

排除：

- smoke/probe run。
- 失败 run。
- 重复 run。
- 与论文表格和最终图件无关的候选图和缓存。
