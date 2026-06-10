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
| `SCRN_BRECQ_app/scrn_brecq/__init__.py` | `scrn_brecq/__init__.py` | 复制 | 是 | 是 | 迁移 BRECQ 内部包说明 | 替换新仓库占位说明；不是旧顶层兼容入口 |
| `SCRN_BRECQ_app/scrn_brecq/model/__init__.py` | `scrn_brecq/model/__init__.py` | 复制 | 是 | 是 | 迁移 SCRN 模型适配子包导出 | 无内容改动 |
| `SCRN_BRECQ_app/scrn_brecq/model/scrn_loader.py` | `scrn_brecq/model/scrn_loader.py` | 复制并修改 | 是 | 是 | 迁移 SCRN checkpoint 加载适配 | import 改为新包名，默认 checkpoint 改为 `checkpoints/fp32/paper5/best.pth` |
| `SCRN_BRECQ_app/scrn_brecq/quant/__init__.py` | `scrn_brecq/quant/__init__.py` | 复制 | 是 | 是 | 迁移 BRECQ 量化子包公开导出 | 无内容改动 |
| `SCRN_BRECQ_app/scrn_brecq/quant/activation_diagnostics.py` | `scrn_brecq/quant/activation_diagnostics.py` | 复制并修改 | 是 | 是 | 迁移激活量化诊断工具 | import 改为 `scrn_brecq...` |
| `SCRN_BRECQ_app/scrn_brecq/quant/activation_precision.py` | `scrn_brecq/quant/activation_precision.py` | 复制并修改 | 是 | 是 | 迁移激活 bitwidth 覆盖和统计逻辑 | import 改为 `scrn_brecq...` |
| `SCRN_BRECQ_app/scrn_brecq/quant/activation_range.py` | `scrn_brecq/quant/activation_range.py` | 复制并修改 | 是 | 是 | 迁移激活范围收集和 selector 归一化逻辑 | import 改为 `scrn_brecq...` |
| `SCRN_BRECQ_app/scrn_brecq/quant/activation_sensitivity.py` | `scrn_brecq/quant/activation_sensitivity.py` | 复制并修改 | 是 | 是 | 迁移激活量化敏感性选择逻辑 | import 改为 `scrn_brecq...` |
| `SCRN_BRECQ_app/scrn_brecq/quant/adaptive_rounding.py` | `scrn_brecq/quant/adaptive_rounding.py` | 复制并修改 | 是 | 是 | 迁移 AdaRound 可学习取整量化器 | import 改为 `scrn_brecq...` |
| `SCRN_BRECQ_app/scrn_brecq/quant/block_recon.py` | `scrn_brecq/quant/block_recon.py` | 复制并修改 | 是 | 是 | 迁移 BRECQ block reconstruction | import 改为 `scrn_brecq...` |
| `SCRN_BRECQ_app/scrn_brecq/quant/data_utils.py` | `scrn_brecq/quant/data_utils.py` | 复制并修改 | 是 | 是 | 迁移重构校准输入输出和梯度缓存工具 | import 改为 `scrn_brecq...` |
| `SCRN_BRECQ_app/scrn_brecq/quant/fold_bn.py` | `scrn_brecq/quant/fold_bn.py` | 复制并修改 | 是 | 是 | 迁移 Conv-BN 折叠逻辑 | import 改为 `scrn_brecq...` |
| `SCRN_BRECQ_app/scrn_brecq/quant/layer_recon.py` | `scrn_brecq/quant/layer_recon.py` | 复制并修改 | 是 | 是 | 迁移 BRECQ layer reconstruction | import 改为 `scrn_brecq...` |
| `SCRN_BRECQ_app/scrn_brecq/quant/quant_block.py` | `scrn_brecq/quant/quant_block.py` | 复制并修改 | 是 | 是 | 迁移 SCRN 特征融合块量化包装 | import 改为 `scrn_brecq...` 和 `scrn_repro...` |
| `SCRN_BRECQ_app/scrn_brecq/quant/quant_layer.py` | `scrn_brecq/quant/quant_layer.py` | 复制 | 是 | 是 | 迁移量化层、均匀仿射量化器和直通估计器 | 无内容改动 |
| `SCRN_BRECQ_app/scrn_brecq/quant/quant_model.py` | `scrn_brecq/quant/quant_model.py` | 复制并修改 | 是 | 是 | 迁移整体量化模型包装 | import 改为 `scrn_brecq...` |
| `SCRN_BRECQ_app/scrn_brecq/utils/__init__.py` | `scrn_brecq/utils/__init__.py` | 复制 | 是 | 是 | 迁移工具子包公开导出 | 无内容改动 |
| `SCRN_BRECQ_app/scrn_brecq/utils/io.py` | `scrn_brecq/utils/io.py` | 复制 | 是 | 是 | 迁移 JSON 和 torch checkpoint 读写辅助 | 无内容改动 |
| `SCRN_BRECQ_app/scrn_brecq/utils/model_size.py` | `scrn_brecq/utils/model_size.py` | 复制并修改 | 是 | 是 | 迁移模型大小和 checkpoint 文件大小统计 | import 改为 `scrn_brecq...` |
| `SCRN_BRECQ_app/scrn_brecq/utils/packed_deployment.py` | `scrn_brecq/utils/packed_deployment.py` | 复制并修改 | 是 | 是 | 迁移 packed 部署恢复和 uint4 解包逻辑 | import 改为 `scrn_brecq...` |
| `SCRN_BRECQ_app/scrn_brecq/utils/packed_export.py` | `scrn_brecq/utils/packed_export.py` | 复制并修改 | 是 | 是 | 迁移 packed 权重导出和 uint4 打包逻辑 | import 改为 `scrn_brecq...` |
| `SCRN_BRECQ_app/scrn_brecq/cli/` | 未迁移 | 排除本阶段 | 否 | 待定 | CLI 留到阶段 4 与配置一起迁移 | 本阶段只迁移核心源码 |
| `SCRN_BRECQ_app/scrn_brecq/configs/` | 未迁移 | 排除本阶段 | 否 | 待定 | 配置需要按论文实验筛选 | 阶段 4 处理 |
| `SCRN_BRECQ_app/scrn_brecq/data/` | 未迁移 | 排除本阶段 | 否 | 待定 | 核心源码导入不依赖该目录 | 阶段 6 处理数据说明与清单 |
| `SCRN_BRECQ_app/scrn_brecq/runs/` | 未迁移 | 排除 | 否 | 待定 | 运行输出不整目录迁移 | 阶段 7 只筛选论文必要结果 |
| `SCRN_BRECQ_app/scrn_brecq/paper_artifacts/` | 未迁移 | 排除本阶段 | 否 | 待定 | 图件脚本和最终图件留到阶段 8 | 本阶段不处理图件 |
| 新生成 | `docs/stage_reviews/STAGE_03_BRECQ_CORE_REVIEW.md` | 生成 | 是 | 是 | 记录阶段三验收结论 | 说明核心源码层面足够，完整量化实验仍依赖后续阶段 |
| 新生成 | `docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 更新阶段三状态 | 阶段三标记为已完成 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录阶段三迁移过程 | 记录复制范围、路径适配、排除项和验证 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段三逐文件来源追踪 | 追加本轮源文件、目标文件和排除项 |
| 新生成 | `MANIFEST_GITHUB.md` | 修改 | 是 | 是 | 同步公开仓库清单 | 加入阶段三已迁移 BRECQ 核心源码 |
| 源仓库只读审计 | `docs/QUANT_EXPERIMENT_OVERVIEW.md` | 生成 | 是 | 是 | 整理量化实验谱系 | 记录权重量化、激活量化、mixed precision、显存分析和 NE009 最终对象 |
| 新生成 | `docs/stage_reviews/STAGE_03A_QUANT_EXPERIMENT_OVERVIEW_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 3A 验收结论 | 说明本阶段只做文档审计，不迁移 CLI、配置、结果或 checkpoint |
| 新生成 | `docs/MIGRATION_PLAN.md` | 修改 | 是 | 是 | 新增阶段 3A | 将量化实验谱系总览作为阶段三与阶段四之间的补充审计 |
| 新生成 | `docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 登记阶段 3A 状态 | 阶段 3A 标记为已完成 |
| 新生成 | `docs/stage_reviews/STAGE_03_BRECQ_CORE_REVIEW.md` | 修改 | 是 | 是 | 校准阶段三边界 | 增加量化实验谱系另见阶段 3A 的说明 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录阶段 3A 文档审计 | 记录只读检查范围、操作、未做事项和验证 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 3A 新增和修改文件 | 追加本轮文档和清单更新记录 |
| 新生成 | `MANIFEST_GITHUB.md` | 修改 | 是 | 是 | 同步公开仓库清单 | 加入量化实验总览和阶段 3A 验收报告 |
| 新生成 | `MANIFEST_FULL_BUNDLE.md` | 修改 | 是 | 是 | 同步完整包清单 | 说明完整包保留量化实验谱系摘要 |
| 本地参考 `paper/` | `.gitignore` | 修改 | 是 | 是 | 防止论文正文和图件误提交 | `paper/` 仅作为本地参考材料，默认不进入 GitHub |
| 本地参考 `paper/main.tex` | `docs/PAPER_REPRO_MAPPING.md` | 生成 | 是 | 是 | 建立论文表格、图件和复现资产映射 | 不提交论文正文，仅提交映射文档 |
| 新生成 | `docs/stage_reviews/STAGE_03B_PAPER_REPRO_MAPPING_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 3B 验收结论 | 说明本阶段只做论文映射，不迁移实验资产 |
| 新生成 | `docs/MIGRATION_PLAN.md` | 修改 | 是 | 是 | 新增阶段 3B | 将论文复现映射作为阶段四前的补充审计 |
| 新生成 | `docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 登记阶段 3B 状态 | 阶段 3B 标记为已完成 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录阶段 3B 文档审计 | 记录本地论文参考、只读检查和未做事项 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 3B 新增和修改文件 | 追加本轮文档和忽略规则 |
| 新生成 | `MANIFEST_GITHUB.md` | 修改 | 是 | 是 | 同步公开仓库清单 | 加入论文复现映射和阶段 3B 验收报告 |
| 新生成 | `MANIFEST_FULL_BUNDLE.md` | 修改 | 是 | 是 | 同步完整包清单 | 说明 `paper/` 不默认进入完整包 |
| `SCRN_BRECQ_app/scrn_brecq/cli/__init__.py` | `scrn_brecq/cli/__init__.py` | 复制 | 是 | 是 | 建立 BRECQ 命令入口子包 | 无内容改动 |
| `SCRN_BRECQ_app/scrn_brecq/cli/quantize_scrn.py` | `scrn_brecq/cli/quantize_scrn.py` | 复制并修改 | 是 | 是 | 迁移 W4A32 权重量化主入口 | import 和默认配置、checkpoint、数据、运行路径改为相对路径 |
| `SCRN_BRECQ_app/scrn_brecq/cli/activation_only_quantize_scrn.py` | `scrn_brecq/cli/activation_only_quantize_scrn.py` | 复制并修改 | 是 | 是 | 迁移 W4A8/W4A4/NE007 激活量化主入口 | import、默认 W4A32 checkpoint、校准数据和 run root 改为相对路径 |
| `SCRN_BRECQ_app/scrn_brecq/cli/evaluate_quantized_scrn.py` | `scrn_brecq/cli/evaluate_quantized_scrn.py` | 复制并修改 | 是 | 是 | 迁移单 checkpoint 量化评估入口 | import 和输出路径改为相对路径 |
| `SCRN_BRECQ_app/scrn_brecq/cli/evaluate_quantized_scrn_multi.py` | `scrn_brecq/cli/evaluate_quantized_scrn_multi.py` | 复制并修改 | 是 | 是 | 迁移多样本量化泛化评估入口 | import、默认测试集和输出路径改为相对路径 |
| `SCRN_BRECQ_app/scrn_brecq/cli/evaluate_quantized_scrn_grid.py` | `scrn_brecq/cli/evaluate_quantized_scrn_grid.py` | 复制并修改 | 是 | 是 | 迁移论文噪声/缺失率网格评估入口 | import、默认测试集和输出路径改为相对路径 |
| `SCRN_BRECQ_app/scrn_brecq/cli/verify_quantized_scrn.py` | `scrn_brecq/cli/verify_quantized_scrn.py` | 复制并修改 | 是 | 是 | 迁移量化 checkpoint 验证入口 | import 改为新包名 |
| `SCRN_BRECQ_app/scrn_brecq/cli/materialize_ne008h_activation_selectors.py` | `scrn_brecq/cli/materialize_ne008h_activation_selectors.py` | 复制并修改 | 是 | 是 | 迁移 NE008H 到 NE009 selector 配置物化入口 | 输出配置目录、source run、checkpoint、数据和 run root 改为相对路径 |
| `SCRN_BRECQ_app/scrn_brecq/cli/profile_quantized_scrn_memory.py` | `scrn_brecq/cli/profile_quantized_scrn_memory.py` | 复制并修改 | 是 | 是 | 迁移 fake quant 显存 profiling 入口 | import、默认测试集和输出路径改为相对路径 |
| `SCRN_BRECQ_app/scrn_brecq/cli/estimate_deployment_memory.py` | `scrn_brecq/cli/estimate_deployment_memory.py` | 复制并修改 | 是 | 是 | 迁移 packed deployment memory 理论估计入口 | import、profile run 和输出路径改为相对路径 |
| 新生成 | `scrn_brecq/data/__init__.py` | 生成 | 是 | 是 | 建立 BRECQ 数据辅助子包最小导出 | 只导出校准 loader，避免整目录迁移数据资产 |
| `SCRN_BRECQ_app/scrn_brecq/data/calibration_loader.py` | `scrn_brecq/data/calibration_loader.py` | 复制并修改 | 是 | 是 | 迁移 BRECQ 校准数据加载辅助 | 默认校准数据目录改为 `data/full/...` 相对路径 |
| `SCRN_BRECQ_app/scrn_brecq/configs/default_quant_config.json` | `configs/default_quant_config.json` | 复制并修改 | 是 | 是 | 迁移默认 BRECQ 权重量化配置 | 默认 checkpoint、校准数据和 run root 改为相对路径 |
| `SCRN_BRECQ_app/scrn_brecq/configs/activation_quantization/ne009/w4a4-fixed.json` | `configs/activation_quantization/ne009/w4a4-fixed.json` | 复制并修改 | 是 | 是 | 迁移 NE009 W4A4 fixed realization 配置 | checkpoint、校准数据和 run root 改为相对路径；阶段 11B 后不作为论文原始 W4A4 主实验配置 |
| `SCRN_BRECQ_app/scrn_brecq/configs/activation_quantization/ne009/w4a8-fixed.json` | `configs/activation_quantization/ne009/w4a8-fixed.json` | 复制并修改 | 是 | 是 | 迁移 NE009 W4A8 fixed realization 配置 | checkpoint、校准数据和 run root 改为相对路径；阶段 11B 后不作为论文原始 W4A8 主实验配置 |
| `SCRN_BRECQ_app/scrn_brecq/configs/activation_quantization/ne009/ne006r-fixed.json` | `configs/activation_quantization/ne009/ne006r-fixed.json` | 复制并修改 | 是 | 是 | 迁移 NE006R all-A4 g4 baseline 配置 | checkpoint、校准数据和 run root 改为相对路径 |
| `SCRN_BRECQ_app/scrn_brecq/configs/activation_quantization/ne009/ne007a-fixed.json` | `configs/activation_quantization/ne009/ne007a-fixed.json` | 复制并修改 | 是 | 是 | 迁移 NE007A selector 配置 | checkpoint、校准数据和 run root 改为相对路径 |
| `SCRN_BRECQ_app/scrn_brecq/configs/activation_quantization/ne009/ne007b-fixed.json` | `configs/activation_quantization/ne009/ne007b-fixed.json` | 复制并修改 | 是 | 是 | 补齐 selector manifest 引用的 NE007B 配置闭包 | checkpoint、校准数据和 run root 改为相对路径 |
| `SCRN_BRECQ_app/scrn_brecq/configs/activation_quantization/ne009/ne007c-fixed.json` | `configs/activation_quantization/ne009/ne007c-fixed.json` | 复制并修改 | 是 | 是 | 迁移 NE007C selector 配置 | checkpoint、校准数据和 run root 改为相对路径 |
| `SCRN_BRECQ_app/scrn_brecq/configs/activation_quantization/ne009/ne007g-fixed.json` | `configs/activation_quantization/ne009/ne007g-fixed.json` | 复制并修改 | 是 | 是 | 迁移 NE007G selector 配置 | checkpoint、校准数据和 run root 改为相对路径 |
| `SCRN_BRECQ_app/scrn_brecq/configs/activation_quantization/ne009/ne007i-fixed.json` | `configs/activation_quantization/ne009/ne007i-fixed.json` | 复制并修改 | 是 | 是 | 迁移 NE007I selector 配置 | checkpoint、校准数据和 run root 改为相对路径 |
| `SCRN_BRECQ_app/scrn_brecq/configs/activation_quantization/ne009/budget-500.json` | `configs/activation_quantization/ne009/budget-500.json` | 复制并修改 | 是 | 是 | 迁移 budget-500 selector 配置 | checkpoint、校准数据和 run root 改为相对路径 |
| `SCRN_BRECQ_app/scrn_brecq/configs/activation_quantization/ne009/budget-640.json` | `configs/activation_quantization/ne009/budget-640.json` | 复制并修改 | 是 | 是 | 补齐 selector manifest 引用的 budget-640 配置闭包 | checkpoint、校准数据和 run root 改为相对路径 |
| `SCRN_BRECQ_app/scrn_brecq/configs/activation_quantization/ne009/budget-680.json` | `configs/activation_quantization/ne009/budget-680.json` | 复制并修改 | 是 | 是 | 补齐 selector manifest 引用的 budget-680 配置闭包 | checkpoint、校准数据和 run root 改为相对路径 |
| `SCRN_BRECQ_app/scrn_brecq/configs/activation_quantization/ne009/selector_manifest.json` | `configs/activation_quantization/ne009/selector_manifest.json` | 复制并修改 | 是 | 是 | 保留 NE009 selector realization provenance 和配置索引 | config path、source run path 和 output dir 改为相对路径 |
| `SCRN_BRECQ_app/scrn_brecq/configs/activation_quantization/` 中非 NE009 配置 | 未迁移 | 排除本批 | 否 | 待定 | 本批只保留论文主线和 selector manifest 闭包 | 如需补充历史消融，进入阶段 4B 先列清单 |
| `SCRN_BRECQ_app/scrn_brecq/runs/` | 未迁移 | 排除本批 | 否 | 待定 | 运行输出和 JSONL 不进入阶段 4A | 阶段 7 只筛选论文必要结果 |
| 新生成 | `docs/stage_reviews/STAGE_04_CLI_CONFIGS_BATCH1_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 4A 验收结论 | 说明主线 CLI/configs 已完成第一批，完整实验仍依赖后续资产 |
| 新生成 | `docs/MIGRATION_PLAN.md` | 修改 | 是 | 是 | 更新阶段 4 拆分和下一步 | 标记阶段 4A 已迁移范围，后续可继续 4B 或进入阶段 5 |
| 新生成 | `docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 登记阶段 4A 状态 | 阶段 4 标记为已完成第一批 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录阶段 4A 迁移过程 | 记录复制范围、路径适配、排除项和验证 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 4A 逐文件来源追踪 | 追加本轮源文件、目标文件和排除项 |
| 新生成 | `MANIFEST_GITHUB.md` | 修改 | 是 | 是 | 同步公开仓库清单 | 加入阶段 4A CLI、data helper 和配置 |
| 新生成 | `MANIFEST_FULL_BUNDLE.md` | 修改 | 是 | 是 | 同步完整包清单 | 说明 CLI/configs 随完整包保留，实际大文件待阶段 6/7 |
| `SCRN_BRECQ_app/scrn_brecq/tests/test_activation_precision.py` | `tests/test_brecq_activation_precision.py` | 复制并修改 | 是 | 是 | 迁移 activation bitwidth override 单元测试 | import 改为 `scrn_brecq...` |
| `SCRN_BRECQ_app/scrn_brecq/tests/test_activation_range.py` | `tests/test_brecq_activation_range.py` | 复制并修改 | 是 | 是 | 迁移 activation range、per-channel/group-wise 单元测试 | import 改为 `scrn_brecq...` |
| `SCRN_BRECQ_app/scrn_brecq/tests/test_activation_scale_constraints.py` | `tests/test_brecq_activation_scale_constraints.py` | 复制并修改 | 是 | 是 | 迁移 activation delta 正值约束测试 | import 改为 `scrn_brecq...` |
| `SCRN_BRECQ_app/scrn_brecq/tests/test_packed_export.py` | `tests/test_brecq_packed_export.py` | 复制并修改 | 是 | 是 | 迁移 packed export 和 uint4 packing 测试 | import 改为 `scrn_brecq...` |
| `SCRN_BRECQ_app/scrn_brecq/tests/test_packed_deployment.py` | `tests/test_brecq_packed_deployment.py` | 复制并修改 | 是 | 是 | 迁移 packed deployment restore 测试 | import 改为 `scrn_brecq...` |
| `SCRN_BRECQ_app/scrn_brecq/tests/test_evaluate_quantized_scrn_grid.py` | `tests/test_brecq_evaluate_quantized_scrn_grid.py` | 复制并修改 | 是 | 是 | 迁移量化网格评估指标聚合测试 | import 改为 `scrn_brecq...` |
| `SCRN_BRECQ_app/scrn_brecq/tests/test_evaluate_quantized_scrn_multi.py` | `tests/test_brecq_evaluate_quantized_scrn_multi.py` | 复制并修改 | 是 | 是 | 迁移量化多样本评估聚合和 device 选择测试 | import 改为 `scrn_brecq...` |
| `SCRN_BRECQ_app/scrn_brecq/tests/test_verify_quantized_scrn.py` | `tests/test_brecq_verify_quantized_scrn.py` | 复制并修改 | 是 | 是 | 迁移量化 checkpoint 验证入口轻量测试 | import 改为 `scrn_brecq...` |
| `SCRN_BRECQ_app/scrn_brecq/tests/test_estimate_deployment_memory.py` | `tests/test_brecq_estimate_deployment_memory.py` | 复制并修改 | 是 | 是 | 迁移 deployment memory estimate 公式测试 | import 改为 `scrn_brecq...` |
| `SCRN_BRECQ_app/scrn_brecq/tests/test_profile_quantized_scrn_memory.py` | `tests/test_brecq_profile_quantized_scrn_memory.py` | 复制并修改 | 是 | 是 | 迁移 memory profile 辅助逻辑测试 | import 和路径期望改为新仓库相对路径 |
| 源测试逻辑改写 | `tests/test_brecq_activation_only_config.py` | 生成 | 是 | 是 | 补齐新仓库 activation-only config 测试 | 用临时 checkpoint、eval 输入和 calibration dir 验证，不依赖完整包数据 |
| 源测试逻辑改写 | `tests/test_brecq_ne009_selector_manifest.py` | 生成 | 是 | 是 | 补齐 NE009 selector manifest/config 一致性测试 | 不重跑依赖历史 NE008H source run 的 materialization |
| `SCRN_BRECQ_app/scrn_repro/cli/smoke_check.py` | 未迁移 | 排除 | 否 | 否 | 用户明确不需要 smoke test | 阶段 5 继续排除 |
| `SCRN_BRECQ_app/scrn_brecq/cli/smoke_check.py` | 未迁移 | 排除 | 否 | 否 | 用户明确不需要 smoke test | 阶段 5 继续排除 |
| `SCRN_BRECQ_app/scrn_brecq/paper_artifacts/tests/` | 未迁移 | 排除本阶段 | 否 | 待定 | 对应图件脚本尚未迁移 | 阶段 8 再判断 |
| `SCRN_BRECQ_app/scrn_brecq/tests/test_stratified_scrn_datasets.py` | 未迁移 | 排除本阶段 | 否 | 待定 | 数据集生成源码和完整数据尚未迁移 | 阶段 6 再判断 |
| `SCRN_BRECQ_app/scrn_brecq/tests/test_paper_scrn_datasets.py` | 未迁移 | 排除本阶段 | 否 | 待定 | 数据集生成源码和完整数据尚未迁移 | 阶段 6 再判断 |
| `SCRN_BRECQ_app/scrn_brecq/tests/test_evaluate_packed_scrn.py` | 未迁移 | 排除本阶段 | 否 | 待定 | packed eval CLI 未进入阶段 4A | 若阶段 4B 迁移再补测 |
| `SCRN_BRECQ_app/scrn_brecq/tests/test_evaluate_packed_scrn_grid.py` | 未迁移 | 排除本阶段 | 否 | 待定 | packed eval grid CLI 未进入阶段 4A | 若阶段 4B 迁移再补测 |
| `SCRN_BRECQ_app/scrn_brecq/tests/test_materialize_ne008h_activation_selectors.py` | 未整文件迁移 | 改写 | 否 | 否 | 原测试会重跑依赖完整历史 source run 的流程 | 改由 `test_brecq_ne009_selector_manifest.py` 验证已迁移 manifest/config |
| `SCRN_BRECQ_app/scrn_brecq/tests/test_activation_only_quantize_scrn.py` | 未整文件迁移 | 改写 | 否 | 否 | 原测试大量引用未迁移旧 E006/E007 配置 | 改由 `test_brecq_activation_only_config.py` 覆盖新仓库 NE009 配置 |
| 新生成 | `docs/stage_reviews/STAGE_05_TESTS_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 5 验收结论 | 说明 77 个非冒烟测试通过，完整实验验证仍依赖后续资产 |
| 新生成 | `docs/MIGRATION_PLAN.md` | 修改 | 是 | 是 | 更新阶段 5 状态和下一步 | 下一步进入阶段 6 数据说明与完整包数据清单 |
| 新生成 | `docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 登记阶段 5 状态 | 阶段 5 标记为已完成 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录阶段 5 迁移过程 | 记录测试筛选、边界修正、排除项和验证 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 5 逐文件来源追踪 | 追加本轮测试文件和排除项 |
| 新生成 | `MANIFEST_GITHUB.md` | 修改 | 是 | 是 | 同步公开仓库清单 | 加入阶段 5 非冒烟测试 |
| 新生成 | `MANIFEST_FULL_BUNDLE.md` | 修改 | 是 | 是 | 同步完整包清单 | 说明测试随完整包保留，checkpoint verification 后续补充 |
| `SCRN_BRECQ_app/scrn_brecq/data/paper_scrn_datasets.py` | `scrn_brecq/data/paper_scrn_datasets.py` | 复制并修改 | 是 | 是 | 迁移 paper-style energy-filtered 数据生成主线源码 | import 改为 `scrn_repro...`，不复制真实数据 |
| `SCRN_BRECQ_app/scrn_brecq/data/per_patch_normalization.py` | `scrn_brecq/data/per_patch_normalization.py` | 复制 | 是 | 是 | 迁移 per-patch absmax 最终主线数据归一化源码 | 无包名路径依赖 |
| `SCRN_BRECQ_app/scrn_brecq/cli/prepare_scrn_paper_datasets.py` | `scrn_brecq/cli/prepare_scrn_paper_datasets.py` | 复制并修改 | 是 | 是 | 迁移从原始 SEG-Y 生成 paper-style energy-filtered 数据的入口 | import 改为 `scrn_brecq...`，默认 raw/intermediate 路径改为相对路径 |
| `SCRN_BRECQ_app/scrn_brecq/cli/prepare_per_patch_normalized_datasets.py` | `scrn_brecq/cli/prepare_per_patch_normalized_datasets.py` | 复制并修改 | 是 | 是 | 迁移从中间数据生成最终 per-patch absmax 数据的入口 | import 改为 `scrn_brecq...`，最终主线输出改为 `data/full/...` |
| 新生成 | `scrn_brecq/data/__init__.py` | 修改 | 是 | 是 | 补充数据子包公开导出 | 导出校准加载、paper-style 数据生成和 per-patch absmax 主线入口 |
| `SCRN_BRECQ_app/scrn_brecq/tests/test_paper_scrn_datasets.py` | `tests/test_paper_scrn_datasets.py` | 复制并修改 | 是 | 是 | 迁移 paper-style 数据生成轻量测试 | import 和临时目录改为新仓库路径 |
| `SCRN_BRECQ_app/scrn_brecq/tests/test_per_patch_normalization.py` | `tests/test_per_patch_normalization.py` | 复制并修改 | 是 | 是 | 迁移 per-patch absmax 归一化轻量测试 | import 和临时目录改为新仓库路径 |
| 新生成 | `data/README.md` | 修改 | 是 | 是 | 明确 GitHub 与完整包数据边界 | 记录最终主线数据集和相对路径生成命令 |
| 新生成 | `data/manifests/README.md` | 生成 | 是 | 是 | 说明数据清单目录用途 | 小型文档，不含大数据 |
| 新生成 | `data/manifests/DATA_PREPARATION.md` | 生成 | 是 | 是 | 记录从原始 SEG-Y 到最终数据集的生成流程 | 命令使用相对路径，校验和留到阶段 10 |
| 新生成 | `data/manifests/raw_segy_sources.csv` | 生成 | 是 | 是 | 记录完整包需要的五个原始 SEG-Y/SGY 文件 | 只记录项目相对审计来源和完整包目标路径 |
| 新生成 | `data/manifests/final_dataset_summary.csv` | 生成 | 是 | 是 | 记录最终主线 train/cali/test 数据集摘要 | 记录样本数、源配比、大小和完整包目标路径 |
| 新生成 | `docs/stage_reviews/STAGE_06_DATA_MANIFEST_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 6 验收结论 | 说明数据清单足够，但大文件尚未进入完整包 |
| 新生成 | `docs/MIGRATION_PLAN.md` | 修改 | 是 | 是 | 更新阶段 6 状态和下一步 | 下一步进入阶段 7 checkpoint 和结果参考 |
| 新生成 | `docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 登记阶段 6 状态 | 阶段 6 标记为已完成 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录阶段 6 迁移过程 | 记录只读审计、迁移源码、数据边界和验证 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 6 逐文件来源追踪 | 追加本轮源码、测试、文档、清单和排除项 |
| 新生成 | `MANIFEST_GITHUB.md` | 修改 | 是 | 是 | 同步公开仓库清单 | 加入阶段 6 轻量源码、测试和数据清单 |
| 新生成 | `MANIFEST_FULL_BUNDLE.md` | 修改 | 是 | 是 | 同步完整包清单 | 加入原始 SEG-Y、最终主线数据集和可选中间数据 |
| `Project/SCRN_quant/data/train/*.segy`、`*.sgy` | `data/raw_segy/` | 排除 GitHub，列入完整包 | 否 | 是 | 原始大数据不进入 GitHub | 阶段 10 实际复制后生成 SHA256 |
| `SCRN_BRECQ_app/scrn_repro/datasets/scrn_paper5_energy_filtered_perpatch_absmax_*` | `data/full/` | 排除 GitHub，列入完整包 | 否 | 是 | 最终主线 NumPy 数据集不进入 GitHub | 阶段 10 实际复制后验证样本数和 SHA256 |
| `SCRN_BRECQ_app/scrn_brecq/data/stratified_scrn_datasets.py` | 未迁移 | 排除本阶段 | 否 | 否 | 非最终主线数据路线 | 若后续确认需要历史数据路线再单独审查 |
| `SCRN_BRECQ_app/scrn_brecq/tests/test_stratified_scrn_datasets.py` | 未迁移 | 排除本阶段 | 否 | 否 | 对应源码未进入当前主线 | 不为历史路线增加测试 |
| 源仓库只读审计 | `docs/CHECKPOINT_RESULT_AUDIT.md` | 生成 | 是 | 是 | 记录阶段 7A checkpoint 和结果候选 | 不复制 `.pth`、`.jsonl`、`.npy` 或完整 run |
| 新生成 | `docs/stage_reviews/STAGE_07A_CHECKPOINT_RESULT_AUDIT_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 7A 验收结论 | 说明本阶段只完成候选审计，阶段 7B 才生成轻量结果摘要 |
| 新生成 | `docs/MIGRATION_PLAN.md` | 修改 | 是 | 是 | 更新阶段 7 状态和下一步 | 阶段 7 拆分为 7A 审计和 7B 轻量结果摘要 |
| 新生成 | `docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 登记阶段 7A 和 7B | 阶段 7A 标记为已完成，阶段 7B 未开始 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录阶段 7A 审计过程 | 记录只读范围、候选结论、排除项和验证 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 7A 新增和修改文件 | 追加本轮审计文档和清单更新记录 |
| 新生成 | `MANIFEST_GITHUB.md` | 修改 | 是 | 是 | 同步公开仓库清单 | 加入阶段 7A 审计文档，说明阶段 7B 轻量结果候选 |
| 新生成 | `MANIFEST_FULL_BUNDLE.md` | 修改 | 是 | 是 | 同步完整包清单 | 加入阶段 7A 确认的 checkpoint、JSONL、verification 和资源结果候选 |
| `SCRN_BRECQ_app/scrn_repro/runs/train/*/checkpoints/epoch_*.pth` | 未迁移 | 排除 | 否 | 否 | 重复 epoch checkpoint 不进入复现最小集 | FP32 主线以 `best.pth` 为候选 |
| `SCRN_BRECQ_app/scrn_brecq/runs/**/smoke*/` | 未迁移 | 排除 | 否 | 否 | 用户明确不迁移 smoke run | NE008/NE009 中含 `smoke` 的半程 run 继续排除 |
| `SCRN_BRECQ_app/scrn_brecq/runs/**/*.npy` | 未迁移 | 排除 | 否 | 否 | 单样本预测文件不支撑主表复现 | 图件阶段若需要可另行审计 |
| 源 metrics 只读提取 | `results_reference/metrics/main_metrics_summary.csv` | 生成 | 是 | 是 | 生成论文主表轻量指标摘要 | 不复制源 metrics JSONL 或 checkpoint |
| 源 metrics 只读提取 | `results_reference/metrics/main_metrics_summary.json` | 生成 | 是 | 是 | 生成论文主表结构化指标摘要 | 记录 paper_reported 与 source_run_measured 口径 |
| 源 metrics 只读提取 | `results_reference/metrics/ne009_selector_summary.csv` | 生成 | 是 | 是 | 生成 NE009 selector realization 摘要 | 包含理论 peak memory、SNR、SSIM 和完整包策略 |
| 源仓库只读审计 | `results_reference/summaries/result_source_map.md` | 生成 | 是 | 是 | 记录结果 metrics、JSONL 和完整包目标映射 | 完整 JSONL 留到阶段 10 |
| 源仓库只读审计 | `results_reference/summaries/checkpoint_source_map.md` | 生成 | 是 | 是 | 记录 checkpoint 源路径和完整包目标映射 | checkpoint 不进入 GitHub |
| 论文映射整理 | `results_reference/paper_tables/table_metric_mapping.csv` | 生成 | 是 | 是 | 记录论文表格到结果来源映射 | 表格结果可追踪到 source metrics 或 NE008 JSON |
| 新生成 | `results_reference/README.md` | 修改 | 是 | 是 | 更新参考结果目录说明 | 明确 GitHub 轻量结果和完整包专属区域 |
| 新生成 | `docs/stage_reviews/STAGE_07B_RESULTS_SUMMARY_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 7B 验收结论 | 说明轻量结果已完成，完整包大文件未复制 |
| 新生成 | `docs/MIGRATION_PLAN.md` | 修改 | 是 | 是 | 更新阶段 7 状态 | 阶段 7B 标记为已完成，阶段 8 可继续 |
| 新生成 | `docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 登记阶段 7B 状态 | 阶段 7B 标记为已完成 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录阶段 7B 过程 | 记录生成文件、验证和排除项 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 7B 文件 | 追加本轮轻量结果和文档记录 |
| 新生成 | `MANIFEST_GITHUB.md` | 修改 | 是 | 是 | 同步公开仓库清单 | 加入阶段 7B 轻量结果 |
| 新生成 | `MANIFEST_FULL_BUNDLE.md` | 修改 | 是 | 是 | 同步完整包清单 | 说明阶段 7B 轻量结果随完整包保留 |
| `SCRN_BRECQ_app/scrn_brecq/cli/visualize_quantized_scrn_grid.py` | `scrn_brecq/cli/visualize_quantized_scrn_grid.py` | 复制并修改 | 是 | 是 | 迁移图件脚本共享辅助入口 | import、默认数据、输出和本地示例路径改为相对路径 |
| `SCRN_BRECQ_app/scrn_brecq/paper_artifacts/experiments/ch4_2_exp01_w4a32_visual_recovery/` | `paper_artifacts/experiments/ch4_2_exp01_w4a32_visual_recovery/` | 复制并修改 | 是 | 是 | 迁移 W4A32 视觉恢复图件脚本和元信息 | 只复制脚本、README 和 `experiment_info.json`，不复制候选图 |
| `SCRN_BRECQ_app/scrn_brecq/paper_artifacts/experiments/ch4_3_exp01_w4a8_visual_recovery/` | `paper_artifacts/experiments/ch4_3_exp01_w4a8_visual_recovery/` | 复制并修改 | 是 | 是 | 迁移 W4A8/W4A4 激活量化图件统一脚本和 W4A8 元信息 | W4A4 复用该脚本，路径改为相对路径 |
| `SCRN_BRECQ_app/scrn_brecq/paper_artifacts/experiments/ch4_3_exp02_w4a4_visual_recovery/` | `paper_artifacts/experiments/ch4_3_exp02_w4a4_visual_recovery/` | 复制并修改 | 是 | 是 | 迁移 W4A4 图件元信息 | 无独立脚本，复用 W4A8/W4A4 激活图件脚本 |
| `SCRN_BRECQ_app/scrn_brecq/paper_artifacts/experiments/ch4_common_exp01_testset_clean_patch_atlas/` | `paper_artifacts/experiments/ch4_common_exp01_testset_clean_patch_atlas/` | 复制并修改 | 是 | 是 | 迁移测试集 clean patch atlas 脚本和元信息 | 默认数据路径改为 `data/full/...` |
| `SCRN_BRECQ_app/scrn_brecq/paper_artifacts/experiments/ch4_common_exp02_shot_window_visualization/` | `paper_artifacts/experiments/ch4_common_exp02_shot_window_visualization/` | 复制并修改 | 是 | 是 | 迁移 shot/window 可视化脚本和元信息 | 默认 SEG-Y 改为 `data/raw_segy/shots0001_0200.segy` |
| `SCRN_BRECQ_app/scrn_brecq/paper_artifacts/experiments/ch4_common_exp03_shots0001_full_shot_recovery/` | `paper_artifacts/experiments/ch4_common_exp03_shots0001_full_shot_recovery/` | 复制并修改 | 是 | 是 | 迁移整 shot 恢复图脚本和元信息 | 默认 SEG-Y、checkpoint 和输出路径改为相对路径 |
| `SCRN_BRECQ_app/scrn_brecq/paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/` | `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/` | 复制并修改 | 是 | 是 | 迁移指定 patch W4A32/W4A8/W4A4 对比图脚本和元信息 | 复用 W4A32 与激活图件脚本 |
| 新生成 | `paper_artifacts/FIGURE_SOURCE_MAP.md` | 生成 | 是 | 是 | 建立论文图件到脚本和完整包资产的映射 | 明确候选图和最终图件不进入 GitHub |
| 新生成 | `paper_artifacts/scripts/README.md` | 生成 | 是 | 是 | 记录图件脚本统一说明和帮助命令 | 不运行长时间图件生成 |
| 新生成 | `paper_artifacts/final_figures/FIGURE_MANIFEST.md` | 生成 | 是 | 是 | 记录最终图件完整包目标 | 阶段 10 复制或生成最终图件后补 SHA256 |
| 新生成 | `docs/stage_reviews/STAGE_08_PAPER_ARTIFACTS_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 8 验收结论 | 说明脚本已迁移，最终图件本体仍未迁入 |
| 新生成 | `paper_artifacts/README.md` | 修改 | 是 | 是 | 更新论文产物目录说明 | 增加图件来源映射和阶段 8 边界 |
| 新生成 | `.gitignore` | 修改 | 是 | 是 | 允许最终图件清单进入 Git | 继续忽略 `paper_artifacts/final_figures/` 中的图片本体 |
| 新生成 | `docs/MIGRATION_PLAN.md` | 修改 | 是 | 是 | 更新阶段 8 状态和下一步 | 下一步进入阶段 9 环境、README 和复现实验报告 |
| 新生成 | `docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 登记阶段 8 状态 | 阶段 8 标记为已完成 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录阶段 8 过程 | 记录只读检查、迁移内容、路径适配、排除项和验证 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 8 文件 | 追加本轮图件脚本、元信息和文档记录 |
| 新生成 | `MANIFEST_GITHUB.md` | 修改 | 是 | 是 | 同步公开仓库清单 | 加入阶段 8 图件脚本和来源映射 |
| 新生成 | `MANIFEST_FULL_BUNDLE.md` | 修改 | 是 | 是 | 同步完整包清单 | 说明最终图件、候选图和 SHA256 后续处理 |
| `SCRN_BRECQ_app/scrn_brecq/paper_artifacts/experiments/**/candidates/**/*.{png,pdf}` | 未迁移 | 排除 GitHub，待完整包确认 | 否 | 待定 | 候选图数量多且不宜公开整目录 | 阶段 10 只复制用户确认的最终图件 |
| `SCRN_BRECQ_app/scrn_brecq/paper_artifacts/experiments/**/candidates/**/manifest_v*.json` | 未迁移 | 排除 GitHub，待完整包确认 | 否 | 待定 | 候选 manifest 属于生成产物 | 阶段 10 如需追踪最终图来源再复制必要文件 |
| `SCRN_BRECQ_app/scrn_brecq/paper_artifacts/tests/` | 未迁移 | 排除本阶段 | 否 | 待定 | 依赖候选图和完整资产 | 若阶段 10 要验证最终图件，可单独审查 |
| 当前新仓库 import 审计 | `environment.yml` | 生成 | 是 | 是 | 建立精简 conda 环境文件 | 只包含当前仓库直接依赖，不导出完整 `quant` 环境 |
| 当前新仓库 import 审计 | `requirements.txt` | 生成 | 是 | 是 | 建立 pip 依赖摘要 | 只包含 `torch`、`numpy`、`matplotlib`、`scikit-image`、`segyio` |
| 当前新仓库 import 审计 | `docs/DEPENDENCY_AUDIT.md` | 生成 | 是 | 是 | 记录阶段 9A 依赖审计过程 | 明确纳入依赖、排除依赖和 PyTorch/CUDA 边界 |
| 新生成 | `docs/stage_reviews/STAGE_09A_ENVIRONMENT_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 9A 验收结论 | 说明环境文件已完成，README/报告仍待后续阶段 |
| 新生成 | `docs/MIGRATION_PLAN.md` | 修改 | 是 | 是 | 更新阶段 9A 状态和下一步 | 下一步进入阶段 9B README |
| 新生成 | `docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 登记阶段 9A 状态 | 阶段 9 标记为已完成第一批 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录阶段 9A 过程 | 记录依赖审计、排除项和验证 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 9A 文件 | 追加环境文件和文档记录 |
| 新生成 | `MANIFEST_GITHUB.md` | 修改 | 是 | 是 | 同步公开仓库清单 | 加入阶段 9A 精简环境依赖 |
| 新生成 | `MANIFEST_FULL_BUNDLE.md` | 修改 | 是 | 是 | 同步完整包清单 | 环境文件随完整包保留 |
| 已迁移文档和 CLI 帮助审计 | `README.md` | 修改 | 是 | 是 | 重写 GitHub 公开仓库入口 | 说明 GitHub/完整包边界、环境、数据、训练、量化、结果和图件命令 |
| 新生成 | `docs/stage_reviews/STAGE_09B_README_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 9B 验收结论 | 说明 README 已完成，复现实验报告仍待阶段 9C |
| 新生成 | `docs/MIGRATION_PLAN.md` | 修改 | 是 | 是 | 更新阶段 9B 状态和下一步 | 下一步进入阶段 9C 报告 |
| 新生成 | `docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 登记阶段 9B 状态 | 阶段 9 保持已完成第一批 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录阶段 9B 过程 | 记录 README 参考依据、边界和验证 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 9B 文件 | 追加 README 和阶段验收记录 |
| 新生成 | `MANIFEST_GITHUB.md` | 修改 | 是 | 是 | 同步公开仓库清单 | 加入阶段 9B README |
| 新生成 | `MANIFEST_FULL_BUNDLE.md` | 修改 | 是 | 是 | 同步完整包清单 | README 随完整包保留 |
| 已迁移轻量结果、数据清单和图件映射审计 | `docs/REPRODUCTION_REPORT.md` | 生成 | 是 | 是 | 生成 GitHub 精简复现实验报告 | 说明公开仓库边界、轻量指标、数据生成命令、训练/量化/评估命令和完整包依赖 |
| 已迁移轻量结果、数据清单和完整包候选审计 | `docs/REPRODUCTION_FULL_REPORT.md` | 生成 | 是 | 是 | 生成完整离线包复现实验报告 | 纯文本报告，列出完整包数据、checkpoint、完整 JSONL、verification、图件和 SHA256 待办 |
| 新生成 | `docs/stage_reviews/STAGE_09C_REPRODUCTION_REPORTS_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 9C 验收结论 | 说明报告层面已完成，完整包资产复制和校验仍留到阶段 10 |
| 新生成 | `README.md` | 修改 | 是 | 是 | 增加阶段 9C 报告入口 | 指向 GitHub 精简报告和完整包报告 |
| 新生成 | `docs/MIGRATION_PLAN.md` | 修改 | 是 | 是 | 更新阶段 9C 状态和下一步 | 下一步进入阶段 10 |
| 新生成 | `docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 登记阶段 9C 状态 | 阶段 9 标记为已完成 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录阶段 9C 过程 | 记录报告生成、边界和验证 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 9C 文件 | 追加本轮报告和文档记录 |
| 新生成 | `MANIFEST_GITHUB.md` | 修改 | 是 | 是 | 同步公开仓库清单 | 加入阶段 9C 复现实验报告 |
| 新生成 | `MANIFEST_FULL_BUNDLE.md` | 修改 | 是 | 是 | 同步完整包清单 | 报告随完整包保留 |
| 已迁移完整包候选清单审计 | `docs/FULL_BUNDLE_ASSET_PLAN.md` | 生成 | 是 | 是 | 生成完整包资产确认计划 | 复制大文件前确认数据、checkpoint、JSONL、verification、资源分析和图件的必选/可选/排除边界 |
| 新生成 | `docs/stage_reviews/STAGE_10A_FULL_BUNDLE_ASSET_PLAN_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 10A 验收结论 | 说明本阶段只做清单，不复制大文件 |
| 新生成 | `docs/MIGRATION_PLAN.md` | 修改 | 是 | 是 | 更新阶段 10A 状态和下一步 | 下一步进入阶段 10B 数据复制前确认 |
| 新生成 | `docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 登记阶段 10A 状态 | 阶段 10 标记为已完成第一批 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录阶段 10A 过程 | 记录只读检查、生成文件、边界和结论 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 10A 文件 | 追加本轮清单和文档记录 |
| 新生成 | `MANIFEST_GITHUB.md` | 修改 | 是 | 是 | 同步公开仓库清单 | 加入阶段 10A 完整包资产确认计划 |
| 新生成 | `MANIFEST_FULL_BUNDLE.md` | 修改 | 是 | 是 | 同步完整包清单 | 指向阶段 10A 复制前基准清单 |
| `Project/SCRN_quant/data/train/1997_2.5D_shots.segy` | `bundles/scrn_brecq_repro_full/data/raw_segy/1997_2.5D_shots.segy` | 复制 | 否 | 是 | 完整包原始 SEG-Y 必选数据 | 文件大小 175046160，Git 忽略 |
| `Project/SCRN_quant/data/train/7m_shots_0201_0329.segy` | `bundles/scrn_brecq_repro_full/data/raw_segy/7m_shots_0201_0329.segy` | 复制 | 否 | 是 | 完整包原始 SEG-Y 必选数据 | 文件大小 947884560，Git 忽略 |
| `Project/SCRN_quant/data/train/Anisotropic_FD_Model_Shots_part1.sgy` | `bundles/scrn_brecq_repro_full/data/raw_segy/Anisotropic_FD_Model_Shots_part1.sgy` | 复制 | 否 | 是 | 完整包原始 SGY 必选数据 | 文件大小 1937603600，Git 忽略 |
| `Project/SCRN_quant/data/train/Kerry3D.segy` | `bundles/scrn_brecq_repro_full/data/raw_segy/Kerry3D.segy` | 复制 | 否 | 是 | 完整包原始 SEG-Y 必选数据 | 文件大小 1107042960，Git 忽略 |
| `Project/SCRN_quant/data/train/shots0001_0200.segy` | `bundles/scrn_brecq_repro_full/data/raw_segy/shots0001_0200.segy` | 复制 | 否 | 是 | 完整包原始 SEG-Y 必选数据 | 文件大小 1980212400，Git 忽略 |
| `SCRN_BRECQ_app/scrn_repro/datasets/scrn_paper5_energy_filtered_perpatch_absmax_train_10750/` | `bundles/scrn_brecq_repro_full/data/full/scrn_paper5_energy_filtered_perpatch_absmax_train_10750/` | 复制 | 否 | 是 | 完整包最终训练数据集 | `.npy` 数量 10750，Git 忽略 |
| `SCRN_BRECQ_app/scrn_repro/datasets/scrn_paper5_energy_filtered_perpatch_absmax_cali_1024_stratified/` | `bundles/scrn_brecq_repro_full/data/full/scrn_paper5_energy_filtered_perpatch_absmax_cali_1024_stratified/` | 复制 | 否 | 是 | 完整包最终校准数据集 | `.npy` 数量 1024，Git 忽略 |
| `SCRN_BRECQ_app/scrn_repro/datasets/scrn_paper5_energy_filtered_perpatch_absmax_test_478/` | `bundles/scrn_brecq_repro_full/data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478/` | 复制 | 否 | 是 | 完整包最终测试数据集 | `.npy` 数量 478，Git 忽略 |
| 新生成 | `docs/stage_reviews/STAGE_10B_DATA_ASSETS_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 10B 数据资产复制验收 | 说明复制范围、验证结果和未复制内容 |
| 新生成 | `docs/FULL_BUNDLE_ASSET_PLAN.md` | 修改 | 是 | 是 | 更新阶段 10B 数据复制状态 | 标记必选数据已进入完整包目录 |
| 新生成 | `docs/MIGRATION_PLAN.md` | 修改 | 是 | 是 | 更新阶段 10B 状态和下一步 | 下一步进入阶段 10C |
| 新生成 | `docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 登记阶段 10B 状态 | 阶段 10 标记为已完成第二批 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录阶段 10B 过程 | 记录复制命令效果、验证和边界 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 10B 数据和文档 | 追加复制资产和文档记录 |
| 新生成 | `MANIFEST_GITHUB.md` | 修改 | 是 | 是 | 同步公开仓库清单 | 加入阶段 10B 验收文档 |
| 新生成 | `MANIFEST_FULL_BUNDLE.md` | 修改 | 是 | 是 | 同步完整包清单 | 记录数据资产已复制到完整包目录 |
| `SCRN_BRECQ_app/scrn_repro/runs/train/20260508_194718_paper5_energy_filtered_perpatch_absmax_10750_ddp3_seed20260425_nodecay_lr1e-3/checkpoints/best.pth` | `bundles/scrn_brecq_repro_full/checkpoints/fp32/paper5/best.pth` | 复制 | 否 | 是 | 完整包 FP32 主线 checkpoint | Git 忽略，SHA256 留到阶段 10E |
| `SCRN_BRECQ_app/scrn_brecq/runs/quant/20260509_182611_normalized_w4a32_1024cali_w20000_dist4_bsz32_global128/checkpoints/quantized_scrn_brecq_pre_recon.pth` | `bundles/scrn_brecq_repro_full/checkpoints/quantized/w4a32/pre_recon.pth` | 复制 | 否 | 是 | 完整包 W4A32 pre-recon checkpoint | Git 忽略，SHA256 留到阶段 10E |
| `SCRN_BRECQ_app/scrn_brecq/runs/quant/20260509_182611_normalized_w4a32_1024cali_w20000_dist4_bsz32_global128/checkpoints/quantized_scrn_brecq.pth` | `bundles/scrn_brecq_repro_full/checkpoints/quantized/w4a32/final.pth` | 复制 | 否 | 是 | 完整包 W4A32 final checkpoint | Git 忽略，SHA256 留到阶段 10E |
| `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/{w4a4-fixed,w4a8-fixed,ne007a-fixed,ne006r-fixed,budget-500}/checkpoints/` | `bundles/scrn_brecq_repro_full/checkpoints/quantized/ne009/<object_id>/` | 复制 | 否 | 是 | 完整包 NE009 主线 checkpoint | 每个对象只复制 pre-act-recon 与 final 两个 `.pth` |
| `SCRN_BRECQ_app/scrn_repro/runs/test_multi/20260508_212429_fp32_nodecay_matching_normalized_grid478_seed20260507/{metrics.json,per_sample_metrics.jsonl}` | `bundles/scrn_brecq_repro_full/results_reference/full_jsonl/fp32/` | 复制 | 否 | 是 | 完整包 FP32 固定网格完整结果 | Git 忽略，SHA256 留到阶段 10E |
| `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/E009_normalized_w4a32_dist4_global128_probe/eval/20260509_202444_normalized_w4a32_dist4_bsz32_global128_grid478_seed20260507/{metrics.json,per_sample_metrics.jsonl}` | `bundles/scrn_brecq_repro_full/results_reference/full_jsonl/w4a32/` | 复制 | 否 | 是 | 完整包 W4A32 固定网格完整结果 | Git 忽略，SHA256 留到阶段 10E |
| `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/eval/<required_object>/{metrics.json,per_sample_metrics.jsonl}` | `bundles/scrn_brecq_repro_full/results_reference/full_jsonl/ne009/<object_id>/` | 复制 | 否 | 是 | 完整包 NE009 主线完整结果 | 覆盖 w4a4-fixed、w4a8-fixed、ne007a-fixed、ne006r-fixed、budget-500 |
| `SCRN_BRECQ_app/scrn_brecq/runs/quant/20260509_182611_normalized_w4a32_1024cali_w20000_dist4_bsz32_global128/summary.md` | `bundles/scrn_brecq_repro_full/results_reference/full_jsonl/w4a32/summary.md` | 复制 | 否 | 是 | 完整包 W4A32 量化摘要 | Git 忽略 |
| `SCRN_BRECQ_app/scrn_brecq/runs/quant/20260509_182611_normalized_w4a32_1024cali_w20000_dist4_bsz32_global128/metrics.json` | `bundles/scrn_brecq_repro_full/results_reference/full_jsonl/w4a32/quant_metrics.json` | 复制并重命名 | 否 | 是 | 完整包 W4A32 资源统计 | 与 eval metrics 区分命名 |
| `SCRN_BRECQ_app/scrn_brecq/runs/quant/20260509_182611_normalized_w4a32_1024cali_w20000_dist4_bsz32_global128/verification.json` | `bundles/scrn_brecq_repro_full/results_reference/verification/w4a32/verification.json` | 复制 | 否 | 是 | 完整包 W4A32 checkpoint verification | Git 忽略，SHA256 留到阶段 10E |
| `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE009_selector_realization_quality_eval/quant/<required_object>/verification_final.json` | `bundles/scrn_brecq_repro_full/results_reference/verification/ne009/<object_id>/verification_final.json` | 复制 | 否 | 是 | 完整包 NE009 checkpoint verification | 覆盖五个主线对象 |
| `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE008_memory_profiling/deployment_estimates/20260518_004624_ne008h_existing_ne007_all_candidate_deployment_estimate/{model_deployment_estimates.json,bitwidth_inventory.json}` | `bundles/scrn_brecq_repro_full/results_reference/resource_analysis/ne008/` | 复制 | 否 | 是 | 完整包 NE008 理论 packed memory 来源 | Git 忽略 |
| `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE008_memory_profiling/multi_baseline_a8_search/20260518_132947_ne008h_2_budget_sweep_protocol_v1_budget_fill_final/combined_policy_summary.json` | `bundles/scrn_brecq_repro_full/results_reference/resource_analysis/ne008/combined_policy_summary.json` | 复制 | 否 | 是 | 完整包 NE008 budget search 来源 | Git 忽略 |
| `w4a32-weight`、`budget-640`、`budget-680`、`ne007g-fixed`、`ne007i-fixed`、`ne007c-fixed`、`ne007b-fixed` | 未迁移 | 排除本阶段 | 否 | 否 | 不属于阶段 10C 确认的完整包必选资产 | 如后续论文补充材料需要，再单独确认 |
| 新生成 | `docs/stage_reviews/STAGE_10C_CHECKPOINT_RESULTS_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 10C 模型与结果资产复制验收 | 说明复制范围、验证结果和未复制内容 |
| 新生成 | `docs/FULL_BUNDLE_ASSET_PLAN.md` | 修改 | 是 | 是 | 更新阶段 10C 复制状态 | 标记模型、结果、verification 和资源分析必选项已复制 |
| 新生成 | `docs/MIGRATION_PLAN.md` | 修改 | 是 | 是 | 更新阶段 10C 状态和下一步 | 下一步进入阶段 10D |
| 新生成 | `docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 登记阶段 10C 状态 | 阶段 10 标记为已完成第三批 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录阶段 10C 过程 | 记录复制内容、验证和边界 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 10C 资产和文档 | 追加复制资产和文档记录 |
| 新生成 | `MANIFEST_GITHUB.md` | 修改 | 是 | 是 | 同步公开仓库清单 | 加入阶段 10C 验收文档 |
| 新生成 | `MANIFEST_FULL_BUNDLE.md` | 修改 | 是 | 是 | 同步完整包清单 | 记录模型与结果资产已复制到完整包目录 |
| `paper/figures/fp32_example.png` | `bundles/scrn_brecq_repro_full/paper_artifacts/final_figures/fp32_example.png` | 复制 | 否 | 是 | 完整包 FP32 最终实验图件 | 文件大小 276613，Git 忽略，SHA256 留到阶段 10E |
| `paper/figures/w4a32_visual_results.png` | `bundles/scrn_brecq_repro_full/paper_artifacts/final_figures/w4a32_visual_results.png` | 复制 | 否 | 是 | 完整包 W4A32 最终实验图件 | 文件大小 775876，Git 忽略，SHA256 留到阶段 10E |
| `paper/figures/w4a8_visual_results.png` | `bundles/scrn_brecq_repro_full/paper_artifacts/final_figures/w4a8_visual_results.png` | 复制 | 否 | 是 | 完整包 W4A8 最终实验图件 | 文件大小 787456，Git 忽略，SHA256 留到阶段 10E |
| `paper/figures/w4a4_visual_results.png` | `bundles/scrn_brecq_repro_full/paper_artifacts/final_figures/w4a4_visual_results.png` | 复制 | 否 | 是 | 完整包 W4A4 最终实验图件 | 文件大小 891363，Git 忽略，SHA256 留到阶段 10E |
| `paper/figures/scrn_network_structure.png` | 未迁移 | 排除本阶段 | 否 | 否 | 用户已明确模型结构图不用管 | 不进入完整包图件目标 |
| `paper/figures/empty-resolution.pdf` | 未迁移 | 排除本阶段 | 否 | 否 | 未在 `paper/main.tex` 中发现明确引用 | 不进入完整包图件目标 |
| `SCRN_BRECQ_app/scrn_brecq/paper_artifacts/experiments/**/candidates/` | 未迁移 | 排除本阶段 | 否 | 否 | 候选图不整目录复制 | 若后续需要候选来源，再单独确认 |
| 新生成 | `docs/stage_reviews/STAGE_10D_FINAL_FIGURES_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 10D 最终图件复制验收 | 说明复制范围、验证结果和未复制内容 |
| 新生成 | `paper_artifacts/final_figures/FIGURE_MANIFEST.md` | 修改 | 是 | 是 | 更新最终图件完整包状态 | 标记四张最终实验图已复制到完整包 |
| 新生成 | `paper_artifacts/FIGURE_SOURCE_MAP.md` | 修改 | 是 | 是 | 更新图件来源映射状态 | 说明阶段 10D 已复制四张最终实验图 |
| 新生成 | `docs/FULL_BUNDLE_ASSET_PLAN.md` | 修改 | 是 | 是 | 更新阶段 10D 图件复制状态 | 标记最终实验图件已复制 |
| 新生成 | `docs/MIGRATION_PLAN.md` | 修改 | 是 | 是 | 更新阶段 10D 状态和下一步 | 下一步进入阶段 10E |
| 新生成 | `docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 登记阶段 10D 状态 | 阶段 10 标记为已完成第四批 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录阶段 10D 过程 | 记录图件复制、验证和边界 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 10D 图件和文档 | 追加复制资产和文档记录 |
| 新生成 | `MANIFEST_GITHUB.md` | 修改 | 是 | 是 | 同步公开仓库清单 | 加入阶段 10D 验收文档和图件 manifest 更新 |
| 新生成 | `MANIFEST_FULL_BUNDLE.md` | 修改 | 是 | 是 | 同步完整包清单 | 记录最终实验图件已复制到完整包目录 |
| 新生成 | `bundles/scrn_brecq_repro_full/SHA256SUMS.txt` | 生成 | 否 | 是 | 完整包 SHA256 校验清单 | 12305 个条目，Git 忽略，`sha256sum -c` 全部通过 |
| 新生成 | `docs/stage_reviews/STAGE_10E_FULL_BUNDLE_VERIFICATION_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 10E SHA256 与一致性验证 | 说明校验范围、数量复核和边界检查 |
| 新生成 | `docs/FULL_BUNDLE_ASSET_PLAN.md` | 修改 | 是 | 是 | 更新阶段 10E SHA256 状态 | 标记完整包校验清单已生成并通过 |
| 新生成 | `docs/REPRODUCTION_REPORT.md` | 修改 | 是 | 是 | 更新 GitHub 精简报告阶段 10 状态 | 说明完整包资产复制和 SHA256 已完成 |
| 新生成 | `docs/REPRODUCTION_FULL_REPORT.md` | 修改 | 是 | 是 | 更新完整包复现实验报告状态 | 说明完整包资产和 SHA256 已完成，剩余打包和发布检查 |
| 新生成 | `docs/MIGRATION_PLAN.md` | 修改 | 是 | 是 | 更新阶段 10E 状态和下一步 | 下一步进入阶段 10F |
| 新生成 | `docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 登记阶段 10E 状态 | 阶段 10 标记为已完成第五批 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录阶段 10E 过程 | 记录 SHA256 生成、完整校验和边界 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 10E 校验清单和文档 | 追加生成资产和文档记录 |
| 新生成 | `MANIFEST_GITHUB.md` | 修改 | 是 | 是 | 同步公开仓库清单 | 加入阶段 10E 验收文档 |
| 新生成 | `MANIFEST_FULL_BUNDLE.md` | 修改 | 是 | 是 | 同步完整包清单 | 记录 SHA256 已生成并通过验证 |
| 新生成 | `paper_artifacts/FIGURE_SOURCE_MAP.md` | 修改 | 是 | 是 | 更新图件来源映射 SHA256 状态 | 说明阶段 10E 已生成并验证校验清单 |
| 新生成 | `paper_artifacts/final_figures/FIGURE_MANIFEST.md` | 修改 | 是 | 是 | 更新最终图件校验状态 | 说明最终图件随完整包 SHA256 记录 |
| 新生成 | `docs/repro_audit/REPRO_AUDIT_PLAN.md` | 生成 | 是 | 是 | 记录阶段 11 复现审计、试运行与仓库改进计划 | 本轮只生成计划，不执行审计或复现实跑 |
| 新生成 | `MANIFEST_GITHUB.md` | 修改 | 是 | 是 | 同步公开仓库清单 | 加入阶段 11 计划文档 |
| 新生成 | `MANIFEST_FULL_BUNDLE.md` | 修改 | 是 | 是 | 同步完整包清单 | 说明阶段 11 计划文档随完整包保留 |
| 新生成 | `docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 登记阶段 11 计划状态 | 标记为计划已生成，正式审计尚未开始 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录阶段 11 计划生成过程 | 说明新增计划、边界和下一步 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 11 计划文档 | 追加本轮计划文档和日志记录 |
| 新生成 | `docs/repro_audit/REPO_BOUNDARY_AUDIT.md` | 生成 | 是 | 是 | 记录阶段 11A 公开仓库边界审计 | 未发现 P0/P1 边界问题，记录 ignored 缓存和 smoke 字样待确认项 |
| 新生成 | `docs/stage_reviews/STAGE_11A_REPO_BOUNDARY_AUDIT_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 11A 验收结论 | 说明公开仓库边界审计通过，后续进入论文结果口径和模型资产审计 |
| 新生成 | `MANIFEST_GITHUB.md` | 修改 | 是 | 是 | 同步公开仓库清单 | 加入阶段 11A 审计报告和验收记录 |
| 新生成 | `MANIFEST_FULL_BUNDLE.md` | 修改 | 是 | 是 | 同步完整包清单 | 说明阶段 11A 审计报告随完整包保留 |
| 新生成 | `docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 登记阶段 11A 状态 | 阶段 11 标记为已完成第一批 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录阶段 11A 审计过程 | 记录扫描范围、验证结果、边界和结论 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 11A 文档和清单更新 | 追加本轮审计文档和同步清单 |
| `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE000_0_normalized_w4a8_activation_reconstruction/quant/20260509_213701_normalized_w4a8_tensor_a5000_1024cali_single_gpu1/checkpoints/` | `bundles/scrn_brecq_repro_full/checkpoints/quantized/activation_baseline/w4a8-original/` | 复制并重命名 | 否 | 是 | 完整包论文原始 W4A8 checkpoint | 复制 input、pre-act-recon、final checkpoint 与 quant config/metrics/summary；Git 忽略 |
| `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE000_2_normalized_w4a4_activation_reconstruction_probe/quant/20260509_232313_normalized_w4a4_tensor_a5000_1024cali_single_gpu1/checkpoints/` | `bundles/scrn_brecq_repro_full/checkpoints/quantized/activation_baseline/w4a4-original/` | 复制并重命名 | 否 | 是 | 完整包论文原始 W4A4 checkpoint | 复制 input、pre-act-recon、final checkpoint 与 quant config/metrics/summary；Git 忽略 |
| `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE000_0_normalized_w4a8_activation_reconstruction/eval/20260509_221644_normalized_w4a8_tensor_a5000_grid478_seed20260507/` | `bundles/scrn_brecq_repro_full/results_reference/full_jsonl/activation_baseline/w4a8-original/` | 复制 | 否 | 是 | 完整包论文原始 W4A8 完整结果 | 复制 metrics、per_sample_metrics、summary 和 eval config；Git 忽略 |
| `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE000_2_normalized_w4a4_activation_reconstruction_probe/eval/20260509_234948_normalized_w4a4_tensor_a5000_grid478_seed20260507/` | `bundles/scrn_brecq_repro_full/results_reference/full_jsonl/activation_baseline/w4a4-original/` | 复制 | 否 | 是 | 完整包论文原始 W4A4 完整结果 | 复制 metrics、per_sample_metrics、summary 和 eval config；Git 忽略 |
| `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE000_0_normalized_w4a8_activation_reconstruction/quant/20260509_213701_normalized_w4a8_tensor_a5000_1024cali_single_gpu1/verification_*.json` | `bundles/scrn_brecq_repro_full/results_reference/verification/activation_baseline/w4a8-original/` | 复制 | 否 | 是 | 完整包论文原始 W4A8 checkpoint verification | 复制 pre-act-recon 与 final verification；Git 忽略 |
| `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE000_2_normalized_w4a4_activation_reconstruction_probe/quant/20260509_232313_normalized_w4a4_tensor_a5000_1024cali_single_gpu1/verification_*.json` | `bundles/scrn_brecq_repro_full/results_reference/verification/activation_baseline/w4a4-original/` | 复制 | 否 | 是 | 完整包论文原始 W4A4 checkpoint verification | 复制 pre-act-recon 与 final verification；Git 忽略 |
| 新生成 | `configs/activation_quantization/baseline/w4a8-original.json` | 生成 | 是 | 是 | 公开论文原始 W4A8 复现配置 | 使用相对路径，checkpoint 目标指向完整包 activation_baseline |
| 新生成 | `configs/activation_quantization/baseline/w4a4-original.json` | 生成 | 是 | 是 | 公开论文原始 W4A4 复现配置 | 使用相对路径，checkpoint 目标指向完整包 activation_baseline |
| 新生成 | `docs/repro_audit/PAPER_ACTIVATION_RESULT_ALIGNMENT.md` | 生成 | 是 | 是 | 记录阶段 11B 论文激活量化结果口径修正 | 明确 original 与 fixed 的区别、源结果和完整包目标 |
| 新生成 | `docs/stage_reviews/STAGE_11B_PAPER_ACTIVATION_RESULT_ALIGNMENT_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 11B 验收结论 | 说明本阶段是口径和资产纠偏，不是完整复现实跑 |
| 新生成 | `results_reference/metrics/main_metrics_summary.*` | 修改 | 是 | 是 | 将论文 W4A8/W4A4 主表切换到 original | W4A8/W4A4 fixed 保留为 NE009 selector 摘要 |
| 新生成 | `results_reference/summaries/result_source_map.md` | 修改 | 是 | 是 | 更新结果来源映射 | 主表 W4A8/W4A4 指向 activation_baseline |
| 新生成 | `results_reference/summaries/checkpoint_source_map.md` | 修改 | 是 | 是 | 更新 checkpoint 来源映射 | 增加 original checkpoint 源和完整包目标 |
| 新生成 | `results_reference/paper_tables/table_metric_mapping.csv` | 修改 | 是 | 是 | 更新论文表格来源映射 | W4A8/W4A4 表格指向 original |
| 新生成 | `paper_artifacts/FIGURE_SOURCE_MAP.md` | 修改 | 是 | 是 | 更新图件来源映射 | W4A8/W4A4 图件指向 original checkpoint 与 JSONL |
| 新生成 | `paper_artifacts/experiments/ch4_3_exp01_w4a8_visual_recovery/experiment_info.json` | 修改 | 是 | 是 | 更新 W4A8 图件实验来源 | source artifacts 指向 activation_baseline/w4a8-original |
| 新生成 | `paper_artifacts/experiments/ch4_3_exp02_w4a4_visual_recovery/experiment_info.json` | 修改 | 是 | 是 | 更新 W4A4 图件实验来源 | source artifacts 指向 activation_baseline/w4a4-original |
| 新生成 | `README.md` | 修改 | 是 | 是 | 同步论文 W4A8/W4A4 主实验命令和指标 | baseline original config 替代 NE009 fixed config |
| 新生成 | `docs/REPRODUCTION_REPORT.md` | 修改 | 是 | 是 | 同步 GitHub 精简复现实验报告 | 区分 original 主实验和 fixed realization |
| 新生成 | `docs/REPRODUCTION_FULL_REPORT.md` | 修改 | 是 | 是 | 同步完整包复现实验报告 | 增加 activation_baseline checkpoint/result 资产 |
| 新生成 | `docs/FULL_BUNDLE_ASSET_PLAN.md` | 修改 | 是 | 是 | 同步完整包资产计划 | 增加 original checkpoint、JSONL 和 verification |
| 新生成 | `docs/repro_audit/REPRO_AUDIT_PLAN.md` | 修改 | 是 | 是 | 插入阶段 11B 口径修正 | 完整包审计顺延为 11C |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录阶段 11B 过程 | 记录源结果、复制目标、边界和结论 |
| 新生成 | `bundles/scrn_brecq_repro_full/SHA256SUMS.txt` | 重新生成 | 否 | 是 | 阶段 11B 新增完整包资产后的校验清单 | 12329 个条目，Git 忽略，`sha256sum -c` 全部通过 |
| 用户确认的论文模型路径总结 | `docs/repro_audit/PAPER_MODEL_ASSET_ALIGNMENT_AUDIT.md` | 生成 | 是 | 是 | 记录阶段 11C 论文模型资产补齐审计 | 只读核对源 checkpoint、eval、verification 和 packed 目录，不复制大文件 |
| 新生成 | `docs/stage_reviews/STAGE_11C_PAPER_MODEL_ASSET_ALIGNMENT_AUDIT_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 11C 验收结论 | 说明当前完整包仍需确认 W4A32 单卡来源、原始 NE006r、原始 NE007a/b/c 和 packed 资产 |
| 新生成 | `docs/repro_audit/REPRO_AUDIT_PLAN.md` | 修改 | 是 | 是 | 插入阶段 11C 模型资产补齐审计 | 原完整包审计顺延为阶段 11D，后续编号同步顺延 |
| 新生成 | `docs/stage_reviews/STAGE_11B_PAPER_ACTIVATION_RESULT_ALIGNMENT_REVIEW.md` | 修改 | 是 | 是 | 修正阶段 11B 后续说明 | 说明 11C 先做论文模型资产补齐审计，完整包审计顺延到 11D |
| 新生成 | `docs/FULL_BUNDLE_ASSET_PLAN.md` | 修改 | 是 | 是 | 增加阶段 11C 后续修订提示 | 保留阶段 10C 历史决策，同时说明最终模型资产清单需等 11C 取舍确认 |
| 新生成 | `docs/CHECKPOINT_RESULT_AUDIT.md` | 修改 | 是 | 是 | 增加阶段 11C 后续修订提示 | 说明新的模型资产缺口审计以 `PAPER_MODEL_ASSET_ALIGNMENT_AUDIT.md` 为准 |
| 新生成 | `docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 登记阶段 11C 状态 | 阶段 11 标记为已完成第三批 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录阶段 11C 过程 | 记录只读核对、发现缺口、边界和下一步 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 11C 文档和清单更新 | 本阶段不记录任何新增大文件复制 |
| 新生成 | `MANIFEST_GITHUB.md` | 修改 | 是 | 是 | 同步公开仓库清单 | 加入阶段 11C 审计文档和验收记录 |
| 新生成 | `MANIFEST_FULL_BUNDLE.md` | 修改 | 是 | 是 | 同步完整包清单 | 说明阶段 11C 为轻量审计，未改变完整包大文件和 SHA256 |
| `SCRN_BRECQ_app/scrn_brecq/runs/quant/20260509_144941_normalized_w4a32_1024cali_w20000_single_gpu1/checkpoints/` | `bundles/scrn_brecq_repro_full/checkpoints/quantized/w4a32-single/` | 复制并重命名 | 否 | 是 | 完整包 W4A32 单卡主来源 checkpoint | 复制 pre、weight、final checkpoint 与 quant config/metrics/summary；Git 忽略 |
| `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/E007_normalized_w4a32_baseline/eval/20260509_153415_normalized_w4a32_single_gpu1_grid478_seed20260507/` | `bundles/scrn_brecq_repro_full/results_reference/full_jsonl/w4a32-single/` | 复制 | 否 | 是 | 完整包 W4A32 单卡完整结果 | 复制 metrics、per_sample_metrics、summary 和 eval config；Git 忽略 |
| `SCRN_BRECQ_app/scrn_brecq/runs/quant/20260509_144941_normalized_w4a32_1024cali_w20000_single_gpu1/verification.json` | `bundles/scrn_brecq_repro_full/results_reference/verification/w4a32-single/verification.json` | 复制 | 否 | 是 | 完整包 W4A32 单卡 checkpoint verification | Git 忽略 |
| `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE006_w4a4_activation_granularity/quant/20260512_194621_ne006r_w4a4_g4_stage145_conv2d_a5000_1024cali_gpu1_rerun2/` | `bundles/scrn_brecq_repro_full/checkpoints/quantized/activation_granularity/ne006r-rerun2/` | 复制并重命名 | 否 | 是 | 完整包原始 NE006r checkpoint | 复制 pre、final checkpoint 与 quant config/metrics/summary；Git 忽略 |
| `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE006_w4a4_activation_granularity/eval/20260512_202217_ne006r_w4a4_g4_stage145_conv2d_grid478_seed20260507/` | `bundles/scrn_brecq_repro_full/results_reference/full_jsonl/activation_granularity/ne006r-rerun2/` | 复制 | 否 | 是 | 完整包原始 NE006r 完整结果 | 复制 metrics、per_sample_metrics、summary 和 eval config；Git 忽略 |
| `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE006_w4a4_activation_granularity/quant/20260512_194621_ne006r_w4a4_g4_stage145_conv2d_a5000_1024cali_gpu1_rerun2/verification_final.json` | `bundles/scrn_brecq_repro_full/results_reference/verification/activation_granularity/ne006r-rerun2/verification_final.json` | 复制 | 否 | 是 | 完整包原始 NE006r verification | Git 忽略 |
| `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE007_w4a4_mixed_precision/quant/20260514_161909_ne007a_w4a4_stage145_conv2d_a8_group4_a5000_1024cali_gpu1/` | `bundles/scrn_brecq_repro_full/checkpoints/quantized/mixed_precision/ne007a-original/` | 复制并重命名 | 否 | 是 | 完整包原始 NE007a checkpoint | 复制 pre、final checkpoint 与 quant config/metrics/summary；Git 忽略 |
| `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE007_w4a4_mixed_precision/quant/20260514_194239_ne007b_w4a4_stage145_g4_stage23_a8_group4_a5000_1024cali_gpu2/` | `bundles/scrn_brecq_repro_full/checkpoints/quantized/mixed_precision/ne007b-original/` | 复制并重命名 | 否 | 是 | 完整包原始 NE007b checkpoint | 复制 pre、final checkpoint 与 quant config/metrics/summary；Git 忽略 |
| `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE007_w4a4_mixed_precision/quant/20260514_194135_ne007c_w4a4_all_conv2d_except_head_a8_group4_a5000_1024cali_gpu3/` | `bundles/scrn_brecq_repro_full/checkpoints/quantized/mixed_precision/ne007c-original/` | 复制并重命名 | 否 | 是 | 完整包原始 NE007c checkpoint | 复制 pre、final checkpoint 与 quant config/metrics/summary；Git 忽略 |
| `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE007_w4a4_mixed_precision/eval/<ne007a,b,c>_grid478_seed20260507/` | `bundles/scrn_brecq_repro_full/results_reference/full_jsonl/mixed_precision/<object_id>/` | 复制 | 否 | 是 | 完整包原始 NE007a/b/c 完整结果 | 每个对象复制 metrics、per_sample_metrics、summary 和 eval config；Git 忽略 |
| `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE007_w4a4_mixed_precision/quant/<ne007a,b,c>/verification_final.json` | `bundles/scrn_brecq_repro_full/results_reference/verification/mixed_precision/<object_id>/verification_final.json` | 复制 | 否 | 是 | 完整包原始 NE007a/b/c verification | Git 忽略 |
| `SCRN_BRECQ_app/scrn_brecq/runs/activation_quantization/NE000_1_packed_deployment_equivalence/{w4a32_packed,w4a8_packed,w4a4_packed}/.../` | `bundles/scrn_brecq_repro_full/checkpoints/packed/{w4a32,w4a8,w4a4}/` | 复制 | 否 | 是 | 完整包 packed 部署格式 | 每个对象复制 weights.bin、aux_fp32.bin、manifest.json、summary.json；Git 忽略 |
| 新生成 | `bundles/scrn_brecq_repro_full/SHA256SUMS.txt` | 重新生成 | 否 | 是 | 阶段 11C 后续新增完整包资产后的校验清单 | 12392 个条目，Git 忽略，`sha256sum -c --quiet` 通过 |
| 新生成 | `docs/stage_reviews/STAGE_11C_FULL_BUNDLE_MODEL_ASSET_COMPLETION_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 11C 后续模型资产补齐验收 | 说明新增资产、数量复核、SHA256 和未复制内容 |
| 新生成 | `results_reference/metrics/main_metrics_summary.*` | 修改 | 是 | 是 | 将 W4A32 主表切换到单卡 run | 分布式 W4A32 保留为完整包旁证 |
| 新生成 | `results_reference/summaries/result_source_map.md` | 修改 | 是 | 是 | 更新结果来源映射 | 增加 W4A32 单卡、原始 NE006r、原始 NE007a/b/c 和 packed 来源 |
| 新生成 | `results_reference/summaries/checkpoint_source_map.md` | 修改 | 是 | 是 | 更新 checkpoint 来源映射 | 增加 W4A32 单卡、原始 NE006r、原始 NE007a/b/c 和 packed 目标 |
| 新生成 | `results_reference/paper_tables/table_metric_mapping.csv` | 修改 | 是 | 是 | 更新论文表格来源映射 | W4A32 表格改用单卡 run |
| 新生成 | `paper_artifacts/FIGURE_SOURCE_MAP.md` | 修改 | 是 | 是 | 更新图件来源映射 | W4A32 图件来源从分布式旁证目录改为 `w4a32-single` |
| 新生成 | `paper_artifacts/experiments/ch4_2_exp01_w4a32_visual_recovery/experiment_info.json` | 修改 | 是 | 是 | 更新 W4A32 图件实验来源 | checkpoint、JSONL 和 metrics 路径改为 `w4a32-single` |
| 新生成 | `paper_artifacts/experiments/ch4_3_exp01_w4a8_visual_recovery/experiment_info.json` | 修改 | 是 | 是 | 更新 W4A8 图件中的 W4A32 对照来源 | W4A32 final 对照 checkpoint 改为 `w4a32-single/final.pth` |
| 新生成 | `paper_artifacts/experiments/ch4_3_exp02_w4a4_visual_recovery/experiment_info.json` | 修改 | 是 | 是 | 更新 W4A4 图件中的 W4A32 对照来源 | W4A32 final 对照 checkpoint 改为 `w4a32-single/final.pth` |
| 新生成 | `README.md` | 修改 | 是 | 是 | 同步 W4A32 主表指标 | W4A32 final 改为单卡 run measured |
| 新生成 | `docs/REPRODUCTION_REPORT.md` | 修改 | 是 | 是 | 同步 GitHub 精简报告 | 更新 W4A32 指标和 SHA256 当前条目数 |
| 新生成 | `docs/REPRODUCTION_FULL_REPORT.md` | 修改 | 是 | 是 | 同步完整包报告 | 更新 W4A32 路径、补充原始 NE006r/NE007/packed、SHA256 当前条目数 |
| 新生成 | `docs/FULL_BUNDLE_ASSET_PLAN.md` | 修改 | 是 | 是 | 同步完整包资产计划 | 标记阶段 11C 后续补齐和新数量基准 |
| 新生成 | `docs/CHECKPOINT_RESULT_AUDIT.md` | 修改 | 是 | 是 | 同步 checkpoint/result 审计 | W4A32 主来源改为单卡，原始 NE006r/NE007 补齐 |
| 新生成 | `docs/repro_audit/PAPER_MODEL_ASSET_ALIGNMENT_AUDIT.md` | 修改 | 是 | 是 | 更新阶段 11C 审计执行状态 | 记录用户确认后已补齐大文件和 SHA256 通过 |
| 新生成 | `docs/repro_audit/PAPER_ACTIVATION_RESULT_ALIGNMENT.md` | 修改 | 是 | 是 | 同步 SHA256 阶段状态 | 阶段 11C 后续条目数更新为 12392 |
| 新生成 | `docs/repro_audit/REPRO_AUDIT_PLAN.md` | 修改 | 是 | 是 | 同步阶段 11C 执行状态 | 下一步进入阶段 11D 完整包审计 |
| 新生成 | `docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 登记阶段 11C 后续补齐状态 | 阶段 11 标记为已完成第四批 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录阶段 11C 后续过程 | 记录复制内容、数量、SHA256、边界和结论 |
| 新生成 | `docs/MIGRATION_PLAN.md` | 修改 | 是 | 是 | 同步 SHA256 阶段状态 | 记录阶段 11C 后续条目数为 12392 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 11C 后续资产和文档 | 本轮追加大文件分组与轻量文档记录 |
| 新生成 | `MANIFEST_GITHUB.md` | 修改 | 是 | 是 | 同步公开仓库清单 | 加入阶段 11C 后续验收文档 |
| 新生成 | `MANIFEST_FULL_BUNDLE.md` | 修改 | 是 | 是 | 同步完整包清单 | 加入新完整包目录和 SHA256 当前条目数 |
| `SCRN-main/test_data/clear.npy` | `bundles/scrn_brecq_repro_full/data/intermediate/scrn_main_test/clear.npy` | 复制 | 否 | 是 | 完整包默认量化评估 clean 输入 | 阶段 11D 补齐，Git 忽略 |
| `SCRN-main/test_data/noise_and_miss.npy` | `bundles/scrn_brecq_repro_full/data/intermediate/scrn_main_test/noise_and_miss.npy` | 复制 | 否 | 是 | 完整包默认量化评估 degraded 输入 | 阶段 11D 补齐，Git 忽略 |
| 新生成 | `bundles/scrn_brecq_repro_full/SHA256SUMS.txt` | 重新生成 | 否 | 是 | 阶段 11D 新增默认评估样本后的校验清单 | 12394 个条目，Git 忽略，`sha256sum -c --quiet` 通过 |
| 新生成 | `docs/repro_audit/FULL_BUNDLE_AUDIT.md` | 生成 | 是 | 是 | 记录阶段 11D 核心复现支撑与完整包审计 | 围绕数据链路、环境链路和结果映射 |
| 新生成 | `docs/stage_reviews/STAGE_11D_FULL_BUNDLE_AUDIT_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 11D 验收结论 | 说明发现并修复的两个 P1 闭合问题 |
| 新生成 | `configs/activation_quantization/ne009/*.json` | 修改 | 是 | 是 | 修正 NE009 配置 W4A32 输入 checkpoint | 改为 `checkpoints/quantized/w4a32-single/weight_recon.pth` |
| 新生成 | `scrn_brecq/cli/activation_only_quantize_scrn.py` | 修改 | 是 | 是 | 修正 activation-only CLI 默认 W4A32 输入 | 改为完整包实际存在的单卡 weight_recon checkpoint |
| 新生成 | `scrn_brecq/cli/materialize_ne008h_activation_selectors.py` | 修改 | 是 | 是 | 修正 NE009 config materialize 默认 W4A32 输入 | 后续生成配置不再写入旧缺失路径 |
| 新生成 | `README.md` | 修改 | 是 | 是 | 同步默认评估样本说明 | 说明 `data/intermediate/scrn_main_test/` 用途 |
| 新生成 | `docs/repro_audit/REPRO_AUDIT_PLAN.md` | 修改 | 是 | 是 | 同步阶段 11D 完成状态 | 11D 定位改为三项核心支撑审计 |
| 新生成 | `docs/FULL_BUNDLE_ASSET_PLAN.md` | 修改 | 是 | 是 | 同步数据资产和 SHA 状态 | 记录默认评估样本和 12394 条 SHA |
| 新生成 | `docs/REPRODUCTION_REPORT.md` | 修改 | 是 | 是 | 同步 GitHub 精简报告 | 当前 SHA 条目数更新为 12394 |
| 新生成 | `docs/REPRODUCTION_FULL_REPORT.md` | 修改 | 是 | 是 | 同步完整包复现报告 | 当前 SHA 条目数更新为 12394 |
| 新生成 | `docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 登记阶段 11D 状态 | 阶段 11 标记为已完成第五批 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录阶段 11D 过程 | 记录检查、修复、SHA 和边界 |
| 新生成 | `docs/MIGRATION_PLAN.md` | 修改 | 是 | 是 | 同步阶段 11 当前状态 | 下一步建议更新为 11E 或 11G |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 11D 资产和文档 | 本轮追加默认评估样本与轻量文档记录 |
| 新生成 | `MANIFEST_GITHUB.md` | 修改 | 是 | 是 | 同步公开仓库清单 | 加入阶段 11D 审计文档 |
| 新生成 | `MANIFEST_FULL_BUNDLE.md` | 修改 | 是 | 是 | 同步完整包清单 | 加入默认评估样本和 12394 条 SHA |
| 新生成 | `docs/repro_audit/SCRIPT_COVERAGE_AUDIT_PLAN.md` | 生成 | 是 | 是 | 记录后续脚本覆盖确认计划 | 明确模型生成脚本、测试脚本、图件脚本、验证层级和执行边界 |
| 新生成 | `docs/repro_audit/REPRO_AUDIT_PLAN.md` | 修改 | 是 | 是 | 同步脚本覆盖确认计划 | 将脚本覆盖确认加入阶段 11 后续专项和建议执行顺序 |
| 新生成 | `MANIFEST_GITHUB.md` | 修改 | 是 | 是 | 同步公开仓库清单 | 加入脚本覆盖确认计划文档；不包含大文件 |
| 新生成 | `MANIFEST_FULL_BUNDLE.md` | 修改 | 是 | 是 | 同步完整包清单 | 完整包保留脚本覆盖确认计划，用于解释后续复现脚本审计边界 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录脚本覆盖确认计划更新 | 本轮未运行训练、量化、评估或图件生成 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录本轮计划文档变更 | 本轮不修改完整包资产和 SHA256 |
| 新生成 | `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md` | 生成 | 是 | 是 | 记录阶段 11 脚本覆盖审计结论 | 初版 L0-L2 已完成；后续 L4 已补充完成 |
| 新生成 | `docs/repro_audit/REPRO_COMMAND_RESULTS.md` | 生成 | 是 | 是 | 记录低成本命令检查结果 | 包导入、CLI `--help`、图件脚本 `--help` 和路径闭合检查 |
| 新生成 | `docs/repro_audit/ISSUES_AND_FIXES.md` | 生成 | 是 | 是 | 记录脚本覆盖审计发现的问题 | 未发现 P0/P1，记录 P2/P3 非阻塞问题 |
| 新生成 | `docs/stage_reviews/STAGE_11_SCRIPT_COVERAGE_AUDIT_REVIEW.md` | 生成 | 是 | 是 | 记录脚本覆盖审计验收 | 初版 L0-L2 通过；后续 L4 已补充完成 |
| 新生成 | `docs/repro_audit/REPRO_AUDIT_PLAN.md` | 修改 | 是 | 是 | 同步脚本覆盖审计执行状态 | 记录 L0-L2 已完成 |
| 新生成 | `docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 登记脚本覆盖审计状态 | 阶段 11 标记为已完成第六批 |
| 新生成 | `MANIFEST_GITHUB.md` | 修改 | 是 | 是 | 同步公开仓库清单 | 加入脚本覆盖审计报告、命令结果和问题清单 |
| 新生成 | `MANIFEST_FULL_BUNDLE.md` | 修改 | 是 | 是 | 同步完整包清单 | 完整包保留脚本覆盖审计相关轻量文档 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录脚本覆盖审计执行 | 本轮未运行训练、量化、verification、fixed-grid eval 或图件生成 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录本轮审计文档变更 | 未修改完整包大文件和 SHA256 |
| 新生成 | `docs/repro_audit/DOCUMENTATION_AUDIT.md` | 生成 | 是 | 是 | 记录阶段 11E 文档一致性审计 | 检查 README、报告、manifest、阶段计划、图件和 SHA256 口径 |
| 新生成 | `docs/stage_reviews/STAGE_11E_DOCUMENTATION_AUDIT_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 11E 验收 | 说明修正 4 处当前-facing 过时表述，未发现 P0/P1 |
| 新生成 | `docs/REPRODUCTION_REPORT.md` | 修改 | 是 | 是 | 修正文档一致性问题 | 图件复现状态改为阶段 10D 已复制、阶段 11 已复核脚本帮助入口 |
| 新生成 | `paper_artifacts/final_figures/FIGURE_MANIFEST.md` | 修改 | 是 | 是 | 修正文档一致性问题 | 完整包目标改为已按用户确认复制，补充阶段 11D SHA256 状态 |
| 新生成 | `docs/FULL_BUNDLE_ASSET_PLAN.md` | 修改 | 是 | 是 | 修正文档一致性问题 | 最终图件表和完整包阶段顺序改为当前状态 |
| 新生成 | `docs/MIGRATION_PLAN.md` | 修改 | 是 | 是 | 修正文档一致性问题 | 当前下一步改为 L4 或 11F，阶段 10A 前置确认改为历史语境 |
| 新生成 | `docs/repro_audit/ISSUES_AND_FIXES.md` | 修改 | 是 | 是 | 记录 11E 已修复问题 | 新增 DOC-P2-001 至 DOC-P2-004 |
| 新生成 | `docs/repro_audit/REPRO_AUDIT_PLAN.md` | 修改 | 是 | 是 | 同步阶段 11E 状态 | 记录文档一致性审计已完成 |
| 新生成 | `docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 登记阶段 11E 状态 | 阶段 11 标记为已完成第七批 |
| 新生成 | `MANIFEST_GITHUB.md` | 修改 | 是 | 是 | 同步公开仓库清单 | 加入 11E 文档一致性审计报告和验收记录 |
| 新生成 | `MANIFEST_FULL_BUNDLE.md` | 修改 | 是 | 是 | 同步完整包清单 | 完整包保留 11E 文档一致性审计轻量文档 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录阶段 11E 执行 | 本轮未修改完整包大文件，未重新生成 SHA256 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 11E 文档变更 | 本轮仅修改轻量文档 |
| `bundles/scrn_brecq_repro_full/checkpoints/quantized/w4a32-single/final.pth` | `runs/repro_audit/script_coverage/l4_verification/w4a32_single_final.json` | 运行生成 verification 输出 | 否 | 否 | 阶段 11 L4 W4A32 single final 最小验证 | 本地运行产物，位于 Git 忽略的 `runs/`，未纳入完整包 SHA256 |
| `bundles/scrn_brecq_repro_full/checkpoints/quantized/activation_baseline/w4a8-original/final.pth` | `runs/repro_audit/script_coverage/l4_verification/w4a8_original_final.json` | 运行生成 verification 输出 | 否 | 否 | 阶段 11 L4 W4A8 original final 最小验证 | 本地运行产物，位于 Git 忽略的 `runs/`，未纳入完整包 SHA256 |
| `bundles/scrn_brecq_repro_full/checkpoints/quantized/activation_baseline/w4a4-original/final.pth` | `runs/repro_audit/script_coverage/l4_verification/w4a4_original_final.json` | 运行生成 verification 输出 | 否 | 否 | 阶段 11 L4 W4A4 original final 最小验证 | 本地运行产物，位于 Git 忽略的 `runs/`，未纳入完整包 SHA256 |
| 新生成 | `docs/stage_reviews/STAGE_11_L4_CHECKPOINT_VERIFICATION_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 11 L4 最小 checkpoint verification 验收 | 说明三个 checkpoint 的验证范围、结果和边界 |
| 新生成 | `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md` | 修改 | 是 | 是 | 同步 L4 验证结果 | 从 L0-L2 更新为 L0-L2 加 L4，写入三 checkpoint 摘要表 |
| 新生成 | `docs/repro_audit/REPRO_COMMAND_RESULTS.md` | 修改 | 是 | 是 | 记录 L4 实际命令和结果 | 写入三条 verification 命令和指标摘要 |
| 新生成 | `docs/repro_audit/REPRO_AUDIT_PLAN.md` | 修改 | 是 | 是 | 同步阶段 11 L4 状态 | 记录 L4 已完成，L3/L5 待用户确认 |
| 新生成 | `docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 登记阶段 11 L4 状态 | 阶段 11 标记为已完成第八批 |
| 新生成 | `MANIFEST_GITHUB.md` | 修改 | 是 | 是 | 同步公开仓库清单 | 加入 L4 验收文档，说明输出 JSON 不进 GitHub |
| 新生成 | `MANIFEST_FULL_BUNDLE.md` | 修改 | 是 | 是 | 同步完整包清单 | 加入 L4 验收文档，说明输出 JSON 未纳入完整包 SHA256 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录阶段 11 L4 执行 | 本轮未修改完整包大文件，未重新生成 SHA256 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 11 L4 文档和本地运行产物 | 区分 GitHub/完整包边界 |
| 用户新建 `test` 环境并安装 `requirements.txt` | 未迁移 | 外部环境操作 | 否 | 否 | 阶段 11F 环境复核运行环境 | conda 环境目录和 pip 缓存不进入 GitHub 或完整包 |
| 新生成 | `docs/repro_audit/ENVIRONMENT_AUDIT.md` | 生成 | 是 | 是 | 记录阶段 11F 环境与依赖复核 | 包含版本、静态依赖扫描、导入、测试和 CLI help 结果 |
| 新生成 | `docs/stage_reviews/STAGE_11F_ENVIRONMENT_AUDIT_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 11F 验收 | 说明验证范围、结论和未执行内容 |
| 新生成 | `docs/DEPENDENCY_AUDIT.md` | 修改 | 是 | 是 | 同步阶段 11F 后续验证 | 记录独立 `test` 环境复核结果 |
| 新生成 | `docs/repro_audit/REPRO_AUDIT_PLAN.md` | 修改 | 是 | 是 | 同步阶段 11F 状态 | 记录环境与依赖复核已完成 |
| 新生成 | `docs/MIGRATION_PLAN.md` | 修改 | 是 | 是 | 同步阶段 11 当前下一步 | L4 和 11F 完成后，下一步改为 11I 或 L3 小范围运行 |
| 新生成 | `docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 登记阶段 11F 状态 | 阶段 11 标记为已完成第九批 |
| 新生成 | `MANIFEST_GITHUB.md` | 修改 | 是 | 是 | 同步公开仓库清单 | 加入 11F 环境审计文档和验收记录 |
| 新生成 | `MANIFEST_FULL_BUNDLE.md` | 修改 | 是 | 是 | 同步完整包清单 | 加入 11F 环境审计文档并说明环境缓存不入包 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录阶段 11F 执行 | 本轮未修改完整包大文件，未重新生成 SHA256 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 11F 文档变更 | 本轮仅新增和修改轻量文档 |
| 新生成 | `docs/repro_audit/TEST_REPRO_COMMAND_PLAN.md` | 生成 | 是 | 是 | 记录阶段 11G-L3 测试复现命令计划 | 明确不训练、不量化、不重建，第一批为三个量化模型小样本 fixed-grid eval |
| 新生成 | `docs/stage_reviews/STAGE_11G_TEST_REPRO_COMMAND_PLAN_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 11G-L3 命令计划验收 | 说明计划范围、发现的 FP32/图件限制和后续执行条件 |
| 新生成 | `docs/repro_audit/SCRIPT_COVERAGE_AUDIT_PLAN.md` | 修改 | 是 | 是 | 同步测试复现后续状态 | 指向 `TEST_REPRO_COMMAND_PLAN.md`，说明第一批测试复现对象 |
| 新生成 | `docs/repro_audit/REPRO_AUDIT_PLAN.md` | 修改 | 是 | 是 | 同步阶段 11G-L3 计划状态 | 增加测试复现命令计划产物和建议执行顺序 |
| 新生成 | `docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 登记阶段 11G-L3 计划状态 | 阶段 11 标记为已完成第十批 |
| 新生成 | `MANIFEST_GITHUB.md` | 修改 | 是 | 是 | 同步公开仓库清单 | 加入测试复现命令计划和验收文档 |
| 新生成 | `MANIFEST_FULL_BUNDLE.md` | 修改 | 是 | 是 | 同步完整包清单 | 完整包保留测试复现命令计划，但本轮不新增大文件 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录阶段 11G-L3 计划生成 | 本轮未运行测试复现命令，未生成 runs 输出 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 11G-L3 文档变更 | 本轮仅新增和修改轻量文档 |
| 新生成 | `scrn_brecq/cli/evaluate_quantized_scrn_grid.py` | 修改 | 是 | 是 | 修复阶段 11G-L3 CPU 测试复现参数问题 | `--cuda-device-index` 默认值由 `1` 改为 `None`，避免 `--device cpu` 被错误阻塞 |
| 新生成 | `tests/test_brecq_evaluate_quantized_scrn_grid.py` | 修改 | 是 | 是 | 增加 CPU 参数解析回归测试 | 新增 `test_parser_allows_cpu_without_cuda_device_index` |
| `bundles/scrn_brecq_repro_full/checkpoints/quantized/w4a32-single/` + `bundles/scrn_brecq_repro_full/data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478/` | `runs/repro_audit/test_repro/grid_eval/20260610_022619_w4a32_single_n2_snr1_missing018/` | 运行生成评估输出 | 否 | 否 | 阶段 11G-L3 W4A32 single 小样本 fixed-grid eval | 本地 ignored 输出，包含 config/metrics/JSONL/summary，未纳入完整包 SHA256 |
| `bundles/scrn_brecq_repro_full/checkpoints/quantized/activation_baseline/w4a8-original/` + `bundles/scrn_brecq_repro_full/data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478/` | `runs/repro_audit/test_repro/grid_eval/20260610_022652_w4a8_original_n2_snr1_missing018/` | 运行生成评估输出 | 否 | 否 | 阶段 11G-L3 W4A8 original 小样本 fixed-grid eval | 本地 ignored 输出，包含 config/metrics/JSONL/summary，未纳入完整包 SHA256 |
| `bundles/scrn_brecq_repro_full/checkpoints/quantized/activation_baseline/w4a4-original/` + `bundles/scrn_brecq_repro_full/data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478/` | `runs/repro_audit/test_repro/grid_eval/20260610_022713_w4a4_original_n2_snr1_missing018/` | 运行生成评估输出 | 否 | 否 | 阶段 11G-L3 W4A4 original 小样本 fixed-grid eval | 本地 ignored 输出，包含 config/metrics/JSONL/summary，未纳入完整包 SHA256 |
| 新生成 | `docs/stage_reviews/STAGE_11G_TEST_REPRO_SMALL_GRID_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 11G-L3 第一批测试复现验收 | 写明三组小样本指标、代码修复和未完成边界 |
| 新生成 | `docs/repro_audit/TEST_REPRO_COMMAND_PLAN.md` | 修改 | 是 | 是 | 同步第一批执行状态 | 增加三组 run_dir、指标和 CPU 参数问题说明 |
| 新生成 | `docs/repro_audit/REPRO_COMMAND_RESULTS.md` | 修改 | 是 | 是 | 记录阶段 11G-L3 实际命令和指标 | 写入三条 fixed-grid eval 命令、结果和 ignored 输出边界 |
| 新生成 | `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md` | 修改 | 是 | 是 | 同步 L3 第一批已通过 | 将 `evaluate_quantized_scrn_grid.py` 覆盖级别更新为 L3 第一批通过 |
| 新生成 | `docs/repro_audit/SCRIPT_COVERAGE_AUDIT_PLAN.md` | 修改 | 是 | 是 | 同步 L3 执行状态 | 说明第一批量化小样本 fixed-grid eval 已完成 |
| 新生成 | `docs/repro_audit/ISSUES_AND_FIXES.md` | 修改 | 是 | 是 | 记录 `TR-P1-001` | CPU 模式 fixed-grid eval 参数问题已修复 |
| 新生成 | `README.md` | 修改 | 是 | 是 | 同步当时测试数量 | 阶段 11G 第一批新增回归测试后，当时完整测试集合为 97 个 |
| 新生成 | `docs/REPRODUCTION_REPORT.md` | 修改 | 是 | 是 | 同步当时测试数量 | 保留阶段 9A/9B 历史 96 个测试，同时说明当时为 97 个 |
| 新生成 | `docs/DEPENDENCY_AUDIT.md` | 修改 | 是 | 是 | 同步当时环境复核测试数量 | 保留阶段 11F 96 个测试，同时说明当时为 97 个 |
| 新生成 | `docs/repro_audit/ENVIRONMENT_AUDIT.md` | 修改 | 是 | 是 | 同步当时环境审计测试数量 | 写入阶段 11G 第一批复跑完整测试 97 个通过 |
| 新生成 | `docs/repro_audit/REPRO_AUDIT_PLAN.md` | 修改 | 是 | 是 | 同步阶段 11G-L3 实跑状态 | 记录第一批量化小样本 eval 已完成，FP32/图件/L5 仍待确认 |
| 新生成 | `docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 登记阶段 11G-L3 第一批实跑状态 | 阶段 11 标记为已完成第十一批 |
| 新生成 | `MANIFEST_GITHUB.md` | 修改 | 是 | 是 | 同步公开仓库清单 | 增加阶段 11G-L3 小样本验收文档和代码修复边界 |
| 新生成 | `MANIFEST_FULL_BUNDLE.md` | 修改 | 是 | 是 | 同步完整包清单 | 完整包保留验收文档，但不纳入本地 `runs/` 输出 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录阶段 11G-L3 第一批实跑 | 记录三组命令、修复、边界和结论 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 11G-L3 第一批实跑清单 | 区分 GitHub 文档/源码和本地 ignored 输出 |
| `results_reference/metrics/main_metrics_summary.json` + `bundles/scrn_brecq_repro_full/results_reference/full_jsonl/*/metrics.json` | 无新输出 | 读取对照 | 是 | 是 | 阶段 11G 第二批结果资产对照 | 5 个主表对象均通过，未生成新大文件 |
| `results_reference/metrics/main_metrics_summary.csv` + `results_reference/metrics/main_metrics_summary.json` | 无新输出 | 读取对照 | 是 | 是 | GitHub 轻量摘要 CSV/JSON 对照 | 5 行摘要一致 |
| 新生成 | `docs/stage_reviews/STAGE_11G_RESULT_ASSET_ALIGNMENT_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 11G 第二批结果资产对照验收 | 写明 5 个对象的 sample/condition/JSONL 行数和 final 指标 |
| 新生成 | `docs/repro_audit/REPRO_COMMAND_RESULTS.md` | 修改 | 是 | 是 | 记录第二批结果资产对照 | 写入对照命令方式和通过结果 |
| 新生成 | `docs/repro_audit/TEST_REPRO_COMMAND_PLAN.md` | 修改 | 是 | 是 | 同步第二批执行状态 | 标记结果资产对照已完成 |
| 新生成 | `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md` | 修改 | 是 | 是 | 同步结果资产对照状态 | 增加 5 个主表对象闭合表 |
| 新生成 | `docs/repro_audit/REPRO_AUDIT_PLAN.md` | 修改 | 是 | 是 | 同步阶段 11G 第二批状态 | 下一步当时改为 FP32 单样本测试或图件脚本验证；后续第三批已完成 FP32 单样本测试 |
| 新生成 | `docs/stage_reviews/STAGE_11G_TEST_REPRO_SMALL_GRID_REVIEW.md` | 修改 | 是 | 是 | 同步阶段 11G 第一批验收后续状态 | 下一步说明改为 FP32 或图件链路 |
| 新生成 | `docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 登记阶段 11G 第二批状态 | 阶段 11 标记为已完成第十二批 |
| 新生成 | `MANIFEST_GITHUB.md` | 修改 | 是 | 是 | 同步公开仓库清单 | 加入第二批结果资产对照验收文档 |
| 新生成 | `MANIFEST_FULL_BUNDLE.md` | 修改 | 是 | 是 | 同步完整包清单 | 完整包保留验收文档，但不新增大文件或 SHA256 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录第二批结果资产对照 | 本轮未运行推理评估或生成新输出 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录第二批结果资产对照清单 | 记录读取对照和文档变更 |
| 新生成 | `.gitignore` | 修改 | 是 | 是 | 阶段 11G 图件候选输出边界准备 | 忽略 `paper_artifacts/experiments/**/candidates/**` 与 `final/**`，保留 README 锚点 |
| `bundles/scrn_brecq_repro_full/checkpoints/fp32/paper5/best.pth` + `bundles/scrn_brecq_repro_full/data/intermediate/scrn_main_test/{clear.npy,noise_and_miss.npy}` | `runs/repro_audit/test_repro/fp32_single/20260610_024936_fp32_paper5_default_sample_cpu/` | 运行生成 FP32 单样本测试输出 | 否 | 否 | 阶段 11G 第三批 FP32 单样本测试复现 | 本地 ignored 输出，包含 config/metrics/prediction/summary，未纳入完整包 SHA256 |
| 新生成 | `docs/stage_reviews/STAGE_11G_FP32_SINGLE_SAMPLE_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 11G 第三批 FP32 单样本测试验收 | 写明命令、指标、输出边界和 fixed-grid 未完成事项 |
| 新生成 | `docs/repro_audit/REPRO_COMMAND_RESULTS.md` | 修改 | 是 | 是 | 记录 FP32 单样本测试命令和结果 | 写入 `test_scrn` 命令、指标和 ignored 输出边界 |
| 新生成 | `docs/repro_audit/TEST_REPRO_COMMAND_PLAN.md` | 修改 | 是 | 是 | 同步第三批执行状态 | FP32 单样本已完成，FP32 fixed-grid 仍待处理 |
| 新生成 | `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md` | 修改 | 是 | 是 | 同步 FP32 单样本覆盖状态 | `test_scrn` 从 L1 help 提升为 L3 单样本实跑通过 |
| 新生成 | `docs/repro_audit/REPRO_AUDIT_PLAN.md` | 修改 | 是 | 是 | 同步阶段 11G 第三批状态 | 记录 FP32 单样本输出位于 ignored `runs/` |
| 新生成 | `docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 登记阶段 11G 第三批状态 | 阶段 11 标记为已完成第十三批 |
| 新生成 | `MANIFEST_GITHUB.md` | 修改 | 是 | 是 | 同步公开仓库清单 | 加入 FP32 单样本验收文档和图件输出忽略边界 |
| 新生成 | `MANIFEST_FULL_BUNDLE.md` | 修改 | 是 | 是 | 同步完整包清单 | 完整包保留验收文档，但不新增大文件或 SHA256 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录图件输出边界准备和 FP32 单样本测试 | 本轮未运行 full fixed-grid eval 或图件生成 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 11G 第三批清单 | 区分 GitHub 文档和本地 ignored 输出 |
| `bundles/scrn_brecq_repro_full/data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478` | `data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478` | 创建本地软链接 | 否 | 否 | 阶段 11G 第四批图件脚本根目录模式审计 | ignored 软链接，不进入 GitHub 或完整包 SHA256 |
| `bundles/scrn_brecq_repro_full/checkpoints/fp32/paper5` | `checkpoints/fp32/paper5` | 创建本地软链接 | 否 | 否 | 阶段 11G 第四批图件脚本根目录模式审计 | ignored 软链接，不进入 GitHub 或完整包 SHA256 |
| `bundles/scrn_brecq_repro_full/checkpoints/quantized/w4a32-single` | `checkpoints/quantized/w4a32-single` | 创建本地软链接 | 否 | 否 | 阶段 11G 第四批图件脚本根目录模式审计 | ignored 软链接，不进入 GitHub 或完整包 SHA256 |
| `bundles/scrn_brecq_repro_full/checkpoints/quantized/activation_baseline` | `checkpoints/quantized/activation_baseline` | 创建本地软链接 | 否 | 否 | 阶段 11G 第四批图件脚本根目录模式审计 | ignored 软链接，不进入 GitHub 或完整包 SHA256 |
| `bundles/scrn_brecq_repro_full/results_reference/full_jsonl/w4a32-single` | `results_reference/full_jsonl/w4a32-single` | 创建本地软链接 | 否 | 否 | 阶段 11G 第四批图件脚本根目录模式审计 | ignored 软链接，不进入 GitHub 或完整包 SHA256 |
| `bundles/scrn_brecq_repro_full/results_reference/full_jsonl/activation_baseline` | `results_reference/full_jsonl/activation_baseline` | 创建本地软链接 | 否 | 否 | 阶段 11G 第四批图件脚本根目录模式审计 | ignored 软链接，不进入 GitHub 或完整包 SHA256 |
| `checkpoints/`、`data/full/`、`results_reference/full_jsonl/` ignored 资产挂载 | `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/candidates/w4a32_selected_patches/` | 运行生成 selected-patch 图件候选 | 否 | 否 | W4A32 单 patch 候选图最小复现 | ignored 输出，生成 PNG/PDF/manifest/summary，未纳入完整包 SHA256 |
| `checkpoints/`、`data/full/`、`results_reference/full_jsonl/` ignored 资产挂载 | `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/candidates/w4a8_selected_patches/` | 运行生成 selected-patch 图件候选 | 否 | 否 | W4A8 original 单 patch 候选图最小复现 | ignored 输出，生成 PNG/PDF/manifest/summary，未纳入完整包 SHA256 |
| `checkpoints/`、`data/full/`、`results_reference/full_jsonl/` ignored 资产挂载 | `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/candidates/w4a4_selected_patches/` | 运行生成 selected-patch 图件候选 | 否 | 否 | W4A4 original 单 patch 候选图最小复现 | ignored 输出，生成 PNG/PDF/manifest/summary，未纳入完整包 SHA256 |
| 新生成 | `docs/stage_reviews/STAGE_11G_SELECTED_PATCH_FIGURE_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 11G 第四批 selected-patch 图件验收 | 写明软链接挂载、命令、指标、像素检查和边界 |
| 新生成 | `docs/repro_audit/REPRO_COMMAND_RESULTS.md` | 修改 | 是 | 是 | 记录第四批图件命令和结果 | 写入三条 figure set 命令、manifest 指标和 ignored 输出边界 |
| 新生成 | `docs/repro_audit/TEST_REPRO_COMMAND_PLAN.md` | 修改 | 是 | 是 | 同步第四批执行状态 | 图件脚本小范围复现已完成 |
| 新生成 | `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md` | 修改 | 是 | 是 | 同步 selected-patch 图件覆盖状态 | `make_selected_patch_visual_recovery.py` 从 L1 help 提升为 L3 单 patch 图件实跑通过 |
| 新生成 | `docs/repro_audit/REPRO_AUDIT_PLAN.md` | 修改 | 是 | 是 | 同步阶段 11G 第四批状态 | 记录图件候选输出位于 ignored candidates 目录 |
| 新生成 | `docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 登记阶段 11G 第四批状态 | 阶段 11 标记为已完成第十四批 |
| 新生成 | `MANIFEST_GITHUB.md` | 修改 | 是 | 是 | 同步公开仓库清单 | 加入 selected-patch 图件验收文档，明确候选图不进 GitHub |
| 新生成 | `MANIFEST_FULL_BUNDLE.md` | 修改 | 是 | 是 | 同步完整包清单 | 完整包保留验收文档，但不新增图件候选或 SHA256 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录 selected-patch 图件最小复现 | 本轮未运行完整图件复现或新增完整包大文件 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 11G 第四批清单 | 区分 GitHub 文档、ignored 软链接和 ignored 图件候选输出 |
| `checkpoints/`、`data/full/`、`results_reference/full_jsonl/` ignored 资产挂载 | `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/candidates/w4a32_selected_patches/` | 运行生成 selected-patch 三样本图件候选 | 否 | 否 | W4A32 三样本候选图复现 | ignored `v002` 输出，生成 combined/single-row PNG/PDF、manifest、summary，未纳入完整包 SHA256 |
| `checkpoints/`、`data/full/`、`results_reference/full_jsonl/` ignored 资产挂载 | `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/candidates/w4a8_selected_patches/` | 运行生成 selected-patch 三样本图件候选 | 否 | 否 | W4A8 original 三样本候选图复现 | ignored `v002` 输出，生成 combined/single-row PNG/PDF、manifest、summary，未纳入完整包 SHA256 |
| `checkpoints/`、`data/full/`、`results_reference/full_jsonl/` ignored 资产挂载 | `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/candidates/w4a4_selected_patches/` | 运行生成 selected-patch 三样本图件候选 | 否 | 否 | W4A4 original 三样本候选图复现 | ignored `v002` 输出，生成 combined/single-row PNG/PDF、manifest、summary，未纳入完整包 SHA256 |
| 新生成 | `docs/stage_reviews/STAGE_11G_SELECTED_PATCH_THREE_SAMPLE_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 11G 第五批 selected-patch 三样本图件验收 | 写明命令、输出文件、manifest 指标、PNG 检查和边界 |
| 新生成 | `docs/repro_audit/REPRO_COMMAND_RESULTS.md` | 修改 | 是 | 是 | 记录第五批三样本图件命令和结果 | 写入命令、manifest 指标、PNG 检查和 ignored 输出边界 |
| 新生成 | `docs/repro_audit/TEST_REPRO_COMMAND_PLAN.md` | 修改 | 是 | 是 | 同步第五批执行状态 | selected-patch 三样本图件复现已完成 |
| 新生成 | `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md` | 修改 | 是 | 是 | 同步 selected-patch 三样本覆盖状态 | `make_selected_patch_visual_recovery.py` 更新为 L3 三样本图件实跑通过 |
| 新生成 | `docs/repro_audit/REPRO_AUDIT_PLAN.md` | 修改 | 是 | 是 | 同步阶段 11G 第五批状态 | 记录 selected-patch 三样本候选图已完成 |
| 新生成 | `docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 登记阶段 11G 第五批状态 | 阶段 11 标记为已完成第十五批 |
| 新生成 | `MANIFEST_GITHUB.md` | 修改 | 是 | 是 | 同步公开仓库清单 | 加入三样本图件验收文档，明确候选图不进 GitHub |
| 新生成 | `MANIFEST_FULL_BUNDLE.md` | 修改 | 是 | 是 | 同步完整包清单 | 完整包保留验收文档，但不新增图件候选或 SHA256 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录 selected-patch 三样本图件复现 | 本轮未运行其他图件脚本或新增完整包大文件 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 11G 第五批清单 | 区分 GitHub 文档和 ignored 图件候选输出 |
| `bundles/scrn_brecq_repro_full/data/raw_segy/shots0001_0200.segy` | `data/raw_segy/shots0001_0200.segy` | 创建本地软链接 | 否 | 否 | 阶段 11G 第六批 common 图件脚本根目录模式审计 | ignored 软链接，不进入 GitHub 或完整包 SHA256 |
| `data/full/scrn_paper5_energy_filtered_perpatch_absmax_test_478` | `paper_artifacts/experiments/ch4_common_exp01_testset_clean_patch_atlas/candidates/clean_patch_atlas/` | 运行生成图件候选 | 否 | 否 | clean patch atlas 图件复现 | ignored `v001` PNG/PDF/manifest/CSV 输出，未纳入完整包 SHA256 |
| `data/raw_segy/shots0001_0200.segy` | `paper_artifacts/experiments/ch4_common_exp02_shot_window_visualization/candidates/shot_window_atlas/` | 运行生成图件候选 | 否 | 否 | shot window atlas 图件复现 | ignored `v001` PNG/PDF/manifest/CSV 输出，未纳入完整包 SHA256 |
| `data/raw_segy/shots0001_0200.segy` + `checkpoints/fp32/paper5` + `checkpoints/quantized/w4a32-single` | `paper_artifacts/experiments/ch4_common_exp03_shots0001_full_shot_recovery/candidates/w4a32_full_shot/` | 运行生成图件候选 | 否 | 否 | W4A32 full-shot recovery 图件复现 | ignored `v001` PNG/PDF/manifest/metrics/summary 输出，未纳入完整包 SHA256 |
| 新生成 | `paper_artifacts/experiments/ch4_common_exp03_shots0001_full_shot_recovery/scripts/make_full_shot_recovery.py` | 修改 | 是 | 是 | 修复阶段 11G 第六批 CPU 图件复现参数问题 | 新增 `cuda_device_index_for_eval()`，避免 `--device cpu` 被默认 CUDA index 阻塞 |
| 新生成 | `tests/test_paper_artifact_full_shot_recovery.py` | 生成 | 是 | 是 | 增加 full-shot CPU 参数回归测试 | 覆盖 CPU/auto 不转发 CUDA index，CUDA 保留 index |
| 新生成 | `docs/stage_reviews/STAGE_11G_COMMON_ATLAS_FULL_SHOT_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 11G 第六批 common atlas 与 full-shot 图件验收 | 写明命令、输出文件、manifest 指标、PNG 检查、论文复现口径和边界 |
| 新生成 | `docs/repro_audit/REPRO_COMMAND_RESULTS.md` | 修改 | 是 | 是 | 记录第六批 common 图件命令和结果 | 写入 clean atlas、shot window atlas、full-shot 命令、manifest 指标和 ignored 输出边界 |
| 新生成 | `docs/repro_audit/TEST_REPRO_COMMAND_PLAN.md` | 修改 | 是 | 是 | 同步第六批执行状态和论文复现口径 | 明确表格复现用完整 test set 固定退化协议，图件复现用论文指定对象 |
| 新生成 | `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md` | 修改 | 是 | 是 | 同步 common atlas/full-shot 覆盖状态 | 三个 common 图件脚本从 L1 help 提升为 L3 图件实跑通过 |
| 新生成 | `docs/repro_audit/REPRO_AUDIT_PLAN.md` | 修改 | 是 | 是 | 同步阶段 11G 第六批状态 | 记录第六批已完成和表格/图件复现口径 |
| 新生成 | `docs/repro_audit/ISSUES_AND_FIXES.md` | 修改 | 是 | 是 | 记录 `TR-P1-002` | full-shot CPU 模式图件复现参数问题已修复 |
| 新生成 | `README.md` | 修改 | 是 | 是 | 同步当前测试数量 | 阶段 11G 时为 99 个；阶段 11H 后续已更新为 102 个 |
| 新生成 | `docs/REPRODUCTION_REPORT.md` | 修改 | 是 | 是 | 同步当前测试数量 | 保留阶段 9A/9B 历史 96 个测试；阶段 11H 后续已更新为 102 个 |
| 新生成 | `docs/DEPENDENCY_AUDIT.md` | 修改 | 是 | 是 | 同步当前环境复核测试数量 | 保留阶段 11F 96 个测试；阶段 11H 后续已更新为 102 个 |
| 新生成 | `docs/repro_audit/ENVIRONMENT_AUDIT.md` | 修改 | 是 | 是 | 同步当前环境审计测试数量 | 阶段 11G 时为 99 个；阶段 11H 后续已更新为 102 个 |
| 新生成 | `docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 登记阶段 11G 第六批状态 | 阶段 11 标记为已完成第十六批 |
| 新生成 | `MANIFEST_GITHUB.md` | 修改 | 是 | 是 | 同步公开仓库清单 | 加入第六批验收文档，明确候选图件和完整输出不进 GitHub |
| 新生成 | `MANIFEST_FULL_BUNDLE.md` | 修改 | 是 | 是 | 同步完整包清单 | 完整包保留验收文档，但不新增图件候选或 SHA256 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录 common atlas 与 full-shot 图件复现 | 本轮未运行训练、量化、重建、全量 fixed-grid eval 或新增完整包大文件 |

