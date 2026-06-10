# 迁移日志

## 2026-06-05 - 第一阶段：仓库骨架

源仓库：

`/home/data1/hanwen/project/Project/SCRN_Quant/SCRN_BRECQ_app`

目标仓库：

`/home/data1/hanwen/project/Project/scrn_brecq_repro`

操作：

- 创建新的隔离目标目录，作为复现实验仓库。
- 添加初始顶层包目录：`scrn_repro/` 与 `scrn_brecq/`。
- 添加配置、脚本、文档、数据、模型检查点、参考结果、论文产物、测试与本地打包目录。
- 添加初始 GitHub 清单与完整包清单。
- 添加迁移协议，记录源仓库只读和目标仓库可写规则。
- 添加 `.gitignore` 规则，使大型数据、模型检查点和结果文件不进入 Git，同时保留目录锚点和轻量参考区域。

说明：

- 本阶段未迁移源码、数据、模型检查点或实验输出。
- 源仓库未被修改。
- 冒烟测试按策略继续排除。

Git 记录：

- 已在 `main` 分支初始化独立 Git 仓库。
- 初始提交内容：28 个跟踪文件，380 行新增。
- 提交后目标仓库状态：`git status --short` 无输出。
- 提交后目标仓库差异：`git diff --stat` 无输出。
- 已通过 `git ls-files` 验证跟踪骨架文件。
- 已用 SEG-Y、NumPy 数组、模型检查点、JSONL 日志、最终图件和本地完整包归档示例路径验证大型文件忽略策略。
- 已验证目录锚点：`.gitkeep` 文件被跟踪且未被忽略。
- 已运行源仓库状态检查：
  `git -C /home/data1/hanwen/project/Project/SCRN_Quant status --short -- SCRN_BRECQ_app`.

后续调整：

- 添加 `tests/README.md`，为后续单元测试、集成测试和模型检查点验证测试保留非冒烟测试区域。
- 统一新仓库说明文字为中文，并将 Git 提交信息约束为中文。

## 2026-06-05 - 中文说明与提交信息约束

操作：

- 将新仓库现有说明文件、`.gitignore` 注释和包级说明统一改为中文。
- 将解释性文字中的“模型检查点”和“运行记录”等术语统一为中文表述；保留必要的技术缩写、路径、文件名和命令名。
- 使用中文提交信息记录本次文档修改。
- 在新仓库尚未连接远端的前提下，重写已有本地提交信息，将早期英文提交信息改为中文。
- 删除 `git filter-branch` 产生的 `refs/original/refs/heads/main` 备份引用。
- 清理新仓库 reflog 与不可达旧对象，避免旧英文提交信息保留在本地历史备份中。

验证：

- `git log --oneline --reverse` 显示提交信息均为中文。
- `git status --short` 无输出。
- 原仓库状态检查无输出，源仓库未被修改。

## 2026-06-05 - 远程发布尝试

目标：

- 将新仓库发布到已配置远程地址：
  `https://github.com/zhw251030-sketch/scrn_brecq_repro.git`

操作：

- 检查新仓库工作区状态，确认 `git status --short` 无输出。
- 检查远程地址，确认 `origin` 已指向上述 GitHub 仓库地址。
- 检查 `gh auth status`，发现当前环境未安装 `gh`。
- 首次执行 `git push -u origin main`，因沙箱网络无法连接远程服务器失败。
- 使用联网权限重试 `git push -u origin main`，网络可达后进入认证阶段，但 HTTPS 无法在非交互环境读取用户名。
- 检查 SSH 方式，首次连接因主机指纹未记录失败。
- 使用一次性 SSH 主机指纹接受选项重试推送，已记录 GitHub 主机指纹，但随后因 `publickey` 权限不足失败。
- 检查 GitHub 相关环境变量名称，未发现可用令牌；检查全局 Git credential helper，未配置。

结论：

- 新仓库本地内容已准备好发布，但当前环境缺少可用 GitHub 认证，尚未成功推送到远程。
- 源仓库状态检查无输出，源仓库未被修改。

## 2026-06-05 - 补全迁移操作协议

目标：

- 将仓库整理行为约束完整写入操作协议，避免后续迁移阶段遗漏执行规则。

开始状态：

- 目标仓库 `git status --short` 无输出。
- 源仓库状态检查无输出。

操作：

- 扩展 `docs/MIGRATION_PROTOCOL.md`，补全原仓库只读、新仓库唯一写入、阶段计划确认、逐轮 Git 状态记录、迁移日志、大文件、非冒烟测试、旧兼容入口、相对路径、删除确认、测试分级、公开说明边界、阶段性审查点和长任务默认不运行等约束。
- 新增 `docs/MIGRATION_MANIFEST.md`，用于后续逐文件记录来源路径、目标路径、处理动作、GitHub 归属、完整包归属和迁移原因。
- 在 `MANIFEST_GITHUB.md` 中加入 `docs/MIGRATION_MANIFEST.md`。
- 在 `.gitignore` 中补充 `*.ckpt`，与协议中的大文件禁止误提交规则保持一致。
- 在 `docs/MIGRATION_MANIFEST.md` 中记录本轮修改文件的来源、目标、动作和原因。

验证：

- 本轮修改只发生在新仓库文档和 `.gitignore`。
- 提交前目标仓库差异统计为 `.gitignore`、`MANIFEST_GITHUB.md`、`docs/MIGRATION_LOG.md`、`docs/MIGRATION_PROTOCOL.md` 和 `docs/MIGRATION_MANIFEST.md`。
- 提交前源仓库状态检查无输出，源仓库未被修改。

后续调整：

- 清理 `docs/MIGRATION_PROTOCOL.md` 示例和测试分类中的英文说明值，保留必要的路径、命令、文件名和字段名。

## 2026-06-05 - 新增整体迁移整理计划

目标：

- 建立整体迁移整理计划文件，明确后续从原仓库审计到最终发布准备的阶段顺序、目标、输入、输出、验证和审查点。

开始状态：

- 目标仓库 `git status --short` 无输出。
- 源仓库状态检查无输出。

操作：

- 新增 `docs/MIGRATION_PLAN.md`。
- 将迁移工作划分为仓库骨架、原仓库审计、SCRN 源码、BRECQ 源码、命令入口与配置、非冒烟测试、数据说明与完整包数据清单、模型检查点与结果参考、论文图件、环境与 README、最终验证和发布准备等阶段。
- 在 `MANIFEST_GITHUB.md` 中加入 `docs/MIGRATION_PLAN.md`。
- 在 `docs/MIGRATION_MANIFEST.md` 中记录本轮新增计划文件。

验证：

- 本轮修改只发生在新仓库文档。
- 提交前检查目标仓库 Git 状态和差异统计。
- 提交前源仓库状态检查无输出，源仓库未被修改。

## 2026-06-08 - 阶段一：原仓库审计与文件分类

目标：

- 在不修改原仓库的前提下，形成源仓库结构、文件规模、Git 跟踪状态、大文件位置和迁移边界的初步结论。
- 为后续 SCRN 源码、BRECQ 源码、配置、测试、数据、模型检查点、结果和图件迁移提供候选清单。

开始状态：

- 目标仓库 `git status --short` 无输出。
- 源仓库状态检查无输出。

只读检查范围：

- `SCRN_BRECQ_app/`
- `SCRN_BRECQ_app/scrn_repro/`
- `SCRN_BRECQ_app/scrn_brecq/`
- `SCRN_BRECQ_app/scrn_repro/datasets/`
- `SCRN_BRECQ_app/scrn_repro/runs/`
- `SCRN_BRECQ_app/scrn_brecq/runs/`
- `SCRN_BRECQ_app/scrn_brecq/paper_artifacts/`

操作：

- 统计源仓库目录结构、文件类型数量、Git 跟踪文件数量和大文件位置。
- 审计 SCRN FP32 源码、数据准备、训练、评估和非冒烟测试候选。
- 审计 BRECQ 权重量化、激活量化、混合精度、导出、验证、评估和配置候选。
- 审计最终主线数据集、论文必要结果、模型检查点、完整 JSONL 和论文图件候选。
- 审计冒烟测试、缓存、旧兼容入口和历史开发噪音排除项。
- 新增 `docs/SOURCE_AUDIT.md`。
- 更新 `docs/MIGRATION_MANIFEST.md`、`MANIFEST_GITHUB.md` 和 `MANIFEST_FULL_BUNDLE.md`，记录阶段一审计产物和初步边界。

结论：

- 源仓库约 `7.4G`，主要体量来自 `scrn_repro/datasets/` 和 `scrn_brecq/runs/`。
- GitHub 不应整目录复制，只应迁移源码、配置、轻量结果摘要、非冒烟测试和复现说明。
- 原始 SEG-Y、最终主线 NumPy 数据集、必要模型检查点、完整 JSONL、验证输出和最终图件只进入完整包。
- 冒烟测试、重复 run、失败 run、临时 probe run、缓存和旧顶层兼容入口继续排除。

验证：

- 本轮只写入新仓库文档，不复制源码或大文件。
- 提交前检查目标仓库 Git 状态和差异统计。
- 提交前源仓库状态检查无输出，源仓库未被修改。

## 2026-06-08 - 阶段二：迁移 SCRN FP32 复现源码

目标：

- 迁移 SCRN FP32 训练、数据准备、测试评估所需的最小源码集合。
- 不迁移数据集、运行输出、模型检查点、完整 JSONL、冒烟测试或缓存。
- 将可运行代码中的旧包名和默认路径改为新仓库相对路径。

开始状态：

- 目标仓库 `git status --short` 无输出。
- 源仓库状态检查无输出。

只读检查：

- 扫描 `SCRN_BRECQ_app/scrn_repro/` 的 Python 文件、Git 跟踪文件和候选源码依赖。
- 检查候选文件中的旧包名、默认路径和冒烟测试引用。
- 确认源目录中存在大量 `datasets/` 与 `runs/` 内容，本阶段不能整目录复制。

迁移内容：

- 复制 `scrn_repro/model/`、`scrn_repro/data/`、`scrn_repro/training/`、`scrn_repro/utils/`。
- 复制 `scrn_repro/cli/prepare_patches.py`、`train_scrn.py`、`test_scrn.py`、`evaluate_scrn_multi.py`。
- 将非冒烟测试 `scrn_repro/tests/test_evaluate_scrn_multi.py` 迁移到 `tests/test_evaluate_scrn_multi.py`。

路径与内容调整：

- 将 `SCRN_BRECQ_app.scrn_repro...` import 改为 `scrn_repro...`。
- 将 SCRN 训练默认数据目录改为 `data/full/scrn_paper5_energy_filtered_perpatch_absmax_train_10750`。
- 将 SCRN 训练、测试和多模型评估输出根目录改为 `runs/scrn_repro/...`。
- 将 FP32 多模型评估默认模型检查点改为 `checkpoints/fp32/...` 相对路径。
- 将 FP32 多模型评估默认测试集改为 `data/full/...` 相对路径。
- 将单样本测试默认输入改为 `data/intermediate/scrn_main_test/...` 相对路径。
- 将测试临时目录改为 `tests/tmp/test_evaluate_scrn_multi`，并在 `.gitignore` 中忽略 `tests/tmp/`。

明确排除：

- `scrn_repro/cli/smoke_check.py`。
- `scrn_repro/datasets/`。
- `scrn_repro/runs/`。
- `scrn_repro/__pycache__/` 及其他缓存目录。
- `scrn_repro/runs/test_multi/` 下的手动评估脚本。

验证：

- 旧包名、本机绝对路径和 `smoke_check.py` 扫描无输出。
- `.npy`、`.pth`、`.jsonl`、`.pyc` 和 `smoke_check.py` 迁入文件扫描无输出。
- `python -m compileall -q scrn_repro tests` 无输出。
- 本轮 `compileall` 生成的 `__pycache__` 属于本地缓存，已清理且不进入 Git。
- 基础 Python 环境缺少 `torch`，导入检查和单元测试改用 `quant` 环境运行。
- `conda run -n quant python -B -m unittest discover -s tests -p 'test_evaluate_scrn_multi.py'` 运行 6 个测试，结果为 `OK`。
- `conda run -n quant python -B -c ...` 完成 SCRN 包和 CLI 入口导入检查，无输出。
- 提交前检查目标仓库 Git 状态和差异统计。
- 提交前源仓库状态检查无输出，源仓库未被修改。

## 2026-06-08 - 建立阶段验收机制

目标：

- 将“每个阶段完成到什么程度、是否足够、还缺什么”的说明固化为后续阶段的固定验收产物。

开始状态：

- 目标仓库 `git status --short` 无输出。
- 源仓库状态检查无输出。

操作：

- 新增 `docs/STAGE_REVIEW_TEMPLATE.md`，规定每个阶段验收报告的固定结构。
- 新增 `docs/STAGE_REVIEW_INDEX.md`，集中记录各阶段状态、验收报告和结论。
- 新增 `docs/stage_reviews/STAGE_02_SCRN_FP32_REVIEW.md`，补写阶段二 SCRN FP32 源码迁移验收报告。
- 更新 `docs/MIGRATION_PROTOCOL.md`，要求后续每个阶段结束后必须写阶段验收报告。
- 更新 `MANIFEST_GITHUB.md` 和 `docs/MIGRATION_MANIFEST.md`，登记本轮新增文档。

结论：

- 后续阶段不能只依赖迁移日志和逐文件清单，还必须提供阶段验收报告。
- 阶段验收报告必须明确区分源码层面完成、配置层面完成、数据层面完成、模型检查点层面完成和完整复现实验层面完成。

验证：

- 本轮只修改新仓库文档。
- 提交前检查目标仓库 Git 状态和差异统计。
- 提交前源仓库状态检查无输出，源仓库未被修改。

## 2026-06-08 - 阶段三：迁移 BRECQ 核心源码

目标：

- 迁移 BRECQ 权重量化、激活量化、重构、SCRN 模型加载和部署辅助所需核心源码。
- 不迁移 CLI、配置、runs、checkpoint、结果、数据或图件。

开始状态：

- 目标仓库 `git status --short` 无输出。
- 源仓库状态检查无输出。

只读检查：

- 扫描 `SCRN_BRECQ_app/scrn_brecq/quant/`、`model/`、`utils/` 的 Python 文件和 Git 跟踪状态。
- 检查核心源码 import，确认阶段三不需要提前迁移 `scrn_brecq/data/`。
- 检查旧包名、旧默认 checkpoint 路径、本机绝对路径和冒烟测试引用。

迁移内容：

- 复制 `scrn_brecq/__init__.py`。
- 复制 `scrn_brecq/quant/`。
- 复制 `scrn_brecq/model/`。
- 复制 `scrn_brecq/utils/`。

路径与内容调整：

- 将 `SCRN_BRECQ_app.scrn_brecq...` import 改为 `scrn_brecq...`。
- 将 `SCRN_BRECQ_app.scrn_repro...` import 改为 `scrn_repro...`。
- 将 `scrn_brecq/model/scrn_loader.py` 的默认 checkpoint 改为 `checkpoints/fp32/paper5/best.pth`。
- 更新默认 checkpoint 注释，说明具体主线 checkpoint 将在模型检查点与结果参考阶段确认。

明确排除：

- `scrn_brecq/cli/`。
- `scrn_brecq/configs/`。
- `scrn_brecq/data/`。
- `scrn_brecq/tests/`。
- `scrn_brecq/runs/`。
- `scrn_brecq/paper_artifacts/`。
- `__pycache__/`。

验证：

- 旧包名、本机绝对路径和 `smoke_check.py` 扫描无输出。
- `.npy`、`.pth`、`.jsonl`、`.pyc` 和 `smoke_check.py` 迁入文件扫描无输出。
- `python -B -c "import ast, pathlib; ..."` 对 `scrn_brecq` 下全部 Python 文件做语法解析，无输出。
- `conda run -n quant python -B -c "import scrn_brecq; import scrn_brecq.quant; import scrn_brecq.model; import scrn_brecq.utils"` 无输出。
- `conda run -n quant python -B -c "from scrn_brecq.quant import QuantModule, QuantModel, AdaRoundQuantizer; from scrn_brecq.utils import build_model_size_report"` 无输出。
- `conda run -n quant python -B -c "from scrn_brecq.model import DEFAULT_RECOMMENDED_SCRN_CHECKPOINT; print(DEFAULT_RECOMMENDED_SCRN_CHECKPOINT)"` 输出 `checkpoints/fp32/paper5/best.pth`。
- 提交前检查目标仓库 Git 状态和差异统计。
- 提交前源仓库状态检查无输出，源仓库未被修改。

## 2026-06-08 20:15:12 CST - 阶段 3A：量化实验谱系总览

目标：

- 在迁移 CLI、配置、checkpoint、结果和图件前，先梳理原仓库量化实验谱系。
- 明确阶段三只完成 BRECQ 核心源码，不代表完整量化实验体系已经整理完成。

开始状态：

- 目标仓库 `git status --short` 无输出。
- 目标仓库 `git diff --stat` 无输出。
- 源仓库 `git status --short -- SCRN_BRECQ_app` 无输出。

只读检查：

- 阅读 `docs/MIGRATION_PLAN.md`、`docs/STAGE_REVIEW_INDEX.md` 和阶段三验收报告，确认当前阶段边界。
- 只读检查源仓库 `SCRN_BRECQ_app/scrn_brecq/runs/`、`configs/activation_quantization/`、`DEVELOPMENT_LOG.md`、`NE008_MEMORY_PROFILING_LOG.md`、`paper_artifacts/ARTIFACTS_LOG.md`。
- 识别权重量化、E001-E006、NE000-NE009、paper artifacts 等实验线。

处理动作：

- 新增阶段 3A 到 `docs/MIGRATION_PLAN.md`。
- 新增 `docs/QUANT_EXPERIMENT_OVERVIEW.md`。
- 新增 `docs/stage_reviews/STAGE_03A_QUANT_EXPERIMENT_OVERVIEW_REVIEW.md`。
- 更新 `docs/STAGE_REVIEW_INDEX.md`。
- 更新阶段三验收报告，说明量化实验谱系另见阶段 3A。
- 更新 `MANIFEST_GITHUB.md`、`MANIFEST_FULL_BUNDLE.md` 和 `docs/MIGRATION_MANIFEST.md`。

是否进入 GitHub：

- 本轮新增和修改的文档均进入 GitHub。

是否进入完整包：

- 本轮新增和修改的文档均进入完整包。

明确未做：

- 未迁移 CLI。
- 未迁移配置。
- 未迁移 checkpoint。
- 未迁移 data、runs、JSONL、verification 输出或图件。
- 未运行训练、量化、verification 或 grid eval。

验证：

- 本轮仅修改新仓库 Markdown 文档。
- 后续提交前检查大文件、缓存、目标仓库状态、差异统计和源仓库状态。
- `git diff --check` 无输出。
- 大文件扫描无输出，未发现 `.npy`、`.npz`、`.pth`、`.pt`、`.ckpt`、`.jsonl`、`.segy` 或 `.sgy`。
- 缓存扫描无输出，未发现 `__pycache__` 或 `matplotlib_cache`。
- 源仓库 `git status --short -- SCRN_BRECQ_app` 无输出。

结束状态：

- 目标仓库 `git status --short` 显示修改 `MANIFEST_FULL_BUNDLE.md`、`MANIFEST_GITHUB.md`、`docs/MIGRATION_LOG.md`、`docs/MIGRATION_MANIFEST.md`、`docs/MIGRATION_PLAN.md`、`docs/STAGE_REVIEW_INDEX.md`、`docs/stage_reviews/STAGE_03_BRECQ_CORE_REVIEW.md`，新增 `docs/QUANT_EXPERIMENT_OVERVIEW.md` 和 `docs/stage_reviews/STAGE_03A_QUANT_EXPERIMENT_OVERVIEW_REVIEW.md`。
- 目标仓库 `git diff --stat` 显示 7 个已跟踪文件变更；新增文档尚未暂存，因此未出现在未暂存 diff stat 中。

