# 仓库结构瘦身审计

日期：2026-06-10

## 审计目标

本阶段进入整理工作。判断标准不是“原仓库里出现过”，而是某个目录或文件是否服务以下论文复现目标：

- 表格复现：论文固定退化质量表、主汇总表、资源表、敏感性分析表、粒度优化表、混合精度表和显存约束表。
- 图件复现：`fp32_example.png`、`w4a32_visual_results.png`、`w4a8_visual_results.png`、`w4a4_visual_results.png`。
- 运行入口：能训练或加载 FP32，能生成/加载 W4A32、W4A8、W4A4、NE009 相关模型，能评估表格结果，能生成最终图件。
- 发布边界：GitHub 只放源码、配置、轻量结果、测试和说明；完整包放数据、checkpoint、full JSONL、最终图件和 SHA256。

本阶段只做审计和候选清单，不删除文件。根据既有迁移协议，删除或移动新仓库文件前需要先列出候选并确认。

## 当前状态证据

| 项目 | 当前结果 | 说明 |
| --- | --- | --- |
| Git 工作区 | 干净 | 阶段 11K 提交后无未提交变更 |
| Git 跟踪文件数 | 249 | `git ls-files | wc -l` |
| Git 跟踪文件总体量 | 约 2.6 MiB | `git ls-files | xargs du -ch` |
| 本地工作区总体量 | 约 7.0 GiB | 主要来自 ignored `bundles/` |
| `bundles/` | 约 6.9 GiB | 完整包资产，不属于 GitHub 跟踪仓库 |
| `paper_artifacts/` | 约 63 MiB | 主要是 ignored 候选图件输出 |
| `paper/` | 约 9.1 MiB | 当前被 `.gitignore` 忽略，只作为论文正文和最终图参考 |
| `docs/stage_reviews/` | 38 个文件 | 阶段验收历史，公开发布时可能过重 |
| `paper_artifacts/experiments/` | 53 个 Git 跟踪文件 | 包含最终图脚本、历史候选脚本和辅助脚本 |

## 复现目标对仓库内容的硬性要求

### 表格目标

论文正文中实际需要支撑的表格包括：

- 数据与训练配置：`tab:dataset_split`、`tab:train_dataset_source_energy`、`tab:test_dataset_source_energy`、`tab:scrn_model_config`、`tab:fp32_train_config`、`tab:quant_model_config`、`tab:weight_recon_config`、`tab:act_recon_config`。
- 质量主表：`tab:fp32_baseline_results`、`tab:w4a32_overall_results`、`tab:w4a8_overall_results`、`tab:w4a4_overall_results`、`tab:quant_main_summary`。
- 资源与部署表：`tab:w4a32_storage_stats`、`tab:w4a32_storage_components`、`tab:w4a8_resource_results`、`tab:w4a4_resource_results`。
- 激活诊断和优化表：`tab:w4a4_w4a8_effective_levels`、`tab:w4a4_outlier_layers`、`tab:w4a4_sensitivity`、`tab:w4a4_granularity_results`。
- 混合精度与显存约束表：`tab:mixed_precision_results`、`tab:memory_constrained_results`。

因此只保留 `scripts/verify_paper_tables.py` 还不够。它已经闭合质量主表，但资源、诊断、敏感性、粒度、mixed precision 和显存约束表仍需要轻量摘要、来源映射或完整包原始 JSON 支撑。

### 图件目标

最终论文实验图只有四张：

| 图件 | 必要脚本或入口 | 当前复现状态 |
| --- | --- | --- |
| `fig:fp32_example` | `scrn_repro.cli.test_scrn --save-figure` | 阶段 11I 已 SHA256 一致 |
| `fig:w4a32_visual_results` | `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py --patch-preset paper-final` | 阶段 11H/11J 已 SHA256 一致 |
| `fig:w4a8_visual_results` | 同上，`figure-set=w4a8`，patch 为 `test_000320/344/359` | 阶段 11H/11J 已 SHA256 一致 |
| `fig:w4a4_visual_results` | 同上，`figure-set=w4a4`，patch 为 `test_000376/388/397` | 阶段 11H/11J 已 SHA256 一致 |

单炮/full-shot、clean atlas、shot window atlas 和旧专用视觉脚本都不是最终论文图件完成证据。阶段 13A 已新增 `scripts/verify_paper_reproduction.py`，用于把论文主表验证和四张最终实验图 SHA256 验证合并为一个整理验收入口。

## 顶层目录职责