## 阶段 11H：论文最终 selected-patch 图件复现修正

| 来源 | 目标 | 动作 | GitHub | 完整包 | 原因 | 备注 |
| --- | --- | --- | --- | --- | --- | --- |
| 新生成 | `docs/repro_audit/PAPER_REPRO_TARGET_MATRIX.md` | 生成 | 是 | 是 | 固定论文表格和图件复现目标 | 区分表格全量 478x25 协议、最终论文 selected-patch 图和辅助/诊断图 |
| 修改 | `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py` | 修改 | 是 | 是 | 支持最终论文 patch preset | 新增默认 `paper-final`、保留 `shared` 和显式 `--patch-files` |
| 新生成 | `tests/test_paper_artifact_selected_patch_visual_recovery.py` | 生成 | 是 | 是 | 增加 patch preset 回归测试 | 覆盖 W4A8 final paper patch、shared preset 和显式 patch override |
| 修改 | `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/experiment_info.json` | 修改 | 是 | 是 | 记录最终论文各 figure set 的 patch 组 | W4A8 为 `test_000320/344/359`，W4A32/W4A4 为 `test_000376/388/397` |
| 完整包 ignored 资产挂载 | `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/candidates/*_selected_patches/` | 运行生成图件候选 | 否 | 否 | 复现最终论文 selected-patch 量化图 | ignored `v003` 输出，三张 combined PNG 与最终论文 PNG 的 SHA256 一致，未纳入完整包 SHA256 |
| 新生成 | `docs/stage_reviews/STAGE_11H_PAPER_FINAL_SELECTED_PATCH_REPRO_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 11H 验收 | 写明命令、patch、manifest 指标、PNG 检查、SHA256 对照和边界 |
| 修改 | `docs/repro_audit/REPRO_COMMAND_RESULTS.md` | 修改 | 是 | 是 | 记录 `paper-final` 实跑结果 | 写入命令输出和三张图 SHA256 一致结论 |
| 修改 | `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md` | 修改 | 是 | 是 | 同步 selected-patch 最终论文图覆盖状态 | 三张量化图已从 shared 候选链路提升为 `paper-final` SHA256 一致 |
| 修改 | `docs/repro_audit/TEST_REPRO_COMMAND_PLAN.md` | 修改 | 是 | 是 | 同步 11G 更正和 11H 完成状态 | 不再把旧 shared W4A8 候选当作最终论文图 |
| 修改 | `paper_artifacts/FIGURE_SOURCE_MAP.md` | 修改 | 是 | 是 | 修正图件来源口径 | full-shot 降级为辅助/诊断，selected-patch 使用 `paper-final` |
| 修改 | `README.md`、`MANIFEST_GITHUB.md`、`MANIFEST_FULL_BUNDLE.md`、`docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 同步用户可见仓库状态 | 当前完整测试集合为 102 个，三张量化图已 SHA256 一致 |
| 修改 | `docs/REPRODUCTION_REPORT.md`、`docs/DEPENDENCY_AUDIT.md`、`docs/repro_audit/ENVIRONMENT_AUDIT.md`、`docs/repro_audit/REPRO_AUDIT_PLAN.md` | 修改 | 是 | 是 | 同步测试数量和阶段状态 | 保留历史 96/99 测试记录，追加当前 102 测试通过 |
| 修改 | `docs/stage_reviews/STAGE_11G_SELECTED_PATCH_FIGURE_REVIEW.md`、`docs/stage_reviews/STAGE_11G_SELECTED_PATCH_THREE_SAMPLE_REVIEW.md`、`docs/stage_reviews/STAGE_11G_COMMON_ATLAS_FULL_SHOT_REVIEW.md` | 修改 | 是 | 是 | 给历史阶段记录加后续更正 | 明确 shared W4A8 与 full-shot 不是最终论文图完成证据 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录阶段 11H 操作 | 本轮未运行训练、量化、重建、全量 fixed-grid eval 或新增完整包大文件 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 11H 逐项清单 | 当前条目记录本轮新增、修改和 ignored 输出边界 |

