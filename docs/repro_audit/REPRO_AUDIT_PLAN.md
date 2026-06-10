# 阶段 11：复现审计、试运行与仓库改进计划

日期：2026-06-09

## 定位

阶段 0 到阶段 10 的主要目标是迁移、筛选、整理、打包和记录。阶段 11 的目标不是继续搬文件，而是把当前仓库当作论文源码交付物来审计：检查公开仓库是否干净，完整包是否可用，README 和报告命令是否可执行，并通过分层复现实跑发现问题、修复问题、记录问题。

阶段 11 应作为一个新的工作阶段执行。它可以在阶段 10F 打包发布前进行，也可以与 10F 的发布前检查相互配合；但阶段 11 的重点是“复现可用性与改进”，不是单纯压缩打包。

## 总体目标

- 确认 GitHub 公开仓库不包含不该公开的大文件、历史噪音或本机路径依赖。
- 确认完整包 `bundles/scrn_brecq_repro_full/` 具备离线校验和复现所需资产。
- 按 README、复现报告和 manifest 中的命令逐层试运行。
- 将发现的问题整理成明确的问题清单，并按影响级别修复。
- 形成发布前可审查的总报告和最终检查清单。

## 继续遵守的约束

- 原仓库 `Project/SCRN_Quant/SCRN_BRECQ_app` 仍然只读，不修改、不删除、不移动、不格式化。
- 新仓库 `Project/scrn_brecq_repro` 是唯一写入目标。
- 所有新增说明、日志和提交信息使用中文。
- 每一轮审计或修复前后记录 `git status --short`，完成后记录 `git diff --stat`。
- 不自动删除新仓库文件；如需删除，先列出候选并等待确认。
- 不运行 SCRN 全量训练、BRECQ 长时间量化或全量 grid eval，除非用户明确确认。
- `bundles/`、数据、checkpoint、完整 JSONL、最终图件和压缩包不进入 GitHub。
- 公开 README、configs 和可运行命令不得依赖本机绝对路径。

## 输出目录

阶段 11 新增审计文档建议统一放在：

```text
docs/repro_audit/
```

计划产物：

- `docs/repro_audit/REPRO_AUDIT_PLAN.md`
- `docs/repro_audit/REPO_BOUNDARY_AUDIT.md`
- `docs/repro_audit/PAPER_ACTIVATION_RESULT_ALIGNMENT.md`
- `docs/repro_audit/PAPER_MODEL_ASSET_ALIGNMENT_AUDIT.md`
- `docs/repro_audit/FULL_BUNDLE_AUDIT.md`
- `docs/repro_audit/SCRIPT_COVERAGE_AUDIT_PLAN.md`
- `docs/repro_audit/DOCUMENTATION_AUDIT.md`
- `docs/repro_audit/ENVIRONMENT_AUDIT.md`
- `docs/repro_audit/TEST_REPRO_COMMAND_PLAN.md`
- `docs/repro_audit/REPRO_RUN_LOG.md`
- `docs/repro_audit/REPRO_COMMAND_RESULTS.md`
- `docs/repro_audit/ISSUES_AND_FIXES.md`
- `docs/repro_audit/FINAL_RELEASE_CHECKLIST.md`
- `docs/stage_reviews/STAGE_11_REPRO_AUDIT_REVIEW.md`

## 阶段 11A：公开仓库边界审计

目标：确认 GitHub 公开仓库只包含源码、配置、轻量结果、文档和短时间测试。

检查内容：

- 是否误包含 `.npy`、`.pth`、`.pt`、`.ckpt`、`.segy`、`.sgy`、完整 `.jsonl`、最终 PNG/PDF。
- 是否存在本机绝对路径 `/home/data1/...`，重点检查 README、configs、CLI 默认参数和报告。
- 是否存在旧包名依赖 `SCRN_BRECQ_app`。
- 是否存在 smoke test、smoke run、失败 run、临时 probe run 或缓存。
- 是否存在不该进入 GitHub 的 `paper/`、`bundles/`、`runs/` 产物。

建议命令：