## 2026-06-08 20:29:57 CST - 阶段 3B：论文复现映射

目标：

- 使用用户复制到 `paper/` 的论文正文和图件作为本地参考，建立论文表格、图件和复现资产之间的映射。
- 保护 `paper/` 不被误提交到 GitHub。

开始状态：

- 目标仓库 `git status --short` 显示 `?? paper/`。
- 源仓库 `git status --short -- SCRN_BRECQ_app` 无输出。

本地参考检查：

- `paper/main.tex` 大小约 95 KB。
- `paper/figures/` 包含 `fp32_example.png`、`w4a32_visual_results.png`、`w4a8_visual_results.png`、`w4a4_visual_results.png`、`scrn_network_structure.png` 和 `empty-resolution.pdf`。
- `scrn_network_structure.png` 为模型结构图，用户已说明不用处理。

只读检查：

- 从 `paper/main.tex` 抽取章节、表格、图件和第 4 章实验设置。
- 只读列出源仓库 `SCRN_BRECQ_app/scrn_brecq/cli/`、`tests/` 和 `paper_artifacts/tests/` 候选文件。
- 源仓库未被修改。

处理动作：

- 将 `paper/` 加入 `.gitignore`，作为本地论文参考材料。
- 新增 `docs/PAPER_REPRO_MAPPING.md`。
- 新增 `docs/stage_reviews/STAGE_03B_PAPER_REPRO_MAPPING_REVIEW.md`。
- 更新 `docs/MIGRATION_PLAN.md`，新增阶段 3B。
- 更新 `docs/STAGE_REVIEW_INDEX.md`。
- 更新 `MANIFEST_GITHUB.md`、`MANIFEST_FULL_BUNDLE.md` 和 `docs/MIGRATION_MANIFEST.md`。

是否进入 GitHub：

- `.gitignore` 和本轮新增/修改文档进入 GitHub。
- `paper/` 不进入 GitHub。

是否进入完整包：

- 本轮新增/修改文档进入完整包。
- `paper/` 不默认进入完整包，后续若需要必须单独确认。

明确未做：

- 未迁移 CLI、配置、测试、checkpoint、results、JSONL 或图件脚本。
- 未提交 `paper/main.tex` 或 `paper/figures/`。
- 未运行训练、量化、评估或图件生成。

验证：

- 后续提交前检查 `paper/` 是否被忽略。
- 后续提交前检查暂存区不包含 `paper/` 文件。
- 后续提交前检查目标仓库状态、差异统计和源仓库状态。
- `git check-ignore -v paper/main.tex paper/figures/w4a32_visual_results.png paper/figures/scrn_network_structure.png` 显示三者均由 `.gitignore` 中 `paper/` 规则忽略。
- `git ls-files paper` 无输出，说明 `paper/` 没有被 Git 跟踪。
- `git status --ignored --short paper` 输出 `!! paper/`，说明该目录作为忽略项存在。
- `git diff --check` 无输出。
- `git ls-files | rg '\.(npy|npz|pth|pt|ckpt|jsonl|segy|sgy)$'` 无匹配，退出码为 1，表示当前 Git 跟踪文件中没有这些大文件类型。
- 源仓库 `git status --short -- SCRN_BRECQ_app` 无输出。

结束状态：

- 目标仓库 `git status --short` 显示修改 `.gitignore`、`MANIFEST_FULL_BUNDLE.md`、`MANIFEST_GITHUB.md`、`docs/MIGRATION_LOG.md`、`docs/MIGRATION_MANIFEST.md`、`docs/MIGRATION_PLAN.md`、`docs/STAGE_REVIEW_INDEX.md`，新增 `docs/PAPER_REPRO_MAPPING.md` 和 `docs/stage_reviews/STAGE_03B_PAPER_REPRO_MAPPING_REVIEW.md`。
- 目标仓库 `git diff --stat` 显示 7 个已跟踪文件变更；新增文档尚未暂存，因此未出现在未暂存 diff stat 中。

## 2026-06-08 - 阶段 4A：迁移主线量化 CLI 与配置

目标：

- 迁移论文复现主线需要的 BRECQ 命令入口、NE009 selector realization 配置、默认权重量化配置，以及直接依赖的轻量辅助源码。
- 不迁移数据、模型检查点、完整 JSONL、运行输出、冒烟测试或历史失败运行。

开始状态：

- 阶段开始前目标仓库 `git status --short` 无输出。
- 阶段开始前目标仓库 `git diff --stat` 无输出。
- 源仓库状态检查无输出。

只读检查：

- 检查 `SCRN_BRECQ_app/scrn_brecq/cli/` 中主线入口依赖。
- 检查 `SCRN_BRECQ_app/scrn_brecq/configs/default_quant_config.json`。
- 检查 `SCRN_BRECQ_app/scrn_brecq/configs/activation_quantization/ne009/` 中 selector manifest 引用的配置闭包。
- 检查迁移文件中的旧包名、本机绝对路径、旧 `SCRN-main` 路径、冒烟测试引用和大文件后缀。

迁移内容：

- 复制 `scrn_brecq/cli/__init__.py`。
- 复制 `quantize_scrn.py`、`activation_only_quantize_scrn.py`、`evaluate_quantized_scrn.py`、`evaluate_quantized_scrn_multi.py`、`evaluate_quantized_scrn_grid.py`、`verify_quantized_scrn.py`。
- 复制 `materialize_ne008h_activation_selectors.py`、`profile_quantized_scrn_memory.py`、`estimate_deployment_memory.py`。
- 复制 `scrn_brecq/data/calibration_loader.py`，并生成最小 `scrn_brecq/data/__init__.py`。
- 复制 `configs/default_quant_config.json`。
- 复制 `configs/activation_quantization/ne009/` 下 `w4a4-fixed.json`、`w4a8-fixed.json`、`ne006r-fixed.json`、`ne007a-fixed.json`、`ne007b-fixed.json`、`ne007c-fixed.json`、`ne007g-fixed.json`、`ne007i-fixed.json`、`budget-500.json`、`budget-640.json`、`budget-680.json` 和 `selector_manifest.json`。

路径与内容调整：

- 将 `SCRN_BRECQ_app.scrn_brecq...` import 改为 `scrn_brecq...`。
- 将 `SCRN_BRECQ_app.scrn_repro...` import 改为 `scrn_repro...`。
- 将默认配置路径改为 `configs/default_quant_config.json`。
- 将量化运行输出路径改为 `runs/scrn_brecq/...`。
- 将 FP32 checkpoint 默认路径改为 `checkpoints/fp32/paper5/best.pth`。
- 将 W4A32 权重量化 checkpoint 默认路径改为 `checkpoints/quantized/w4a32/e007_w4a32_nbitsa4_metadata_seed.pth`。
- 将校准数据默认路径改为 `data/full/scrn_paper5_energy_filtered_perpatch_absmax_cali_1024_stratified`。
- 将测试数据默认路径改为 `data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478`。
- 将原 `SCRN-main/test_data/...` 默认路径改为 `data/intermediate/scrn_main_test/...`。

明确排除：

- 原仓库 `scrn_brecq/runs/`。
- 数据集、模型检查点、完整 JSONL 和 checkpoint 验证输出。
- 非 NE009 配置目录中的历史实验配置。
- 临时 probe、失败运行和冒烟测试相关脚本或产物。

验证：

- 旧包名、本机绝对路径、旧 `SCRN-main` 路径、冒烟测试引用和 `__pycache__` 扫描无输出。
- `.npy`、`.npz`、`.pth`、`.pt`、`.ckpt`、`.segy`、`.sgy`、`.jsonl` 大文件后缀扫描无输出。
- `python -B -m py_compile scrn_brecq/cli/*.py scrn_brecq/data/*.py` 通过。
- 所有 `configs/**/*.json` 可被 `json.loads` 解析。
- 在 `quant` 环境中完成阶段 4A 主要 CLI 与 `scrn_brecq.data` 导入检查。
- 已检查主线 CLI 的 `--help`，参数解析正常。
- 本轮验证产生的 `__pycache__` 已清理，未进入 Git。
- 源仓库状态检查无输出，源仓库未被修改。

结束状态：

- 目标仓库 `git status --short` 显示新增 `configs/activation_quantization/`、`configs/default_quant_config.json`、`scrn_brecq/cli/`、`scrn_brecq/data/`，并修改阶段文档和清单。
- 目标仓库 `git diff --stat` 显示已跟踪文档变更；新增源码和配置尚未暂存，因此未出现在未暂存 diff stat 中。

结论：

- 主线量化 CLI、NE009 论文配置和轻量依赖源码已迁移到新仓库。
- 当前只是阶段 4A，不等于量化实验资产全部完成。
- 阶段 6/7 仍需迁移或清单化数据、checkpoint、结果和校验信息。

## 2026-06-08 - 阶段五：迁移非冒烟测试

目标：

- 迁移或补齐短时间、确定性、非冒烟测试，覆盖当前已迁移 SCRN 和 BRECQ 源码、CLI 与配置。
- 不迁移依赖真实大数据、模型检查点、完整 JSONL、历史 source run 或未迁移图件脚本的测试。

开始状态：

- 阶段开始前目标仓库 `git status --short` 无输出。
- 源仓库状态检查无输出。

只读检查：

- 列出源仓库 `SCRN_BRECQ_app/scrn_repro/tests/`、`SCRN_BRECQ_app/scrn_brecq/tests/` 和 `SCRN_BRECQ_app/scrn_brecq/paper_artifacts/tests/`。
- 检查测试文件中是否引用旧包名、本机绝对路径、`SCRN-main`、`smoke_check`、真实数据集、runs、checkpoint、CUDA 或未迁移脚本。
- 将测试候选分为直接迁移、改写补齐、后续阶段处理和排除四类。

迁移内容：

- 迁移并适配 BRECQ activation precision、activation range、activation scale constraints 测试。
- 迁移并适配 packed export/deployment 测试。
- 迁移并适配 quantized eval grid/multi、verify、memory profile 和 deployment memory estimate 测试。
- 新建 `tests/test_brecq_activation_only_config.py`，专门验证新仓库 activation-only 默认路径、parser、checkpoint config 和 NE009 config 解析。
- 新建 `tests/test_brecq_ne009_selector_manifest.py`，验证已迁移 `selector_manifest.json` 与配置文件一致，不重跑依赖历史 NE008H source run 的 materialization 流程。

路径与内容调整：

- 将测试 import 从 `SCRN_BRECQ_app.scrn_brecq...` 改为 `scrn_brecq...`。
- 将测试中旧 runs、configs 和 datasets 路径改为新仓库相对路径。
- activation-only 配置测试使用临时 checkpoint、评估输入和校准目录，避免依赖完整包数据。
- NE009 selector 测试只读取已迁移 manifest/config，不要求历史 source run 目录存在。

明确排除：

- `SCRN_BRECQ_app/scrn_repro/cli/smoke_check.py` 和 `SCRN_BRECQ_app/scrn_brecq/cli/smoke_check.py`。
- `SCRN_BRECQ_app/scrn_brecq/paper_artifacts/tests/`，留到阶段 8 判断。
- `test_stratified_scrn_datasets.py` 和 `test_paper_scrn_datasets.py`，留到阶段 6 判断。
- `test_evaluate_packed_scrn.py` 和 `test_evaluate_packed_scrn_grid.py`，因为 packed eval CLI 未进入阶段 4A。
- 原 `test_materialize_ne008h_activation_selectors.py` 不整文件迁移，因为它会重跑依赖完整历史 source run 的流程。
- 原 `test_activation_only_quantize_scrn.py` 不整文件迁移，因为它大量引用未迁移旧 E006/E007 配置。

验证：

- 首次运行测试发现两类边界问题：activation-only 测试未提供临时校准目录；原 materialize 测试依赖缺失的 NE008H source run。
- 按根因修正后运行：
  `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m unittest discover -s tests -p 'test_*.py'`
- 结果：`Ran 77 tests in 0.139s`，`OK`。
- 新增测试文件中旧包名、本机绝对路径、`SCRN-main` 和 `smoke_check` 扫描无匹配。
- 测试运行后未发现 `__pycache__`。
- 源仓库状态检查无输出，源仓库未被修改。

结论：

- 新仓库已有阶段 5 非冒烟测试集合。
- 当前测试可验证迁移源码、配置解析和轻量算法逻辑，不替代阶段 6/7/8 的数据、checkpoint、结果和图件验证。

## 2026-06-08 - 阶段六：数据说明与完整包数据清单

目标：

- 明确 GitHub 不包含大数据，但完整包可包含原始 SEG-Y 和最终主线数据集。
- 迁移生成最终主线数据集所需的轻量源码和命令入口。
- 生成数据准备说明、原始 SEG-Y 清单和最终数据集摘要。

开始状态：

- 阶段开始前目标仓库 `git status --short` 无输出。
- 源仓库状态检查无输出。

只读检查：

- 审计 `SCRN_BRECQ_app/scrn_repro/datasets/` 下最终主线数据集。
- 审计 `Project/SCRN_quant/data/train/` 下五个原始 SEG-Y/SGY 文件。
- 读取最终三份数据集的 `manifest.json`，确认 `dataset_type`、样本数、source 配比、energy filter 和 manifest 大小。
- 检查 `scrn_brecq/data/paper_scrn_datasets.py`、`scrn_brecq/data/per_patch_normalization.py` 以及对应 CLI 和测试。

迁移内容：

- 复制并适配 `scrn_brecq/data/paper_scrn_datasets.py`。
- 复制并适配 `scrn_brecq/data/per_patch_normalization.py`。
- 复制并适配 `scrn_brecq/cli/prepare_scrn_paper_datasets.py`。
- 复制并适配 `scrn_brecq/cli/prepare_per_patch_normalized_datasets.py`。
- 更新 `scrn_brecq/data/__init__.py`，导出数据生成和 per-patch absmax 主线入口。
- 复制并适配 `tests/test_paper_scrn_datasets.py` 和 `tests/test_per_patch_normalization.py`。
- 更新 `data/README.md`。
- 新增 `data/manifests/README.md`、`DATA_PREPARATION.md`、`raw_segy_sources.csv` 和 `final_dataset_summary.csv`。

路径与内容调整：

- 将旧 import 改为 `scrn_brecq...` 和 `scrn_repro...`。
- 将原始 SEG-Y 默认路径改为 `data/raw_segy`。
- 将 paper-style energy-filtered 中间数据默认路径改为 `data/intermediate/...`。
- 将最终主线 per-patch absmax 数据默认路径改为 `data/full/...`。
- 将数据测试临时目录改为 `tests/tmp/...`。
- 数据清单中的源位置只保留项目相对审计来源，不写入本机绝对路径作为可运行路径。

完整包数据边界：

- 原始 SEG-Y：五个文件进入 `data/raw_segy/`。
- 最终主线数据集：三份 energy-filtered + per-patch absmax 数据集进入 `data/full/`。
- 中间 energy-filtered 数据：如完整包需要支持从中间数据继续生成最终数据集，可进入 `data/intermediate/`。
- `SHA256SUMS.txt` 在阶段 10 实际复制大文件后生成。

明确排除：

- 不复制任何 `.segy`、`.sgy` 或 `.npy`。
- 不复制完整大 `manifest.json`。
- 不迁移 `stratified_scrn_datasets.py` 和对应测试，因为它不是最终主线数据路线。
- 不运行长时间 SEG-Y 数据生成。

验证：

- 迁移源码和测试中旧包名、本机绝对路径、`SCRN-main` 和 `smoke_check` 扫描无匹配。
- 数据准备源码和测试通过静态编译检查。
- 本轮 `py_compile` 生成的 `__pycache__` 已清理。
- `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m unittest discover -s tests -p 'test_*.py'` 运行 96 个测试，结果为 `OK`。
- 两个新增数据 CLI 的 `--help` 检查通过。
- 数据生成模块和 CLI 导入检查通过。
- 大文件扫描无输出，未发现超过 5 MB 的待发布文件。
- 缓存扫描无输出，未发现 `__pycache__`。
- `git diff --check` 无输出。
- 源仓库状态检查无输出，源仓库未被修改。

结论：

- 阶段 6 已完成数据说明、生成代码、轻量测试和完整包数据清单。
- 当前 GitHub 仓库仍不包含真实大数据。
- 下一阶段应进入模型检查点与结果参考筛选。

## 2026-06-08 - 阶段 7A：模型检查点与结果候选审计

目标：

- 在不复制大文件的前提下，确认论文复现需要的 checkpoint、metrics、summary、verification、JSONL 和资源分析结果候选。
- 区分 GitHub 轻量结果、完整包大文件和明确排除项。
- 为阶段 7B 生成轻量结果摘要和阶段 10 制作完整包提供依据。

开始状态：

- 目标仓库 `git status --short` 无输出。
- 源仓库状态检查无输出。

只读检查范围：

- `SCRN_BRECQ_app/scrn_repro/runs/train/`
- `SCRN_BRECQ_app/scrn_repro/runs/test_multi/`
- `SCRN_BRECQ_app/scrn_brecq/runs/quant/`
- `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/E009_normalized_w4a32_dist4_global128_probe/`
- `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE008_memory_profiling/`
- `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/`

操作：

- 审计 FP32 固定网格评估 metrics、JSONL 和主线 `best.pth` checkpoint 候选。
- 审计 W4A32 单 run checkpoint、verification、summary 和固定网格 metrics/JSONL。
- 审计 NE009 W4A4、W4A8、NE006R、budget-500、NE007A、budget-640、budget-680、NE007G、NE007I、NE007C 等正式 selector realization 结果。
- 审计 NE008 理论 packed memory、memory composition 和 budget search 的轻量/完整包候选。
- 明确排除名称含 `smoke` 的 run、重复 epoch checkpoint、单样本 `.npy`、整段 `runs/`、失败 run、临时 probe run 和缓存。
- 新增 `docs/CHECKPOINT_RESULT_AUDIT.md`。
- 新增 `docs/stage_reviews/STAGE_07A_CHECKPOINT_RESULT_AUDIT_REVIEW.md`。
- 更新 `docs/MIGRATION_PLAN.md`、`docs/STAGE_REVIEW_INDEX.md`、`docs/MIGRATION_MANIFEST.md`、`MANIFEST_GITHUB.md` 和 `MANIFEST_FULL_BUNDLE.md`。

结论：

- 阶段 7A 已足以指导阶段 7B：GitHub 只应生成轻量主表摘要、结果来源映射和 checkpoint 来源映射。
- 模型检查点、完整 JSONL 和 verification 原始文件只应进入完整包，实际复制与 SHA256 留到阶段 10。
- 论文 W4A8、W4A4 报告值与 NE009 源 run 存在口径差异，后续摘要应保留 `paper_reported` 与 `source_run_measured` 两列。

验证：

- 本轮只写入新仓库文档和清单，不复制 `.pth`、`.jsonl`、`.npy`、SEG-Y 或 NumPy 数据集。
- 提交前检查目标仓库 Git 状态和差异统计。
- 提交前源仓库状态检查无输出，源仓库未被修改。

## 2026-06-08 - 阶段 7B：轻量结果摘要与来源映射

目标：

- 基于阶段 7A 已确认候选，生成 GitHub 可公开的轻量结果摘要。
- 建立论文表格、结果 metrics、checkpoint 和完整包目标路径之间的来源映射。
- 继续保持 checkpoint、完整 JSONL、verification 原始文件和完整 run 不进入 GitHub。

开始状态：

- 目标仓库 `git status --short` 无输出。
- 源仓库状态检查无输出。

只读检查：