| 路径 | 当前职责 | GitHub 保留判断 | 完整包判断 | 瘦身意见 |
| --- | --- | --- | --- | --- |
| `README.md` | 公开复现入口 | 必须保留 | 保留 | 后续发布前再压缩成最终用户 README |
| `environment.yml`、`requirements.txt` | 精简环境 | 必须保留 | 保留 | 保留 |
| `MANIFEST_GITHUB.md` | 公开仓库边界 | 必须保留 | 保留 | 可在最终发布时精简 |
| `MANIFEST_FULL_BUNDLE.md` | 完整包边界 | 必须保留 | 保留 | 保留 |
| `scrn_repro/` | FP32 SCRN 数据、模型、训练、测试 | 必须保留 | 保留 | 保留 |
| `scrn_brecq/` | BRECQ 量化、评估、导出和验证 | 必须保留 | 保留 | 保留，但后续可检查辅助 CLI 是否都进入 README |
| `configs/` | 量化和 NE009 配置 | 必须保留一部分 | 保留 | 见配置瘦身表 |
| `scripts/` | 仓库级验证脚本 | 必须保留 | 保留 | `verify_paper_tables.py` 保留，阶段 12B-1 已删除冗余 `.gitkeep` |
| `tests/` | 非冒烟回归测试 | 建议保留 | 保留 | 若删除辅助图件脚本，对应测试同步删除 |
| `data/` | 数据说明和完整包挂载位置 | 必须保留 README/manifest | 完整包放数据本体 | 保留目录锚点和说明 |
| `checkpoints/` | checkpoint 说明和完整包挂载位置 | 必须保留 README/锚点 | 完整包放 checkpoint | 保留目录锚点和说明 |
| `results_reference/` | 轻量结果摘要、表格映射、来源映射 | 必须保留 | 完整包放 full JSONL | 保留 |
| `paper_artifacts/` | 图件脚本和图件来源映射 | 保留最终图脚本，其他候选降级 | 完整包放最终图和必要候选记录 | 重点瘦身 |
| `docs/` | 迁移、审计、复现报告、阶段记录 | 保留必要公开文档，历史记录可归档 | 完整包可保留全文 | 重点瘦身 |
| `paper/` | 本地论文正文与图件参考 | 当前不进入 GitHub | 待第三阶段决定 | 若作为论文源码仓库，应单独解除忽略并纳入 |
| `bundles/` | 本地完整包 | 不进入 GitHub | 完整包本体 | 保持 ignored |
| `runs/` | 本地审计和复现实跑输出 | 不进入 GitHub | 不默认进入完整包 | 保持 ignored |

## 源码目录职责

### `scrn_repro/`

| 子目录或文件 | 功能 | 复现关系 | 结论 |
| --- | --- | --- | --- |
| `scrn_repro/model/scrn.py` | SCRN 网络定义 | FP32、W4A32、W4A8、W4A4 checkpoint 加载和前向都依赖 | 保留 |
| `scrn_repro/data/` | 数据集、退化和 patch 处理 | 训练、测试、固定退化协议和图件输入依赖 | 保留 |
| `scrn_repro/training/` | checkpoint 和 run 管理 | FP32 训练与 checkpoint 保存依赖 | 保留 |
| `scrn_repro/utils/metrics.py` | SNR/SSIM 等指标 | 表格和测试复现依赖 | 保留 |
| `scrn_repro/cli/train_scrn.py` | FP32 训练入口 | 支撑“得到 FP32 模型”的复现链路 | 保留 |
| `scrn_repro/cli/test_scrn.py` | FP32 单样本测试和保存图 | `fp32_example.png` 复现必需 | 保留 |
| `scrn_repro/cli/evaluate_scrn_multi.py` | FP32 fixed-grid 评估 | 主表 FP32 全量评估的潜在入口 | 保留，但后续可改进路径参数 |
| `scrn_repro/cli/prepare_patches.py` | 从 SEG-Y 准备 patch | 数据生成链路辅助 | 保留 |

### `scrn_brecq/`

| 子目录或文件 | 功能 | 复现关系 | 结论 |
| --- | --- | --- | --- |
| `scrn_brecq/quant/` | 权重量化、激活量化、重建、诊断和敏感性模块 | 量化训练、激活优化和诊断表依赖 | 保留 |
| `scrn_brecq/data/` | 论文数据集准备、校准加载、per-patch 归一化 | 数据和校准链路依赖 | 保留 |
| `scrn_brecq/model/scrn_loader.py` | 加载 SCRN FP32 模型 | BRECQ CLI 依赖 | 保留 |
| `scrn_brecq/utils/packed_export.py`、`packed_deployment.py` | packed 导出和恢复 | W4A32 存储组成、packed 验证依赖 | 保留 |
| `scrn_brecq/cli/quantize_scrn.py` | W4A32 权重量化入口 | W4A32 checkpoint 生成依赖 | 保留 |
| `scrn_brecq/cli/activation_only_quantize_scrn.py` | W4A8/W4A4/NE006/NE007/NE009 激活量化入口 | 激活量化模型生成依赖 | 保留 |
| `scrn_brecq/cli/evaluate_quantized_scrn_grid.py` | 固定退化网格评估入口 | 论文量化表格复现依赖 | 保留 |
| `scrn_brecq/cli/verify_quantized_scrn.py` | checkpoint verification | 模型可加载性验证依赖 | 保留 |
| `scrn_brecq/cli/estimate_deployment_memory.py` | 理论显存和部署存储估计 | 资源表和显存约束表依赖 | 保留 |
| `scrn_brecq/cli/materialize_ne008h_activation_selectors.py` | NE009 selector materialization | 显存约束 mixed precision 配置链路依赖 | 保留 |
| `evaluate_quantized_scrn.py`、`evaluate_quantized_scrn_multi.py`、`visualize_quantized_scrn_grid.py`、`profile_quantized_scrn_memory.py` | 辅助评估、可视化和 profiling | 非最终主入口，但仍覆盖诊断/开发验证 | 暂保留，后续可并入辅助脚本清单 |