```bash
git status --short
find . -path ./.git -prune -o -path ./paper -prune -o -path ./bundles -prune -o -type f -size +5M -print
rg -n "/home/data1|SCRN_BRECQ_app|smoke|__pycache__" README.md configs docs scrn_repro scrn_brecq tests results_reference paper_artifacts
git ls-files | rg "\.(npy|pth|pt|ckpt|segy|sgy|jsonl|png|pdf)$"
```

产物：

- `docs/repro_audit/REPO_BOUNDARY_AUDIT.md`

## 阶段 11B：论文激活量化结果口径修正

目标：确认论文 W4A8/W4A4 主表、图件来源、checkpoint 和完整 JSONL 对应 NE000 原始激活量化实验，而不是 NE009 `fixed` realization。

检查内容：

- 论文 W4A8 的 source metrics 是否对应 NE000 `NE000_0_normalized_w4a8_activation_reconstruction`。
- 论文 W4A4 的 source metrics 是否对应 NE000 `NE000_2_normalized_w4a4_activation_reconstruction_probe`。
- `w4a8-fixed` 与 `w4a4-fixed` 是否只作为 NE009 selector/search realization 参考对象保留。
- README、复现报告、图件来源、结果来源和完整包清单是否统一使用 `w4a8-original` / `w4a4-original` 作为论文主实验对象。
- 完整包是否保留原始 W4A8/W4A4 checkpoint、verification、metrics 和 per-sample JSONL。

产物：

- `docs/repro_audit/PAPER_ACTIVATION_RESULT_ALIGNMENT.md`
- `docs/stage_reviews/STAGE_11B_PAPER_ACTIVATION_RESULT_ALIGNMENT_REVIEW.md`

## 阶段 11C：论文模型资产补齐审计

目标：根据论文正文、图件来源和用户确认的模型路径，重新检查完整包是否保留了论文复现真正需要的模型、结果和 packed 部署资产。

阶段 11C 后续执行状态：用户已确认补齐清单，已将 W4A32 单卡主来源、原始 NE006r rerun2、原始 NE007a/b/c 和 W4A32/W4A8/W4A4 packed 部署格式补入完整包；`SHA256SUMS.txt` 已重新生成并校验通过，当时条目数为 12392。阶段 11D 已继续补入默认评估样本并再次生成校验清单，当前条目数为 12394。

检查内容：

- W4A32 是否应从当前完整包的分布式 run 切换为论文图件和日志反复引用的单卡 run。
- W4A32 是否缺少 `quantized_scrn_brecq_weight_recon.pth`。
- 原始 NE006r rerun2 是否需要作为 A4-G4 低显存参考独立保留，而不是只保留 NE009 `ne006r-fixed`。
- 原始 NE007a、NE007b、NE007c 是否需要作为人工 mixed precision 结构组合实验保留。
- NE009 主线对象是否为 `ne006r-fixed`、`budget-500`、`ne007a-fixed`，而 `w4a4-fixed`、`w4a8-fixed`、`ne007c-fixed` 只作为可选或诊断 anchor。
- corrected `w4a8-fixed` 是否明确使用 `20260518_173854`，并排除第一次无效 run `20260518_171000`。
- W4A32/W4A8/W4A4 packed 部署格式目录是否需要进入完整包。
- 上述对象是否都有 checkpoint、verification、metrics、per-sample JSONL 或 summary 旁证。

产物：

- `docs/repro_audit/PAPER_MODEL_ASSET_ALIGNMENT_AUDIT.md`
- `docs/stage_reviews/STAGE_11C_PAPER_MODEL_ASSET_ALIGNMENT_AUDIT_REVIEW.md`

## 阶段 11D：核心复现支撑与完整包审计

目标：按数据链路、环境链路和结果映射三个支撑，确认完整包和公开仓库能支撑论文源码交付。

执行状态：已完成。详见 `docs/repro_audit/FULL_BUNDLE_AUDIT.md` 和 `docs/stage_reviews/STAGE_11D_FULL_BUNDLE_AUDIT_REVIEW.md`。

检查内容：