- 从 FP32 固定网格 `metrics.json` 提取 `output_snr_db_mean` 和 `output_ssim_mean`。
- 从 W4A32 固定网格 `metrics.json` 提取 `quant_pre_recon_*` 和 `quant_post_recon_*`。
- 从 NE009 正式 selector realization `metrics.json` 提取 11 个对象的 pre/final SNR 与 SSIM。
- 从 NE008 theoretical deployment JSON 和 budget search JSON 提取 selector 理论 peak memory。
- 从 W4A32 verification/metrics 中确认 checkpoint 文件大小和 theoretical packed model size 的区别。

生成内容：

- `results_reference/metrics/main_metrics_summary.csv`
- `results_reference/metrics/main_metrics_summary.json`
- `results_reference/metrics/ne009_selector_summary.csv`
- `results_reference/summaries/result_source_map.md`
- `results_reference/summaries/checkpoint_source_map.md`
- `results_reference/paper_tables/table_metric_mapping.csv`
- 更新 `results_reference/README.md`
- 新增 `docs/stage_reviews/STAGE_07B_RESULTS_SUMMARY_REVIEW.md`
- 更新阶段计划、阶段索引、迁移清单、GitHub 清单和完整包清单。

结论：

- GitHub 现在有足够的轻量指标、selector summary、结果来源映射和 checkpoint 来源映射，用于支撑 README 和论文主表复现说明。
- 完整 JSONL、checkpoint、verification 原始文件和 SHA256 校验和仍留到阶段 10。
- W4A8 与 W4A4 的论文报告值和源 run measured 值差异已通过 `paper_reported` 与 `source_run_measured` 分列保留。

验证：

- `results_reference/metrics/main_metrics_summary.json` 通过 `jq empty` 校验。
- 三个 CSV 分别通过列数一致性检查。
- 大文件扫描无输出，未发现超过 5 MB 的待发布文件。
- 实际大文件后缀扫描无输出，未发现 `.pth`、`.jsonl`、`.npy`、`.segy` 或 `.sgy` 文件进入新仓库。
- `git diff --check` 无输出。
- 源仓库状态检查无输出，源仓库未被修改。

## 2026-06-08 - 阶段 8：论文图件脚本与最终图件边界

目标：

- 迁移论文第 4 章图件生成脚本和轻量元信息。
- 建立论文图件、生成脚本、完整包资产和最终图件目标之间的映射。
- 明确候选图、最终图件、完整 JSONL、checkpoint 和数据集不进入 GitHub。

开始状态：

- 阶段开始前目标仓库 `git status --short` 无输出。
- 源仓库 `git status --short -- SCRN_BRECQ_app/scrn_brecq/paper_artifacts` 无输出。

只读检查：

- 审计 `SCRN_BRECQ_app/scrn_brecq/paper_artifacts/experiments/`。
- 确认七个图件实验目录均有 `scripts/`、`candidates/`、`shortlisted/` 和 `final/`。
- 确认原仓库 `final/` 目录只有 README，没有最终 PNG/PDF 本体。
- 统计原仓库候选 PNG/PDF 共 250 个，本阶段不复制。

迁移内容：

- 复制并适配七个图件实验目录中的脚本、README 和 `experiment_info.json`。
- 复制并适配 `scrn_brecq/cli/visualize_quantized_scrn_grid.py`，作为图件脚本共享辅助入口。
- 新增 `paper_artifacts/FIGURE_SOURCE_MAP.md`。
- 新增 `paper_artifacts/scripts/README.md`。
- 新增 `paper_artifacts/final_figures/FIGURE_MANIFEST.md`。
- 新增 `docs/stage_reviews/STAGE_08_PAPER_ARTIFACTS_REVIEW.md`。
- 更新 `paper_artifacts/README.md`、阶段计划、阶段索引、迁移清单、GitHub 清单和完整包清单。
- 更新 `.gitignore`，允许 `paper_artifacts/final_figures/FIGURE_MANIFEST.md` 进入 Git，同时继续忽略最终图件本体。

路径与内容调整：

- 将图件脚本 import 从 `SCRN_BRECQ_app.scrn_brecq...` 改为 `scrn_brecq...`。
- 将图件脚本 import 从 `SCRN_BRECQ_app.scrn_repro...` 改为 `scrn_repro...`。
- 将图件脚本仓库根目录层级推断改为新仓库结构。
- 将默认数据、checkpoint、完整 JSONL、原始 SEG-Y 和输出 cache 路径改为新仓库相对路径。

明确排除：

- 不复制候选 PNG/PDF。
- 不复制候选 manifest。
- 不复制最终图件本体。
- 不复制完整 JSONL、checkpoint、NumPy 数据集或 SEG-Y。
- 不迁移图件脚本测试目录，因为它依赖候选图和完整资产。
- 不处理用户已说明不用管的 `scrn_network_structure.png`。

验证：

- 阶段 8 脚本和图件目录中旧包名、本机绝对路径、`SCRN-main` 和旧仓库根目录层级扫描无匹配。
- `paper_artifacts/experiments/` 未发现 `.png`、`.pdf`、`.pyc`、`.npy`、`.pth`、`.jsonl`、`.segy` 或 `.sgy`。
- 对图件脚本和 `visualize_quantized_scrn_grid.py` 运行语法检查。
- 对七个图件相关命令运行 `--help` 检查。
- 大文件扫描无输出。
- `git diff --check` 无输出。
- 源仓库状态检查无输出，源仓库未被修改。

结论：

- GitHub 现在具备论文图件复现所需的脚本、元信息和来源映射。
- 完整包仍需在阶段 10 由用户确认最终选用图件后复制或重新生成，并生成 SHA256。

## 2026-06-09 - 阶段 9A：精简环境依赖

目标：

- 基于当前新仓库源码实际 import 反推精简复现依赖。
- 生成 `environment.yml` 和 `requirements.txt`。
- 明确本环境文件不是原开发环境 `quant` 的完整导出，也不参考其它无关项目。

开始状态：

- 阶段开始前目标仓库 `git status --short` 无输出。
- 源仓库 `git status --short -- SCRN_BRECQ_app` 无输出。

审计范围：

- `scrn_repro/`
- `scrn_brecq/`
- `tests/`
- `paper_artifacts/experiments/`

审计结论：

- 外部直接依赖为 `torch`、`numpy`、`matplotlib`、`scikit-image` 和 `segyio`。
- 当前验证环境 `quant` 中参考版本为 Python 3.10.20、torch 2.10.0、numpy 2.2.6、matplotlib 3.10.8、scikit-image 0.25.2、segyio 1.9.14。
- 当前验证环境 PyTorch CUDA 为 12.8。

明确排除：

- 不导出 `conda env export -n quant`。
- 不纳入未被当前仓库直接导入的开发环境包。
- 不参考 `seismic-inr-reconstruction` 或其它无关项目的环境、Makefile 和复现报告。
- 不纳入 `pandas`、`scipy`、`scikit-learn`、`opencv-python`、`pillow`、`pyyaml`、`tqdm`、`pylops`、`curvelops`、`deepwave`、`torchvision`。

生成内容：

- `environment.yml`
- `requirements.txt`
- `docs/DEPENDENCY_AUDIT.md`
- `docs/stage_reviews/STAGE_09A_ENVIRONMENT_REVIEW.md`
- 更新阶段计划、阶段索引、迁移清单、GitHub 清单和完整包清单。

验证：

- 五个直接依赖在当前 `quant` 环境中导入通过。
- 阶段 9A 环境文件中没有本机绝对路径。
- 阶段 9A 环境文件中没有无关项目依赖。
- `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m unittest discover -s tests -p 'test_*.py'` 运行 96 个测试，结果为 `OK`。

结论：

- 阶段 9A 已完成精简环境依赖整理。
- README 和复现实验报告仍留到阶段 9B/9C。

## 2026-06-09 - 阶段 9B：GitHub README

目标：

- 将顶层 `README.md` 从初始骨架说明重写为 GitHub 公开仓库入口。
- 明确 GitHub 轻量仓库和完整离线包的边界。
- 提供环境、数据、FP32 训练、BRECQ 量化、结果、图件和测试的命令索引。

开始状态：

- 阶段开始前目标仓库 `git status --short` 无输出。
- 源仓库 `git status --short -- SCRN_BRECQ_app` 无输出。

参考依据：

- `data/README.md`
- `data/manifests/DATA_PREPARATION.md`
- `results_reference/README.md`
- `results_reference/metrics/main_metrics_summary.csv`
- `results_reference/summaries/checkpoint_source_map.md`
- `paper_artifacts/FIGURE_SOURCE_MAP.md`
- `docs/DEPENDENCY_AUDIT.md`
- 已迁移 CLI 的 `--help` 输出。

迁移内容：

- 重写 `README.md`。
- 新增 `docs/stage_reviews/STAGE_09B_README_REVIEW.md`。
- 更新阶段计划、阶段索引、迁移清单、GitHub 清单和完整包清单。

边界：

- 本阶段不生成 `docs/REPRODUCTION_REPORT.md`。
- 本阶段不生成 `docs/REPRODUCTION_FULL_REPORT.md`。
- 本阶段不复制数据、checkpoint、完整 JSONL 或最终图件。
- 本阶段不运行长时间训练、量化、固定网格评估或图件生成。

验证：

- README 中本机绝对路径扫描无匹配。
- README 中无关项目引用扫描无匹配。
- README 中未出现旧仓库兼容入口。
- README 命令使用新仓库相对路径。
- `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m unittest discover -s tests -p 'test_*.py'` 运行 96 个测试，结果为 `OK`。

结论：

- 阶段 9B 已完成 GitHub README。
- 复现实验报告仍留到阶段 9C。

## 2026-06-09 - 阶段 9C：复现实验报告

目标：

- 生成 GitHub 精简复现实验报告和完整离线包复现实验报告。
- 将公开仓库、完整包、论文主表指标、数据资产、checkpoint 资产、完整 JSONL、verification 输出和最终图件之间的边界写清楚。
- 明确阶段 10 需要复制和校验的完整包资产。

开始状态：

- 阶段开始前目标仓库 `git status --short` 无输出。
- 源仓库 `git status --short -- SCRN_BRECQ_app` 无输出。

参考依据：

- `README.md`
- `data/manifests/DATA_PREPARATION.md`
- `results_reference/metrics/main_metrics_summary.csv`
- `results_reference/metrics/ne009_selector_summary.csv`
- `results_reference/summaries/result_source_map.md`
- `results_reference/summaries/checkpoint_source_map.md`
- `MANIFEST_FULL_BUNDLE.md`
- `paper_artifacts/FIGURE_SOURCE_MAP.md`
- `docs/CHECKPOINT_RESULT_AUDIT.md`

生成内容：

- 新增 `docs/REPRODUCTION_REPORT.md`。
- 新增 `docs/REPRODUCTION_FULL_REPORT.md`。
- 新增 `docs/stage_reviews/STAGE_09C_REPRODUCTION_REPORTS_REVIEW.md`。
- 更新 `README.md`、阶段计划、阶段索引、迁移清单、GitHub 清单和完整包清单。

边界：

- 本阶段只生成纯文本报告和记录文档。
- 不复制原始 SEG-Y、NumPy 数据集、模型检查点、完整 JSONL、verification 原始输出或最终图件。
- 不运行长时间训练、量化、固定网格评估或图件生成。
- 不参考其它无关项目。

验证：

- 报告和 README 中本机绝对路径扫描无匹配。
- 报告和 README 中无关项目引用扫描无匹配。
- 排除本地参考 `paper/` 后，大文件扫描无输出。
- `git diff --check` 无输出。
- `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m unittest discover -s tests -p 'test_*.py'` 运行 96 个测试，结果为 `OK`。

结论：

- 阶段 9 环境、README 和复现实验报告已完成。
- 下一步进入阶段 10：完整包资产复制、SHA256 校验、最终验证、打包与发布准备。

## 2026-06-09 - 阶段 10A：完整包资产确认计划

目标：

- 在复制任何大文件之前，确认完整离线复现包的最终资产范围。
- 将数据、checkpoint、完整 JSONL、verification、资源分析文件和最终图件分为必选、可选和排除三类。
- 为阶段 10B 到 10F 的复制、校验和打包提供基准清单。

开始状态：

- 阶段开始前目标仓库 `git status --short` 无输出。
- 源仓库 `git status --short -- SCRN_BRECQ_app` 无输出。

只读检查：

- 检查 `MANIFEST_FULL_BUNDLE.md`、`data/manifests/DATA_PREPARATION.md`、`results_reference/summaries/checkpoint_source_map.md`、`results_reference/summaries/result_source_map.md`、`results_reference/metrics/ne009_selector_summary.csv` 和 `paper_artifacts/FIGURE_SOURCE_MAP.md`。
- 只读确认五个原始 SEG-Y/SGY 文件存在。
- 只读确认三份最终主线数据集目录存在。
- 只读确认 FP32、W4A32 和 NE009 主要 checkpoint 候选存在。
- 只读确认 FP32、W4A32 和 NE009 主要 metrics/JSONL 候选存在。
- 只读确认原仓库 `paper_artifacts/experiments/*/final/` 只有 README，没有最终图件本体；本地 `paper/figures/` 存在四张建议最终图件和一张本阶段排除的模型结构图。

生成内容：

- 新增 `docs/FULL_BUNDLE_ASSET_PLAN.md`。
- 新增 `docs/stage_reviews/STAGE_10A_FULL_BUNDLE_ASSET_PLAN_REVIEW.md`。
- 更新阶段计划、阶段索引、迁移清单、GitHub 清单和完整包清单。

边界：

- 本阶段只生成清单和验收文档。
- 不复制原始 SEG-Y、NumPy 数据集、模型检查点、完整 JSONL、verification 原始输出或最终图件。
- 不运行训练、量化、固定网格评估、checkpoint verification 或图件生成。

验证：

- 新文档、阶段计划和 manifest 中本机绝对路径与无关项目引用扫描无匹配。
- 排除本地参考 `paper/` 后，大文件扫描无输出。
- `git diff --check` 无输出。
- `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m unittest discover -s tests -p 'test_*.py'` 运行 96 个测试，结果为 `OK`。
- 源仓库状态检查无输出，源仓库未被修改。

结论：

- 阶段 10A 已明确完整包必选、可选和排除资产。
- 下一步进入阶段 10B 前，需要用户确认中间数据是否不默认复制、可选 selector checkpoint 是否复制、最终图件是否使用 `paper/figures/` 中的四张论文图。

## 2026-06-09 - 阶段 10B：完整包数据资产复制

目标：

- 将完整包必选数据资产复制到 `bundles/scrn_brecq_repro_full/`。
- 复制五个原始 SEG-Y/SGY 文件和三份最终主线 per-patch absmax 数据集。
- 验证目标文件大小、数据集 `.npy` 数量和 rsync dry-run 差异。

开始状态：

- 阶段开始前目标仓库 `git status --short` 无输出。
- 源仓库 `git status --short -- SCRN_BRECQ_app` 无输出。
- `bundles/scrn_brecq_repro_full/` 不存在。
- 磁盘剩余约 13T。

复制内容：

- 从 `Project/SCRN_quant/data/train/` 复制五个原始 SEG-Y/SGY 到 `bundles/scrn_brecq_repro_full/data/raw_segy/`。
- 从 `SCRN_BRECQ_app/scrn_repro/datasets/` 复制三份最终主线数据集到 `bundles/scrn_brecq_repro_full/data/full/`。

验证：

- 原始 SEG-Y/SGY 目标文件大小为：
  - `1997_2.5D_shots.segy`：175046160
  - `7m_shots_0201_0329.segy`：947884560
  - `Anisotropic_FD_Model_Shots_part1.sgy`：1937603600
  - `Kerry3D.segy`：1107042960
  - `shots0001_0200.segy`：1980212400
- 最终数据集 `.npy` 数量为：
  - train：10750
  - calibration：1024
  - test：478
- `rsync -ain` dry-run 对原始 SEG-Y/SGY 无输出。
- `rsync -ain` dry-run 对三份最终主线数据集无输出。
- `git status --ignored --short bundles/scrn_brecq_repro_full` 显示该目录被忽略。
- `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m unittest discover -s tests -p 'test_*.py'` 运行 96 个测试，结果为 `OK`。
- 源仓库状态检查无输出，源仓库未被修改。

边界：

- 本阶段不复制 `data/intermediate/`。
- 本阶段不复制 checkpoint、完整 JSONL、verification 或最终图件。
- 本阶段不生成 SHA256，留到阶段 10E。
- 完整包大文件写入 `bundles/`，不进入 GitHub。

结论：

- 阶段 10B 已完成完整包数据资产复制。
- 下一步进入阶段 10C：复制 checkpoint、完整 JSONL、verification 和资源分析文件。

## 2026-06-09 - 阶段 10C：完整包模型与结果资产复制

目标：

- 将完整包必选的 FP32、W4A32 和 NE009 主线 checkpoint 复制到 `bundles/scrn_brecq_repro_full/`。
- 将完整包必选的完整 JSONL、metrics、verification 原始输出和 NE008 资源分析 JSON 复制到完整包目录。
- 保持所有大文件资产被 Git 忽略，不进入 GitHub。

开始状态：

- 阶段开始前目标仓库 `git status --short` 无输出。
- 源仓库 `git status --short -- SCRN_BRECQ_app` 无输出。
- 目标完整包已包含阶段 10B 数据资产。

复制内容：

- 复制 `checkpoints/fp32/paper5/best.pth`。
- 复制 `checkpoints/quantized/w4a32/pre_recon.pth` 和 `checkpoints/quantized/w4a32/final.pth`。
- 复制 NE009 必选对象 `w4a4-fixed`、`w4a8-fixed`、`ne007a-fixed`、`ne006r-fixed`、`budget-500` 的 `quantized_scrn_brecq_pre_act_recon.pth` 与 `quantized_scrn_brecq.pth`。
- 复制 FP32、W4A32 和 NE009 五个主线对象的完整 `metrics.json` 与 `per_sample_metrics.jsonl`。
- 复制 W4A32 `summary.md`、W4A32 量化 `metrics.json` 到 `quant_metrics.json`。
- 复制 W4A32 `verification.json` 和 NE009 五个主线对象的 `verification_final.json`。
- 复制 NE008 `model_deployment_estimates.json`、`bitwidth_inventory.json` 和 `combined_policy_summary.json`。

验证：

- checkpoint `.pth` 数量为 13。
- 完整 `per_sample_metrics.jsonl` 数量为 7。
- 完整评测 `metrics.json` 数量为 7。
- checkpoint verification JSON 数量为 6。
- NE008 资源分析 JSON 数量为 3。
- W4A32 `summary.md` 和 `quant_metrics.json` 均存在。
- `git status --ignored --short bundles/scrn_brecq_repro_full` 显示完整包目录被忽略。

边界：

- 未复制 `w4a32-weight`、`budget-640`、`budget-680`、`ne007g-fixed`、`ne007i-fixed`、`ne007c-fixed` 或 `ne007b-fixed`。
- 未复制完整 run 目录、重复 run、失败 run、临时 probe run、smoke run、预测 `.npy` 或缓存。
- 本阶段不生成 SHA256，留到阶段 10E。
- 本阶段不复制最终图件，留到阶段 10D。

结论：

- 阶段 10C 已完成完整包模型与结果资产复制。
- 下一步进入阶段 10D：复制或确认最终论文图件。

## 2026-06-09 - 阶段 10D：完整包最终论文图件复制

目标：

- 从本地论文参考目录 `paper/figures/` 复制最终实验图件到完整包目录。
- 只处理论文实验图件，不处理模型结构图、未引用 PDF 或候选图目录。
- 保持最终图件本体被 Git 忽略，不进入 GitHub。

开始状态：