## 配置瘦身判断

| 配置 | 论文关系 | 结论 |
| --- | --- | --- |
| `configs/default_quant_config.json` | W4A32 权重量化默认配置 | 保留 |
| `configs/activation_quantization/baseline/w4a8-original.json` | 原始 W4A8 主实验 | 保留 |
| `configs/activation_quantization/baseline/w4a4-original.json` | 原始 W4A4 主实验 | 保留 |
| `configs/activation_quantization/ne009/ne006r-fixed.json` | 低显存基线和粒度优化表相关 | 保留 |
| `configs/activation_quantization/ne009/budget-500.json` | 500 MiB 显存约束搜索表 | 保留 |
| `configs/activation_quantization/ne009/ne007a-fixed.json` | W4A4 + 选择性 A8 主方案 | 保留 |
| `configs/activation_quantization/ne009/selector_manifest.json` | NE009 配置索引 | 保留 |
| `budget-640.json`、`budget-680.json` | 当前论文表没有直接列出，但用于预算搜索轨迹解释 | 暂保留，候选降级为完整包附录 |
| `ne007b-fixed.json`、`ne007c-fixed.json`、`ne007g-fixed.json`、`ne007i-fixed.json` | mixed precision 补充/候选结果 | 暂保留，后续按论文表是否保留补充行决定 |
| `w4a4-fixed.json`、`w4a8-fixed.json` | NE009 fixed 参考，不是原始 W4A4/W4A8 主实验 | 暂保留，但 README 必须持续强调不能与 original 混写 |

## 图件脚本瘦身判断

| 目录 | 作用 | 当前复现证据 | 瘦身判断 |
| --- | --- | --- | --- |
| `ch4_common_exp04_selected_patch_visual_recovery/` | 生成三张最终量化视觉图 | 阶段 11H/11J SHA256 一致 | 必须保留 |
| `ch4_2_exp01_w4a32_visual_recovery/` | W4A32 专用候选图脚本 | 不是最终图公开入口；阶段 12B-2A 后不再被最终脚本依赖 | 删除或归档候选 |
| `ch4_3_exp01_w4a8_visual_recovery/` | W4A8/W4A4 专用候选图脚本 | 不是最终图公开入口；阶段 12B-2A 后不再被最终脚本依赖 | 删除或归档候选 |
| `ch4_3_exp02_w4a4_visual_recovery/` | W4A4 候选图目录，无独立脚本 | 不是最终图公开入口；阶段 12B-2A 后不再提供最终脚本默认元信息 | 删除或归档候选 |
| `ch4_common_exp01_testset_clean_patch_atlas/` | 测试集 clean atlas | 辅助挑样，不是最终图 | 从 GitHub 删除或放入 `docs/archive/figure_selection/` |
| `ch4_common_exp02_shot_window_visualization/` | shot/window atlas | 辅助定位，不是最终图 | 从 GitHub 删除或放入 `docs/archive/figure_selection/` |
| `ch4_common_exp03_shots0001_full_shot_recovery/` | full-shot 候选图 | 明确未进入最终论文图 | 从 GitHub 删除或放入完整包附录 |

如果执行上述瘦身，需同步删除或调整：

- `tests/test_paper_artifact_full_shot_recovery.py`
- `paper_artifacts/FIGURE_SOURCE_MAP.md` 中对应辅助脚本章节
- `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md` 中 common atlas/full-shot 覆盖结论
- README 中关于候选/历史图件脚本的说明

阶段 12B 后续复核更正：阶段 12B-2A 已完成最终 selected-patch 图脚本独立化，`ch4_2_exp01`、`ch4_3_exp01` 和 `ch4_3_exp02` 不再是最终图脚本运行依赖。阶段 12B-2B 已新增 `docs/repro_audit/FIGURE_DIRECTORY_CLEANUP_CANDIDATES.md`，后续可按该清单在用户确认后执行删除或归档。