## 阶段 11I：FP32 示例图件复现闭合

| 来源 | 目标 | 动作 | GitHub | 完整包 | 原因 | 备注 |
| --- | --- | --- | --- | --- | --- | --- |
| 原仓库 `scrn_repro/runs/test/.../comparison.png` | `paper/figures/fp32_example.png` | 只读 SHA256 对照 | 否 | 否 | 定位最终 FP32 图件来源 | 原仓库只读，不复制新文件 |
| 完整包 FP32 checkpoint 和默认样本 | `runs/repro_audit/test_repro/fp32_single_figure/.../comparison.png` | 运行生成图件 | 否 | 否 | 复现最终论文 FP32 示例图 | ignored 输出，生成 PNG 与最终论文 PNG 的 SHA256 一致，未纳入完整包 SHA256 |
| 新生成 | `docs/stage_reviews/STAGE_11I_FP32_EXAMPLE_FIGURE_REPRO_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 11I 验收 | 写明来源、命令、指标、SHA256 对照和边界 |
| 修改 | `docs/repro_audit/PAPER_REPRO_TARGET_MATRIX.md` | 修改 | 是 | 是 | 同步 FP32 图件完成状态 | `fp32_example.png` 已由 `test_scrn --save-figure` 复现到 SHA256 一致 |
| 修改 | `paper_artifacts/FIGURE_SOURCE_MAP.md`、`paper_artifacts/final_figures/FIGURE_MANIFEST.md` | 修改 | 是 | 是 | 同步最终图件来源和完整包状态 | 四张最终实验图件均已 SHA256 一致 |
| 修改 | `docs/repro_audit/REPRO_COMMAND_RESULTS.md`、`docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md` | 修改 | 是 | 是 | 记录 FP32 图件命令和脚本覆盖 | `test_scrn --save-figure` 从单样本测试链路提升为最终图件复现证据 |
| 修改 | `README.md`、`MANIFEST_GITHUB.md`、`MANIFEST_FULL_BUNDLE.md`、`docs/STAGE_REVIEW_INDEX.md`、`docs/PAPER_REPRO_MAPPING.md` | 修改 | 是 | 是 | 同步用户可见仓库状态 | 四张最终实验图件均可由完整包资产复现到 SHA256 一致 |
| 新生成 | `docs/MIGRATION_LOG.md` | 修改 | 是 | 是 | 记录阶段 11I 操作 | 本轮未运行训练、量化、重建、全量 fixed-grid eval 或新增完整包大文件 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 11I 逐项清单 | 当前条目记录本轮新增、修改和 ignored 输出边界 |
| 新生成 | `docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 11G 第六批清单 | 区分 GitHub 文档/源码、ignored 软链接和 ignored 图件候选输出 |

