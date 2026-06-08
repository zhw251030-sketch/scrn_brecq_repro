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
