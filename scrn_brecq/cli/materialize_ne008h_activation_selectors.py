"""Materialize NE008H selector-search results as NE009 activation configs."""

from __future__ import annotations

import argparse
from datetime import datetime
import json
from pathlib import Path
from typing import Any, Iterable, Mapping, Sequence

from scrn_brecq.quant.activation_diagnostics import infer_quantizer_structure


ALL_NE009_OBJECT_IDS = (
    "w4a4-fixed",
    "ne006r-fixed",
    "ne007b-fixed",
    "ne007a-fixed",
    "ne007g-fixed",
    "ne007i-fixed",
    "ne007c-fixed",
    "w4a8-fixed",
    "budget-500",
    "budget-640",
    "budget-680",
)
DEFAULT_NE008H_RUN_DIRS = (
    Path(
        "runs/scrn_brecq/activation_quantization/"
        "NE008_memory_profiling/multi_baseline_a8_search/"
        "20260518_130544_ne008h_1_baseline_low_mid_protocol_v1_budget_resolved"
    ),
    Path(
        "runs/scrn_brecq/activation_quantization/"
        "NE008_memory_profiling/multi_baseline_a8_search/"
        "20260518_132947_ne008h_2_budget_sweep_protocol_v1_budget_fill_final"
    ),
    Path(
        "runs/scrn_brecq/activation_quantization/"
        "NE008_memory_profiling/multi_baseline_a8_search/"
        "20260518_133757_ne008h_3_high_quality_baseline_protocol_v1"
    ),
)
DEFAULT_OUTPUT_DIR = Path("configs/activation_quantization/ne009")
NE009_RUN_ROOT = (
    "runs/scrn_brecq/activation_quantization/"
    "NE009_selector_realization_quality_eval/quant"
)
NE009_WEIGHT_RECON_CHECKPOINT = (
    "runs/scrn_brecq/activation_quantization/"
    "NE000_2_normalized_w4a4_activation_reconstruction_probe/inputs/"
    "e007_w4a32_nbitsa4_metadata_seed.pth"
)
NE009_CALIBRATION_DATASET_DIR = (
    "data/full/"
    "scrn_paper5_energy_filtered_perpatch_absmax_cali_1024_stratified"
)
DEFAULT_RANGE_MSE_SHRINK_RATIOS = (
    "1.0,0.999,0.995,0.99,0.98,0.97,0.96,0.95,0.925,0.9,"
    "0.875,0.85,0.8,0.75,0.7,0.65,0.6,0.55,0.5"
)
NE006R_G4_STAGES = {"stage1", "stage4", "stage5"}
LINEAR_PROFILE_ROLES = {"attention_qkv", "attention_proj", "mlp_fc1", "mlp_fc2"}
IMPLICIT_FIRST_LAST_A8_NAMES = ("model.head", "model.stage5.1")


def build_parser() -> argparse.ArgumentParser:
    """Build the NE009 selector materialization parser."""
    parser = argparse.ArgumentParser(description="Materialize NE008H A8 selector results as NE009 configs.")
    parser.add_argument("--output-dir", default=str(DEFAULT_OUTPUT_DIR))
    parser.add_argument("--objects", default=",".join(ALL_NE009_OBJECT_IDS))
    parser.add_argument(
        "--source-run-dir",
        action="append",
        default=None,
        help="NE008H source run directory. May be repeated; defaults to NE008H-1/2/3 formal runs.",
    )
    parser.add_argument("--manifest-name", default="selector_manifest.json")
    return parser


def main() -> None:
    """Materialize requested NE009 selector configs and print a compact audit summary."""
    args = build_parser().parse_args()
    source_run_dirs = tuple(Path(path) for path in args.source_run_dir) if args.source_run_dir else DEFAULT_NE008H_RUN_DIRS
    manifest = materialize_ne008h_activation_selectors(
        output_dir=Path(args.output_dir),
        object_ids=parse_object_ids(args.objects),
        source_run_dirs=source_run_dirs,
        manifest_name=str(args.manifest_name),
    )
    audits = [entry["selector_audit"] for entry in manifest["objects"]]
    missing = sum(len(audit["missing_a8_quantizer_names"]) for audit in audits)
    unexpected = sum(len(audit["unexpected_a8_quantizer_names"]) for audit in audits)
    print(
        f"objects={len(manifest['objects'])} output_dir={manifest['output_dir']} "
        f"manifest={manifest['manifest_path']} selector_audit_missing={missing} "
        f"selector_audit_unexpected={unexpected}",
        flush=True,
    )