## 阶段 11J：论文图件测试样本复核

| 来源 | 目标 | 动作 | GitHub | 完整包 | 原因 | 备注 |
| --- | --- | --- | --- | --- | --- | --- |
| 原仓库 selected-patch 最终候选 manifest 和 PNG | 无新输出 | 只读 SHA256 与 patch 组对照 | 否 | 否 | 复核最终论文图件来源 | W4A32 对应 `manifest_v006`，W4A8 对应 `manifest_v006`，W4A4 对应 `manifest_v005` |
| 新生成 | `docs/stage_reviews/STAGE_11J_PAPER_FIGURE_TESTSET_RECHECK_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 11J 验收 | 明确最终论文图不使用单炮/full-shot，W4A8 patch 组不同于 W4A32/W4A4 |
| 修改 | `README.md` | 修改 | 是 | 是 | 同步最终论文图件脚本口径 | `make_selected_patch_visual_recovery.py --patch-preset paper-final` 是最终量化图闭合脚本，专用脚本为候选/历史链路 |
| 修改 | `paper_artifacts/FIGURE_SOURCE_MAP.md` | 修改 | 是 | 是 | 修正图件到脚本和 manifest 的映射 | 写明原仓库最终候选 manifest、patch 组和 full-shot 辅助边界 |
| 修改 | `MANIFEST_GITHUB.md`、`MANIFEST_FULL_BUNDLE.md`、`docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 同步用户可见仓库状态 | 阶段 11 标记为已完成第十九批 |
| 修改 | `docs/MIGRATION_LOG.md`、`docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 11J 操作 | 本轮未新增图件输出，未修改完整包大文件 |

## 阶段 11K：论文表格质量指标验证

| 来源 | 目标 | 动作 | GitHub | 完整包 | 原因 | 备注 |
| --- | --- | --- | --- | --- | --- | --- |
| 新生成 | `scripts/verify_paper_tables.py` | 生成 | 是 | 是 | 固化论文表格质量指标验证入口 | 读取 GitHub 轻量摘要、完整包 metrics 和完整 JSONL 行数，不重新运行 fixed-grid eval |
| 新生成 | `scripts/README.md` | 生成 | 是 | 是 | 说明仓库级辅助脚本用途 | 当前记录 `verify_paper_tables.py` |
| 新生成 | `tests/test_verify_paper_tables.py` | 生成 | 是 | 是 | 增加论文表格验证脚本回归测试 | 覆盖报告生成、说明通过状态和 CLI 输出 JSON |
| 完整包 `results_reference/full_jsonl/*/{metrics.json,per_sample_metrics.jsonl}` + `results_reference/metrics/main_metrics_summary.csv` | `runs/repro_audit/test_repro/table_metrics/paper_table_metrics_report.json` | 运行生成验证报告 | 否 | 否 | 验证 5 个主对象、21 行论文指标和 11950 行 JSONL 口径 | ignored `runs/` 输出，不进入 GitHub 或完整包 SHA256 |
| 新生成 | `docs/stage_reviews/STAGE_11K_PAPER_TABLE_METRICS_REPRO_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 11K 验收 | 写明命令、结果、说明通过行和边界 |
| 修改 | `README.md`、`MANIFEST_GITHUB.md`、`MANIFEST_FULL_BUNDLE.md` | 修改 | 是 | 是 | 同步用户可见仓库状态 | 当前完整测试集合为 104 个；表格指标已程序化验证 |
| 修改 | `docs/repro_audit/PAPER_REPRO_TARGET_MATRIX.md`、`docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md`、`docs/repro_audit/REPRO_COMMAND_RESULTS.md`、`docs/repro_audit/TEST_REPRO_COMMAND_PLAN.md`、`docs/repro_audit/REPRO_AUDIT_PLAN.md` | 修改 | 是 | 是 | 同步测试复现口径和阶段 11K 状态 | 明确表格为完整 478x25 协议，图件为最终 selected-patch 口径 |
| 修改 | `docs/REPRODUCTION_REPORT.md`、`docs/DEPENDENCY_AUDIT.md`、`docs/repro_audit/ENVIRONMENT_AUDIT.md` | 修改 | 是 | 是 | 同步测试数量 | 阶段 11K 后当前完整测试集合为 104 个 |
| 修改 | `results_reference/README.md`、`paper_artifacts/scripts/README.md` | 修改 | 是 | 是 | 同步结果和图件脚本说明 | 表格验证脚本与最终图件脚本边界保持一致 |
| 修改 | `docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 登记阶段 11K 状态 | 阶段 11 标记为已完成第二十批 |
| 修改 | `docs/MIGRATION_LOG.md`、`docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 11K 操作 | 本轮未运行训练、量化、重建或全量 fixed-grid eval |

## 阶段 12A：仓库结构瘦身审计

| 来源 | 目标 | 动作 | GitHub | 完整包 | 原因 | 备注 |
| --- | --- | --- | --- | --- | --- | --- |
| 新生成 | `docs/repro_audit/REPO_STRUCTURE_SLIMMING_AUDIT.md` | 生成 | 是 | 是 | 记录仓库结构、目录职责和瘦身候选 | 只列保留/删除/归档候选，不直接删除文件 |
| 新生成 | `docs/stage_reviews/STAGE_12A_REPO_STRUCTURE_SLIMMING_AUDIT_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 12A 验收 | 写明审计依据、主要结论、删除候选和后续验证 |
| 修改 | `docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 登记阶段 12A 状态 | 阶段 12 标记为已完成第一批 |
| 修改 | `MANIFEST_GITHUB.md`、`MANIFEST_FULL_BUNDLE.md` | 修改 | 是 | 是 | 同步公开仓库和完整包清单 | 阶段 12A 未新增大文件或 SHA256 |
| 修改 | `docs/MIGRATION_LOG.md`、`docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 12A 操作 | 本轮未运行训练、量化、重建或图件生成 |

## 阶段 12B：文件职责总表与瘦身执行计划

| 来源 | 目标 | 动作 | GitHub | 完整包 | 原因 | 备注 |
| --- | --- | --- | --- | --- | --- | --- |
| 新生成 | `docs/repro_audit/REPO_FILE_RESPONSIBILITY_MAP.md` | 生成 | 是 | 是 | 记录目录和关键文件职责 | 覆盖源码、配置、结果、图件、测试、文档和 ignored 本地内容 |
| 新生成 | `docs/repro_audit/SLIMMING_EXECUTION_PLAN.md` | 生成 | 是 | 是 | 固化后续实际瘦身批次 | 包含 `.gitkeep`、图件脚本、历史文档、结果配置和论文源码格式整理 |
| 新生成 | `docs/stage_reviews/STAGE_12B_FILE_RESPONSIBILITY_AND_SLIMMING_PLAN_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 12B 验收 | 本阶段只新增文档，不删除文件 |
| 修改 | `docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 登记阶段 12B 状态 | 阶段 12 标记为已完成第二批 |
| 修改 | `MANIFEST_GITHUB.md`、`MANIFEST_FULL_BUNDLE.md` | 修改 | 是 | 是 | 同步公开仓库和完整包清单 | 阶段 12B 未新增大文件或 SHA256 |
| 修改 | `docs/MIGRATION_LOG.md`、`docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 12B 操作 | 本轮未运行训练、量化、重建或图件生成 |

## 阶段 12B 补充：图件脚本瘦身依赖复核

| 来源 | 目标 | 动作 | GitHub | 完整包 | 原因 | 备注 |
| --- | --- | --- | --- | --- | --- | --- |
| 新生成 | `docs/repro_audit/FIGURE_SCRIPT_SLIMMING_IMPACT_AUDIT.md` | 生成 | 是 | 是 | 记录图件脚本瘦身依赖关系 | 确认最终 selected-patch 脚本仍依赖历史 W4A32/W4A8 helper 和 W4A4 元信息 |
| 新生成 | `docs/stage_reviews/STAGE_12B_FIGURE_SCRIPT_DEPENDENCY_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 12B 补充验收 | 明确 full-shot 可降级，但历史 helper 目录不能直接删除 |
| 修改 | `docs/repro_audit/SLIMMING_EXECUTION_PLAN.md` | 修改 | 是 | 是 | 修正图件脚本瘦身策略 | 将 `ch4_2_exp01`、`ch4_3_exp01`、`ch4_3_exp02` 调整为先重构或最小保留 |
| 修改 | `docs/repro_audit/REPO_FILE_RESPONSIBILITY_MAP.md` | 修改 | 是 | 是 | 同步文件职责判断 | 将历史 helper 目录标记为当前最终图脚本依赖 |
| 修改 | `docs/repro_audit/REPO_STRUCTURE_SLIMMING_AUDIT.md` | 修改 | 是 | 是 | 同步结构瘦身判断 | 避免把“非最终入口”误写为“可直接删除” |
| 修改 | `MANIFEST_GITHUB.md`、`MANIFEST_FULL_BUNDLE.md`、`docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 同步公开仓库、完整包和阶段索引 | 阶段 12 标记为已完成第三批 |
| 修改 | `docs/MIGRATION_LOG.md`、`docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 12B 补充操作 | 本轮未删除文件，未修改完整包大文件 |

## 阶段 12B-1：冗余目录锚点清理

| 来源 | 目标 | 动作 | GitHub | 完整包 | 原因 | 备注 |
| --- | --- | --- | --- | --- | --- | --- |
| 新仓库冗余目录锚点 | `configs/.gitkeep`、`data/manifests/.gitkeep`、`results_reference/metrics/.gitkeep`、`results_reference/paper_tables/.gitkeep`、`results_reference/summaries/.gitkeep`、`paper_artifacts/scripts/.gitkeep`、`paper_artifacts/final_figures/.gitkeep`、`scripts/.gitkeep` | 删除 | 否 | 否 | 所在目录已有其它 Git 跟踪文件 | 只删除无功能锚点，不影响目录存在 |
| 新生成 | `docs/stage_reviews/STAGE_12B_GITKEEP_CLEANUP_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 12B-1 验收 | 写明删除文件、保留文件、验证和边界 |
| 修改 | `docs/repro_audit/SLIMMING_EXECUTION_PLAN.md` | 修改 | 是 | 是 | 标记 12B-1 已完成 | 当前推荐顺序转向图件脚本和文档瘦身 |
| 修改 | `docs/repro_audit/REPO_FILE_RESPONSIBILITY_MAP.md` | 修改 | 是 | 是 | 移除已删除锚点职责项 | 继续保留完整包挂载目录 `.gitkeep` |
| 修改 | `docs/repro_audit/REPO_STRUCTURE_SLIMMING_AUDIT.md` | 修改 | 是 | 是 | 同步已清理状态 | 8 个冗余 `.gitkeep` 从候选变为已删除 |
| 修改 | `MANIFEST_GITHUB.md`、`MANIFEST_FULL_BUNDLE.md`、`docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 同步公开仓库、完整包和阶段索引 | 阶段 12 标记为已完成第四批 |
| 修改 | `docs/MIGRATION_LOG.md`、`docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 12B-1 操作 | 本轮未修改完整包大文件 |

## 阶段 12B-2A：selected-patch 最终图脚本独立化

| 来源 | 目标 | 动作 | GitHub | 完整包 | 原因 | 备注 |
| --- | --- | --- | --- | --- | --- | --- |
| `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py` | 同路径 | 修改 | 是 | 是 | 解除最终图脚本对历史 helper 的动态导入依赖 | 默认改为读取自身 `experiment_info.json`，并内置必要推理/metric/manifest/display helper |
| `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/experiment_info.json` | 同路径 | 修改 | 是 | 是 | 将三类最终图 source artifacts 并入最终实验元信息 | 不再默认引用三个历史 `experiment_info.json` |
| `tests/test_paper_artifact_selected_patch_visual_recovery.py` | 同路径 | 修改 | 是 | 是 | 增加独立化回归测试 | 确认脚本源码不含历史目录名，默认参数读取最终实验元信息 |
| 新生成 | `docs/stage_reviews/STAGE_12B_SELECTED_PATCH_SCRIPT_INDEPENDENCE_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 12B-2A 验收 | 写明命令、输出、SHA256 对照和后续删除/归档边界 |
| 修改 | `docs/repro_audit/FIGURE_SCRIPT_SLIMMING_IMPACT_AUDIT.md` | 修改 | 是 | 是 | 更新图件脚本瘦身影响结论 | 历史专用图件目录不再是最终脚本依赖 |
| 修改 | `docs/repro_audit/SLIMMING_EXECUTION_PLAN.md` | 修改 | 是 | 是 | 更新 12B-2 执行状态 | 策略 A 标记为已完成，下一步转入删除/归档清单 |
| 修改 | `docs/repro_audit/REPO_FILE_RESPONSIBILITY_MAP.md` | 修改 | 是 | 是 | 更新文件职责判断 | 三个历史图件目录改为删除或归档候选 |
| 修改 | `paper_artifacts/FIGURE_SOURCE_MAP.md` | 修改 | 是 | 是 | 同步最终图件入口 | 最终闭合脚本不再列历史脚本为依赖入口 |
| 修改 | `MANIFEST_GITHUB.md`、`MANIFEST_FULL_BUNDLE.md`、`docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 同步公开仓库、完整包和阶段索引 | 阶段 12 标记为已完成第五批 |
| ignored 完整包资产挂载 | `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/candidates/*/v004` | 运行生成候选图 | 否 | 否 | 验证独立化后的最终图复现能力 | 三张 combined PNG 与论文最终 PNG SHA256 一致；输出不进入 GitHub 或完整包 SHA256 |
| 修改 | `docs/MIGRATION_LOG.md`、`docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 12B-2A 操作 | 本轮未删除历史目录，未修改完整包大文件 |