- 阶段开始前目标仓库 `git status --short` 无输出。
- 源仓库 `git status --short -- SCRN_BRECQ_app` 无输出。
- `paper/figures/` 中存在 `fp32_example.png`、`w4a32_visual_results.png`、`w4a8_visual_results.png`、`w4a4_visual_results.png`、`scrn_network_structure.png` 和 `empty-resolution.pdf`。

只读检查：

- `paper/main.tex` 引用了四张实验图和一张模型结构图。
- 用户此前已明确模型结构图不用管。
- `empty-resolution.pdf` 未在 `paper/main.tex` 中发现明确引用。

复制内容：

- `paper/figures/fp32_example.png` 复制到 `bundles/scrn_brecq_repro_full/paper_artifacts/final_figures/fp32_example.png`。
- `paper/figures/w4a32_visual_results.png` 复制到 `bundles/scrn_brecq_repro_full/paper_artifacts/final_figures/w4a32_visual_results.png`。
- `paper/figures/w4a8_visual_results.png` 复制到 `bundles/scrn_brecq_repro_full/paper_artifacts/final_figures/w4a8_visual_results.png`。
- `paper/figures/w4a4_visual_results.png` 复制到 `bundles/scrn_brecq_repro_full/paper_artifacts/final_figures/w4a4_visual_results.png`。

验证：

- 完整包 `final_figures/` 中存在四张 PNG。
- 文件大小分别为 `276613`、`775876`、`787456` 和 `891363` 字节。
- `rsync -ain` dry-run 无输出。
- `git status --ignored --short bundles/scrn_brecq_repro_full/paper_artifacts/final_figures` 显示完整包目录被忽略。

边界：

- 未复制 `scrn_network_structure.png`。
- 未复制 `empty-resolution.pdf`。
- 未复制原仓库候选图、候选 manifest 或空 final 目录。
- 本阶段不生成 SHA256，留到阶段 10E。

结论：

- 阶段 10D 已完成完整包最终实验图件复制。
- 下一步进入阶段 10E：生成 SHA256 并做完整包一致性验证。

## 2026-06-09 - 阶段 10E：完整包 SHA256 与一致性验证

目标：

- 在完整包根目录生成 `SHA256SUMS.txt`。
- 校验完整包内数据、checkpoint、完整 JSONL、verification、资源分析和最终图件的一致性。
- 确认完整包仍被 Git 忽略，公开仓库区域没有误加入大文件。

开始状态：

- 阶段开始前目标仓库 `git status --short` 无输出。
- 源仓库 `git status --short -- SCRN_BRECQ_app` 无输出。
- 完整包目录大小约 `6.7G`。

生成内容：

- 在 `bundles/scrn_brecq_repro_full/SHA256SUMS.txt` 生成完整包校验清单。
- 校验清单使用相对完整包根目录的 `./...` 路径。
- `SHA256SUMS.txt` 行数为 12305。
- 完整包内除 `SHA256SUMS.txt` 自身外的文件数为 12305。
- `SHA256SUMS.txt` 大小约 `1.8M`。

验证：

- 执行 `sha256sum -c SHA256SUMS.txt`，命令退出码为 0，全部条目校验成功。
- 原始 SEG-Y/SGY 数量为 5。
- 最终数据集 `.npy` 数量为 train 10750、calibration 1024、test 478。
- checkpoint `.pth` 数量为 13。
- 完整 `per_sample_metrics.jsonl` 数量为 7。
- 完整评测 `metrics.json` 数量为 7。
- verification JSON 数量为 6。
- NE008 资源分析 JSON 数量为 3。
- 最终实验图件数量为 4。
- `git status --ignored --short bundles/scrn_brecq_repro_full` 显示完整包目录被忽略。
- 排除 `paper/` 和 `bundles/` 后，公开仓库区域未发现超过 5MB 的文件。
- 源仓库状态检查无输出，源仓库未被修改。

边界：

- 本阶段不生成完整包压缩文件，留到阶段 10F。
- 本阶段不推送 GitHub。
- 本阶段不运行长时间训练、量化或固定网格评估。

结论：

- 阶段 10E 已完成完整包 SHA256 生成与一致性验证。
- 下一步进入阶段 10F：生成完整包压缩包、发布前最终检查和远端发布准备。

## 2026-06-09 - 阶段 11 计划：复现审计、试运行与仓库改进

目标：

- 将“复现审计、试运行与仓库改进”整理为独立阶段计划。
- 明确公开仓库审计、完整包审计、文档一致性审计、环境复核、分层复现实跑、问题修复和发布前总审计的边界。
- 在正式执行阶段 11 前，先建立可审查的中文计划文档。

新增内容：

- 新增 `docs/repro_audit/REPRO_AUDIT_PLAN.md`。
- 更新 `MANIFEST_GITHUB.md`、`MANIFEST_FULL_BUNDLE.md` 和 `docs/STAGE_REVIEW_INDEX.md`，登记阶段 11 计划状态。
- 更新 `docs/MIGRATION_MANIFEST.md`，记录本轮新增计划文档和清单同步。

边界：

- 本轮只生成计划文档，不执行审计命令。
- 本轮不修改源码、配置、数据、checkpoint、完整 JSONL、verification、图件或完整包。
- 本轮不运行训练、量化、评估、压缩打包或远端推送。

结论：

- 阶段 11 已形成执行计划。
- 下一步可按计划从阶段 11A 公开仓库边界审计开始。

## 2026-06-09 - 阶段 11A：公开仓库边界审计

目标：

- 检查 GitHub 公开仓库是否误包含大文件、受禁扩展、完整包资产、论文本地目录、运行产物、本机绝对路径、旧包名运行依赖或 smoke/失败/临时 run。
- 验证 `.gitignore` 对完整包、论文目录、数据、checkpoint、完整 JSONL 和最终图件的保护。
- 生成公开仓库边界审计报告和阶段验收记录。

开始状态：

- 阶段开始前目标仓库 `git status --short` 无输出。
- 源仓库 `git status --short -- SCRN_BRECQ_app` 无输出。
- 目标仓库 Git 跟踪文件数为 210。

检查结果：

- 排除 `paper/` 和 `bundles/` 后，公开仓库区域未发现超过 5MB 的文件。
- Git 跟踪文件中未发现 `.npy`、`.npz`、`.pth`、`.pt`、`.ckpt`、`.segy`、`.sgy`、`.jsonl`、`.png`、`.pdf` 或 `.log`。
- `paper/`、`bundles/` 和 `runs/` 没有进入 Git 跟踪。
- 公开 README、配置、源码、测试和复现实验报告未发现 `/home/data1/...` 本机绝对路径。
- `SCRN_BRECQ_app` 只作为 source path 或迁移说明出现，不构成可运行依赖。
- 未发现 `*smoke*` 文件；未发现 `__pycache__`、`.pytest_cache`、`outputs/` 或 `logs/` 进入公开仓库。
- 工作区存在 ignored 的 `runs/paper_artifacts/matplotlib_cache/fontlist-v390.json`，大小约 124K，不进入 GitHub。
- `.gitignore` 成功忽略 `bundles/**`、`paper/`、`.segy`、`.pth` 和 `.jsonl` 等关键目标。

新增内容：

- 新增 `docs/repro_audit/REPO_BOUNDARY_AUDIT.md`。
- 新增 `docs/stage_reviews/STAGE_11A_REPO_BOUNDARY_AUDIT_REVIEW.md`。
- 更新 `MANIFEST_GITHUB.md`、`MANIFEST_FULL_BUNDLE.md`、`docs/STAGE_REVIEW_INDEX.md` 和 `docs/MIGRATION_MANIFEST.md`。

边界：

- 本阶段只做公开仓库边界审计和文档记录，不删除 ignored 缓存。
- 本阶段不修改源码、配置、数据、checkpoint、完整 JSONL、verification、图件或完整包资产。
- 本阶段不运行训练、量化、固定网格评估、checkpoint verification 或压缩打包。

结论：

- 阶段 11A 公开仓库边界审计通过，未发现 P0/P1 问题。
- 下一步进入阶段 11B：论文激活量化结果口径修正。

## 2026-06-09 - 阶段 11B：论文激活量化结果口径修正

目标：

- 将论文 W4A8/W4A4 主表、图件来源、checkpoint 和完整 JSONL 对齐到 NE000 原始激活量化结果。
- 保留 NE009 `w4a8-fixed` 与 `w4a4-fixed` 作为 selector/search realization 参考对象，不再把它们作为论文原始 W4A8/W4A4 主实验来源。
- 追加论文原始 W4A8/W4A4 必要资产到完整包，并同步公开轻量文档和结果映射。

开始状态：

- 阶段开始前目标仓库 `git status --short` 无输出。
- 源仓库 `git status --short -- SCRN_BRECQ_app` 无输出。

只读确认：

- W4A8 原始结果来自 `NE000_0_normalized_w4a8_activation_reconstruction`，final 指标为 `17.449507 / 0.962868`。
- W4A4 原始结果来自 `NE000_2_normalized_w4a4_activation_reconstruction_probe`，final 指标为 `12.914963 / 0.939563`。
- 两者均为 478 个测试样本乘 25 个退化条件，总样本条件数 11950。

完整包新增：

- 复制 `w4a8-original` 与 `w4a4-original` 的 input、pre-act-recon、final checkpoint 到 `bundles/scrn_brecq_repro_full/checkpoints/quantized/activation_baseline/`。
- 复制对应 `metrics.json`、`per_sample_metrics.jsonl`、`summary.md`、`eval_config.json` 到 `bundles/scrn_brecq_repro_full/results_reference/full_jsonl/activation_baseline/`。
- 复制对应 `verification_pre_act_recon.json` 与 `verification_final.json` 到 `bundles/scrn_brecq_repro_full/results_reference/verification/activation_baseline/`。
- 重新生成并验证完整包 `SHA256SUMS.txt`，当前条目数为 12329。
- 数量复核结果：原始 SEG-Y/SGY 5 个，train/cali/test `.npy` 分别为 10750/1024/478，checkpoint `.pth` 为 19 个，完整 `per_sample_metrics.jsonl` 为 9 个，评测 `metrics.json` 为 9 个，verification JSON 为 10 个，NE008 资源 JSON 为 3 个，最终图件为 4 个。

GitHub 轻量更新：

- 新增 `configs/activation_quantization/baseline/w4a8-original.json` 与 `w4a4-original.json`。
- 更新主表 metrics、结果来源映射、checkpoint 来源映射、论文表格映射和图件来源映射。
- 更新 README、两份复现实验报告、论文复现映射、checkpoint/result 审计、完整包资产计划和 manifest。
- 新增 `docs/repro_audit/PAPER_ACTIVATION_RESULT_ALIGNMENT.md` 和 `docs/stage_reviews/STAGE_11B_PAPER_ACTIVATION_RESULT_ALIGNMENT_REVIEW.md`。

边界：

- 本阶段不重跑 W4A8/W4A4 激活量化。
- 本阶段不重跑全量 fixed-grid eval。
- 本阶段不重新生成最终论文图件。
- 本阶段不删除 NE009 `w4a8-fixed` 或 `w4a4-fixed` 资产。

结论：

- 论文 W4A8/W4A4 主实验口径已从 NE009 `fixed` realization 修正为 NE000 `original`。
- 新增完整包资产仍被 `.gitignore` 保护，不进入 GitHub。
- 完整包 SHA256 已重新生成并校验通过。
- 下一步进入阶段 11C：论文模型资产补齐审计。

## 2026-06-09 - 阶段 11C：论文模型资产补齐审计

目标：

- 根据论文复现真实需要，重新检查完整包模型资产闭包。
- 区分 W4A32 单卡/分布式 run、原始 W4A8/W4A4、原始 NE006r、原始 NE007a/b/c、NE009 fixed realization 和 packed 部署格式。
- 只记录审计结论，不直接复制或删除大文件。

开始状态：

- 阶段开始前目标仓库 `git status --short` 无输出。
- 源仓库 `git status --short -- SCRN_BRECQ_app` 无输出。
- 目标仓库上一提交为 `896f058 修正论文激活量化结果口径`。

只读确认：

- 用户列出的 FP32、W4A32、原始 W4A8、原始 W4A4、原始 NE006r、原始 NE007a/b/c、NE009 主线与可选对象 checkpoint 均已确认存在。
- 原始 NE006r rerun2、原始 NE007a/b/c、NE009 主线与可选对象均有 verification 和 grid478 eval 旁证。
- W4A32/W4A8/W4A4 packed 部署格式目录存在，且均包含 `weights.bin`、`aux_fp32.bin`、`manifest.json` 和 `summary.json`。

发现：

- 当前完整包 W4A32 使用分布式 run `20260509_182611_normalized_w4a32_1024cali_w20000_dist4_bsz32_global128`，而论文图件和源日志反复引用单卡 run `20260509_144941_normalized_w4a32_1024cali_w20000_single_gpu1`。
- 当前完整包 W4A32 未包含 `quantized_scrn_brecq_weight_recon.pth`。
- 当前完整包未独立保留原始 NE006r rerun2。
- 当前完整包未独立保留原始 NE007a、NE007b、NE007c。
- 当前完整包未复制 W4A32/W4A8/W4A4 packed 部署格式文件。
- NE009 `w4a4-fixed` 与 `w4a8-fixed` 应作为 selector/search realization 参考或诊断 anchor，不应作为原始 W4A4/W4A8 主实验来源。
- corrected `w4a8-fixed` 应使用 `20260518_173854`，第一次 `20260518_171000` run 不应进入最终资产。

新增内容：

- 新增 `docs/repro_audit/PAPER_MODEL_ASSET_ALIGNMENT_AUDIT.md`。
- 新增 `docs/stage_reviews/STAGE_11C_PAPER_MODEL_ASSET_ALIGNMENT_AUDIT_REVIEW.md`。
- 更新 `docs/repro_audit/REPRO_AUDIT_PLAN.md`，将原完整包审计顺延为阶段 11D。
- 更新 `docs/STAGE_REVIEW_INDEX.md`。

边界：

- 本阶段不复制 checkpoint、JSONL、packed `.bin` 或图件。
- 本阶段不删除当前完整包中的 NE009 `w4a4-fixed` 或 `w4a8-fixed`。
- 本阶段不重新生成 `SHA256SUMS.txt`。
- 本阶段不运行训练、量化、fixed-grid eval 或 checkpoint verification。

结论：

- 当前完整包不能直接视为最终论文模型资产闭包。
- 下一轮应先由用户确认 W4A32 来源、原始 NE006r、原始 NE007a/b/c、packed 三类目录和 NE009 可选对象的保留级别，然后再补复制大文件并重新生成 SHA256。

## 2026-06-09 - 阶段 11C 后续：完整包模型资产补齐

目标：

- 根据用户确认的推荐清单补齐完整包模型资产。
- 写入范围仅限 `bundles/scrn_brecq_repro_full/` 和公开轻量文档。
- 原仓库继续只读。

开始状态：

- 阶段开始前目标仓库 `git status --short` 无输出。
- 源仓库 `git status --short -- SCRN_BRECQ_app` 无输出。
- 目标仓库上一提交为 `7475eba 记录论文模型资产补齐审计`。

完整包新增：

- 复制 W4A32 单卡主来源到 `checkpoints/quantized/w4a32-single/`。
- 复制 W4A32 单卡 fixed-grid eval 到 `results_reference/full_jsonl/w4a32-single/`。
- 复制 W4A32 单卡 verification 到 `results_reference/verification/w4a32-single/`。
- 复制原始 NE006r rerun2 到 `checkpoints/quantized/activation_granularity/ne006r-rerun2/`、`results_reference/full_jsonl/activation_granularity/ne006r-rerun2/` 和 `results_reference/verification/activation_granularity/ne006r-rerun2/`。
- 复制原始 NE007a、NE007b、NE007c 到 `checkpoints/quantized/mixed_precision/`、`results_reference/full_jsonl/mixed_precision/` 和 `results_reference/verification/mixed_precision/`。
- 复制 W4A32、W4A8、W4A4 packed 部署格式到 `checkpoints/packed/{w4a32,w4a8,w4a4}/`。

数量复核：

- 原始 SEG-Y/SGY：5。
- train/cali/test `.npy`：10750 / 1024 / 478。
- checkpoint `.pth`：30。
- packed `.bin`：6。
- 完整 `per_sample_metrics.jsonl`：14。
- 完整 `metrics.json`：14。
- verification JSON：15。
- NE008 资源 JSON：3。
- 最终实验图件：4。

SHA256：

- 重新生成 `bundles/scrn_brecq_repro_full/SHA256SUMS.txt`。
- 阶段 11C 后续完成时条目数为 12392。
- 执行 `sha256sum -c --quiet SHA256SUMS.txt`，退出码为 0，校验通过。

GitHub 轻量更新：

- W4A32 主表来源从 E009 分布式 run 切换为 E007 单卡 run。
- 更新 `results_reference/metrics/main_metrics_summary.csv` 与 `.json`。
- 更新 `results_reference/paper_tables/table_metric_mapping.csv`。
- 更新 `results_reference/summaries/result_source_map.md` 与 `checkpoint_source_map.md`。
- 更新 W4A32/W4A8/W4A4 图件实验元信息，将 W4A32 参考 checkpoint、JSONL 和 metrics 来源同步为 `w4a32-single`。
- 更新 `paper_artifacts/FIGURE_SOURCE_MAP.md`，将 W4A32 图件来源同步为单卡主 run。
- 更新 README、复现实验报告、完整包资产计划、完整包 manifest、阶段索引和阶段 11 审计计划。
- 新增 `docs/stage_reviews/STAGE_11C_FULL_BUNDLE_MODEL_ASSET_COMPLETION_REVIEW.md`。

边界：

- 未删除当前完整包中的 W4A32 分布式 run 资产，保留为旁证。
- 未删除 NE009 `w4a4-fixed` 或 `w4a8-fixed`。
- 未复制 NE009 `ne007c-fixed` checkpoint 或完整 JSONL，该对象仍为可选高质量 anchor。
- 未复制 `budget-640`、`budget-680`、`ne007g-fixed`、`ne007i-fixed`、`ne007b-fixed` checkpoint 或完整 JSONL。
- 未复制完整 run 目录、预测 `.npy`、失败 run、临时 probe run、smoke run 或缓存。

结论：

- 阶段 11C 后续模型资产补齐已完成。
- 当前完整包已包含用户确认的 W4A32 单卡、原始 NE006r、原始 NE007a/b/c 和 packed 三类目录。
- 下一步可进入阶段 11D：完整包审计。

## 2026-06-10 - 阶段 11D：核心复现支撑与完整包审计

目标：

- 按数据链路、环境链路和结果映射三个支撑审计复现仓库。
- 检查完整包资产、关键配置输入路径、主包导入、CLI 帮助入口和图件脚本帮助入口。
- 原仓库继续只读。

开始状态：

- 阶段开始前目标仓库 `git status --short` 无输出。
- 目标仓库上一提交为 `f115134 补齐完整包论文模型资产`。

检查结果：

- 完整包原始 SEG-Y/SGY 数量为 5。
- train/cali/test `.npy` 数量为 10750 / 1024 / 478。
- checkpoint `.pth` 数量为 30。
- packed `.bin` 数量为 6。
- 完整 `metrics.json` 和 `per_sample_metrics.jsonl` 数量均为 14。
- verification JSON 数量为 15。
- NE008 资源 JSON 数量为 3。
- 最终实验图件数量为 4。
- 主包导入检查通过。
- 数据生成、训练、量化、评估、验证和图件脚本的 `--help` 均通过。
- 配置关键输入字段共检查 30 个，均能在 GitHub 仓库或完整包中找到。

修复：

