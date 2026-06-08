# 迁移清单

本文件用于逐文件记录从源仓库到复现仓库的迁移来源、目标、动作和原因。它补充 `MANIFEST_GITHUB.md` 与 `MANIFEST_FULL_BUNDLE.md`，不替代二者。

## 字段说明

- `source`：源仓库相对路径；生成文件可写为“新生成”。
- `target`：目标仓库相对路径。
- `action`：复制、重命名、修改、生成、排除。
- `github`：是否进入 GitHub。
- `full_bundle`：是否进入完整包。
- `reason`：纳入、排除或修改原因。
- `notes`：路径修改、依赖调整、验证结果等补充信息。

## 当前记录

| source | target | action | github | full_bundle | reason | notes |
| --- | --- | --- | --- | --- | --- | --- |
| 新生成 | `docs/MIGRATION_PROTOCOL.md` | 修改 | 是 | 是 | 补全仓库整理操作协议 | 记录原仓库只读、新仓库可写、Git 记录、大文件、测试、清单和审查约束 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 生成 | 是 | 是 | 建立逐文件迁移来源追踪清单 | 后续每轮迁移按本文件格式追加 |
| 新生成 | `.gitignore` | 修改 | 是 | 是 | 补充模型检查点忽略规则 | 新增 `*.ckpt`，与大文件禁止误提交协议一致 |
| 新生成 | `MANIFEST_GITHUB.md` | 修改 | 是 | 是 | 同步公开仓库清单 | 将 `docs/MIGRATION_MANIFEST.md` 加入 GitHub 清单 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录本轮协议补全操作 | 记录目标、操作、验证与源仓库只读状态 |
| 新生成 | `docs/MIGRATION_PLAN.md` | 生成 | 是 | 是 | 建立整体迁移整理计划 | 分阶段描述审计、源码迁移、配置、测试、数据、模型检查点、结果、图件、报告、验证和发布准备 |
| 源仓库只读审计 | `docs/SOURCE_AUDIT.md` | 生成 | 是 | 是 | 记录阶段一源仓库结构、文件用途和迁移边界 | 本轮未迁移源码、数据、模型检查点或实验输出 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录阶段一审计过程 | 记录只读检查范围、操作、结论和验证要求 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段一新增和修改文件 | 追加本轮审计文档与清单更新记录 |
| 新生成 | `MANIFEST_GITHUB.md` | 修改 | 是 | 是 | 同步公开仓库清单 | 加入 `docs/SOURCE_AUDIT.md` 和阶段一公开候选边界 |
| 新生成 | `MANIFEST_FULL_BUNDLE.md` | 修改 | 是 | 是 | 同步完整包清单 | 加入阶段一完整包候选边界 |
| `SCRN_BRECQ_app/scrn_repro/__init__.py` | `scrn_repro/__init__.py` | 复制 | 是 | 是 | 迁移 SCRN FP32 包说明 | 替换初始占位文件，保留独立复现包说明 |
| `SCRN_BRECQ_app/scrn_repro/cli/__init__.py` | `scrn_repro/cli/__init__.py` | 复制 | 是 | 是 | 建立 SCRN 命令入口子包 | 无内容改动 |
| `SCRN_BRECQ_app/scrn_repro/cli/prepare_patches.py` | `scrn_repro/cli/prepare_patches.py` | 复制并修改 | 是 | 是 | 迁移 SEG-Y 到 patch 数据准备入口 | import 改为 `scrn_repro...` |
| `SCRN_BRECQ_app/scrn_repro/cli/train_scrn.py` | `scrn_repro/cli/train_scrn.py` | 复制并修改 | 是 | 是 | 迁移 SCRN FP32 训练入口 | import 改为 `scrn_repro...`，默认数据和输出路径改为相对路径 |
| `SCRN_BRECQ_app/scrn_repro/cli/test_scrn.py` | `scrn_repro/cli/test_scrn.py` | 复制并修改 | 是 | 是 | 迁移 SCRN 单模型测试入口 | import 改为 `scrn_repro...`，默认输入和输出路径改为相对路径 |
| `SCRN_BRECQ_app/scrn_repro/cli/evaluate_scrn_multi.py` | `scrn_repro/cli/evaluate_scrn_multi.py` | 复制并修改 | 是 | 是 | 迁移 FP32 多模型多测试集评估入口 | import、默认模型检查点、默认测试集和输出路径改为相对路径 |
| `SCRN_BRECQ_app/scrn_repro/data/__init__.py` | `scrn_repro/data/__init__.py` | 复制 | 是 | 是 | 迁移数据模块公开导出 | 无内容改动 |
| `SCRN_BRECQ_app/scrn_repro/data/dataset.py` | `scrn_repro/data/dataset.py` | 复制 | 是 | 是 | 迁移在线退化训练数据集封装 | 无内容改动 |
| `SCRN_BRECQ_app/scrn_repro/data/degradation.py` | `scrn_repro/data/degradation.py` | 复制 | 是 | 是 | 迁移缺失道和噪声退化逻辑 | 无内容改动 |
| `SCRN_BRECQ_app/scrn_repro/data/patches.py` | `scrn_repro/data/patches.py` | 复制 | 是 | 是 | 迁移 SEG-Y patch 切分逻辑 | 无内容改动 |
| `SCRN_BRECQ_app/scrn_repro/model/__init__.py` | `scrn_repro/model/__init__.py` | 复制 | 是 | 是 | 迁移模型模块公开导出 | 无内容改动 |
| `SCRN_BRECQ_app/scrn_repro/model/scrn.py` | `scrn_repro/model/scrn.py` | 复制 | 是 | 是 | 迁移 SCRN 网络结构实现 | 无内容改动 |
| `SCRN_BRECQ_app/scrn_repro/training/__init__.py` | `scrn_repro/training/__init__.py` | 复制 | 是 | 是 | 迁移训练工具公开导出 | 无内容改动 |
| `SCRN_BRECQ_app/scrn_repro/training/checkpoint.py` | `scrn_repro/training/checkpoint.py` | 复制 | 是 | 是 | 迁移 checkpoint 保存与加载工具 | 无内容改动 |
| `SCRN_BRECQ_app/scrn_repro/training/run_manager.py` | `scrn_repro/training/run_manager.py` | 复制 | 是 | 是 | 迁移运行目录和记录文件工具 | 无内容改动 |
| `SCRN_BRECQ_app/scrn_repro/utils/__init__.py` | `scrn_repro/utils/__init__.py` | 复制 | 是 | 是 | 迁移工具模块公开导出 | 无内容改动 |
| `SCRN_BRECQ_app/scrn_repro/utils/metrics.py` | `scrn_repro/utils/metrics.py` | 复制 | 是 | 是 | 迁移 SNR 与 SSIM 指标工具 | 无内容改动 |
| `SCRN_BRECQ_app/scrn_repro/utils/misc.py` | `scrn_repro/utils/misc.py` | 复制 | 是 | 是 | 迁移随机种子和目录检查工具 | 无内容改动 |
| `SCRN_BRECQ_app/scrn_repro/tests/test_evaluate_scrn_multi.py` | `tests/test_evaluate_scrn_multi.py` | 复制并修改 | 是 | 是 | 迁移非冒烟单元测试 | import 改为 `scrn_repro...`，临时目录改为 `tests/tmp/...` |
| `SCRN_BRECQ_app/scrn_repro/cli/smoke_check.py` | 未迁移 | 排除 | 否 | 否 | 冒烟测试不进入新仓库 | 符合操作协议 |
| `SCRN_BRECQ_app/scrn_repro/datasets/` | 未迁移 | 排除本阶段 | 否 | 待定 | 大型数据集不进入 GitHub | 阶段 6 先列完整包清单后再处理 |
| `SCRN_BRECQ_app/scrn_repro/runs/` | 未迁移 | 排除本阶段 | 否 | 待定 | 运行输出不整目录迁移 | 阶段 7 只选择论文必要 checkpoint 和结果 |
| 新生成 | `.gitignore` | 修改 | 是 | 是 | 忽略单元测试临时目录 | 新增 `tests/tmp/` |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录阶段二 SCRN 源码迁移 | 记录复制范围、路径适配、排除项和验证 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段二逐文件来源追踪 | 追加本轮源文件、目标文件和排除项 |
| 新生成 | `MANIFEST_GITHUB.md` | 修改 | 是 | 是 | 同步公开仓库清单 | 加入阶段二已迁移 SCRN 源码和测试 |
| 新生成 | `docs/STAGE_REVIEW_TEMPLATE.md` | 生成 | 是 | 是 | 建立后续阶段统一验收模板 | 用于记录每个阶段完成范围、足够性判断、可验证内容和不可验证内容 |
| 新生成 | `docs/STAGE_REVIEW_INDEX.md` | 生成 | 是 | 是 | 建立阶段验收索引 | 集中追踪各阶段状态、验收报告和结论 |
| 新生成 | `docs/stage_reviews/STAGE_02_SCRN_FP32_REVIEW.md` | 生成 | 是 | 是 | 补写阶段二验收报告 | 说明 SCRN 源码层面足够，但完整实验仍依赖后续数据、checkpoint、环境和结果阶段 |
| 新生成 | `docs/MIGRATION_PROTOCOL.md` | 修改 | 是 | 是 | 固化阶段验收机制 | 要求后续每个阶段结束后必须写阶段验收报告 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录阶段验收机制建立过程 | 记录目标、操作、结论和验证 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录本轮新增文档 | 追加阶段验收相关文件 |
| 新生成 | `MANIFEST_GITHUB.md` | 修改 | 是 | 是 | 同步公开仓库清单 | 加入阶段验收索引、模板和阶段二验收报告 |