- `SHA256SUMS.txt` 是否存在，是否能 `sha256sum -c` 通过。
- 原始 SEG-Y/SGY 数量是否为 5。
- train、calibration、test 三个最终数据集样本数是否分别为 10750、1024、478。
- checkpoint `.pth` 数量是否与阶段 11C 确认后的完整包模型清单一致。
- 完整 `per_sample_metrics.jsonl` 数量是否与阶段 11C 确认后的完整包结果清单一致。
- 完整评测 `metrics.json` 数量是否与阶段 11C 确认后的完整包结果清单一致。
- verification JSON 数量是否与阶段 11C 确认后的完整包验证清单一致。
- NE008 资源分析 JSON 数量是否为 3。
- 最终实验图件数量是否为 4。
- 数据生成入口、训练入口、量化入口、评估入口和图件入口的 `--help` 是否通过。
- `configs/` 中关键输入路径是否能在 GitHub 仓库或完整包中找到。

建议命令：

```bash
cd bundles/scrn_brecq_repro_full
sha256sum -c SHA256SUMS.txt
find data/raw_segy -maxdepth 1 -type f | wc -l
find data/full/scrn_paper5_energy_filtered_perpatch_absmax_train_10750 -type f -name "*.npy" | wc -l
find data/full/scrn_paper5_energy_filtered_perpatch_absmax_cali_1024_stratified -type f -name "*.npy" | wc -l
find data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478 -type f -name "*.npy" | wc -l
find checkpoints -type f -name "*.pth" | wc -l
find results_reference/full_jsonl -type f -name "per_sample_metrics.jsonl" | wc -l
find results_reference/full_jsonl -type f -name "metrics.json" | wc -l
find results_reference/verification -type f -name "*.json" | wc -l
find results_reference/resource_analysis/ne008 -type f -name "*.json" | wc -l
find paper_artifacts/final_figures -maxdepth 1 -type f | wc -l
```

产物：

- `docs/repro_audit/FULL_BUNDLE_AUDIT.md`

## 阶段 11D 后续专项：脚本覆盖确认计划

目标：在真正进行分层复现实跑前，先确认论文需要的两条核心链路是否闭合：模型如何生成，以及模型如何测试。

执行状态：已完成 L0 到 L2，并补充完成 L4 最小 checkpoint verification、L3 第一批小样本 fixed-grid eval、阶段 11G 第二批结果资产对照、第三批 FP32 单样本测试复现、第四批 selected-patch 图件最小复现、第五批 selected-patch 三样本图件复现和第六批 common atlas/full-shot 图件复现。详见 `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md`、`docs/repro_audit/REPRO_COMMAND_RESULTS.md`、`docs/stage_reviews/STAGE_11_L4_CHECKPOINT_VERIFICATION_REVIEW.md`、`docs/stage_reviews/STAGE_11G_TEST_REPRO_SMALL_GRID_REVIEW.md`、`docs/stage_reviews/STAGE_11G_RESULT_ASSET_ALIGNMENT_REVIEW.md`、`docs/stage_reviews/STAGE_11G_FP32_SINGLE_SAMPLE_REVIEW.md`、`docs/stage_reviews/STAGE_11G_SELECTED_PATCH_FIGURE_REVIEW.md`、`docs/stage_reviews/STAGE_11G_SELECTED_PATCH_THREE_SAMPLE_REVIEW.md` 和 `docs/stage_reviews/STAGE_11G_COMMON_ATLAS_FULL_SHOT_REVIEW.md`。FP32 fixed-grid eval、W4A32 专用视觉脚本、W4A8/W4A4 activation 专用视觉脚本和 L5 尚未执行，需后续确认设备、预计耗时、输出目录和是否保留结果。

检查内容：

- 论文每一类主实验模型是否都有生成脚本、配置、输入资产和输出位置。
- 论文每一类主实验结果、表格和图件是否都有测试、评估或图件脚本。
- README、复现报告和 `paper_artifacts/FIGURE_SOURCE_MAP.md` 中的命令是否都能对应到真实脚本。
- `configs/activation_quantization/baseline/*.json` 与 `configs/activation_quantization/ne009/*.json` 是否能闭合到完整包资产。
- W4A8/W4A4 original 与 NE009 `fixed` realization 的脚本和结果口径是否分离。
- packed 部署格式是否有明确的导出/恢复模块说明，或明确只作为完整包已有资产提供。

