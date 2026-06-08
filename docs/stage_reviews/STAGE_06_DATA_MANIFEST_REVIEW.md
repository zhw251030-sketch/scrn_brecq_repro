# 阶段 6 验收：数据说明与完整包数据清单

## 基本信息

- 阶段编号：6
- 阶段名称：数据说明与完整包数据清单
- 对应计划：`docs/MIGRATION_PLAN.md` 中“阶段 6：整理数据说明与完整包数据清单”
- 审查日期：2026-06-08

## 阶段目标

本阶段目标是明确数据复现链条和完整包数据边界：

- GitHub 保留数据生成源码、命令入口和小型清单。
- 完整包保留原始 SEG-Y、必要中间数据、最终主线数据集和后续校验和。
- 不将 `.segy`、`.sgy`、`.npy` 或完整大 manifest 提交到 GitHub。

## 完成范围

已迁移数据生成源码：

- `scrn_brecq/data/paper_scrn_datasets.py`
- `scrn_brecq/data/per_patch_normalization.py`
- `scrn_brecq/cli/prepare_scrn_paper_datasets.py`
- `scrn_brecq/cli/prepare_per_patch_normalized_datasets.py`

已补充数据包导出：

- `scrn_brecq/data/__init__.py`

已迁移轻量数据测试：

- `tests/test_paper_scrn_datasets.py`
- `tests/test_per_patch_normalization.py`

已生成数据说明和小型清单：

- `data/README.md`
- `data/manifests/README.md`
- `data/manifests/DATA_PREPARATION.md`
- `data/manifests/raw_segy_sources.csv`
- `data/manifests/final_dataset_summary.csv`

## 迁移后结构

```text
data/
  README.md
  raw_segy/.gitkeep
  intermediate/.gitkeep
  full/.gitkeep
  manifests/
    README.md
    DATA_PREPARATION.md
    raw_segy_sources.csv
    final_dataset_summary.csv
scrn_brecq/
  cli/
    prepare_scrn_paper_datasets.py
    prepare_per_patch_normalized_datasets.py
  data/
    paper_scrn_datasets.py
    per_patch_normalization.py
tests/
  test_paper_scrn_datasets.py
  test_per_patch_normalization.py
```

## 文件足够性判断

| 功能块 | 当前文件 | 是否足够 | 依据 | 后续依赖 |
| --- | --- | --- | --- | --- |
| 原始 SEG-Y 清单 | `raw_segy_sources.csv` | 当前足够 | 已列出五个完整包必需原始文件、字节数和用途 | 阶段 10 实际复制后生成 SHA256 |
| 最终主线数据集 | `final_dataset_summary.csv` | 当前足够 | 已确认 train/cali/test 三个 per-patch absmax 数据集、样本数、大小和来源配比 | 完整包复制数据后验证文件数和 manifest |
| 数据生成流程 | `DATA_PREPARATION.md`、两个 prepare CLI | 当前足够 | 命令使用相对路径，从 `data/raw_segy` 到 `data/intermediate` 再到 `data/full` | 读取 SEG-Y 需要 `segyio` 环境 |
| 数据生成源码 | `paper_scrn_datasets.py`、`per_patch_normalization.py` | 当前足够 | 覆盖 paper-style energy-filtered 数据、stratified calibration 和 per-patch absmax normalization | 不包含旧 stratified 数据路线 |
| 数据测试 | 两个数据测试文件 | 当前足够 | 使用合成数组验证几何、augmentation、energy filter、calibration 和 normalization | 不替代完整数据复制后的校验 |

阶段 6 结论：

- 数据说明、生成代码和完整包数据清单已经足够支撑后续 README 与完整包打包。
- 当前没有把任何真实大数据放入 GitHub。
- 当前还不能宣称完整数据资产已经进入完整包，因为阶段 6 只列清单，不复制大文件。

## 当前可验证内容

已验证：

- 数据准备源码和 CLI 已改为 `scrn_brecq...`、`scrn_repro...` import。
- 默认原始 SEG-Y 路径为 `data/raw_segy`。
- 中间数据默认路径为 `data/intermediate/...`。
- 最终主线数据默认路径为 `data/full/...`。
- 旧包名、本机绝对路径、`SCRN-main` 和 `smoke_check` 在迁移源码与测试中扫描无匹配。
- 数据生成源码和测试可通过静态编译检查。
- `PYTHONDONTWRITEBYTECODE=1 conda run -n quant python -B -m unittest discover -s tests -p 'test_*.py'` 运行 96 个测试，结果为 `OK`。
- `python -m scrn_brecq.cli.prepare_scrn_paper_datasets --help` 检查通过。
- `python -m scrn_brecq.cli.prepare_per_patch_normalized_datasets --help` 检查通过。
- 数据生成模块和 CLI 导入检查通过。
- 大文件扫描、缓存扫描和 `git diff --check` 均无输出。
- 源仓库状态检查无输出，源仓库未被修改。

## 当前不可验证内容

当前不能验证：

- 五个 SEG-Y 文件是否已经进入完整包。
- 三份最终主线 `.npy` 数据集是否已经进入完整包。
- 完整包 `SHA256SUMS.txt` 是否已经生成。
- 从原始 SEG-Y 重新生成最终数据集的耗时流程是否已完整执行。

原因：

- 阶段 6 按协议只迁移源码、说明和清单，不复制大文件，不运行长时间数据生成。

## 明确排除内容

| 来源 | 处理 | 原因 |
| --- | --- | --- |
| `SCRN_BRECQ_app/scrn_repro/datasets/**/*.npy` | 不迁入 GitHub | 大型数据，只进入完整包 |
| `SCRN_BRECQ_app/scrn_repro/datasets/**/manifest.json` | 不迁入 GitHub | train manifest 超过 10 MB，完整包中随数据保留 |
| `Project/SCRN_quant/data/train/*.segy`、`*.sgy` | 不迁入 GitHub | 原始大数据，只进入完整包 |
| `scrn_brecq/data/stratified_scrn_datasets.py` | 不迁移本阶段 | 属于较早数据路线，最终主线使用 paper-style energy-filtered + per-patch absmax |
| `test_stratified_scrn_datasets.py` | 不迁移本阶段 | 对应源码未进入当前主线 |

## 风险与待确认问题

- 完整包实际复制数据前，应再次确认是否只保留最终主线数据集，还是同时保留中间 energy-filtered 数据。
- 如果后续 README 要支持“从原始 SEG-Y 完整重生成”，需要在环境阶段确保 `segyio` 被写入依赖。
- 阶段 10 需要对 raw SEG-Y 和最终数据集 manifest 生成 SHA256 校验。

## 进入下一阶段条件

阶段 6 可以进入阶段 7，前提是用户认可当前数据边界：

- GitHub 只保留数据说明、生成代码和小型清单。
- 完整包再复制原始 SEG-Y、最终数据集和校验和。
- 不为历史数据路线迁移额外脚本或测试。