## 文档瘦身判断

| 文档类别 | 当前文件 | 公开发布建议 |
| --- | --- | --- |
| 用户入口 | `README.md`、`docs/REPRODUCTION_REPORT.md`、`docs/DEPENDENCY_AUDIT.md` | 保留并精简 |
| 复现目标和证据 | `PAPER_REPRO_TARGET_MATRIX.md`、`SCRIPT_COVERAGE_AUDIT.md`、`REPRO_COMMAND_RESULTS.md`、`ISSUES_AND_FIXES.md` | 保留核心版本 |
| 数据/模型/结果来源 | `PAPER_REPRO_MAPPING.md`、`CHECKPOINT_RESULT_AUDIT.md`、`FULL_BUNDLE_ASSET_PLAN.md`、`results_reference/summaries/*` | 保留或合并成最终 manifest |
| 迁移过程历史 | `MIGRATION_LOG.md`、`MIGRATION_MANIFEST.md`、`SOURCE_AUDIT.md`、`STAGE_REVIEW_INDEX.md`、`docs/stage_reviews/*` | 最终 GitHub 可移入 `docs/archive/` 或从发布版排除 |
| 操作协议和计划 | `MIGRATION_PROTOCOL.md`、`MIGRATION_PLAN.md`、`REPRO_AUDIT_PLAN.md`、`SCRIPT_COVERAGE_AUDIT_PLAN.md` | 整理阶段保留，最终发布可归档 |
| 完整包全文报告 | `docs/REPRODUCTION_FULL_REPORT.md` | GitHub 可只保留精简报告，全文报告放完整包 |

文档是当前公开仓库最主要的“臃肿感”来源。它们体量不大，但会让读者难以判断真正入口。最终建议保留 5 到 8 个面向复现用户的文档，其余作为 `docs/archive/` 或不进入 GitHub release。

## 已清理的轻量文件

阶段 12B-1 已删除以下冗余 `.gitkeep`。这些文件不是功能风险点，且所在目录均已有其它 Git 跟踪文件：

| 文件 | 原因 | 建议 |
| --- | --- | --- |
| `configs/.gitkeep` | `configs/` 已有实际文件 | 已删除 |
| `data/manifests/.gitkeep` | `data/manifests/` 已有实际文件 | 已删除 |
| `results_reference/metrics/.gitkeep` | `metrics/` 已有实际文件 | 已删除 |
| `results_reference/paper_tables/.gitkeep` | `paper_tables/` 已有实际文件 | 已删除 |
| `results_reference/summaries/.gitkeep` | `summaries/` 已有实际文件 | 已删除 |
| `paper_artifacts/scripts/.gitkeep` | `paper_artifacts/scripts/` 已有 README | 已删除 |
| `scripts/.gitkeep` | `scripts/` 已有 README 和脚本 | 已删除 |
| `paper_artifacts/final_figures/.gitkeep` | `final_figures/` 已有 manifest | 已删除 |

## 本地 ignored 内容处理

这些内容不进入 GitHub，但会让本地目录看起来很大：

| 路径 | 当前用途 | 建议 |
| --- | --- | --- |
| `bundles/` | 完整包本体 | 保留到完整包最终校验结束；发布 GitHub 时不提交 |
| `runs/` | 审计试运行输出 | 可在最终发布前清理或保留本地，不提交 |
| `paper/` | 论文正文和图件参考 | 第三阶段决定是否纳入真正论文源码；当前保持 ignored |
| `paper_artifacts/experiments/**/candidates/` | 候选图输出 | 若不再需要人工查看，可清理本地；不影响 Git |
| `__pycache__/` | Python 缓存 | 可清理本地；不影响 Git |

## 当前结论

当前仓库在功能上已经覆盖论文复现所需的主要链路，但公开仓库结构还没有达到最终论文源码仓库的简洁状态：

- 源码、配置、轻量结果和测试整体应保留。
- 最终图件公开入口只需要 `ch4_common_exp04_selected_patch_visual_recovery`；阶段 12B-2A 已完成该脚本独立化，历史 W4A32/W4A8/W4A4 图件目录可进入删除或归档候选清单。
- 文档需要从“迁移过程记录”转为“复现用户入口”，历史阶段记录应归档或移出公开版。
- `paper/` 是否纳入 GitHub 是第三阶段必须确认的发布格式问题。若目标是完整论文源码仓库，应解除忽略并只纳入 `main.tex`、必要 `.bib`、必要最终图，不纳入中间候选图。

## 建议下一步

1. 为历史 W4A32/W4A8/W4A4 图件目录和 common 辅助图件目录列出删除或归档清单。
2. 之后压缩公开文档结构，把迁移历史移入 archive 或完整包。
3. 最后处理 `paper/` 是否进入 GitHub 的论文源码发布格式。