## 阶段 12B-2B：图件目录删除/归档候选清单

| 来源 | 目标 | 动作 | GitHub | 完整包 | 原因 | 备注 |
| --- | --- | --- | --- | --- | --- | --- |
| 新生成 | `docs/repro_audit/FIGURE_DIRECTORY_CLEANUP_CANDIDATES.md` | 生成 | 是 | 是 | 列出非最终图件目录删除/归档候选 | 记录 6 个候选目录、44 个 Git 跟踪文件、ignored 输出边界和后续同步范围 |
| 新生成 | `docs/stage_reviews/STAGE_12B_FIGURE_DIRECTORY_CLEANUP_CANDIDATES_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 12B-2B 验收 | 本阶段不删除、不移动、不重命名文件 |
| 修改 | `docs/repro_audit/REPO_STRUCTURE_SLIMMING_AUDIT.md` | 修改 | 是 | 是 | 更新图件脚本瘦身判断 | 历史 W4A32/W4A8/W4A4 图件目录不再是最终脚本依赖 |
| 修改 | `docs/repro_audit/SLIMMING_EXECUTION_PLAN.md` | 修改 | 是 | 是 | 指向删除/归档候选清单 | 后续实际删除或归档需用户确认 |
| 修改 | `docs/repro_audit/REPO_FILE_RESPONSIBILITY_MAP.md` | 修改 | 是 | 是 | 同步图件目录职责判断 | 6 个非最终图件目录以后续候选清单为准 |
| 修改 | `MANIFEST_GITHUB.md`、`MANIFEST_FULL_BUNDLE.md`、`docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 同步公开仓库、完整包和阶段索引 | 阶段 12 标记为已完成第六批 |
| 修改 | `docs/MIGRATION_LOG.md`、`docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 12B-2B 操作 | 本轮未修改运行代码、测试代码或完整包大文件 |

## 阶段 12B-2C：图件目录实际瘦身执行计划

| 来源 | 目标 | 动作 | GitHub | 完整包 | 原因 | 备注 |
| --- | --- | --- | --- | --- | --- | --- |
| 新生成 | `docs/repro_audit/FIGURE_DIRECTORY_CLEANUP_EXECUTION_PLAN.md` | 生成 | 是 | 是 | 将 6 个非最终图件目录候选转化为可执行删除计划 | 阶段 12B-2C 当时拆成两批执行；阶段 14B 已更正为合并执行 |
| 新生成 | `docs/stage_reviews/STAGE_12B_FIGURE_DIRECTORY_CLEANUP_EXECUTION_PLAN_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 12B-2C 验收 | 本阶段不删除、不移动、不重命名文件 |
| 修改 | `docs/repro_audit/SLIMMING_EXECUTION_PLAN.md` | 修改 | 是 | 是 | 同步实际瘦身策略 | 指向 12B-2C 执行计划 |
| 修改 | `docs/repro_audit/FIGURE_DIRECTORY_CLEANUP_CANDIDATES.md` | 修改 | 是 | 是 | 补充候选清单后续方案 | 阶段 12B-2C 当时标明两批执行；阶段 14B 已更正为合并执行 |
| 修改 | `MANIFEST_GITHUB.md`、`MANIFEST_FULL_BUNDLE.md`、`docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 同步公开仓库、完整包和阶段索引 | 阶段 12 标记为已完成第七批 |
| 修改 | `docs/MIGRATION_LOG.md`、`docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 12B-2C 操作 | 本轮未修改运行代码、测试代码或完整包大文件 |

