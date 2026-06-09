# 脚本覆盖确认计划

> 本计划用于阶段 11 后续审计。目标不是立即运行长时间训练或量化，而是先确认“论文需要的模型如何得到”和“论文需要的结果如何测试”这两条脚本链路是否闭合。

日期：2026-06-10

## 目标

本计划要回答三个问题：

- 论文中的每一类模型，是否都有明确的生成脚本、配置、输入资产和输出位置。
- 论文中的每一类测试结果、表格和图件，是否都有明确的评估或图件脚本。
- 当前 README、复现报告、配置文件和完整包资产，是否能支撑这些脚本按相对路径运行。

脚本覆盖确认完成后，应形成一份正式审计报告：

```text
docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md
```

如发现问题，再进入：

```text
docs/repro_audit/ISSUES_AND_FIXES.md
```

## 后续状态

阶段 11G-L3 已将“测试复现”从训练、量化和重建复现中单独拆出，并生成：

```text
docs/repro_audit/TEST_REPRO_COMMAND_PLAN.md
```

该计划优先复核使用完整包已有 checkpoint 和 test 数据进行测试/评估的链路；第一批 W4A32 single、W4A8 original、W4A4 original 三个量化模型的小样本 fixed-grid eval 已完成。执行中发现并修复 `evaluate_quantized_scrn_grid.py` 的 CPU 参数默认值问题。FP32 测试和图件脚本因路径/参数前置条件单独记录，不直接并入第一批实跑。

## 审计边界

本计划阶段只记录后续怎么检查，不立即执行耗时任务。

默认不做：

- 不启动 SCRN FP32 全量训练。
- 不启动 BRECQ 权重量化长时间重建。
- 不启动 W4A8、W4A4 或 mixed precision 激活量化长时间重建。
- 不启动全量 fixed-grid eval，除非用户明确确认。
- 不修改原仓库 `Project/SCRN_Quant`。
- 不把 checkpoint、完整 JSONL、`.npy`、packed `.bin` 或最终图件加入 GitHub。

允许做的低成本检查：

- 文件存在性检查。
- Python import 检查。
- CLI `--help` 检查。
- 配置路径闭合检查。
- 使用已有 checkpoint 做一次短 verification。
- 使用 1 到 2 个样本做小范围评估或图件脚本试运行，前提是输出目录和耗时已记录。

## 脚本覆盖分层

| 层级 | 名称 | 检查内容 | 是否默认执行 |
| --- | --- | --- | --- |
| L0 | 文件存在性 | 脚本、配置、README 命令和完整包资产是否存在 | 是 |
| L1 | 导入与帮助入口 | `python -m ... --help` 或脚本 `--help` 是否通过 | 是 |
| L2 | 路径闭合 | 配置和默认参数中的输入路径是否能在 GitHub 仓库或完整包中找到 | 是 |
| L3 | 低成本试运行 | 小样本、短路径、只写审计输出目录 | 第一批量化小样本 fixed-grid eval 已执行；后续 FP32/图件仍需确认 |
| L4 | 关键 checkpoint 复核 | 用已有 checkpoint 做 verification 或少量 eval | 用户确认后执行 |
| L5 | 完整复现 | 全量训练、全量量化、全量 fixed-grid eval | 默认不执行，需单独确认 |

## 脚本类别与责任

### 数据准备脚本

| 论文任务 | 脚本 | 主要作用 | 需要确认 |
| --- | --- | --- | --- |
| 原始 SEG-Y 到论文数据集 | `scrn_brecq/cli/prepare_scrn_paper_datasets.py` | 从原始 SEG-Y/SGY 生成论文主线数据集 | README 命令、原始 SEG-Y 路径、输出目录、样本数量 |
| per-patch 归一化数据集 | `scrn_brecq/cli/prepare_per_patch_normalized_datasets.py` | 生成 train/cali/test 三类 per-patch 归一化数据 | 输出是否对应 10750/1024/478 |
| SCRN 基础 patch 准备 | `scrn_repro/cli/prepare_patches.py` | SCRN 原始 patch 准备入口 | 是否属于主线复现或仅作为辅助入口 |