后续正式审计产物：

- `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md`
- `docs/repro_audit/REPRO_COMMAND_RESULTS.md`
- `docs/repro_audit/ISSUES_AND_FIXES.md`
- `docs/stage_reviews/STAGE_11_SCRIPT_COVERAGE_AUDIT_REVIEW.md`

边界：

- 本专项计划本身不运行长时间训练、量化或全量 fixed-grid eval。
- 后续低成本试运行统一写入 Git 忽略的审计目录或候选图件目录，不进入 GitHub。阶段 11 L4 已将三个最小 checkpoint verification 输出写入 `runs/repro_audit/script_coverage/`；阶段 11G-L3 第一批已将三个小样本 fixed-grid eval 输出写入 `runs/repro_audit/test_repro/grid_eval/`；阶段 11G 第三批已将 FP32 单样本测试输出写入 `runs/repro_audit/test_repro/fp32_single/`；阶段 11G 第四批和第五批已将 selected-patch 候选图写入 `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/candidates/`；阶段 11G 第六批已将 clean patch atlas、shot window atlas 和 W4A32 full-shot 候选输出写入对应 `paper_artifacts/experiments/*/candidates/`，均确认被 `.gitignore` 忽略。
- 原仓库继续只读。

## 阶段 11E：文档一致性审计

目标：确认 README、复现报告、manifest 和阶段计划之间没有互相矛盾。

执行状态：已完成。详见 `docs/repro_audit/DOCUMENTATION_AUDIT.md` 和 `docs/stage_reviews/STAGE_11E_DOCUMENTATION_AUDIT_REVIEW.md`。

检查对象：

- `README.md`
- `docs/REPRODUCTION_REPORT.md`
- `docs/REPRODUCTION_FULL_REPORT.md`
- `MANIFEST_GITHUB.md`
- `MANIFEST_FULL_BUNDLE.md`
- `docs/MIGRATION_PLAN.md`
- `docs/STAGE_REVIEW_INDEX.md`
- `docs/FULL_BUNDLE_ASSET_PLAN.md`
- `paper_artifacts/FIGURE_SOURCE_MAP.md`
- `paper_artifacts/final_figures/FIGURE_MANIFEST.md`

重点问题：

- 文档是否还写“SHA256 待生成”，但阶段 10E 已完成。
- 文档是否还写“最终图件未复制”，但阶段 10D 已完成。
- README 命令是否和实际目录一致。
- GitHub 边界和完整包边界是否一致。
- 论文报告值和 source run measured 值是否区分清楚。
- W4A8/W4A4 是否统一指向 `w4a8-original` 和 `w4a4-original`，而不是 NE009 `fixed`。

产物：

- `docs/repro_audit/DOCUMENTATION_AUDIT.md`
- `docs/stage_reviews/STAGE_11E_DOCUMENTATION_AUDIT_REVIEW.md`

## 阶段 11F：环境与依赖复核

目标：确认精简依赖足以支撑当前仓库短时间验证和命令入口。

执行状态：已完成。用户手动创建 `test` 环境并安装 `requirements.txt`，本阶段在该环境中完成依赖版本确认、静态 import 扫描、包导入、96 个单元测试和 22 个 CLI/图件脚本 `--help` 检查；阶段 11G 新增 3 个回归测试后为 99 个测试通过；阶段 11H 新增 3 个 selected-patch patch preset 回归测试后为 102 个测试通过；阶段 11K 新增 2 个论文表格验证测试后为 104 个测试通过；阶段 12B-2A 新增 1 个最终图脚本独立化回归测试后为 105 个测试通过；阶段 13A 新增 3 个论文图表闭合验证脚本测试后为 108 个测试通过。删除非最终 full-shot 辅助测试后，当前复跑为 106 个测试通过。详见 `docs/repro_audit/ENVIRONMENT_AUDIT.md` 和 `docs/stage_reviews/STAGE_11F_ENVIRONMENT_AUDIT_REVIEW.md`。