## 阶段 12B-2D：公开图件命令入口降级

| 来源 | 目标 | 动作 | GitHub | 完整包 | 原因 | 备注 |
| --- | --- | --- | --- | --- | --- | --- |
| 修改 | `paper_artifacts/scripts/README.md` | 修改 | 是 | 是 | 降低公开图件命令入口复杂度 | 当前主要命令只保留最终 selected-patch 图脚本和通用 grid 可视化辅助入口 |
| 修改 | `paper_artifacts/FIGURE_SOURCE_MAP.md` | 修改 | 是 | 是 | 同步图件目录状态 | common 辅助图件目录标注为非最终辅助和删除候选 |
| 修改 | `docs/PAPER_REPRO_MAPPING.md` | 修改 | 是 | 是 | 修正论文图件复现资产映射 | 三张最终量化图统一指向最终 selected-patch 脚本 |
| 修改 | `docs/repro_audit/SCRIPT_COVERAGE_AUDIT.md` | 修改 | 是 | 是 | 区分历史覆盖记录和当前公开入口 | 历史图件脚本标注为不作为当前公开入口 |
| 修改 | `docs/repro_audit/REPRO_COMMAND_RESULTS.md` | 修改 | 是 | 是 | 保留历史命令结果并补充当前入口说明 | 历史命令不再作为当前公开入口 |
| 新生成 | `docs/stage_reviews/STAGE_12B_FIGURE_COMMAND_ENTRY_CLEANUP_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 12B-2D 验收 | 本阶段不删除、不移动、不重命名文件 |
| 修改 | `MANIFEST_GITHUB.md`、`MANIFEST_FULL_BUNDLE.md`、`docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 同步公开仓库、完整包和阶段索引 | 阶段 12 标记为已完成第八批 |
| 修改 | `docs/MIGRATION_LOG.md`、`docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 12B-2D 操作 | 本轮未修改运行代码、测试代码或完整包大文件 |

## 阶段 12B-2E：剩余审计文档图件入口口径统一

| 来源 | 目标 | 动作 | GitHub | 完整包 | 原因 | 备注 |
| --- | --- | --- | --- | --- | --- | --- |
| 修改 | `docs/repro_audit/ENVIRONMENT_AUDIT.md` | 修改 | 是 | 是 | 同步当前入口与测试数量口径 | 阶段 12B-2A 后当时完整测试集合为 105 个，阶段 13A 后当前值已更新为 108 个；补充最终三类量化图样本组 |
| 修改 | `docs/repro_audit/FULL_BUNDLE_AUDIT.md` | 修改 | 是 | 是 | 同步完整包图件复现入口边界 | 明确 single-shot/full-shot 非最终论文图，selected-patch 样本组不完全相同 |
| 修改 | `docs/REPRODUCTION_FULL_REPORT.md` | 修改 | 是 | 是 | 同步完整复现报告图件口径 | 补充最终论文图不含 full-shot 和三类样本组表 |
| 修改 | `docs/repro_audit/SCRIPT_COVERAGE_AUDIT_PLAN.md` | 修改 | 是 | 是 | 同步脚本覆盖计划优先级 | full-shot 标为历史辅助脚本；表格仍按 478x25 fixed-grid 协议 |
| 新生成 | `docs/stage_reviews/STAGE_12B_FIGURE_AUDIT_ENTRY_ALIGNMENT_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 12B-2E 验收 | 记录本轮复核依据、结论、修改文件和边界 |
| 修改 | `MANIFEST_GITHUB.md`、`MANIFEST_FULL_BUNDLE.md`、`docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 同步公开仓库、完整包和阶段索引 | 阶段 12 标记为已完成第九批 |
| 修改 | `docs/MIGRATION_LOG.md`、`docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 12B-2E 操作 | 本轮未修改运行代码、测试代码或完整包大文件 |