def parse_object_ids(text: str) -> list[str]:
    """Parse and validate comma-separated NE009 object ids."""
    object_ids = [part.strip() for part in str(text).split(",") if part.strip()]
    if not object_ids:
        raise ValueError("--objects must contain at least one object id")
    unsupported = [object_id for object_id in object_ids if object_id not in ALL_NE009_OBJECT_IDS]
    if unsupported:
        raise ValueError(f"Unsupported NE009 object id: {unsupported[0]}")
    return object_ids


def materialize_ne008h_activation_selectors(
    *,
    output_dir: Path = DEFAULT_OUTPUT_DIR,
    object_ids: Sequence[str] | None = None,
    source_run_dirs: Sequence[Path] = DEFAULT_NE008H_RUN_DIRS,
    manifest_name: str = "selector_manifest.json",
) -> dict[str, Any]:
    """Generate NE009 activation configs and a selector-realization manifest."""
    selected_object_ids = list(object_ids or ALL_NE009_OBJECT_IDS)
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    source = _load_source_runs(source_run_dirs)
    candidate_universe = _build_candidate_universe(source["candidate_by_label"])
    entries: list[dict[str, Any]] = []
    for object_id in selected_object_ids:
        entry = _build_materialized_object(object_id, source, candidate_universe)
        config = build_activation_config(entry)
        config_path = output_dir / f"{object_id}.json"
        _write_json(config_path, config)
        entry["config_path"] = str(config_path)
        entry["selector_audit"] = audit_materialized_selector(entry, config, candidate_universe)
        entries.append(entry)

    manifest = {
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "experiment": "NE009_selector_realization_quality_eval",
        "boundary": (
            "NE009 selector materialization converts NE008H theoretical deployment estimate "
            "candidates into activation-only config selectors. It does not measure packed backend memory."
        ),
        "source_run_dirs": [str(path) for path in source_run_dirs],
        "output_dir": str(output_dir),
        "candidate_universe": candidate_universe,
        "objects": entries,
    }
    manifest_path = output_dir / manifest_name
    _write_json(manifest_path, manifest)
    manifest["manifest_path"] = str(manifest_path)
    return manifest


def build_activation_config(entry: Mapping[str, Any]) -> dict[str, Any]:
    """Build one activation_only_quantize_scrn config for a materialized selector."""
    object_id = str(entry["object_id"])
    is_upper_anchor = bool(entry.get("is_upper_anchor", False))
    expected_names = list(entry["expected_a8_quantizer_names"])
    range_names = list(entry.get("range_calibration_quantizer_names") or [])
    config: dict[str, Any] = {
        "weight_recon_checkpoint": NE009_WEIGHT_RECON_CHECKPOINT,
        "calibration_dataset_dir": NE009_CALIBRATION_DATASET_DIR,
        "run_root": NE009_RUN_ROOT,
        "run_name": f"ne009_{_slug(object_id)}_selector_realization_g4_a5000_1024cali",
        "device": "cuda",
        "gpus": "",
        "cuda_device_index": None,
        "seed": 1005,
        "num_samples": 1024,
        "batch_size": 16,
        "num_workers": 0,
        "init_batch_size": 64,
        "n_bits_w": 4,
        "n_bits_a": 8 if is_upper_anchor else 4,
        "channel_wise": True,
        "act_quant": True,
        "disable_8bit_head_stem": False,
        "scale_method": "mse",
        "iters_a": 5000,
        "activation_lr": 0.0004,
        "lp_norm": 2.4,
        "activation_range_method": "mse_grid",
        "activation_granularity": "group_wise",
        "activation_group_size": 4,
        "range_mse_shrink_ratios": DEFAULT_RANGE_MSE_SHRINK_RATIOS,
        "range_loss_p": 2.4,
        "range_selector_groups": None if is_upper_anchor else _name_selector_groups(range_names),
        "activation_bitwidth_overrides": []
        if is_upper_anchor
        else [{"n_bits": 8, "selector_groups": _name_selector_groups(expected_names)}],
        "range_max_values_per_layer": 500000,
        "include_output_quantizer": False,
        "distributed": False,
        "asym": True,
        "save_figure": False,
        "skip_act_recon": False,
    }
    return config


