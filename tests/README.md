# 测试目录说明

`tests/` 存放仓库整理后保留的短时间、确定性、CPU 兼容回归测试。测试目标不是启动完整训练或长时间量化，而是保护源码、配置、路径、论文图表验证脚本和关键量化工具不被整理过程破坏。

本目录不保留 smoke test、临时 smoke 命令或 smoke run 产物。

## 目录职责

| 目录 | 作用 |
| --- | --- |
| `repository/` | 仓库结构和文件职责索引约束。 |
| `reproduction/` | 论文图件、表格验证和表格对照报告脚本测试。 |
| `scrn/` | SCRN FP32 评估入口和固定退化网格逻辑测试。 |
| `data/` | 论文数据集生成和 per-patch absmax 归一化测试。 |
| `brecq/` | BRECQ 量化配置、激活量化、固定网格评估、checkpoint 验证、显存估计和 packed 工具测试。 |

## 文件职责

| 文件 | 作用 |
| --- | --- |
| `__init__.py` | 测试包初始化，保证 `unittest discover` 可递归发现子目录测试。 |
| `repository/__init__.py` | 仓库结构测试子包初始化。 |
| `repository/test_repository_file_role_index.py` | 校验 `docs/FILE_ROLE_INDEX.md` 覆盖所有 Git 跟踪文件。 |
| `reproduction/__init__.py` | 论文复现输出测试子包初始化。 |
| `reproduction/test_verify_paper_tables.py` | 测试论文表格验证脚本和关键结果行。 |
| `reproduction/test_verify_paper_reproduction.py` | 测试论文图表总验证脚本。 |
| `reproduction/test_export_paper_table_comparison.py` | 测试表格对照 Markdown 导出脚本。 |
| `reproduction/test_figure_reproduction_selected_patch_visual_recovery.py` | 测试最终 selected-patch 图脚本的样本、文件名和输出策略。 |
| `scrn/__init__.py` | SCRN FP32 测试子包初始化。 |
| `scrn/test_evaluate_scrn_multi.py` | 测试 FP32 多条件固定退化评估入口。 |
| `data/__init__.py` | 数据集测试子包初始化。 |
| `data/test_paper_scrn_datasets.py` | 测试论文数据集生成、能量过滤、校准抽样和 manifest 逻辑。 |
| `data/test_per_patch_normalization.py` | 测试 per-patch absmax 归一化数据生成逻辑。 |
| `brecq/__init__.py` | BRECQ 量化测试子包初始化。 |
| `brecq/test_activation_only_config.py` | 测试激活量化配置解析、默认路径和 NE009 配置加载。 |
| `brecq/test_ne009_selector_manifest.py` | 测试 NE009 selector manifest 与迁移配置一致性。 |
| `brecq/test_activation_precision.py` | 测试 mixed precision 激活 bitwidth override。 |
| `brecq/test_activation_range.py` | 测试激活范围初始化、截断、MSE grid、per-channel 和 group-wise 逻辑。 |
| `brecq/test_activation_scale_constraints.py` | 测试激活量化尺度约束和非正 delta 修正。 |
| `brecq/test_eval_helpers.py` | 测试量化评估共享工具和 CUDA 设备选择。 |
| `brecq/test_evaluate_quantized_scrn_grid.py` | 测试量化固定退化网格评估入口、指标行和聚合逻辑。 |
| `brecq/test_verify_quantized_scrn.py` | 测试量化 checkpoint verification 参数和激活量化统计。 |
| `brecq/test_estimate_deployment_memory.py` | 测试论文资源表使用的理论峰值显存估计。 |
| `brecq/test_packed_export.py` | 测试 packed 权重导出。 |
| `brecq/test_packed_deployment.py` | 测试 packed 权重恢复和部署等价性。 |

## 运行方式

```bash
PYTHONDONTWRITEBYTECODE=1 python -B -m unittest discover -s tests -p 'test_*.py'
```

该命令应在不依赖大数据、checkpoint 和 GPU 的情况下完成。
