"""量化评估流程复用工具。"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import torch

from scrn_brecq.cli.evaluate_quantized_scrn import (
    build_quant_model_from_checkpoint,
    load_quant_checkpoint,
    normalize_quant_config,
    restore_quantizer_state_shapes,
    select_device,
)


def load_eval_model(checkpoint_path: Path, device: torch.device) -> dict[str, Any]:
    """恢复量化 checkpoint 对应的 QuantModel 和最终量化状态。"""
    checkpoint = load_quant_checkpoint(checkpoint_path)
    quant_config = normalize_quant_config(checkpoint.get("quant_config", {}))
    quant_model = build_quant_model_from_checkpoint(checkpoint)
    state_dict = checkpoint["quant_model_state_dict"]
    restore_quantizer_state_shapes(quant_model, state_dict)
    quant_model.load_state_dict(state_dict, strict=True)
    quant_model.to(device)
    quant_model.eval()

    final_state = checkpoint.get("final_quant_state", {})
    weight_quant = bool(final_state.get("weight_quant", True))
    act_quant = bool(final_state.get("act_quant", quant_config.get("act_quant", False)))
    if act_quant:
        # 与单样本评估保持一致：activation quant 时关闭网络最终输出量化。
        quant_model.disable_network_output_quantization()
    return {
        "checkpoint": checkpoint,
        "quant_config": quant_config,
        "model": quant_model,
        "weight_quant": weight_quant,
        "act_quant": act_quant,
    }


def select_eval_device(device_arg: str, cuda_device_index: int | None = None) -> torch.device:
    """选择评估设备，并支持显式指定 CUDA 设备序号。"""
    if cuda_device_index is None:
        return select_device(device_arg)
    if device_arg != "cuda":
        raise ValueError("--cuda-device-index requires --device cuda.")
    if int(cuda_device_index) < 0:
        raise ValueError(f"--cuda-device-index must be non-negative, got {cuda_device_index}")
    if not torch.cuda.is_available():
        raise RuntimeError("CUDA was requested but torch.cuda.is_available() is False")
    device_count = torch.cuda.device_count()
    if int(cuda_device_index) >= device_count:
        raise ValueError(f"--cuda-device-index {cuda_device_index} is out of range for {device_count} CUDA devices.")
    return torch.device(f"cuda:{int(cuda_device_index)}")