def audit_materialized_selector(
    entry: Mapping[str, Any],
    config: Mapping[str, Any],
    candidate_universe: Sequence[Mapping[str, Any]],
) -> dict[str, Any]:
    """Compare expected A8 names with the names selected by the generated config."""
    expected = list(entry["expected_a8_quantizer_names"])
    actual = _actual_a8_names_from_config(config, candidate_universe)
    expected_set = set(expected)
    actual_set = set(actual)
    return {
        "object_id": entry["object_id"],
        "expected_a8_quantizer_names": expected,
        "actual_a8_quantizer_names": actual,
        "missing_a8_quantizer_names": [name for name in expected if name not in actual_set],
        "unexpected_a8_quantizer_names": [name for name in actual if name not in expected_set],
        "expected_count": len(expected),
        "actual_count": len(actual),
    }


def _load_source_runs(source_run_dirs: Sequence[Path]) -> dict[str, Any]:
    candidate_by_label: dict[str, dict[str, Any]] = {}
    candidate_labels_by_object: dict[str, set[str]] = {}
    combined_by_object: dict[str, dict[str, Any]] = {}
    inventory_by_object: dict[str, dict[str, Any]] = {}
    source_run_by_object: dict[str, str] = {}

    for run_dir in source_run_dirs:
        run_dir = Path(run_dir)
        if not run_dir.is_dir():
            raise FileNotFoundError(f"NE008H source run directory does not exist: {run_dir}")
        candidate_rows = _read_json(run_dir / "candidate_inventory.json")["rows"]
        for row in candidate_rows:
            label = str(row["label"])
            object_id = str(row["object_id"])
            candidate_labels_by_object.setdefault(object_id, set()).add(label)
            normalized = _normalize_candidate_row(row)
            previous = candidate_by_label.get(label)
            if previous is not None and previous["name"] != normalized["name"]:
                raise ValueError(f"Candidate label maps to multiple names: {label}")
            candidate_by_label[label] = normalized

        for row in _read_json(run_dir / "combined_policy_summary.json")["rows"]:
            object_id = str(row["object_id"])
            combined_by_object[object_id] = dict(row)
            source_run_by_object[object_id] = str(run_dir)

        for row in _read_json(run_dir / "search_object_inventory.json")["rows"]:
            inventory_by_object[str(row["object_id"])] = dict(row)

    missing = [
        object_id
        for object_id in ALL_NE009_OBJECT_IDS
        if object_id != "w4a8-fixed" and object_id not in combined_by_object
    ]
    if missing:
        raise ValueError(f"Missing NE008H combined policy row for object: {missing[0]}")
    return {
        "candidate_by_label": candidate_by_label,
        "candidate_labels_by_object": candidate_labels_by_object,
        "combined_by_object": combined_by_object,
        "inventory_by_object": inventory_by_object,
        "source_run_by_object": source_run_by_object,
    }


def _build_candidate_universe(candidate_by_label: Mapping[str, Mapping[str, Any]]) -> list[dict[str, Any]]:
    rows_by_name: dict[str, dict[str, Any]] = {}
    label_to_name = _materialized_name_by_label(candidate_by_label)
    for label in _candidate_label_order(candidate_by_label):
        name = label_to_name.get(label)
        if not name:
            continue
        candidate = candidate_by_label[label]
        structure = infer_quantizer_structure(name)
        row = rows_by_name.setdefault(
            name,
            {
                "name": name,
                "stage": structure["stage"],
                "branch": structure["branch"],
                "role": structure["role"],
                "module_type": _module_type_for_candidate(candidate),
                "source_candidate_labels": [],
            },
        )
        row["source_candidate_labels"].append(label)
    return list(rows_by_name.values())