## 阶段 13A：论文图表复现闭合验证

| 来源 | 目标 | 动作 | GitHub | 完整包 | 原因 | 备注 |
| --- | --- | --- | --- | --- | --- | --- |
| 新生成 | `scripts/verify_paper_reproduction.py` | 生成 | 是 | 是 | 统一验证论文表格和最终图件 SHA256 | 调用表格验证脚本，检查完整包最终图、可选论文参考图和本地生成图 |
| 新生成 | `tests/test_verify_paper_reproduction.py` | 生成 | 是 | 是 | 增加总验证脚本回归测试 | 覆盖缺失、通过和 SHA256 不匹配路径 |
| ignored 本地输出 | `runs/repro_audit/test_repro/paper_reproduction/paper_reproduction_report.json` | 运行生成 | 否 | 否 | 保存本轮论文图表闭合验证报告 | 总状态 `pass`，不进入 GitHub 或完整包 SHA256 |
| 新生成 | `docs/stage_reviews/STAGE_13A_PAPER_REPRODUCTION_CLOSURE_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 13A 验收 | 写明命令、结果、图表覆盖和边界 |
| 修改 | `README.md`、`scripts/README.md` | 修改 | 是 | 是 | 同步用户可见复现命令 | 新增 `verify_paper_reproduction.py` 用法；测试数更新为 108 |
| 修改 | `MANIFEST_GITHUB.md`、`MANIFEST_FULL_BUNDLE.md`、`docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 同步公开仓库、完整包和阶段索引 | 阶段 13 标记为已完成第一批 |
| 修改 | `docs/MIGRATION_LOG.md`、`docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 13A 操作 | 本轮未修改运行代码以外的大文件资产 |

## 阶段 14A：复现闭合后的仓库瘦身执行基线

| 来源 | 目标 | 动作 | GitHub | 完整包 | 原因 | 备注 |
| --- | --- | --- | --- | --- | --- | --- |
| 新生成 | `docs/repro_audit/REPO_SLIMMING_BASELINE_AFTER_REPRO.md` | 生成 | 是 | 是 | 固定阶段 13A 后的仓库瘦身执行基线 | 阶段 14A 当时记录 14B-1 到 14E；阶段 14B 已更正为合并图件瘦身批次 |
| 新生成 | `docs/stage_reviews/STAGE_14A_REPO_SLIMMING_BASELINE_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 14A 验收 | 本阶段不删除、不移动、不重命名文件 |
| 修改 | `docs/repro_audit/SLIMMING_EXECUTION_PLAN.md` | 修改 | 是 | 是 | 将阶段 12 的旧推荐顺序更新为阶段 14 执行批次 | 阶段 14A 当时推荐先执行 14B-1；阶段 14B 已更正为不单独执行 |
| 修改 | `docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 同步阶段索引 | 阶段 14 标记为已完成第一批 |
| 修改 | `docs/MIGRATION_LOG.md`、`docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 14A 操作 | 实际删除仍需用户确认 |