- 从原仓库只读复制 `SCRN-main/test_data/clear.npy` 到完整包 `data/intermediate/scrn_main_test/clear.npy`。
- 从原仓库只读复制 `SCRN-main/test_data/noise_and_miss.npy` 到完整包 `data/intermediate/scrn_main_test/noise_and_miss.npy`。
- 将 `configs/activation_quantization/ne009/*.json` 中旧 W4A32 输入 checkpoint 改为 `checkpoints/quantized/w4a32-single/weight_recon.pth`。
- 将 `scrn_brecq/cli/activation_only_quantize_scrn.py` 和 `scrn_brecq/cli/materialize_ne008h_activation_selectors.py` 中的默认 W4A32 输入路径同步为 `checkpoints/quantized/w4a32-single/weight_recon.pth`。

SHA256：

- 重新生成 `bundles/scrn_brecq_repro_full/SHA256SUMS.txt`。
- 当前条目数为 12394。
- 执行 `sha256sum -c --quiet SHA256SUMS.txt`，退出码为 0，校验通过。

文档：

- 新增 `docs/repro_audit/FULL_BUNDLE_AUDIT.md`。
- 新增 `docs/stage_reviews/STAGE_11D_FULL_BUNDLE_AUDIT_REVIEW.md`。
- 更新 README、完整包清单、GitHub 清单、复现报告、完整包资产计划、迁移计划和阶段索引。

边界：

- 本阶段不运行长时间训练、量化、全量 fixed-grid eval 或图件生成。
- 新增 `.npy` 仅进入完整包，受 `.gitignore` 保护，不进入 GitHub。
- 未删除任何完整包资产。

结论：

- 数据链路、环境链路和结果映射三个支撑已通过阶段 11D 审计。
- 下一步可进入阶段 11E 文档一致性审计，或由用户确认后进入阶段 11G 低成本分层复现实跑。

## 2026-06-10 - 阶段 11 后续：脚本覆盖确认计划

目标：

- 在进入进一步试运行前，先记录“模型如何得到”和“模型如何测试”两条脚本链路的确认方法。
- 将脚本覆盖确认拆分为文件存在性、`--help`、配置路径闭合、低成本试运行和完整复现五类验证层级。
- 明确论文主实验模型、结果表格和图件脚本分别需要哪些脚本支撑。

开始状态：

- 本轮开始前目标仓库 `git status --short` 无输出。
- 原仓库继续只读，本轮未读取或修改原仓库文件。

操作：

- 新增 `docs/repro_audit/SCRIPT_COVERAGE_AUDIT_PLAN.md`。
- 更新 `docs/repro_audit/REPRO_AUDIT_PLAN.md`，将脚本覆盖确认计划加入阶段 11 后续执行顺序。
- 更新 `MANIFEST_GITHUB.md` 与 `MANIFEST_FULL_BUNDLE.md`，登记该计划文档的公开仓库和完整包边界。
- 更新 `docs/MIGRATION_MANIFEST.md`，记录本轮文档变更。

边界：

- 本轮只做计划记录，不运行训练、量化、评估或图件生成。
- 未复制、删除或修改任何 checkpoint、数据、完整 JSONL、packed `.bin` 或最终图件。
- 未改动完整包 `SHA256SUMS.txt`。

结论：

- 脚本覆盖确认的后续做法已成文。
- 下一步可按该计划生成 `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md`，或先执行阶段 11E 文档一致性审计。

## 2026-06-10 - 阶段 11 后续：脚本覆盖审计执行

目标：

- 按 `docs/repro_audit/SCRIPT_COVERAGE_AUDIT_PLAN.md` 执行 L0、L1、L2。
- 形成正式脚本覆盖审计报告、命令结果记录和问题清单。
- 原仓库继续只读。

开始状态：

- 本轮开始前目标仓库 `git status --short` 无输出。
- 源仓库 `SCRN_BRECQ_app SCRN-main` 状态无输出。

执行内容：

- L0：核对 `scrn_repro/cli/`、`scrn_brecq/cli/`、`paper_artifacts/experiments/*/scripts/`、`configs/` 和 README/报告命令引用。
- L1：执行包导入、4 个 SCRN CLI、12 个 BRECQ CLI 和 6 个图件脚本 `--help`，全部通过。
- L2：结构化检查 22 个 JSON 文件中的 56 个关键输入路径，缺失 0 个。
- L2：公开 README、复现报告、配置和源码中未发现本机绝对路径或旧包名依赖。
- L2：确认 `runs/repro_audit/script_coverage/` 被 `.gitignore` 的 `runs/` 规则忽略。

新增文档：

- `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md`
- `docs/repro_audit/REPRO_COMMAND_RESULTS.md`
- `docs/repro_audit/ISSUES_AND_FIXES.md`
- `docs/stage_reviews/STAGE_11_SCRIPT_COVERAGE_AUDIT_REVIEW.md`

同步文档：

- `docs/repro_audit/REPRO_AUDIT_PLAN.md`
- `docs/STAGE_REVIEW_INDEX.md`
- `MANIFEST_GITHUB.md`
- `MANIFEST_FULL_BUNDLE.md`
- `docs/MIGRATION_MANIFEST.md`

问题记录：

- 未发现 P0/P1。
- 记录 `SC-P2-001`：NE006r 与 NE007a/b/c original 的精确配置主要保存在完整包 checkpoint 目录 `quant_config.json`，GitHub `configs/` 下无单独公开配置。
- 记录 `SC-P3-001`：packed 导出/恢复是模块级工具，无独立 CLI。

边界：

- 本轮未运行训练、量化、checkpoint verification、fixed-grid eval 或图件生成。
- 未新增或修改完整包大文件。
- 未修改完整包 `SHA256SUMS.txt`。

结论：

- 脚本覆盖审计 L0-L2 已完成。
- 下一步可进入阶段 11E 文档一致性审计，或由用户确认后执行 L4 最小 checkpoint verification。

## 2026-06-10 - 阶段 11E：文档一致性审计

目标：

- 检查 README、复现报告、manifest、阶段计划、完整包资产计划和图件来源文档之间是否仍有口径冲突。
- 修正当前-facing 文档中的过时状态表述。
- 原仓库继续只读。

开始状态：

- 本轮开始前目标仓库 `git status --short` 无输出。
- 源仓库 `SCRN_BRECQ_app SCRN-main` 状态无输出。

执行内容：

- 扫描 `待生成`、`待复制`、`未复制`、`未完成`、`待确认`、`TODO`、`TBD` 等状态词。
- 扫描 `/home/data1`、`/home/hanwen` 和 `SCRN_BRECQ_app`，区分公开命令问题与历史来源追踪。
- 扫描 W4A8/W4A4 original 与 NE009 fixed 的口径。
- 扫描 `SHA256SUMS`、`12329`、`12392`、`12394`、`final_figures` 和最终图件状态。

修正：

- `docs/REPRODUCTION_REPORT.md`：将图件复现状态从“留到阶段 10”改为阶段 10D 已复制，阶段 11 脚本覆盖审计已确认图件脚本 `--help`。
- `paper_artifacts/final_figures/FIGURE_MANIFEST.md`：将“后续完整包应放入”改为阶段 10D 已按用户确认放入，并补充阶段 11D SHA256 当前状态。
- `docs/FULL_BUNDLE_ASSET_PLAN.md`：将最终图件表改为“已复制必选最终图件”，将阶段顺序改为当前执行状态。
- `docs/MIGRATION_PLAN.md`：将当前下一步从进入 11E 改为 11E 后建议 L4 或 11F，并将阶段 10A 历史前置确认改成历史语境。

新增文档：

- `docs/repro_audit/DOCUMENTATION_AUDIT.md`
- `docs/stage_reviews/STAGE_11E_DOCUMENTATION_AUDIT_REVIEW.md`

同步文档：

- `docs/repro_audit/ISSUES_AND_FIXES.md`
- `docs/repro_audit/REPRO_AUDIT_PLAN.md`
- `docs/STAGE_REVIEW_INDEX.md`
- `MANIFEST_GITHUB.md`
- `MANIFEST_FULL_BUNDLE.md`
- `docs/MIGRATION_MANIFEST.md`

边界：

- 本轮未运行训练、量化、checkpoint verification、fixed-grid eval 或图件生成。
- 未新增或修改完整包大文件。
- 未重新生成 `SHA256SUMS.txt`。

结论：

- 阶段 11E 文档一致性审计已完成。
- 未发现 P0/P1 文档问题。
- 4 处 P2 级当前-facing 文档过时表述已修正。
- 下一步可由用户确认后执行 L4 最小 checkpoint verification，或先进入阶段 11F 环境与依赖复核。

## 2026-06-10 - 阶段 11 L4：最小 checkpoint verification

目标：

- 使用新仓库 `scrn_brecq.cli.verify_quantized_scrn` 对完整包内三个论文主线量化 checkpoint 做最小验证。
- 确认 W4A32 single final、W4A8 original final、W4A4 original final 可加载、量化状态可恢复、前向输出检查通过。
- 运行结果只写入被 Git 忽略的本地 `runs/` 目录，公开仓库只记录命令和结论。

开始状态：

- 本轮开始前目标仓库 `git status --short` 无输出。
- 源仓库 `SCRN_BRECQ_app SCRN-main` 状态无输出。
- 已确认 `runs/repro_audit/script_coverage/l4_verification/` 被 `.gitignore` 的 `runs/` 规则忽略。

执行内容：

- 运行 W4A32 single final CPU verification，输出 `runs/repro_audit/script_coverage/l4_verification/w4a32_single_final.json`，结果通过。
- 运行 W4A8 original final CPU verification，输出 `runs/repro_audit/script_coverage/l4_verification/w4a8_original_final.json`，结果通过。
- 运行 W4A4 original final CPU verification，输出 `runs/repro_audit/script_coverage/l4_verification/w4a4_original_final.json`，结果通过。
- 汇总三个 verification JSON 的关键字段：`passed`、`final_quant_state`、bit count、`level_offender_count`、`missing_activation_state_count`、`quant_snr_db`、`quant_ssim`。

新增文档：

- `docs/stage_reviews/STAGE_11_L4_CHECKPOINT_VERIFICATION_REVIEW.md`

同步文档：

- `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md`
- `docs/repro_audit/REPRO_COMMAND_RESULTS.md`
- `docs/repro_audit/REPRO_AUDIT_PLAN.md`
- `docs/STAGE_REVIEW_INDEX.md`
- `MANIFEST_GITHUB.md`
- `MANIFEST_FULL_BUNDLE.md`
- `docs/MIGRATION_MANIFEST.md`

边界：

- 本轮未运行训练、量化、fixed-grid eval 或图件生成。
- 未修改原仓库。
- 未修改完整包大文件。
- 未重新生成完整包 `SHA256SUMS.txt`。
- L4 输出 JSON 保留在本地 ignored `runs/` 目录，不进入 GitHub；也未纳入完整包资产。

结论：

- 三个论文主线量化 checkpoint 的最小 verification 均通过。
- W4A8/W4A4 original 与 NE009 `fixed` realization 的口径继续分离。
- 下一步可进入阶段 11F 环境与依赖复核，或由用户确认后继续 L3 小样本评估/图件小范围生成。

## 2026-06-10 - 阶段 11F：环境与依赖复核

目标：

- 使用用户新建的 `test` 环境复核当前精简依赖是否足以支撑新仓库基础运行。
- 检查源码直接导入的外部依赖是否与 `requirements.txt` / `environment.yml` 一致。
- 运行包导入、单元测试、核心 CLI 和图件脚本帮助入口。

开始状态：

- 本轮开始前目标仓库 `git status --short` 无输出。
- 源仓库 `SCRN_BRECQ_app SCRN-main` 状态无输出。
- 用户已手动创建 `test` 环境并安装 `requirements.txt`，基础依赖导入和仓库包导入通过。

执行内容：

- 记录 `test` 环境版本：Python 3.10.20、torch 2.10.0+cu128、numpy 2.2.6、matplotlib 3.10.8、scikit-image 0.25.2，segyio import 通过。
- 静态扫描 `scrn_repro/`、`scrn_brecq/`、`tests/`、`paper_artifacts/experiments/`，外部依赖集合为 `matplotlib`、`numpy`、`segyio`、`skimage`、`torch`。
- 使用 `test` 环境运行 `import scrn_repro, scrn_brecq`，通过。
- 使用 `test` 环境运行 `python -m unittest discover -s tests -p "test_*.py"`，96 个测试通过。
- 使用 `test` 环境批量运行 16 个 SCRN/BRECQ CLI 和 6 个图件脚本 `--help`，全部通过。
- 在沙箱环境中发现 Matplotlib 默认配置目录不可写提示，后续自动化命令显式设置 `MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test`。

新增文档：

- `docs/repro_audit/ENVIRONMENT_AUDIT.md`
- `docs/stage_reviews/STAGE_11F_ENVIRONMENT_AUDIT_REVIEW.md`

同步文档：

- `docs/DEPENDENCY_AUDIT.md`
- `docs/repro_audit/REPRO_AUDIT_PLAN.md`
- `docs/STAGE_REVIEW_INDEX.md`
- `MANIFEST_GITHUB.md`
- `MANIFEST_FULL_BUNDLE.md`
- `docs/MIGRATION_MANIFEST.md`

边界：

- 本轮未修改原仓库。
- 本轮未修改完整包大文件，未重新生成 `SHA256SUMS.txt`。
- 本轮未运行训练、量化、fixed-grid eval 或图件生成。
- `test` conda 环境目录和 pip 缓存不进入 GitHub 或完整包。

结论：

- 精简依赖可以支撑当前仓库导入、测试、核心 CLI 和图件脚本入口。
- 未发现 P0/P1 环境问题。
- 下一步可进入阶段 11I 发布前总审计，或在用户确认后执行 L3 小样本评估/图件小范围生成。

## 2026-06-10 - 阶段 11G-L3：测试复现命令计划

目标：

- 将“测试复现”从训练/量化/重建复现中单独拆出。
- 先计划如何使用完整包已有模型和数据复现测试指标、表格和图件链路。
- 明确第一批小样本 fixed-grid eval 命令、输出目录和 GitHub/完整包边界。

开始状态：

- 本轮开始前目标仓库 `git status --short` 无输出。
- 源仓库 `SCRN_BRECQ_app SCRN-main` 状态无输出。

执行内容：

- 读取 `evaluate_quantized_scrn_grid.py`、`verify_quantized_scrn.py`、`evaluate_scrn_multi.py` 和 selected patch 图件脚本参数。
- 检查完整包当前本地嵌套路径 `bundles/scrn_brecq_repro_full/` 中的 checkpoint、test 数据和 full JSONL。
- 明确量化测试第一批命令：W4A32 single、W4A8 original、W4A4 original，各取 2 个样本、1 个退化条件、CPU 运行。
- 记录 FP32 测试复现现有限制：`evaluate_scrn_multi.py` 当前 preset 路径固定，暂不作为第一批直接实跑对象。
- 记录图件脚本现有限制：`experiment_info.json` 假设完整包资产位于仓库根目录，当前本地嵌套完整包模式下需先确认 staging 或 ignored 资产挂载方案。

新增文档：

- `docs/repro_audit/TEST_REPRO_COMMAND_PLAN.md`
- `docs/stage_reviews/STAGE_11G_TEST_REPRO_COMMAND_PLAN_REVIEW.md`

同步文档：

- `docs/repro_audit/REPRO_AUDIT_PLAN.md`
- `docs/STAGE_REVIEW_INDEX.md`
- `MANIFEST_GITHUB.md`
- `MANIFEST_FULL_BUNDLE.md`
- `docs/MIGRATION_MANIFEST.md`

边界：

- 本轮只生成测试复现命令计划。
- 未运行训练、量化、重建、fixed-grid eval 或图件生成。
- 未修改原仓库。
- 未修改完整包大文件，未重新生成 `SHA256SUMS.txt`。
- 未产生 `runs/repro_audit/test_repro/` 输出。

结论：

- 测试复现建议优先从三个量化模型小样本 fixed-grid eval 开始。
- FP32 测试和图件脚本需要后续单独处理路径/参数前置条件。
- 下一步可由用户确认后执行第一批三个量化模型测试复现命令。

## 2026-06-10 - 阶段 11G-L3：第一批测试复现小样本 fixed-grid eval

目标：

- 使用完整包已有 W4A32 single、W4A8 original、W4A4 original checkpoint 和 test 数据，执行第一批小样本 fixed-grid eval。
- 验证“已有模型用于测试复现”的关键链路，而不训练、不量化、不重建。
- 将输出限制在 Git 忽略的 `runs/repro_audit/test_repro/grid_eval/` 目录。

开始状态：

- 本轮开始前目标仓库 `git status --short` 仅有本轮代码修复文件待提交。
- 源仓库 `SCRN_BRECQ_app SCRN-main` 状态无输出。
- `runs/repro_audit/test_repro/grid_eval/` 被 `.gitignore` 的 `runs/` 规则忽略。

执行内容：

- 运行 W4A32 single CPU 小样本 fixed-grid eval，输出 `20260610_022619_w4a32_single_n2_snr1_missing018`，结果通过。
- 运行 W4A8 original CPU 小样本 fixed-grid eval，输出 `20260610_022652_w4a8_original_n2_snr1_missing018`，结果通过。
- 运行 W4A4 original CPU 小样本 fixed-grid eval，输出 `20260610_022713_w4a4_original_n2_snr1_missing018`，结果通过。
- 汇总三个 `metrics.json` 的 sample/patch/condition 数量、SNR 和 SSIM。
- 修复 `evaluate_quantized_scrn_grid.py` 的 CPU 参数默认值问题：`--cuda-device-index` 默认值由 `1` 改为 `None`。
- 新增单元测试 `test_parser_allows_cpu_without_cuda_device_index`。
- 重新运行完整单元测试，当时测试集合为 97 个测试通过，并同步当时 current-facing 文档中的测试数量口径。

新增文档：

- `docs/stage_reviews/STAGE_11G_TEST_REPRO_SMALL_GRID_REVIEW.md`

同步文档：

- `README.md`
- `docs/REPRODUCTION_REPORT.md`
- `docs/DEPENDENCY_AUDIT.md`
- `docs/repro_audit/TEST_REPRO_COMMAND_PLAN.md`
- `docs/repro_audit/ENVIRONMENT_AUDIT.md`
- `docs/repro_audit/REPRO_COMMAND_RESULTS.md`
- `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md`
- `docs/repro_audit/SCRIPT_COVERAGE_AUDIT_PLAN.md`
- `docs/repro_audit/ISSUES_AND_FIXES.md`
- `docs/repro_audit/REPRO_AUDIT_PLAN.md`
- `docs/STAGE_REVIEW_INDEX.md`
- `MANIFEST_GITHUB.md`
- `MANIFEST_FULL_BUNDLE.md`
- `docs/MIGRATION_MANIFEST.md`

边界：

- 本轮未运行训练、量化、重建、全量 fixed-grid eval 或图件生成。
- 未修改原仓库。
- 未修改完整包大文件，未重新生成 `SHA256SUMS.txt`。
- 三组 `runs/` 输出只作为本地审计记录，不进入 GitHub，也未纳入完整包。

结论：

- 阶段 11G-L3 第一批测试复现已完成。
- 三个论文主线量化对象均可使用完整包 checkpoint 和 test 数据完成小样本 fixed-grid eval。
- 当前仍未完成 FP32 单样本 eval、图件脚本小范围生成和 L5 完整复现；后续第三批已完成 FP32 单样本测试复现，FP32 fixed-grid eval 仍未执行。

## 2026-06-10 - 阶段 11G：第二批结果资产对照

目标：

- 使用 GitHub 轻量摘要和完整包 full metrics/JSONL 做结果资产对照。
- 确认论文主表对象的结果来源闭合，而不重新推理、不训练、不量化、不生成图件。

开始状态：