### FP32 模型脚本

| 论文任务 | 脚本 | 主要作用 | 需要确认 |
| --- | --- | --- | --- |
| 训练 FP32 SCRN | `scrn_repro/cli/train_scrn.py` | 得到 FP32 基准 checkpoint | 默认数据路径、输出路径、README 命令、是否支持相对路径 |
| 测试 FP32 SCRN | `scrn_repro/cli/evaluate_scrn_multi.py` | 对 FP32 checkpoint 做多样本评估 | 是否能使用完整包 FP32 checkpoint 和 test 数据 |
| 单模型测试辅助 | `scrn_repro/cli/test_scrn.py` | 对单个模型或样本做基础测试 | 是否进入主线命令，或仅保留为辅助脚本 |

### 权重量化与激活量化脚本

| 论文任务 | 脚本 | 主要作用 | 需要确认 |
| --- | --- | --- | --- |
| W4A32 权重量化 | `scrn_brecq/cli/quantize_scrn.py` | 从 FP32 checkpoint 生成 W4A32 pre/weight/final checkpoint | 默认 FP32 checkpoint、cali 数据、输出路径、配置与 README 一致性 |
| W4A8 原始激活量化 | `scrn_brecq/cli/activation_only_quantize_scrn.py` + `configs/activation_quantization/baseline/w4a8-original.json` | 在 W4A32 基础上生成原始 W4A8 pre/final checkpoint | 必须与 NE000 原始主实验对应，不混入 `w4a8-fixed` |
| W4A4 原始激活量化 | `scrn_brecq/cli/activation_only_quantize_scrn.py` + `configs/activation_quantization/baseline/w4a4-original.json` | 在 W4A32 基础上生成原始 W4A4 pre/final checkpoint | 必须与 NE000 原始主实验对应，不混入 `w4a4-fixed` |
| NE006r A4-G4 低显存参考 | `scrn_brecq/cli/activation_only_quantize_scrn.py` | 生成 group-wise g4 粒度低显存参考模型 | 需区分 NE006r 与普通 W4A4 |
| NE007a/b/c 人工 mixed precision | `scrn_brecq/cli/activation_only_quantize_scrn.py` | 生成人工 mixed precision 结构组合模型 | 需确认配置或命令能表达三个方案 |
| NE009 selector/search realization | `scrn_brecq/cli/materialize_ne008h_activation_selectors.py` + `scrn_brecq/cli/activation_only_quantize_scrn.py` + `configs/activation_quantization/ne009/*.json` | 生成 fixed 或 budget selector realization 配置与模型 | `w4a8-fixed`、`w4a4-fixed` 只作为 NE009 参考，不作为原始主实验 |

### 测试与验证脚本

| 论文任务 | 脚本 | 主要作用 | 需要确认 |
| --- | --- | --- | --- |
| 量化 checkpoint verification | `scrn_brecq/cli/verify_quantized_scrn.py` | 检查 checkpoint 可加载、前向和配置一致性 | 至少覆盖 W4A32、W4A8 original、W4A4 original 的已有 checkpoint |
| 固定网格评估 | `scrn_brecq/cli/evaluate_quantized_scrn_grid.py` | 生成主表 metrics 和完整 per-sample JSONL | README 命令、完整包 test 数据、输出目录是否闭合 |
| 量化评估辅助 | `scrn_brecq/cli/evaluate_quantized_scrn.py` | 对默认样本或单任务做量化模型评估 | 默认输入是否对应完整包 `data/intermediate/scrn_main_test/` |
| 多模型量化评估 | `scrn_brecq/cli/evaluate_quantized_scrn_multi.py` | 批量评估多个量化 checkpoint | 是否在复现报告中需要保留为辅助命令 |
| 量化可视化辅助 | `scrn_brecq/cli/visualize_quantized_scrn_grid.py` | 基于量化 checkpoint 和数据生成网格可视化 | 是否作为图件脚本补充入口 |