## 阶段 14B：图件瘦身预检与论文图件口径复核

| 来源 | 目标 | 动作 | GitHub | 完整包 | 原因 | 备注 |
| --- | --- | --- | --- | --- | --- | --- |
| 只读查询 `paper/main.tex`、最终图脚本和原仓库 selected-patch manifest | 无新资产 | 查询 | 否 | 否 | 复核最终论文图件是否使用 full-shot，以及三张量化图的最终 patch 组 | 原仓库只读；确认 W4A8 patch 组不同于 W4A32/W4A4 |
| 新生成 | `docs/stage_reviews/STAGE_14B_FIGURE_SLIMMING_PREFLIGHT_REVIEW.md` | 生成 | 是 | 是 | 记录阶段 14B 预检验收 | 本阶段不删除文件，只记录断引用风险和修正后的合并瘦身建议 |
| 修改 | `docs/repro_audit/REPO_SLIMMING_BASELINE_AFTER_REPRO.md` | 修改 | 是 | 是 | 修正阶段 14A 后续执行基线 | 明确最终论文图不包含 single-shot/full-shot，表格仍为完整 478x25 口径 |
| 修改 | `docs/repro_audit/SLIMMING_EXECUTION_PLAN.md` | 修改 | 是 | 是 | 修正后续瘦身顺序 | 不再推荐单独执行 14B-1，改为合并图件瘦身批次 |
| 修改 | `docs/repro_audit/FIGURE_DIRECTORY_CLEANUP_CANDIDATES.md`、`docs/repro_audit/FIGURE_DIRECTORY_CLEANUP_EXECUTION_PLAN.md`、`docs/stage_reviews/STAGE_12B_FIGURE_DIRECTORY_CLEANUP_EXECUTION_PLAN_REVIEW.md`、`docs/stage_reviews/STAGE_14A_REPO_SLIMMING_BASELINE_REVIEW.md` | 修改 | 是 | 是 | 标记早期两批删除计划已被 14B 预检更正 | 避免留下 full-shot 辅助脚本断引用 |
| 修改 | `MANIFEST_GITHUB.md`、`MANIFEST_FULL_BUNDLE.md`、`docs/STAGE_REVIEW_INDEX.md` | 修改 | 是 | 是 | 同步公开仓库、完整包和阶段索引 | 阶段 14 标记为已完成第二批 |
| 修改 | `docs/MIGRATION_LOG.md`、`docs/MIGRATION_MANIFEST.md` | 修改 | 是 | 是 | 记录阶段 14B 操作 | 实际删除仍需用户确认 |