- 本轮开始前目标仓库 `git status --short` 无输出。
- 源仓库 `SCRN_BRECQ_app SCRN-main` 状态无输出。

执行内容：

- 读取 `results_reference/metrics/main_metrics_summary.json` 和 `main_metrics_summary.csv`。
- 读取完整包中 5 个对象的 `metrics.json`：`fp32`、`w4a32-single`、`w4a8-original`、`ne007a-fixed`、`w4a4-original`。
- 统计对应 `per_sample_metrics.jsonl` 行数。
- 检查 `sample_count=11950`、`condition_count=25`、final SNR/SSIM、量化对象 pre SNR/SSIM。
- 检查 CSV 与 JSON 轻量摘要一致。

新增文档：

- `docs/stage_reviews/STAGE_11G_RESULT_ASSET_ALIGNMENT_REVIEW.md`

同步文档：

- `docs/repro_audit/REPRO_COMMAND_RESULTS.md`
- `docs/repro_audit/TEST_REPRO_COMMAND_PLAN.md`
- `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md`
- `docs/repro_audit/REPRO_AUDIT_PLAN.md`
- `docs/stage_reviews/STAGE_11G_TEST_REPRO_SMALL_GRID_REVIEW.md`
- `docs/STAGE_REVIEW_INDEX.md`
- `MANIFEST_GITHUB.md`
- `MANIFEST_FULL_BUNDLE.md`
- `docs/MIGRATION_MANIFEST.md`

边界：

- 本轮未运行训练、量化、重建、推理评估或图件生成。
- 未修改原仓库。
- 未修改完整包大文件，未重新生成 `SHA256SUMS.txt`。
- 未生成新的 `runs/` 输出。

结论：

- 5 个主表对象全部通过结果资产对照。
- GitHub 轻量摘要、完整包 `metrics.json` 和完整包 `per_sample_metrics.jsonl` 行数闭合。
- 下一步当时建议处理 FP32 小样本 eval 入口，或进入图件脚本 staging/根目录模式验证；后续第三批已完成 FP32 单样本测试复现，FP32 fixed-grid eval 仍未执行。

## 2026-06-10 - 阶段 11G：图件候选输出边界准备

目标：

- 在运行图件脚本前，先保护 `paper_artifacts/experiments/*/candidates/` 和 `final/` 下可能生成的 PNG/PDF/manifest 等候选输出。
- 避免后续图件小范围复现时误将候选图件或最终图件加入 GitHub。

开始状态：

- 本轮开始前目标仓库 `git status --short` 显示阶段 11G 第二批结果资产对照文档已有未提交修改。
- 源仓库 `SCRN_BRECQ_app SCRN-main` 状态无输出。

执行内容：

- 修改 `.gitignore`，新增忽略 `paper_artifacts/experiments/**/candidates/**`。
- 修改 `.gitignore`，新增忽略 `paper_artifacts/experiments/**/final/**`。
- 保留 `paper_artifacts/experiments/**/candidates/**/README.md` 和 `paper_artifacts/experiments/**/final/**/README.md` 可进入 GitHub，用于目录锚点和说明。

边界：

- 本轮只修改 `.gitignore`，未生成图件，未修改完整包大文件，未重新生成 `SHA256SUMS.txt`。
- 后续若生成候选图件，默认仍只作为本地审计输出；如需纳入完整包，必须重新确认最终文件并重新生成 SHA256。

结论：

- 图件脚本候选输出边界已提前加固，可支撑后续 selected-patch 图件小范围复现。

## 2026-06-10 - 阶段 11G：第三批 FP32 单样本测试复现

目标：

- 使用完整包已有 FP32 `paper5` checkpoint 和默认 clean/degraded 输入，验证 FP32 单模型测试入口。
- 只运行低成本单样本测试，不运行 FP32 全量 fixed-grid eval。

开始状态：

- 本轮开始前目标仓库 `git status --short` 显示阶段 11G 第二批文档和图件输出忽略规则仍未提交。
- 源仓库 `SCRN_BRECQ_app SCRN-main` 状态无输出。
- `runs/repro_audit/test_repro/fp32_single/` 受 `.gitignore` 的 `runs/` 规则忽略。

执行内容：

- 运行 `scrn_repro.cli.test_scrn`，输入：
  - checkpoint：`bundles/scrn_brecq_repro_full/checkpoints/fp32/paper5/best.pth`
  - clean：`bundles/scrn_brecq_repro_full/data/intermediate/scrn_main_test/clear.npy`
  - degraded：`bundles/scrn_brecq_repro_full/data/intermediate/scrn_main_test/noise_and_miss.npy`
- 输出目录：`runs/repro_audit/test_repro/fp32_single/20260610_024936_fp32_paper5_default_sample_cpu/`
- 记录指标：
  - `before_snr_db=3.969324`
  - `after_snr_db=13.880677`
  - `before_ssim=0.605276`
  - `after_ssim=0.932394`
  - `inference_seconds=0.107889`

新增文档：

- `docs/stage_reviews/STAGE_11G_FP32_SINGLE_SAMPLE_REVIEW.md`

同步文档：

- `docs/repro_audit/REPRO_COMMAND_RESULTS.md`
- `docs/repro_audit/TEST_REPRO_COMMAND_PLAN.md`
- `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md`
- `docs/repro_audit/REPRO_AUDIT_PLAN.md`
- `docs/STAGE_REVIEW_INDEX.md`
- `MANIFEST_GITHUB.md`
- `MANIFEST_FULL_BUNDLE.md`
- `docs/MIGRATION_MANIFEST.md`

边界：

- 本轮未运行训练、量化、重建、FP32 full fixed-grid eval 或图件生成。
- 未修改原仓库。
- 未修改完整包大文件，未重新生成 `SHA256SUMS.txt`。
- 本地输出包含 `prediction.npy`，但位于 Git 忽略的 `runs/` 下，不进入 GitHub，也未纳入完整包。

结论：

- 阶段 11G 第三批 FP32 单样本测试复现已完成。
- 新仓库可使用完整包 FP32 checkpoint 和默认样本通过 `scrn_repro.cli.test_scrn` 生成指标与预测结果。
- FP32 fixed-grid eval 仍未执行，后续需要处理 `evaluate_scrn_multi.py` preset 路径或补显式参数。

## 2026-06-10 - 阶段 11G：第四批 selected-patch 图件最小复现

目标：

- 使用完整包已有 checkpoint、test 数据和完整 JSONL，验证 selected-patch 图件脚本能否生成论文相关候选图。
- 只运行一个 patch、一个退化条件的低成本图件生成，不运行完整图件复现。

开始状态：

- 本轮开始前目标仓库 `git status --short` 显示阶段 11G 第二批、第三批文档和 `.gitignore` 修改仍未提交。
- 源仓库 `SCRN_BRECQ_app SCRN-main` 状态无输出。
- `paper_artifacts/experiments/**/candidates/**` 已由 `.gitignore` 保护。

执行内容：

- 在 Git 忽略范围内建立本地软链接，模拟正式完整包根目录模式：
  - `data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478`
  - `checkpoints/fp32/paper5`
  - `checkpoints/quantized/w4a32-single`
  - `checkpoints/quantized/activation_baseline`
  - `results_reference/full_jsonl/w4a32-single`
  - `results_reference/full_jsonl/activation_baseline`
- 运行 `make_selected_patch_visual_recovery.py --figure-set w4a32`，patch 为 `test_000376.npy`，结果通过，耗时 15.49s。
- 运行 `make_selected_patch_visual_recovery.py --figure-set w4a8`，patch 为 `test_000376.npy`，结果通过，耗时 3.69s。
- 运行 `make_selected_patch_visual_recovery.py --figure-set w4a4`，patch 为 `test_000376.npy`，结果通过，耗时 3.70s。
- 检查三个 manifest 的 patch、condition 和 final SNR/SSIM。
- 检查三张 combined PNG 的尺寸和像素方差，确认不是空白图。
- 检查 `git status --ignored --short`，确认软链接和候选图件输出均为 `!!`。

新增文档：

- `docs/stage_reviews/STAGE_11G_SELECTED_PATCH_FIGURE_REVIEW.md`

同步文档：

- `docs/repro_audit/REPRO_COMMAND_RESULTS.md`
- `docs/repro_audit/TEST_REPRO_COMMAND_PLAN.md`
- `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md`
- `docs/repro_audit/REPRO_AUDIT_PLAN.md`
- `docs/STAGE_REVIEW_INDEX.md`
- `MANIFEST_GITHUB.md`
- `MANIFEST_FULL_BUNDLE.md`
- `docs/MIGRATION_MANIFEST.md`

边界：

- 本轮未运行训练、量化、重建、全量 fixed-grid eval 或完整图件复现。
- 未修改原仓库。
- 未修改完整包大文件，未重新生成 `SHA256SUMS.txt`。
- 新生成 PNG/PDF/manifest/summary 只作为本地审计输出，不进入 GitHub，也未纳入完整包。
- 本轮建立的软链接只用于当前本地嵌套完整包模式；正式完整包根目录模式下不需要这些软链接。

结论：

- 阶段 11G 第四批 selected-patch 图件最小复现已完成。
- W4A32、W4A8 original、W4A4 original 三类论文相关图件链路均可使用完整包资产生成候选图。
- 后续第五批已扩大到三个 selected patch；当前仍可继续处理其他图件脚本或 FP32 fixed-grid eval。

## 2026-06-10 - 阶段 11G：第五批 selected-patch 三样本图件复现

目标：

- 在第四批单 patch 图件最小复现通过后，按 `experiment_info.json` 中记录的三个手选样本生成完整 selected-patch 候选图。
- 继续验证图件脚本能否生成 combined 图、single-row 图和 manifest。

开始状态：

- 本轮开始前目标仓库 `git status --short` 无输出。
- 源仓库 `SCRN_BRECQ_app SCRN-main` 状态无输出。
- 本地 ignored 软链接仍可解析完整包数据、checkpoint 和 full JSONL。
- `paper_artifacts/experiments/**/candidates/**` 已由 `.gitignore` 保护。

执行内容：

- 运行 `make_selected_patch_visual_recovery.py --figure-set all`。
- 输入 patch：
  - `test_000376.npy`
  - `test_000388.npy`
  - `test_000397.npy`
- 统一条件：`condition_index=12`、`snr_setting_db=1.0`、`missing_rate=0.18`。
- 生成 W4A32 `v002` combined 图、3 张 single-row 图、manifest 和 selection summary。
- 生成 W4A8 original `v002` combined 图、3 张 single-row 图、manifest 和 selection summary。
- 生成 W4A4 original `v002` combined 图、3 张 single-row 图、manifest 和 selection summary。
- 检查三个 manifest 的行数、patch 列表和 final SNR/SSIM。
- 检查三张 combined PNG 的尺寸和像素方差，确认不是空白图。
- 检查 `git status --ignored --short`，确认所有 `v002` 输出均为 `!!`。

新增文档：

- `docs/stage_reviews/STAGE_11G_SELECTED_PATCH_THREE_SAMPLE_REVIEW.md`

同步文档：

- `docs/repro_audit/REPRO_COMMAND_RESULTS.md`
- `docs/repro_audit/TEST_REPRO_COMMAND_PLAN.md`
- `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md`
- `docs/repro_audit/REPRO_AUDIT_PLAN.md`
- `docs/STAGE_REVIEW_INDEX.md`
- `MANIFEST_GITHUB.md`
- `MANIFEST_FULL_BUNDLE.md`
- `docs/MIGRATION_MANIFEST.md`

边界：

- 本轮未运行训练、量化、重建、全量 fixed-grid eval 或其他图件脚本。
- 未修改原仓库。
- 未修改完整包大文件，未重新生成 `SHA256SUMS.txt`。
- 新生成 PNG/PDF/manifest/summary 只作为本地审计输出，不进入 GitHub，也未纳入完整包。

结论：

- 阶段 11G 第五批 selected-patch 三样本图件复现已完成。
- 新仓库可用完整包资产生成三类 selected-patch 三样本候选图，且输出文件、manifest 与 PNG 非空白检查均通过。
- 下一步应继续检查其他论文图件脚本，或处理 FP32 fixed-grid eval。

## 2026-06-10 - 阶段 11G：第六批 common atlas 与 full-shot 图件复现

目标：

- 验证 common 图件脚本，而不是任意抽样可视化；阶段 11H 后续确认这些 common 图件不属于最终论文图清单。
- 运行 clean patch atlas、shot window atlas 和 W4A32 full-shot recovery。
- 继续保持表格/图件口径分离：表格复现以 478 个 test patch 乘以 25 个退化条件的完整固定协议为准；阶段 11H 后续确认最终论文量化图以 selected-patch `paper-final` preset 为准，full-shot 仅为辅助/诊断。

开始状态：

- 本轮开始前目标仓库 `git status --short` 无输出。
- 源仓库 `SCRN_Quant` 状态无输出。
- 本地 ignored 软链接仍可解析完整包数据、checkpoint 和 full JSONL。
- 新增 `data/raw_segy/shots0001_0200.segy` ignored 软链接，用于当前嵌套完整包模式下运行 shot/window 与 full-shot 图件脚本。

执行内容：

- 运行 `make_testset_clean_atlas.py`，生成 478 个 test patch、10 页 clean atlas。
- 运行 `make_shot_window_atlas.py`，生成 Shots0001 的 shot 3-7、175 个窗口、8 页 shot/window atlas。
- 运行 `make_full_shot_recovery.py --device cpu` 前发现 CPU 参数问题：默认 `--cuda-device-index=1` 会阻塞 CPU 模式。
- 新增 `cuda_device_index_for_eval()`，非 CUDA 设备返回 `None`，CUDA 设备保留 index。
- 新增 `tests/test_paper_artifact_full_shot_recovery.py`，覆盖 CPU/auto 不转发 CUDA index、CUDA 保留 index。
- 运行 W4A32 full-shot recovery，生成 Shots0001 shot 3、condition index 12、432 个 patch 的 `v001` 候选图和 metrics。
- 检查 atlas/full-shot manifest、PNG 尺寸、像素方差和 PDF 文件存在性，确认不是空白输出。
- 更新阶段 11G 文档，明确小样本 fixed-grid eval 只验证脚本链路，论文表格结果仍以完整 test set 固定退化协议和 full JSONL/metrics 为准。

新增文档：

- `docs/stage_reviews/STAGE_11G_COMMON_ATLAS_FULL_SHOT_REVIEW.md`
- `tests/test_paper_artifact_full_shot_recovery.py`

同步文档：

- `README.md`
- `docs/REPRODUCTION_REPORT.md`
- `docs/DEPENDENCY_AUDIT.md`
- `docs/repro_audit/ENVIRONMENT_AUDIT.md`
- `docs/repro_audit/REPRO_COMMAND_RESULTS.md`
- `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md`
- `docs/repro_audit/TEST_REPRO_COMMAND_PLAN.md`
- `docs/repro_audit/REPRO_AUDIT_PLAN.md`
- `docs/repro_audit/ISSUES_AND_FIXES.md`
- `docs/STAGE_REVIEW_INDEX.md`
- `MANIFEST_GITHUB.md`
- `MANIFEST_FULL_BUNDLE.md`
- `docs/MIGRATION_MANIFEST.md`

边界：

- 本轮未运行训练、量化、重建或全量 fixed-grid eval。
- 未修改原仓库。
- 未修改完整包大文件，未重新生成 `SHA256SUMS.txt`。
- 新生成 PNG/PDF/manifest/metrics/CSV/summary 只作为本地审计输出，不进入 GitHub，也未纳入完整包。
- 新建 raw SEG-Y 软链接只用于当前本地嵌套完整包模式；正式完整包根目录模式下不需要该软链接。

结论：

- 阶段 11G 第六批 common atlas 与 full-shot 图件复现已完成。
- clean patch atlas、shot window atlas 和 W4A32 full-shot recovery 均可用完整包资产生成辅助/诊断候选图件。
- 当前完整测试集合在阶段 11G 时为 99 个测试通过；阶段 11H 后续已更新为 102 个测试通过。
- 下一步应继续检查 W4A32 专用视觉脚本、W4A8/W4A4 activation 专用视觉脚本，或处理 FP32 fixed-grid eval。

## 2026-06-10 - 阶段 11H：论文最终 selected-patch 图件复现修正

目标：

- 修正阶段 11G 中 selected-patch 图件的 patch 口径。
- 明确表格复现与图件复现的目标矩阵。
- 按最终论文图件实际采用的 patch 组复跑 W4A32、W4A8 original、W4A4 original 三张量化图，并验证是否与最终论文 PNG 一致。

开始状态：

- 本轮开始前目标仓库已有待修改文件，均来自当前复现审计工作，不涉及原仓库修改。
- 原仓库只读，仅用于前序 SHA256/manifest 来源确认；本轮未修改原仓库。
- 完整包资产通过 ignored 软链接挂载到 `data/full/`、`checkpoints/` 和 `results_reference/full_jsonl/`。

执行内容：

- 新增 `docs/repro_audit/PAPER_REPRO_TARGET_MATRIX.md`，固定论文表格与图件复现目标。
- 修改 `make_selected_patch_visual_recovery.py`：
  - 新增默认 `--patch-preset paper-final`。
  - 保留 `--patch-preset shared` 兼容旧 shared 三样本候选链路。
  - 保留 `--patch-files` 手工覆盖能力。
- 新增 `tests/test_paper_artifact_selected_patch_visual_recovery.py`，覆盖：
  - 默认 `paper-final` preset 中 W4A8 使用 `test_000320.npy`、`test_000344.npy`、`test_000359.npy`。
  - `shared` preset 保留旧三样本。
  - 显式 `--patch-files` 覆盖 preset。
- 更新 selected-patch `experiment_info.json`，记录每个 figure set 的最终论文 patch 组。
- 更新 README、图件来源映射、脚本覆盖审计、测试复现命令计划、命令结果和阶段验收文档，明确：
  - common atlas、shot window atlas 和 full-shot recovery 是辅助/诊断，不是最终论文图完成证据。
  - W4A8 final paper 图不使用 `test_000376.npy`、`test_000388.npy`、`test_000397.npy`。
- 运行 `make_selected_patch_visual_recovery.py --figure-set all --patch-preset paper-final --device cpu`。
- 生成 `v003` 候选图：
  - W4A32：`test_000376.npy`、`test_000388.npy`、`test_000397.npy`
  - W4A8 original：`test_000320.npy`、`test_000344.npy`、`test_000359.npy`
  - W4A4 original：`test_000376.npy`、`test_000388.npy`、`test_000397.npy`
- 比较 `v003` combined PNG 与 `paper/figures/` 中最终论文 PNG 的 SHA256，三张均一致。
- 运行完整测试集合：`conda run -n test python -B -m unittest discover -s tests -v`，102 个测试通过。

新增文档：

- `docs/repro_audit/PAPER_REPRO_TARGET_MATRIX.md`
- `docs/stage_reviews/STAGE_11H_PAPER_FINAL_SELECTED_PATCH_REPRO_REVIEW.md`
- `tests/test_paper_artifact_selected_patch_visual_recovery.py`

同步文档：

- `README.md`
- `MANIFEST_GITHUB.md`
- `MANIFEST_FULL_BUNDLE.md`
- `paper_artifacts/FIGURE_SOURCE_MAP.md`
- `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/experiment_info.json`
- `docs/REPRODUCTION_REPORT.md`
- `docs/DEPENDENCY_AUDIT.md`
- `docs/repro_audit/ENVIRONMENT_AUDIT.md`
- `docs/repro_audit/REPRO_AUDIT_PLAN.md`
- `docs/repro_audit/REPRO_COMMAND_RESULTS.md`
- `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md`
- `docs/repro_audit/TEST_REPRO_COMMAND_PLAN.md`
- `docs/stage_reviews/STAGE_11G_SELECTED_PATCH_FIGURE_REVIEW.md`
- `docs/stage_reviews/STAGE_11G_SELECTED_PATCH_THREE_SAMPLE_REVIEW.md`
- `docs/stage_reviews/STAGE_11G_COMMON_ATLAS_FULL_SHOT_REVIEW.md`
- `docs/STAGE_REVIEW_INDEX.md`
- `docs/MIGRATION_MANIFEST.md`
- `docs/MIGRATION_LOG.md`

