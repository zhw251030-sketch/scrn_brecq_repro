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