### 资源、显存与 packed 部署脚本

| 论文任务 | 脚本或模块 | 主要作用 | 需要确认 |
| --- | --- | --- | --- |
| NE008/NE008H 显存估计 | `scrn_brecq/cli/estimate_deployment_memory.py` | 生成 theoretical ideal_packed protocol-v1 估计 | 需明确这不是 PyTorch fake-quant 实测显存 |
| PyTorch 量化模型显存 profiling | `scrn_brecq/cli/profile_quantized_scrn_memory.py` | 辅助 profiling | 是否为论文主表必需，或只作为诊断辅助 |
| packed 导出 | `scrn_brecq/utils/packed_export.py` | 导出 packed 权重、aux 和 manifest | 若无 CLI，应确认 README 是否只说明已有 packed 资产，不要求从命令行重导出 |
| packed 恢复与部署一致性 | `scrn_brecq/utils/packed_deployment.py` | 从 packed 文件恢复或部署 | 确认 packed 三类目录是否能与该模块对应 |

### 图件脚本

| 论文图件或图件准备 | 脚本 | 主要作用 | 需要确认 |
| --- | --- | --- | --- |
| W4A32 视觉恢复 | `paper_artifacts/experiments/ch4_2_exp01_w4a32_visual_recovery/scripts/make_w4a32_visual_recovery.py` | 生成 W4A32 pre/weight/final 视觉对比候选图 | 使用 `w4a32-single` checkpoint 和完整 JSONL |
| W4A8/W4A4 视觉恢复 | `paper_artifacts/experiments/ch4_3_exp01_w4a8_visual_recovery/scripts/make_activation_visual_recovery.py` | 生成 W4A8 或 W4A4 激活量化视觉恢复图 | W4A8/W4A4 必须指向 original，不指向 fixed |
| 测试集 clean patch atlas | `paper_artifacts/experiments/ch4_common_exp01_testset_clean_patch_atlas/scripts/make_testset_clean_atlas.py` | 生成测试样本浏览图册 | 需确认输入数据路径和输出目录 |
| shot/window 可视化 | `paper_artifacts/experiments/ch4_common_exp02_shot_window_visualization/scripts/make_shot_window_atlas.py` | 基于原始 SEG-Y 生成 shot/window 浏览图 | 需要完整包原始 SEG-Y |
| 整炮恢复图 | `paper_artifacts/experiments/ch4_common_exp03_shots0001_full_shot_recovery/scripts/make_full_shot_recovery.py` | 用滑窗推理生成整炮恢复图 | 需要完整包原始 SEG-Y、测试数据和 checkpoint |
| 指定 patch 对比图 | `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py` | 生成 W4A32/W4A8/W4A4 指定 patch 对比图 | 需要三类 checkpoint、测试数据和完整 JSONL |

## 覆盖矩阵字段

正式审计报告 `SCRIPT_COVERAGE_AUDIT.md` 中，每个任务至少记录以下字段：

| 字段 | 含义 |
| --- | --- |
| `paper_item` | 对应论文表格、图件、模型或诊断项 |
| `script` | 负责该任务的脚本或模块 |
| `config` | 使用的配置文件；没有配置文件则写明命令参数来源 |
| `input_assets` | 需要的 checkpoint、数据集、SEG-Y、JSONL 或 manifest |
| `output_assets` | 预期产生的 checkpoint、metrics、JSONL、图件或 summary |
| `verification_level` | L0 到 L5 的最高已验证层级 |
| `status` | 通过、需修复、需用户确认、非主线辅助 |
| `notes` | 路径调整、口径说明、耗时或 GPU 要求 |

## 具体执行步骤

### 步骤 1：生成脚本总清单

执行只读检查：