边界：

- 本轮未运行训练、量化、重建或全量 fixed-grid eval。
- 未修改原仓库。
- 未修改完整包大文件，未重新生成 `SHA256SUMS.txt`。
- 新生成 `v003` PNG/PDF/manifest/summary 只作为本地审计输出，不进入 GitHub，也未纳入完整包。
- `fp32_example.png` 的最终图件来源仍需后续单独闭合。

结论：

- 阶段 11H 已完成论文最终 selected-patch 量化图件复现修正。
- 新仓库可用完整包资产将 W4A32、W4A8 original、W4A4 original 三张量化图复现到与最终论文 PNG 的 SHA256 一致。
- 当前完整测试集合为 102 个测试通过。

## 2026-06-10 - 阶段 11I：FP32 示例图件复现闭合

目标：

- 定位最终论文 `fp32_example.png` 的来源。
- 使用新仓库和完整包资产复现该图。
- 验证新生成图件与最终论文 PNG 是否 SHA256 一致。

开始状态：

- 目标仓库处于阶段 11H 提交后的干净状态。
- 原仓库只读，仅用于 SHA256 搜索和读取来源 run 的 config/metrics/summary。
- 完整包已有 FP32 checkpoint 和默认 clean/degraded 输入。

执行内容：

- 对 `paper/figures/fp32_example.png` 计算 SHA256，并在原仓库所有 PNG 中搜索匹配项。
- 确认来源为：
  `SCRN_BRECQ_app/scrn_repro/runs/test/20260525_151109_paper5_energy_filtered_perpatch_absmax_10750_ddp3_seed20260425_nodecay_lr1e-3_best_eval_symmetric_axes_v4/comparison.png`
- 读取来源 run 的 `config.json`、`metrics.json` 和 `summary.md`，确认：
  - checkpoint 为 paper5 FP32 `best.pth`
  - clean/input 为 `SCRN-main/test_data/clear.npy` 和 `noise_and_miss.npy`
  - device 为 CPU
  - `save_figure=true`
- 使用新仓库命令运行：
  `scrn_repro.cli.test_scrn --save-figure`
- 输出目录：
  `runs/repro_audit/test_repro/fp32_single_figure/20260610_041339_fp32_paper5_default_sample_figure_cpu/`
- 检查输出文件：`comparison.png`、`metrics.json`、`prediction.npy`、`summary.md`。
- 对比新生成 `comparison.png` 与 `paper/figures/fp32_example.png`，SHA256 一致。

新增文档：

- `docs/stage_reviews/STAGE_11I_FP32_EXAMPLE_FIGURE_REPRO_REVIEW.md`

同步文档：

- `README.md`
- `MANIFEST_GITHUB.md`
- `MANIFEST_FULL_BUNDLE.md`
- `paper_artifacts/FIGURE_SOURCE_MAP.md`
- `paper_artifacts/final_figures/FIGURE_MANIFEST.md`
- `docs/PAPER_REPRO_MAPPING.md`
- `docs/repro_audit/PAPER_REPRO_TARGET_MATRIX.md`
- `docs/repro_audit/REPRO_COMMAND_RESULTS.md`
- `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md`
- `docs/STAGE_REVIEW_INDEX.md`
- `docs/MIGRATION_MANIFEST.md`
- `docs/MIGRATION_LOG.md`

边界：

- 本轮未运行训练、量化、重建或全量 fixed-grid eval。
- 未修改原仓库。
- 未修改完整包大文件，未重新生成 `SHA256SUMS.txt`。
- 新生成 `comparison.png`、`prediction.npy`、`metrics.json` 和 `summary.md` 只作为本地审计输出，不进入 GitHub，也未纳入完整包。

结论：

- 阶段 11I 已完成 FP32 示例图件复现闭合。
- 新仓库可用完整包资产将 `fp32_example.png` 复现到与最终论文 PNG 的 SHA256 一致。
- 至此，四张最终实验图件均已可由当前新仓库和完整包资产复现到 SHA256 一致。

## 2026-06-10 - 阶段 11J：论文图件测试样本复核

目标：

- 根据用户复核意见重新查询论文最终图件来源。
- 确认单炮/full-shot recovery 是否进入最终论文图。
- 确认 W4A32、W4A8 original、W4A4 original 三张量化视觉图是否共用完全相同的 selected patch 组。

执行内容：

- 只读检查 `paper/main.tex`、当前新仓库图件映射文档、原仓库最终候选 manifest 和最终候选 PNG。
- 对 `paper/figures/w4a32_visual_results.png`、`w4a8_visual_results.png`、`w4a4_visual_results.png` 与原仓库 selected-patch 最终候选 PNG 做 SHA256 对照。
- 确认：
  - W4A32 最终图对应 `w4a32_selected_patches/manifest_v006.json`，patch 为 `test_000376.npy`、`test_000388.npy`、`test_000397.npy`。
  - W4A8 original 最终图对应 `w4a8_selected_patches/manifest_v006.json`，patch 为 `test_000320.npy`、`test_000344.npy`、`test_000359.npy`。
  - W4A4 original 最终图对应 `w4a4_selected_patches/manifest_v005.json`，patch 为 `test_000376.npy`、`test_000388.npy`、`test_000397.npy`。
- 确认最终论文图没有采用单炮/full-shot recovery 图；common atlas、shot window atlas 和 full-shot recovery 只保留为辅助/诊断脚本。

新增文档：

- `docs/stage_reviews/STAGE_11J_PAPER_FIGURE_TESTSET_RECHECK_REVIEW.md`

同步文档：

- `README.md`
- `paper_artifacts/FIGURE_SOURCE_MAP.md`
- `MANIFEST_GITHUB.md`
- `MANIFEST_FULL_BUNDLE.md`
- `docs/STAGE_REVIEW_INDEX.md`
- `docs/MIGRATION_MANIFEST.md`
- `docs/MIGRATION_LOG.md`

边界：

- 本轮未修改原仓库。
- 本轮未运行训练、量化、重建、全量 fixed-grid eval 或图件生成命令。
- 未新增候选 PNG/PDF/manifest，未修改完整包大文件，未重新生成 `SHA256SUMS.txt`。

结论：

- 阶段 11J 已确认最终论文量化图应以 selected-patch `paper-final` 口径为准。
- 单炮/full-shot recovery 不属于最终论文图件。
- W4A8 selected patch 组不同于 W4A32/W4A4；表格仍以完整 478 x 25 固定退化协议为准。

## 2026-06-10 - 阶段 11K：论文表格质量指标验证

目标：

- 将论文固定退化质量表和主汇总表的指标核查固化为可重复执行脚本。
- 验证 GitHub 轻量摘要、完整包 `metrics.json` 和完整包 `per_sample_metrics.jsonl` 行数是否足以支撑论文表格复现。
- 明确表格口径为完整 `paper5_energy_filtered_perpatch_absmax_478` 测试集和 25 条固定退化条件，即 11950 条样本条件组合。

执行内容：

- 新增 `scripts/verify_paper_tables.py`，读取 `results_reference/metrics/main_metrics_summary.csv`、完整包 full metrics 和完整 JSONL。
- 新增 `tests/test_verify_paper_tables.py`，覆盖验证报告生成和 CLI 输出 JSON。
- 运行：
  `scripts/verify_paper_tables.py --repo-root . --output-json runs/repro_audit/test_repro/table_metrics/paper_table_metrics_report.json`
- 验证对象：
  - FP32
  - W4A32
  - W4A8 original
  - W4A4 original
  - NE009 `ne007a-fixed`
- 验证结果：
  - 5 个对象的 `sample_count=11950`。
  - 5 个对象的 `condition_count=25`。
  - 5 个 `per_sample_metrics.jsonl` 行数均为 11950。
  - 21 行论文 SNR/SSIM 表格指标通过。
  - 少数论文显示口径行以 `paper_reported` 或显示值差分说明通过。

新增文档：

- `docs/stage_reviews/STAGE_11K_PAPER_TABLE_METRICS_REPRO_REVIEW.md`
- `scripts/README.md`

同步文档：

- `README.md`
- `MANIFEST_GITHUB.md`
- `MANIFEST_FULL_BUNDLE.md`
- `results_reference/README.md`
- `paper_artifacts/scripts/README.md`
- `docs/repro_audit/PAPER_REPRO_TARGET_MATRIX.md`
- `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md`
- `docs/repro_audit/REPRO_COMMAND_RESULTS.md`
- `docs/repro_audit/TEST_REPRO_COMMAND_PLAN.md`
- `docs/repro_audit/REPRO_AUDIT_PLAN.md`
- `docs/repro_audit/ENVIRONMENT_AUDIT.md`
- `docs/REPRODUCTION_REPORT.md`
- `docs/DEPENDENCY_AUDIT.md`
- `docs/STAGE_REVIEW_INDEX.md`
- `docs/MIGRATION_MANIFEST.md`
- `docs/MIGRATION_LOG.md`

边界：

- 本轮未修改原仓库。
- 本轮未运行训练、量化、重建或全量 fixed-grid eval。
- 输出 JSON 位于 ignored `runs/repro_audit/test_repro/table_metrics/`，不进入 GitHub，也未纳入完整包 SHA256。
- 未修改完整包大文件，未重新生成 `SHA256SUMS.txt`。

结论：

- 阶段 11K 已将论文表格复现从人工结果对照提升为仓库级可执行验证脚本。
- 当前仓库加完整包资产能够证明论文主质量表和主汇总表来自完整 478 x 25 固定退化协议。

## 2026-06-10 - 阶段 12A：仓库结构瘦身审计

目标：

- 进入第二部分“整理”，按论文复现目标重新审计当前仓库结构。
- 明确每个顶层目录和关键子目录的职责。
- 区分必须保留、可合并、可归档和删除候选。
- 先列候选，不直接删除文件。

执行内容：

- 检查新仓库 Git 状态，开始时无未提交变更。
- 统计 Git 跟踪文件数量和体量：
  - Git 跟踪文件数为 249。
  - Git 跟踪文件总体量约 2.6 MiB。
- 统计本地工作区主要目录体量：
  - `bundles/` 约 6.9 GiB，属于 ignored 完整包资产。
  - `paper_artifacts/` 约 63 MiB，主要来自 ignored 候选图件输出。
  - `paper/` 约 9.1 MiB，当前被 `.gitignore` 忽略。
- 读取 `paper/main.tex` 的图表 label，确认除质量主表外，还存在资源、诊断、敏感性、粒度优化、mixed precision 和显存约束表需要支撑。
- 读取 `results_reference/paper_tables/table_metric_mapping.csv`、`results_reference/summaries/result_source_map.md` 和 `paper_artifacts/FIGURE_SOURCE_MAP.md`，避免误删仍支撑论文表格或最终图件的内容。

新增文档：

- `docs/repro_audit/REPO_STRUCTURE_SLIMMING_AUDIT.md`
- `docs/stage_reviews/STAGE_12A_REPO_STRUCTURE_SLIMMING_AUDIT_REVIEW.md`

同步文档：

- `MANIFEST_GITHUB.md`
- `MANIFEST_FULL_BUNDLE.md`
- `docs/STAGE_REVIEW_INDEX.md`
- `docs/MIGRATION_MANIFEST.md`
- `docs/MIGRATION_LOG.md`

主要结论：

- 当前 GitHub 跟踪内容没有大文件误入，公开仓库体量不大。
- 臃肿感主要来自历史迁移文档和非最终图件脚本。
- 最终图件脚本只必须保留 `ch4_common_exp04_selected_patch_visual_recovery`；其它图件脚本应作为删除或归档候选。
- `results_reference/` 中的轻量摘要和来源映射仍需要保留，因为论文不仅有质量主表，也有资源、诊断、敏感性、粒度优化、mixed precision 和显存约束表。
- `paper/` 当前不进入 GitHub；第三阶段需要决定是否将其作为论文源码正式纳入。

边界：

- 本轮未修改原仓库。
- 本轮未删除、移动或重命名新仓库既有文件。
- 本轮未运行训练、量化、重建、全量 fixed-grid eval 或图件生成。
- 本轮未修改完整包大文件，未重新生成 `SHA256SUMS.txt`。

## 2026-06-10 - 阶段 12B：文件职责总表与瘦身执行计划

目标：

- 将阶段 12A 的结构审计转化为更具体的文件职责总表。
- 给后续实际瘦身提供可执行批次计划。
- 在未得到删除确认前，不删除或移动任何文件。

执行内容：

- 新增 `docs/repro_audit/REPO_FILE_RESPONSIBILITY_MAP.md`。
  - 记录顶层文件、资产挂载目录、`scrn_repro/`、`scrn_brecq/`、`configs/`、`results_reference/`、`paper_artifacts/`、`scripts/`、`tests/`、`docs/` 和 ignored 本地内容的职责。
  - 标记保留、暂保留、归档候选、删除候选、完整包资产和本地忽略内容。
- 新增 `docs/repro_audit/SLIMMING_EXECUTION_PLAN.md`。
  - 将后续整理拆分为 `.gitkeep` 清理、非最终图件脚本删除或归档、历史迁移文档归档、结果与配置压缩、论文源码格式整理。
  - 明确每批候选文件、同步文档、测试要求和风险。
- 新增 `docs/stage_reviews/STAGE_12B_FILE_RESPONSIBILITY_AND_SLIMMING_PLAN_REVIEW.md`。
- 更新 `MANIFEST_GITHUB.md`、`MANIFEST_FULL_BUNDLE.md`、`docs/STAGE_REVIEW_INDEX.md`、`docs/MIGRATION_LOG.md` 和 `docs/MIGRATION_MANIFEST.md`。

当前待确认项：

- 12B-1 中 8 个冗余 `.gitkeep` 文件已在后续阶段完成删除。
- 非最终图件脚本采用删除还是归档。
- 历史迁移文档采用移入 `docs/archive/` 还是完整包保留、GitHub 删除。
- `paper/` 是否最终纳入 GitHub。

边界：

- 本轮未修改原仓库。
- 本轮未删除、移动或重命名新仓库既有文件。
- 本轮未修改源码、配置或测试。
- 本轮未运行训练、量化、重建、全量 fixed-grid eval 或图件生成。
- 本轮未修改完整包大文件，未重新生成 `SHA256SUMS.txt`。

## 2026-06-10 - 阶段 12B 补充：图件脚本瘦身依赖复核

目标：

- 根据最新确认的图件和表格复现口径，复核阶段 12A/12B 中图件脚本瘦身计划是否会误删最终图脚本依赖。
- 将“最终论文图公开入口”和“最终图脚本当前代码依赖”区分开。

执行内容：

- 只读检查 `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py`。
- 确认该脚本当前通过 `BASE_SCRIPT_PATH` 动态导入 `ch4_2_exp01_w4a32_visual_recovery/scripts/make_w4a32_visual_recovery.py`。
- 确认该脚本当前通过 `ACTIVATION_SCRIPT_PATH` 动态导入 `ch4_3_exp01_w4a8_visual_recovery/scripts/make_activation_visual_recovery.py`。
- 确认该脚本默认读取 `ch4_2_exp01_w4a32_visual_recovery/experiment_info.json`、`ch4_3_exp01_w4a8_visual_recovery/experiment_info.json` 和 `ch4_3_exp02_w4a4_visual_recovery/experiment_info.json`。
- 新增 `docs/repro_audit/FIGURE_SCRIPT_SLIMMING_IMPACT_AUDIT.md`。
- 新增 `docs/stage_reviews/STAGE_12B_FIGURE_SCRIPT_DEPENDENCY_REVIEW.md`。
- 更新 `docs/repro_audit/SLIMMING_EXECUTION_PLAN.md`、`docs/repro_audit/REPO_FILE_RESPONSIBILITY_MAP.md` 和 `docs/repro_audit/REPO_STRUCTURE_SLIMMING_AUDIT.md`，将历史 helper 目录从“可直接删除候选”改为“先重构或最小保留”。
- 更新 `MANIFEST_GITHUB.md`、`MANIFEST_FULL_BUNDLE.md`、`docs/STAGE_REVIEW_INDEX.md` 和 `docs/MIGRATION_MANIFEST.md`。

主要结论：

- 单炮/full-shot 图件不属于最终论文图目标，可以从公开主链路降级。
- `ch4_common_exp01`、`ch4_common_exp02` 和 `ch4_common_exp03` 不被最终 selected-patch 图脚本依赖，仍可作为删除或归档候选。
- `ch4_2_exp01`、`ch4_3_exp01` 和 `ch4_3_exp02` 虽不是最终论文图公开入口，但当前仍是最终 selected-patch 图脚本的 helper 或元信息依赖。
- 后续如果要删除这些历史 helper 目录，必须先执行最终图脚本独立化，并重新验证三张最终量化图 SHA256 一致；否则应保留最小 helper/元信息。

边界：

- 本轮未修改原仓库。
- 本轮未删除、移动或重命名新仓库既有文件。
- 本轮未修改源码、配置或测试。
- 本轮未运行训练、量化、重建、全量 fixed-grid eval 或图件生成。
- 本轮未修改完整包大文件，未重新生成 `SHA256SUMS.txt`。

## 2026-06-10 - 阶段 12B-1：冗余目录锚点清理

目标：

- 删除已有实际 Git 跟踪文件的目录锚点。
- 保留完整包挂载目录所需 `.gitkeep`。
- 在不影响论文图表复现能力的前提下减少无功能文件。

执行内容：

- 删除 8 个冗余 `.gitkeep`：
  - `configs/.gitkeep`
  - `data/manifests/.gitkeep`
  - `results_reference/metrics/.gitkeep`
  - `results_reference/paper_tables/.gitkeep`
  - `results_reference/summaries/.gitkeep`
  - `paper_artifacts/scripts/.gitkeep`
  - `paper_artifacts/final_figures/.gitkeep`
  - `scripts/.gitkeep`
- 保留 8 个完整包挂载目录 `.gitkeep`：
  - `checkpoints/fp32/.gitkeep`
  - `checkpoints/quantized/.gitkeep`
  - `checkpoints/packed/.gitkeep`
  - `data/raw_segy/.gitkeep`
  - `data/full/.gitkeep`
  - `data/intermediate/.gitkeep`
  - `results_reference/full_jsonl/.gitkeep`
  - `results_reference/verification/.gitkeep`
- 新增 `docs/stage_reviews/STAGE_12B_GITKEEP_CLEANUP_REVIEW.md`。
- 更新 `docs/repro_audit/SLIMMING_EXECUTION_PLAN.md`、`docs/repro_audit/REPO_FILE_RESPONSIBILITY_MAP.md`、`docs/repro_audit/REPO_STRUCTURE_SLIMMING_AUDIT.md`。
- 更新 `MANIFEST_GITHUB.md`、`MANIFEST_FULL_BUNDLE.md`、`docs/STAGE_REVIEW_INDEX.md` 和 `docs/MIGRATION_MANIFEST.md`。

验证：

- `git ls-files '*gitkeep'` 只剩 8 个完整包挂载目录锚点。
- 被清理的目录均仍有其它 Git 跟踪文件。

边界：

- 本轮未修改原仓库。
- 本轮未删除源码、配置、数据说明、结果摘要、测试、图件脚本或完整包资产。
- 本轮未运行训练、量化、重建、全量 fixed-grid eval 或图件生成。
- 本轮未修改完整包大文件，未重新生成 `SHA256SUMS.txt`。