def _build_materialized_object(
    object_id: str,
    source: Mapping[str, Any],
    candidate_universe: Sequence[Mapping[str, Any]],
) -> dict[str, Any]:
    if object_id == "w4a8-fixed":
        all_names = [str(row["name"]) for row in candidate_universe]
        return {
            "object_id": object_id,
            "source": "synthetic_all_a8_upper_anchor",
            "source_run_dir": None,
            "is_upper_anchor": True,
            "expected_a8_candidate_labels": [],
            "ne008h_candidate_a8_quantizer_names": all_names,
            "implicit_a8_quantizer_names": [],
            "expected_a8_quantizer_names": all_names,
            "range_calibration_quantizer_names": all_names,
            "starting_policy_label": "w4a8_all_activation_quantizers",
            "starting_granularity_policy": "all activation quantizers use A8 group-wise g4 metadata",
            "protocol": {
                "estimate_protocol_version": "ne008_theoretical_deployment_estimate_v1",
                "reported_peak_mib": 754.2700,
                "reported_peak_boundary": "theoretical ideal_packed estimate, not packed backend measurement",
            },
        }

    candidate_by_label = source["candidate_by_label"]
    label_to_name = _materialized_name_by_label(candidate_by_label)
    all_labels = set(candidate_by_label)
    currently_a4_labels = set(source["candidate_labels_by_object"].get(object_id, set()))
    starting_a8_labels = all_labels - currently_a4_labels
    combined = dict(source["combined_by_object"][object_id])
    inventory = dict(source["inventory_by_object"][object_id])
    final_labels = starting_a8_labels | {str(label) for label in combined.get("candidate_labels", [])}
    ordered_labels = [label for label in _candidate_label_order(candidate_by_label) if label in final_labels]
    ne008h_names = _dedupe(label_to_name[label] for label in ordered_labels if label in label_to_name)
    implicit_names = _implicit_first_last_a8_names(candidate_universe)
    expected_names = _order_names_by_universe(_dedupe([*ne008h_names, *implicit_names]), candidate_universe)
    range_names = _build_range_names(
        expected_names=expected_names,
        starting_policy_label=str(inventory["starting_policy_label"]),
        candidate_universe=candidate_universe,
    )
    return {
        "object_id": object_id,
        "source": "ne008h_combined_policy_summary",
        "source_run_dir": source["source_run_by_object"][object_id],
        "is_upper_anchor": False,
        "expected_a8_candidate_labels": ordered_labels,
        "ne008h_candidate_a8_quantizer_names": ne008h_names,
        "implicit_a8_quantizer_names": implicit_names,
        "expected_a8_quantizer_names": expected_names,
        "range_calibration_quantizer_names": range_names,
        "starting_policy_label": inventory["starting_policy_label"],
        "starting_granularity_policy": inventory["starting_granularity_policy"],
        "protocol": {
            "estimate_protocol_version": combined.get("estimate_protocol_version"),
            "budget_mib": combined.get("object_budget_mib"),
            "budget_source": combined.get("object_budget_source"),
            "reported_peak_mib": combined.get("reported_peak_mib"),
            "reported_peak_source": combined.get("reported_peak_source"),
            "stage_output_a8_count": combined.get("stage_output_a8_count"),
            "stage_output_conv_a8_count": combined.get("stage_output_conv_a8_count"),
            "module_local_a8_count": combined.get("module_local_a8_count"),
            "total_profiled_module_a8_count": combined.get("total_profiled_module_a8_count"),
            "total_protocol_a8_positions": combined.get("total_protocol_a8_positions"),
            "reported_peak_boundary": "theoretical ideal_packed estimate, not packed backend measurement",
        },
    }


def _build_range_names(
    *,
    expected_names: Sequence[str],
    starting_policy_label: str,
    candidate_universe: Sequence[Mapping[str, Any]],
) -> list[str]:
    names = list(expected_names)
    if starting_policy_label == "ne006r_style_all_a4_g4":
        names.extend(
            str(row["name"])
            for row in candidate_universe
            if row.get("stage") in NE006R_G4_STAGES and row.get("module_type") == "Conv2d"
        )
    return _dedupe(names)


def _actual_a8_names_from_config(
    config: Mapping[str, Any],
    candidate_universe: Sequence[Mapping[str, Any]],
) -> list[str]:
    universe = [dict(row) for row in candidate_universe]
    if int(config.get("n_bits_a", 4)) == 8 and not config.get("activation_bitwidth_overrides"):
        return [str(row["name"]) for row in universe]

    bits_by_name = {str(row["name"]): int(config.get("n_bits_a", 4)) for row in universe}
    if not bool(config.get("disable_8bit_head_stem", False)):
        for name in _implicit_first_last_a8_names(universe):
            bits_by_name[name] = 8
    for override in config.get("activation_bitwidth_overrides") or []:
        selected = _select_universe_rows(universe, override.get("selector_groups"))
        excluded = (
            []
            if override.get("exclude_selector_groups") is None
            else _select_universe_rows(universe, override.get("exclude_selector_groups"))
        )
        excluded_names = {str(row["name"]) for row in excluded}
        for row in selected:
            name = str(row["name"])
            if name not in excluded_names:
                bits_by_name[name] = int(override["n_bits"])
    return [str(row["name"]) for row in universe if bits_by_name[str(row["name"])] == 8]