```bash
rg --files scrn_repro scrn_brecq paper_artifacts | rg '(cli/|scripts/|packed|export|deploy|visual|eval|verify|train|quantize)'
find configs -maxdepth 4 -type f
rg -n "python -m|conda run|torchrun|make_" README.md docs/REPRODUCTION_REPORT.md docs/REPRODUCTION_FULL_REPORT.md paper_artifacts -g "*.md" -g "*.json"
```

产出：

- `SCRIPT_COVERAGE_AUDIT.md` 的“脚本总清单”部分。
- 标记脚本是否为主线复现必需、图件必需、诊断辅助或历史辅助。

### 步骤 2：建立论文任务到脚本的覆盖矩阵

按以下任务分组建立矩阵：

- 数据准备：原始 SEG-Y 到最终 train/cali/test 数据集。
- FP32：训练、评估、单样本展示。
- W4A32：权重量化、重建前/后评估、视觉对比。
- W4A8 original：激活量化、重建前/后评估、视觉对比。
- W4A4 original：激活量化、重建前/后评估、视觉对比。
- NE006r：A4-G4 低显存参考。
- NE007a/b/c：人工 mixed precision 结果。
- NE009：selector/search realization 主线与可选 anchor。
- packed：W4A32/W4A8/W4A4 部署格式。
- 图件：`paper_artifacts/FIGURE_SOURCE_MAP.md` 中列出的图件脚本。

判定：

- 每个论文主表或主图必须至少有一个脚本覆盖。
- 每个保存的关键 checkpoint 必须至少有一个生成路径和一个测试路径。
- 每个完整包中的 full JSONL 必须能对应一个评估脚本或已有结果来源。

### 步骤 3：做 L1 帮助入口检查

优先检查 README 和报告中实际写出的命令：

```bash
conda run -n quant python -m scrn_brecq.cli.prepare_scrn_paper_datasets --help
conda run -n quant python -m scrn_brecq.cli.prepare_per_patch_normalized_datasets --help
conda run -n quant python -m scrn_repro.cli.train_scrn --help
conda run -n quant python -m scrn_repro.cli.evaluate_scrn_multi --help
conda run -n quant python -m scrn_brecq.cli.quantize_scrn --help
conda run -n quant python -m scrn_brecq.cli.activation_only_quantize_scrn --help
conda run -n quant python -m scrn_brecq.cli.evaluate_quantized_scrn_grid --help
conda run -n quant python -m scrn_brecq.cli.verify_quantized_scrn --help
conda run -n quant python -m scrn_brecq.cli.visualize_quantized_scrn_grid --help
conda run -n quant python -m scrn_brecq.cli.estimate_deployment_memory --help
```

图件脚本检查：

```bash
conda run -n quant python paper_artifacts/experiments/ch4_2_exp01_w4a32_visual_recovery/scripts/make_w4a32_visual_recovery.py --help
conda run -n quant python paper_artifacts/experiments/ch4_3_exp01_w4a8_visual_recovery/scripts/make_activation_visual_recovery.py --help
conda run -n quant python paper_artifacts/experiments/ch4_common_exp01_testset_clean_patch_atlas/scripts/make_testset_clean_atlas.py --help
conda run -n quant python paper_artifacts/experiments/ch4_common_exp02_shot_window_visualization/scripts/make_shot_window_atlas.py --help
conda run -n quant python paper_artifacts/experiments/ch4_common_exp03_shots0001_full_shot_recovery/scripts/make_full_shot_recovery.py --help
conda run -n quant python paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py --help
```

记录：

- 命令。
- 退出码。
- 是否通过。
- 如失败，记录缺失依赖、import 问题或参数解析问题。

### 步骤 4：做 L2 配置与路径闭合检查

检查对象：

- `README.md`
- `docs/REPRODUCTION_REPORT.md`
- `docs/REPRODUCTION_FULL_REPORT.md`
- `configs/default_quant_config.json`
- `configs/activation_quantization/baseline/*.json`
- `configs/activation_quantization/ne009/*.json`
- `paper_artifacts/experiments/*/experiment_info.json`
- `paper_artifacts/FIGURE_SOURCE_MAP.md`

检查规则：