检查内容：

- `environment.yml` 与 `requirements.txt` 是否只包含当前仓库直接依赖。
- `python -m unittest discover` 是否通过。
- 核心包导入是否通过。
- 关键 CLI 的 `--help` 是否通过。
- 图件脚本的 `--help` 是否通过。

建议命令：

```bash
PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m unittest discover -s tests -p "test_*.py"
conda run -n quant python -B -c "import scrn_repro, scrn_brecq"
conda run -n quant python -m scrn_repro.cli.train_scrn --help
conda run -n quant python -m scrn_repro.cli.evaluate_scrn_multi --help
conda run -n quant python -m scrn_brecq.cli.quantize_scrn --help
conda run -n quant python -m scrn_brecq.cli.activation_only_quantize_scrn --help
conda run -n quant python -m scrn_brecq.cli.evaluate_quantized_scrn_multi --help
conda run -n quant python -m scrn_brecq.cli.verify_quantized_scrn --help
conda run -n quant python -m scrn_brecq.cli.visualize_quantized_scrn_grid --help
```

产物：

- `docs/repro_audit/ENVIRONMENT_AUDIT.md`

## 阶段 11G：分层复现实跑

阶段 11G 不应直接从全量训练开始，应按成本分层。

论文复现口径必须保持清楚：

- 表格复现面向论文主表，应使用完整 test set 固定退化协议，即 478 个 test patch 乘以 25 个退化条件。小样本 fixed-grid eval 只作为测试脚本链路验证，不替代表格结果。
- 图件复现面向最终论文实际采用的图件对象。最终量化图使用 selected-patch `paper-final` preset；clean atlas、shot window atlas 和 full-shot recovery 仅作为样本选择或诊断辅助，不作为最终论文图完成证据。

阶段 11G-L3 测试复现命令计划已生成，详见 `docs/repro_audit/TEST_REPRO_COMMAND_PLAN.md`。该计划明确当前只优先复核“给定完整包模型和数据后的测试链路”，不训练、不量化、不重建；第一批 W4A32、W4A8 original、W4A4 original 三个量化模型的小样本 fixed-grid eval 已执行通过，第二批结果资产对照也已通过，第三到第六批已完成 FP32 单样本测试、shared selected-patch 图件链路、clean patch atlas、shot window atlas 和 W4A32 full-shot 辅助脚本验证；阶段 11H 已按最终论文 `paper-final` patch preset 复跑三张量化图并确认 SHA256 一致。

### 第 1 层：快速命令检查

目标：确认仓库基础可用。

内容：

- import 检查。
- CLI `--help`。
- 单元测试。
- `SHA256SUMS.txt` 校验。

### 第 2 层：已有资产复核

目标：使用完整包现有资产复核结果来源。

内容：

- 用完整包 checkpoint 做 verification。
- 使用完整包 full JSONL 和轻量 metrics 对照。
- 检查最终图件存在、文件名与 `FIGURE_MANIFEST.md` 一致。

### 第 3 层：中等成本复现

目标：实际运行部分评估命令，但不启动全量训练或长时间量化。

候选内容：

- 对少量样本运行固定网格评估。
- 对一个已确认 checkpoint 运行 verification。
- 对图件脚本运行小范围输入。

执行前需明确记录命令、预期耗时、GPU、输出目录和是否写入 Git。

执行状态：

- W4A32 single、W4A8 original、W4A4 original 三个量化对象已完成 2 样本、1 个退化条件的小样本 fixed-grid eval。
- 输出写入 `runs/repro_audit/test_repro/grid_eval/`，不进入 GitHub 或完整包。
- 执行中发现的 CPU 参数默认值问题已修复，并记录为 `TR-P1-001`。
- 结果资产对照已完成，5 个主表对象的 GitHub 轻量摘要、完整包 metrics 和完整 JSONL 行数闭合。
- FP32 单样本测试复现已完成；selected-patch 三样本图件复现已完成；clean patch atlas、shot window atlas 和 W4A32 full-shot 图件复现已完成。
- 执行中发现的 full-shot CPU 参数默认值问题已修复，并记录为 `TR-P1-002`。
- FP32 fixed-grid eval、W4A32 专用视觉脚本和 W4A8/W4A4 activation 专用视觉脚本仍待后续单独处理。