def _select_universe_rows(
    universe: Sequence[Mapping[str, Any]],
    selector_groups: Any,
) -> list[dict[str, Any]]:
    if selector_groups is None:
        return [dict(row) for row in universe]
    selected_names: set[str] = set()
    for group in selector_groups:
        for row in universe:
            if _row_matches_selector_group(row, group):
                selected_names.add(str(row["name"]))
    return [dict(row) for row in universe if str(row["name"]) in selected_names]


def _row_matches_selector_group(row: Mapping[str, Any], group: Mapping[str, Any]) -> bool:
    for key, value in group.items():
        if key == "name_contains":
            if str(value) not in str(row["name"]):
                return False
        elif str(row.get(key)) != str(value):
            return False
    return True


def _materialized_name_by_label(candidate_by_label: Mapping[str, Mapping[str, Any]]) -> dict[str, str]:
    stage_output_conv_by_stage = {
        str(row["stage"]): str(row["name"])
        for row in candidate_by_label.values()
        if row.get("candidate_kind") == "stage_output_module" and row.get("role") == "stage_output_conv"
    }
    names: dict[str, str] = {}
    for label, row in candidate_by_label.items():
        kind = str(row["candidate_kind"])
        stage = str(row["stage"])
        if kind in {"module_local", "stage_output_module"}:
            names[label] = str(row["name"])
        elif kind == "stage_output" and stage == "head":
            names[label] = str(row["name"])
        elif kind == "stage_output" and stage in stage_output_conv_by_stage:
            names[label] = stage_output_conv_by_stage[stage]
    return names


def _normalize_candidate_row(row: Mapping[str, Any]) -> dict[str, Any]:
    return {
        "label": str(row["label"]),
        "candidate_kind": str(row["candidate_kind"]),
        "stage": str(row["stage"]),
        "role": str(row["role"]),
        "name": str(row["name"]),
        "propagates_live_activation": bool(row.get("propagates_live_activation", False)),
        "description": str(row.get("description", "")),
    }


def _candidate_label_order(candidate_by_label: Mapping[str, Mapping[str, Any]]) -> list[str]:
    return sorted(candidate_by_label, key=lambda label: _candidate_sort_key(candidate_by_label[label]))


def _candidate_sort_key(row: Mapping[str, Any]) -> tuple[int, int, str, str, str]:
    stage_order = {"head": 0, "stage1": 1, "stage2": 2, "stage3": 3, "stage4": 4, "stage5": 5, "tail": 6}
    kind_order = {"stage_output": 0, "stage_output_module": 1, "module_local": 2}
    return (
        stage_order.get(str(row["stage"]), 99),
        kind_order.get(str(row["candidate_kind"]), 99),
        str(row["role"]),
        str(row["name"]),
        str(row["label"]),
    )


def _module_type_for_candidate(candidate: Mapping[str, Any]) -> str:
    if str(candidate.get("role")) in LINEAR_PROFILE_ROLES:
        return "Linear"
    return "Conv2d"


def _implicit_first_last_a8_names(candidate_universe: Sequence[Mapping[str, Any]]) -> list[str]:
    names = {str(row["name"]) for row in candidate_universe}
    return [name for name in IMPLICIT_FIRST_LAST_A8_NAMES if name in names]


def _order_names_by_universe(names: Sequence[str], candidate_universe: Sequence[Mapping[str, Any]]) -> list[str]:
    selected = {str(name) for name in names}
    return [str(row["name"]) for row in candidate_universe if str(row["name"]) in selected]


def _name_selector_groups(names: Iterable[str]) -> list[dict[str, str]]:
    return [{"name_contains": str(name)} for name in names]


def _dedupe(values: Iterable[str]) -> list[str]:
    result: list[str] = []
    seen: set[str] = set()
    for value in values:
        text = str(value)
        if text not in seen:
            result.append(text)
            seen.add(text)
    return result


def _slug(value: str) -> str:
    return str(value).replace("-", "_")


def _read_json(path: Path) -> Any:
    with Path(path).open("r", encoding="utf-8") as handle:
        return json.load(handle)


def _write_json(path: Path, payload: Any) -> None:
    with Path(path).open("w", encoding="utf-8") as handle:
        json.dump(payload, handle, indent=2, sort_keys=True)
        handle.write("\n")


if __name__ == "__main__":
    main()