- 公开命令不得依赖 `/home/data1/...`。
- 代码默认路径不得依赖旧包名 `SCRN_BRECQ_app`。
- 主实验 W4A8/W4A4 必须使用 `activation_baseline/w4a8-original` 和 `activation_baseline/w4a4-original`。
- NE009 `w4a8-fixed` 与 `w4a4-fixed` 必须标为 fixed realization，不得混写为原始主实验。
- `configs/activation_quantization/ne009/*.json` 中的 W4A32 输入必须指向 `checkpoints/quantized/w4a32-single/weight_recon.pth`。
- 所有关键输入路径必须能在 GitHub 仓库或完整包内找到。

### 步骤 5：做 L3/L4 低成本复核方案

在用户确认后，只选择少量代表对象执行：

| 对象 | 建议命令类型 | 目的 |
| --- | --- | --- |
| FP32 | `evaluate_scrn_multi` 小样本或已有 metrics 对照 | 确认 FP32 测试脚本可用 |
| W4A32 | `verify_quantized_scrn` | 确认 W4A32 checkpoint 可加载 |
| W4A8 original | `verify_quantized_scrn` 或 1 到 2 样本 grid eval | 确认原始 W4A8 主实验测试链路可用 |
| W4A4 original | `verify_quantized_scrn` 或 1 到 2 样本 grid eval | 确认原始 W4A4 主实验测试链路可用 |
| 图件脚本 | 选 1 个 selected patch 脚本做小范围输出 | 确认图件链路可读 checkpoint、JSONL 和数据 |

输出位置统一使用：

```text
runs/repro_audit/script_coverage/
```

该目录应受 `.gitignore` 保护，不进入 GitHub。若产生需要保留的日志，则只将轻量日志摘要写入 `docs/repro_audit/REPRO_COMMAND_RESULTS.md`。

阶段 11G-L3 第一批量化小样本 fixed-grid eval 的输出位置为：

```text
runs/repro_audit/test_repro/grid_eval/
```

该目录同样受 `.gitignore` 的 `runs/` 规则保护，不进入 GitHub 或完整包。

### 步骤 6：形成问题清单和修复计划

问题分级：

| 等级 | 含义 | 示例 |
| --- | --- | --- |
| P0 | 脚本不存在或无法导入，导致主线复现无法开始 | README 命令指向不存在模块 |
| P1 | 脚本存在但关键输入路径不闭合 | 配置指向缺失 checkpoint |
| P2 | 脚本可用但文档口径不清楚 | W4A4 original 与 w4a4-fixed 说明混乱 |
| P3 | 辅助脚本或体验优化 | 帮助信息不够详细 |

修复顺序：

1. 先修 P0/P1。
2. 再修会误导论文结果口径的 P2。
3. P3 只记录，除非用户确认需要改进。

## 完成标准

脚本覆盖确认完成时，需要满足：

- 每个论文主实验模型都有生成脚本或明确的历史 run 来源说明。
- 每个论文主实验模型都有测试脚本或 verification 路径。
- 每个论文主图都有图件脚本、输入资产和输出边界。
- README 和复现报告中的命令均有对应脚本。
- 关键 CLI 的 `--help` 通过。
- 关键配置输入路径闭合。
- W4A8/W4A4 original 与 NE009 fixed 的口径不再混淆。
- 如有未执行的长时间任务，文档中明确写明“未执行原因”和“执行前需要用户确认的内容”。

## 后续文档更新

完成正式脚本覆盖审计后，需要同步更新：

- `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md`
- `docs/repro_audit/REPRO_COMMAND_RESULTS.md`
- `docs/repro_audit/ISSUES_AND_FIXES.md`
- `README.md`
- `docs/REPRODUCTION_REPORT.md`
- `docs/REPRODUCTION_FULL_REPORT.md`
- `MANIFEST_GITHUB.md`
- `MANIFEST_FULL_BUNDLE.md`
- `docs/MIGRATION_LOG.md`
- `docs/MIGRATION_MANIFEST.md`