### 第 4 层：完整复现

目标：从头复现实验主线。

内容：

- SCRN FP32 训练。
- W4A32 权重量化。
- W4A8、W4A4、NE007A 激活量化或 mixed precision realization。
- 全量 fixed-grid eval。

边界：

- 第 4 层默认不运行。
- 必须由用户明确确认 GPU、预计耗时、输出目录和是否保留结果。

产物：

- `docs/repro_audit/REPRO_RUN_LOG.md`
- `docs/repro_audit/REPRO_COMMAND_RESULTS.md`

## 阶段 11H：问题清单与改进

目标：把审计和复现实跑发现的问题转化为可追踪修复项。

问题分级：

| 等级 | 含义 | 处理要求 |
| --- | --- | --- |
| P0 | 导致仓库不能安装、不能导入、完整包不能校验或主流程无法运行 | 立即修复 |
| P1 | 导致关键复现命令失败、结果无法追踪或论文主表/图件无法对应 | 本阶段修复 |
| P2 | 文档不清楚、路径不一致、说明过时、用户体验差 | 本阶段尽量修复 |
| P3 | 可选优化或补充说明 | 记录，视时间处理 |

每个问题记录字段：

- 问题编号。
- 等级。
- 发现命令或发现位置。
- 问题描述。
- 影响范围。
- 修复方案。
- 修改文件。
- 验证命令。
- 对应 commit。
- 当前状态。

产物：

- `docs/repro_audit/ISSUES_AND_FIXES.md`

## 阶段 11I：发布前总审计

目标：阶段 11 完成后判断是否可以进入最终打包发布。

检查内容：

- `git status --short` 是否干净。
- 提交信息是否为中文。
- GitHub 公开仓库是否无大文件。
- 完整包是否能通过 `sha256sum -c`。
- README 命令是否和实际目录一致。
- 复现报告、manifest、阶段计划是否互相一致。
- 远端 GitHub 地址是否正确。
- 是否需要生成 release 附件，或只保留本地完整包。

产物：

- `docs/repro_audit/FINAL_RELEASE_CHECKLIST.md`
- `docs/stage_reviews/STAGE_11_REPRO_AUDIT_REVIEW.md`

## 建议执行顺序

1. 创建 `docs/repro_audit/` 并提交本计划。
2. 执行阶段 11A 公开仓库边界审计。
3. 执行阶段 11B 论文激活量化结果口径修正。
4. 执行阶段 11C 论文模型资产补齐审计。
5. 根据 11C 结论确认是否补复制完整包大文件并重新生成 SHA256。
6. 执行阶段 11D 完整包审计。
7. 完成脚本覆盖确认计划，并在后续正式审计中生成 `SCRIPT_COVERAGE_AUDIT.md`。
8. 执行阶段 11E 文档一致性审计。
9. 执行阶段 11F 环境与依赖复核，已完成。
10. 执行阶段 11G 第 1 层和第 2 层复现实跑；其中 L4 最小 checkpoint verification 已完成，环境与依赖复核已完成。
11. 根据 `docs/repro_audit/TEST_REPRO_COMMAND_PLAN.md`，已完成第一批 L3 测试复现小样本评估。
12. 第二批结果资产对照已完成。
13. FP32 单样本测试复现和 selected-patch 三样本图件复现已完成；阶段 11K 已将论文主质量表和主汇总表的 21 行 SNR/SSIM 指标固化为程序化验证脚本。
14. 维护 `ISSUES_AND_FIXES.md`，逐项修复和提交。
15. 执行阶段 11I 发布前总审计。

## 阶段 11 完成标准

- 所有 P0、P1 问题已修复。
- P2 问题已修复或明确记录为暂缓。
- 完整包 SHA256 校验通过。
- 公开仓库无误提交大文件。
- README、复现报告、manifest 和阶段计划无关键矛盾。
- 短时间单元测试和核心 CLI `--help` 通过。
- 是否执行长时间完整复现已有明确决策记录。
