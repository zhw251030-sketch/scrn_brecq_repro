# 阶段 11F 环境与依赖复核

日期：2026-06-10

## 目标

本阶段检查精简复现环境是否足以支撑当前仓库的短时间验证和命令入口。检查对象是新仓库 `environment.yml`、`requirements.txt`、源码 import、单元测试、核心 CLI 和图件脚本帮助入口。

本阶段不运行 SCRN 全量训练、BRECQ 长时间量化、fixed-grid eval 或图件生成。

## 环境来源

用户手动创建了独立测试环境：

```bash
conda create -n test python=3.10 pip -y
conda activate test
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

该 `test` 环境只用于阶段 11F 审计，不代表公开仓库必须把环境名称改为 `test`。当前 `environment.yml` 仍保留阶段 9A 的精简复现环境定义。

## 版本确认

命令：

```bash
conda run -n test python -B -c "import sys, torch, numpy, matplotlib, skimage, segyio; print(sys.version.split()[0]); print(torch.__version__); print(numpy.__version__); print(matplotlib.__version__); print(skimage.__version__)"
```

结果：

| 项目 | 版本 |
| --- | --- |
| Python | 3.10.20 |
| torch | 2.10.0+cu128 |
| numpy | 2.2.6 |
| matplotlib | 3.10.8 |
| scikit-image | 0.25.2 |
| segyio | import 通过 |

## 静态依赖扫描

扫描范围：

- `scrn_repro/`
- `scrn_brecq/`
- `tests/`
- `paper_artifacts/experiments/`

结果：

```text
matplotlib
numpy
segyio
skimage
torch
```

结论：当前源码、测试和图件脚本直接导入的外部依赖与 `requirements.txt` / `environment.yml` 一致。

## 运行验证

### 包导入

命令：

```bash
MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B -c "import scrn_repro, scrn_brecq; print('repo import ok')"
```

结果：通过，输出 `repo import ok`。

### 单元测试

命令：

```bash
MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test PYTHONDONTWRITEBYTECODE=1 conda run -n test python -B -m unittest discover -s tests -p "test_*.py"
```

结果：阶段 11F 通过，`Ran 96 tests`，`OK`。阶段 11G 新增 3 个回归测试后通过，`Ran 99 tests`，`OK`。阶段 11H 新增 3 个 selected-patch patch preset 回归测试后通过，`Ran 102 tests`，`OK`。阶段 11K 新增 2 个论文表格验证测试后通过，`Ran 104 tests`，`OK`。阶段 12B-2A 新增 1 个最终图脚本独立化回归测试后通过，`Ran 105 tests`，`OK`。阶段 13A 新增 3 个论文图表闭合验证脚本测试后，当前完整测试集合通过，`Ran 108 tests`，`OK`。

### CLI 与图件脚本入口

阶段 11F 曾检查 22 个 `--help` 入口，全部通过。阶段 12B-2D 后，历史图件脚本不再作为当前公开入口；当前公开图件入口只保留最终 selected-patch 脚本。

阶段 12B-2E 复核最终论文图清单后确认：单炮/full-shot 图件没有进入最终论文图；三张量化视觉图均使用 selected-patch 脚本，但各 figure set 的最终样本组不完全相同。当前公开入口的默认 `--patch-preset paper-final` 应保持：

- W4A32：`test_000376.npy`、`test_000388.npy`、`test_000397.npy`
- W4A8 original：`test_000320.npy`、`test_000344.npy`、`test_000359.npy`
- W4A4 original：`test_000376.npy`、`test_000388.npy`、`test_000397.npy`

| 类别 | 数量 | 结果 |
| --- | --- | --- |
| SCRN CLI | 4 | 通过 |
| BRECQ CLI | 12 | 通过 |
| 图件脚本 | 历史 6 个，当前公开 1 个 | 历史通过，当前入口已降级 |

覆盖入口：

- `scrn_repro.cli.prepare_patches`
- `scrn_repro.cli.train_scrn`
- `scrn_repro.cli.evaluate_scrn_multi`
- `scrn_repro.cli.test_scrn`
- `scrn_brecq.cli.prepare_scrn_paper_datasets`
- `scrn_brecq.cli.prepare_per_patch_normalized_datasets`
- `scrn_brecq.cli.quantize_scrn`
- `scrn_brecq.cli.activation_only_quantize_scrn`
- `scrn_brecq.cli.evaluate_quantized_scrn_grid`
- `scrn_brecq.cli.verify_quantized_scrn`
- `scrn_brecq.cli.evaluate_quantized_scrn`
- `scrn_brecq.cli.evaluate_quantized_scrn_multi`
- `scrn_brecq.cli.visualize_quantized_scrn_grid`
- `scrn_brecq.cli.materialize_ne008h_activation_selectors`
- `scrn_brecq.cli.estimate_deployment_memory`
- `scrn_brecq.cli.profile_quantized_scrn_memory`
- `paper_artifacts/experiments/ch4_common_exp04_selected_patch_visual_recovery/scripts/make_selected_patch_visual_recovery.py`

历史已验证但不再作为当前公开入口的图件脚本：

- `paper_artifacts/experiments/ch4_2_exp01_w4a32_visual_recovery/scripts/make_w4a32_visual_recovery.py`
- `paper_artifacts/experiments/ch4_3_exp01_w4a8_visual_recovery/scripts/make_activation_visual_recovery.py`
- `paper_artifacts/experiments/ch4_common_exp01_testset_clean_patch_atlas/scripts/make_testset_clean_atlas.py`
- `paper_artifacts/experiments/ch4_common_exp02_shot_window_visualization/scripts/make_shot_window_atlas.py`
- `paper_artifacts/experiments/ch4_common_exp03_shots0001_full_shot_recovery/scripts/make_full_shot_recovery.py`

## 运行注意事项

在当前沙箱中，直接导入 Matplotlib 时出现过默认配置目录不可写提示。后续自动化验证建议显式设置：

```bash
export MPLCONFIGDIR=/tmp/mplconfig-scrn-brecq-test
```

这不是项目依赖缺失问题，而是无写权限 home 配置目录下的运行环境问题。

## 结论

- `requirements.txt` 中的精简依赖可以支撑当前仓库导入、单元测试、核心 CLI 和图件脚本帮助入口。
- `environment.yml` / `requirements.txt` 与源码静态导入集合一致。
- 阶段 11F 未发现 P0/P1 环境问题。
- 后续若新增脚本引入其它第三方包，应同步更新 `docs/DEPENDENCY_AUDIT.md`、`environment.yml` 和 `requirements.txt`。

## 未执行内容

- 未从 `environment.yml` 自动创建环境；本轮使用用户手动创建的 `test` 环境验证。
- 未运行 GPU 训练或长时间量化。
- 未运行 fixed-grid eval。
- 未生成图件。