## 2026-06-10 - 阶段 12B-2A：selected-patch 最终图脚本独立化

目标：

- 解除最终论文量化图脚本对历史 W4A32/W4A8/W4A4 图件目录的运行依赖。
- 在不删除历史目录的前提下，为后续仓库瘦身提供可验证前置条件。
- 继续保证三张最终量化图能够由新仓库和完整包资产复现到与论文最终 PNG 完全一致。

执行内容：

- 修改 `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py`：
  - 移除动态导入历史 helper 的逻辑。
  - 默认参数改为 `--experiment-info`，默认读取自身目录下 `experiment_info.json`。
  - 将 W4A32、W4A8/W4A4 activation 图件所需的推理、metric、manifest、显示 helper 迁入最终图脚本。
- 修改 `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/experiment_info.json`：
  - 将 W4A32、W4A8 original、W4A4 original 三类 `source_artifacts` 直接写入最终实验元信息。
  - 移除对三个历史 `experiment_info.json` 的默认引用。
- 修改 `tests/test_paper_artifact_selected_patch_visual_recovery.py`：
  - 增加回归测试，确认最终脚本默认不依赖历史图件实验目录。
- 新增 `docs/stage_reviews/STAGE_12B_SELECTED_PATCH_SCRIPT_INDEPENDENCE_REVIEW.md`。
- 更新 `docs/repro_audit/FIGURE_SCRIPT_SLIMMING_IMPACT_AUDIT.md`、`docs/repro_audit/SLIMMING_EXECUTION_PLAN.md`、`docs/repro_audit/REPO_FILE_RESPONSIBILITY_MAP.md`、`paper_artifacts/FIGURE_SOURCE_MAP.md`、`MANIFEST_GITHUB.md`、`MANIFEST_FULL_BUNDLE.md` 和 `docs/STAGE_REVIEW_INDEX.md`。

验证：

- `PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B -m unittest tests.test_paper_artifact_selected_patch_visual_recovery`：4 个测试通过。
- `make_selected_patch_visual_recovery.py --patch-preset paper-final --device cpu`：生成 W4A32/W4A8/W4A4 三组 `v004` 候选图。
- SHA256 对照：
  - W4A32：`4b6d5b354bae68199ed9ce34a1018e64307ff91b6b8b3b9d9d821dc88748abb5`，与论文最终 PNG 一致。
  - W4A8：`8f9c8a655d4a7f7a5f67c02dbd67c1b740ba5b289d414e03b04b53179f19b23e`，与论文最终 PNG 一致。
  - W4A4：`87173289a9b49f2f1077203c1926458d84a1dacf5fac44cfcd05616269bf56b7`，与论文最终 PNG 一致。

主要结论：

- 最终 selected-patch 图脚本已经独立，不再依赖 W4A32/W4A8/W4A4 历史 helper 或历史 `experiment_info.json`。
- 历史专用图件目录可以进入下一批删除或归档候选清单，但不能在未列清单和未确认前直接删除。
- 三张最终论文量化图复现能力未被破坏。

边界：

- 本轮未修改原仓库。
- 本轮未删除、移动或重命名历史图件目录。
- 本轮未运行训练、量化、重建或全量 fixed-grid eval。
- 本轮生成的 `v004` PNG/PDF/manifest/summary 位于 ignored candidates 目录，不进入 GitHub。
- 本轮未修改完整包大文件，未重新生成 `SHA256SUMS.txt`。

## 2026-06-10 - 阶段 12B-2B：图件目录删除/归档候选清单

目标：

- 在最终 selected-patch 图脚本独立化后，列出不再属于最终论文图表复现主链路的图件目录。
- 为后续实际删除或归档提供逐目录依据和同步修改范围。
- 继续遵守“删除前先列清单并确认”的整理协议。

执行内容：

- 新增 `docs/repro_audit/FIGURE_DIRECTORY_CLEANUP_CANDIDATES.md`：
  - 记录必须保留的最终图件目录 `ch4_common_exp04_selected_patch_visual_recovery/`。
  - 列出 6 个删除/归档候选目录。
  - 记录候选目录共 44 个 Git 跟踪文件。
  - 区分 Git 跟踪文件和 ignored 本地候选输出。
  - 写明每个候选目录的当前职责、处置建议、理由和后续同步文件。
- 新增 `docs/stage_reviews/STAGE_12B_FIGURE_DIRECTORY_CLEANUP_CANDIDATES_REVIEW.md`。
- 更新 `docs/repro_audit/REPO_STRUCTURE_SLIMMING_AUDIT.md`：
  - 将历史 W4A32/W4A8/W4A4 图件目录从“当前 helper 依赖”更新为“删除或归档候选”。
- 更新 `docs/repro_audit/SLIMMING_EXECUTION_PLAN.md` 和 `docs/repro_audit/REPO_FILE_RESPONSIBILITY_MAP.md`：
  - 指向新候选清单。
- 更新 `MANIFEST_GITHUB.md`、`MANIFEST_FULL_BUNDLE.md` 和 `docs/STAGE_REVIEW_INDEX.md`。

候选目录：

- `paper_artifacts/experiments/ch4_2_exp01_w4a32_visual_recovery/`
- `paper_artifacts/experiments/ch4_3_exp01_w4a8_visual_recovery/`
- `paper_artifacts/experiments/ch4_3_exp02_w4a4_visual_recovery/`
- `paper_artifacts/experiments/ch4_common_exp01_testset_clean_patch_atlas/`
- `paper_artifacts/experiments/ch4_common_exp02_shot_window_visualization/`
- `paper_artifacts/experiments/ch4_common_exp03_shots0001_full_shot_recovery/`

验证：

- `git status --short`：执行前仓库干净。
- `git ls-files <6 个候选目录>`：共 44 个 Git 跟踪文件。
- `git status --ignored --short <common candidates>`：确认 common atlas/full-shot 候选 PNG/PDF/manifest/CSV/summary 为 ignored 本地输出。
- 本阶段只修改文档，后续提交前运行 `git diff --check`。

边界：

- 本轮未修改原仓库。
- 本轮未删除、移动或重命名任何图件目录。
- 本轮未修改运行代码、测试代码或完整包大文件。
- 本轮未运行训练、量化、重建、全量 fixed-grid eval 或图件生成。
- 实际删除或归档仍需用户确认后分批执行。

## 2026-06-10 - 阶段 12B-2C：图件目录实际瘦身执行计划

目标：

- 将阶段 12B-2B 的删除/归档候选清单转化为可执行计划。
- 明确推荐策略、删除批次、同步修改范围和验收命令。
- 继续保持不经确认不删除文件的约束。

执行内容：

- 新增 `docs/repro_audit/FIGURE_DIRECTORY_CLEANUP_EXECUTION_PLAN.md`：
  - 推荐 GitHub 发布版删除 6 个非最终图件目录，而不是在公开仓库内归档。
  - 将实际删除拆成两批：
    - 批次 1：历史专用量化候选图目录。
    - 批次 2：common 辅助图件目录和 full-shot 测试。
  - 写明每批 `git rm -r` 命令、需要同步修改的文档、预期测试数量和验收命令。
  - 明确 `git rm -r` 不清理本地 ignored PNG/PDF/manifest/CSV/summary 输出。
- 新增 `docs/stage_reviews/STAGE_12B_FIGURE_DIRECTORY_CLEANUP_EXECUTION_PLAN_REVIEW.md`。
- 更新 `docs/repro_audit/SLIMMING_EXECUTION_PLAN.md`、`docs/repro_audit/FIGURE_DIRECTORY_CLEANUP_CANDIDATES.md`、`MANIFEST_GITHUB.md`、`MANIFEST_FULL_BUNDLE.md` 和 `docs/STAGE_REVIEW_INDEX.md`。

主要结论：

- 当时推荐下一步优先执行批次 1：删除历史专用量化候选图目录。阶段 14B 预检后该建议已废止，不再建议单独执行。
- 批次 1 不删除测试文件；阶段 12B-2C 当时预计完整测试数仍为 105，阶段 13A 后实际执行应按 108 个测试作为基准。
- 批次 2 删除 `tests/test_paper_artifact_full_shot_recovery.py`；阶段 12B-2C 当时预计完整测试数从 105 降为 103，阶段 13A 后实际执行应按 108 降为 106 作为基准。

边界：

- 本轮未修改原仓库。
- 本轮未删除、移动或重命名任何文件。
- 本轮未修改运行代码、测试代码或完整包大文件。
- 本轮未运行训练、量化、重建、全量 fixed-grid eval 或图件生成。
- 实际删除仍需用户确认后执行。

## 2026-06-10 - 阶段 12B-2D：公开图件命令入口降级

目标：

- 在实际删除非最终图件目录前，先降低公开说明中的入口复杂度。
- 让当前公开图件命令只展示最终论文图件所需入口。
- 保留历史脚本覆盖和 common 辅助图件实跑结果为历史审计记录。

执行内容：

- 修改 `paper_artifacts/scripts/README.md`：
  - 删除历史 W4A32/W4A8/W4A4 专用脚本、clean atlas、shot window atlas、full-shot 脚本的主要命令展示。
  - 只保留最终 selected-patch 图脚本和通用 grid 可视化辅助入口。
- 修改 `paper_artifacts/FIGURE_SOURCE_MAP.md`：
  - 将 common 图件实验表改为图件实验目录状态表。
  - 标明 `ch4_common_exp04_selected_patch_visual_recovery/` 是当前唯一量化图复现入口。
  - 标明 common atlas/full-shot 是非最终辅助目录和删除候选。
- 修改 `docs/PAPER_REPRO_MAPPING.md`：
  - 将 W4A32/W4A8/W4A4 三张典型恢复图全部指向最终 selected-patch 脚本。
- 修改 `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md`：
  - 区分历史 `--help` 通过记录和当前公开主入口。
  - 将历史图件脚本标注为不作为当前公开入口。
- 修改 `docs/repro_audit/REPRO_COMMAND_RESULTS.md`：
  - 保留历史命令结果并补充当前入口说明。
- 新增 `docs/stage_reviews/STAGE_12B_FIGURE_COMMAND_ENTRY_CLEANUP_REVIEW.md`。
- 更新 `MANIFEST_GITHUB.md`、`MANIFEST_FULL_BUNDLE.md` 和 `docs/STAGE_REVIEW_INDEX.md`。

边界：

- 本轮未修改原仓库。
- 本轮未删除、移动或重命名任何文件。
- 本轮未修改运行代码、测试代码或完整包大文件。
- 本轮未运行训练、量化、重建、全量 fixed-grid eval 或图件生成。
- 历史图件目录的实际删除仍需用户确认。

## 2026-06-10 - 阶段 12B-2E：剩余审计文档图件入口口径统一

目标：

- 根据最终论文图清单再次复核图件复现目标。
- 明确单炮/full-shot 不属于最终论文图件。
- 明确 W4A32、W4A8 original、W4A4 original 三张量化图的 selected patch 组不完全相同。
- 将剩余审计和报告文档中的当前入口说明统一到最终 selected-patch 脚本。

执行内容：

- 修改 `docs/repro_audit/ENVIRONMENT_AUDIT.md`：
  - 当时将阶段 12B-2A 后完整测试集合更新为 105 个测试通过；阶段 13A 后该当前值已由后续记录更新为 108。
  - 补充 `--patch-preset paper-final` 下三类量化图的最终样本组。
- 修改 `docs/repro_audit/FULL_BUNDLE_AUDIT.md`：
  - 在图件复现入口中写明 single-shot/full-shot 不是最终论文图完成证据。
  - 补充 W4A32、W4A8 original、W4A4 original 的最终样本组表。
- 修改 `docs/REPRODUCTION_FULL_REPORT.md`：
  - 补充最终论文图不包含 single-shot/full-shot。
  - 补充三张最终量化图的 selected patch 组差异。
- 修改 `docs/repro_audit/SCRIPT_COVERAGE_AUDIT_PLAN.md`：
  - 将 full-shot 明确标记为历史辅助脚本。
  - 补充图件复现和表格复现的边界。
- 新增 `docs/stage_reviews/STAGE_12B_FIGURE_AUDIT_ENTRY_ALIGNMENT_REVIEW.md`。
- 更新 `MANIFEST_GITHUB.md`、`MANIFEST_FULL_BUNDLE.md` 和 `docs/STAGE_REVIEW_INDEX.md`。

边界：

- 本轮未修改原仓库。
- 本轮未删除、移动或重命名任何文件。
- 本轮未修改运行代码、测试代码、checkpoint、数据、完整 JSONL 或最终图件。
- 本轮未运行训练、量化、重建、fixed-grid eval 或图件生成。
- 历史图件目录的实际删除仍需用户确认。

## 2026-06-10 - 阶段 13A：论文图表复现闭合验证

目标：

- 将论文表格验证和最终图件 SHA256 验证合并为一个仓库级命令。
- 明确当前复现仓库加完整包资产是否足以证明论文主要图表结果可复现。
- 为后续仓库瘦身提供“复现闭合后再整理”的依据。

执行内容：

- 新增 `scripts/verify_paper_reproduction.py`：
  - 调用 `scripts/verify_paper_tables.py` 验证论文表格。
  - 检查完整包四张最终实验图件 SHA256。
  - 可选要求本地 `paper/figures/` 论文参考图存在并匹配。
  - 可选要求本地已生成图件输出存在并匹配。
- 新增 `tests/test_verify_paper_reproduction.py`：
  - 覆盖完整包最终图缺失。
  - 覆盖要求论文参考图和已生成图时的通过路径。
  - 覆盖 SHA256 不匹配失败路径。
- 修改 `README.md`、`scripts/README.md`、`MANIFEST_GITHUB.md`、`MANIFEST_FULL_BUNDLE.md` 和 `docs/STAGE_REVIEW_INDEX.md`。
- 新增 `docs/stage_reviews/STAGE_13A_PAPER_REPRODUCTION_CLOSURE_REVIEW.md`。

验证命令：

```bash
PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B -m unittest tests.test_verify_paper_reproduction
PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B scripts/verify_paper_reproduction.py \
  --repo-root . \
  --require-paper-reference \
  --require-generated-figures \
  --output-json runs/repro_audit/test_repro/paper_reproduction/paper_reproduction_report.json
```

验证结果：

- 新增测试：3 个测试通过。
- 论文图表闭合验证：退出码 0，总状态 `pass`。
- 表格：21 行论文指标通过，5 个对象的完整包 JSONL 行数均为 11950，退化条件数为 25。
- 图件：`fp32_example.png`、`w4a32_visual_results.png`、`w4a8_visual_results.png`、`w4a4_visual_results.png` 的完整包最终图、论文参考图和本地生成图均匹配内置 SHA256。

边界：

- 本轮未修改原仓库。
- 本轮未修改 checkpoint、数据、完整 JSONL、最终图件或生成图件。
- 本轮未运行训练、量化、重建、fixed-grid eval 或图件生成。
- `runs/repro_audit/test_repro/paper_reproduction/paper_reproduction_report.json` 是 ignored 本地审计输出，不进入 GitHub。

## 2026-06-10 - 阶段 14A：复现闭合后的仓库瘦身执行基线

目标：

- 在阶段 13A 论文图表闭合后，重新固定整理阶段的执行基线。
- 明确后续删除或归档必须守住 `scripts/verify_paper_reproduction.py` 通过。
- 将非最终图件目录、文档归档、配置瘦身和论文源码格式拆成后续批次。

执行内容：

- 新增 `docs/repro_audit/REPO_SLIMMING_BASELINE_AFTER_REPRO.md`：
  - 记录当前 Git 跟踪文件总数为 259。
  - 记录 `docs/` 为 81 个跟踪文件、`paper_artifacts/experiments/` 为 53 个跟踪文件、`tests/` 为 20 个跟踪文件。
  - 写明后续整理必须运行 `git diff --check`、完整测试和 `scripts/verify_paper_reproduction.py`。
  - 固定论文表格复现仍以 `478 x 25 = 11950` 为准。
  - 固定最终图件只包含 `fp32_example.png`、`w4a32_visual_results.png`、`w4a8_visual_results.png`、`w4a4_visual_results.png`。
  - 当时推荐下一步优先执行 14B-1，删除三个历史专用量化候选图目录；阶段 14B 预检后该建议已废止。
- 新增 `docs/stage_reviews/STAGE_14A_REPO_SLIMMING_BASELINE_REVIEW.md`。
- 更新 `docs/repro_audit/SLIMMING_EXECUTION_PLAN.md`，当时把推荐顺序改为 14B-1 到 14E；阶段 14B 后续更正为合并图件瘦身批次。
- 更新 `docs/STAGE_REVIEW_INDEX.md`。

验证命令：

```bash
git diff --check
PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B -m unittest discover -s tests -p "test_*.py"
PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B scripts/verify_paper_reproduction.py \
  --repo-root . \
  --require-paper-reference \
  --require-generated-figures
```

验证结果：

- `git diff --check` 通过。
- 完整测试集合：108 个测试通过。
- 论文图表总验证：退出码 0，总状态 `pass`。

边界：

- 本轮未修改原仓库。
- 本轮未删除、移动或重命名任何文件。
- 本轮未修改运行代码、测试代码、checkpoint、数据、完整 JSONL 或最终图件。
- 实际删除仍需用户确认。

## 2026-06-10 - 阶段 14B：图件瘦身预检与论文图件口径复核

目标：

- 在实际删除非最终图件目录前，复核历史专用图件目录和 common 辅助图件目录之间是否存在断引用风险。
- 根据用户复核意见再次确认最终论文图件是否使用 single-shot/full-shot。
- 明确三张量化视觉图的最终 selected patch 组并不完全相同。

执行内容：

- 新增 `docs/stage_reviews/STAGE_14B_FIGURE_SLIMMING_PREFLIGHT_REVIEW.md`：
  - 记录原计划 14B-1 三个历史专用量化候选图目录不能单独删除。
  - 记录 `ch4_common_exp03_shots0001_full_shot_recovery` 仍引用 W4A32 历史目录。
  - 记录重新查询 `paper/main.tex`、最终 selected-patch 脚本、最终 `experiment_info.json` 和原仓库最终候选 manifest 的结论。
- 修改 `docs/repro_audit/REPO_SLIMMING_BASELINE_AFTER_REPRO.md`：
  - 标明最终论文图不包含 single-shot/full-shot recovery。
  - 标明 W4A32/W4A4 使用 `test_000376.npy`、`test_000388.npy`、`test_000397.npy`，W4A8 使用 `test_000320.npy`、`test_000344.npy`、`test_000359.npy`。
  - 标明论文表格仍以完整 `478 x 25 = 11950` 固定退化结果为准。
- 修改 `docs/repro_audit/SLIMMING_EXECUTION_PLAN.md` 和 `docs/repro_audit/FIGURE_DIRECTORY_CLEANUP_CANDIDATES.md`：
  - 废止阶段 12B-2C 的“两批删除”执行建议。
  - 推荐后续如执行图件瘦身，应合并处理 6 个非最终图件目录和 full-shot 辅助测试。
- 修改 `MANIFEST_GITHUB.md`、`MANIFEST_FULL_BUNDLE.md`、`docs/STAGE_REVIEW_INDEX.md` 以及相关阶段验收文档，统一阶段 14B 口径。

验证：

- 本阶段先执行只读查询和文档修正。
- 提交前运行 `git diff --check`、完整测试集合和 `scripts/verify_paper_reproduction.py`。

边界：

- 本轮未修改原仓库。
- 本轮未删除、移动或重命名任何文件。
- 本轮未修改运行代码、测试代码、checkpoint、数据、完整 JSONL 或最终图件。
- 本轮未运行训练、量化、重建、fixed-grid eval 或图件生成。
- 实际删除仍需用户确认。
