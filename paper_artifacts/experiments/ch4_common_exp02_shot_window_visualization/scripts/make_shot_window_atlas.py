"""Generate a clean shot-window atlas for selecting thesis visual examples."""

from __future__ import annotations

import argparse
import csv
from datetime import datetime
import json
import math
import os
from pathlib import Path
import sys
from typing import Any, Iterable, Mapping, Sequence

import numpy as np

os.environ.setdefault("MPLCONFIGDIR", "runs/paper_artifacts/matplotlib_cache")

SCRIPT_PATH = Path(__file__).resolve()
EXPERIMENT_DIR = SCRIPT_PATH.parents[1]
REPO_ROOT = SCRIPT_PATH.parents[4]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scrn_brecq.data.paper_scrn_datasets import (  # noqa: E402
    PAPER_TEST_SOURCES,
    PaperTestSource,
    read_shot_matrices_from_segy,
)


DEFAULT_SEGY_PATH = REPO_ROOT / "data" / "raw_segy" / "shots0001_0200.segy"
DEFAULT_OUTPUT_DIR = EXPERIMENT_DIR / "candidates" / "shot_window_atlas"
DEFAULT_VERSION = 1
DEFAULT_TEST_SHOT_COUNT = 5
DEFAULT_WINDOW_SIZE = (512, 512)
DEFAULT_WINDOW_STEP = (128, 128)
PAGE_ROWS = 4
PAGE_COLS = 6
SELECTION_INDEX_FIELDS = (
    "source",
    "shot_index",
    "window_index",
    "top",
    "left",
    "height",
    "width",
    "absmax",
    "std",
    "visual_score",
    "page",
    "row",
    "col",
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--segy-path", default=str(DEFAULT_SEGY_PATH))
    parser.add_argument("--output-dir", default=str(DEFAULT_OUTPUT_DIR))
    parser.add_argument("--version", type=int, default=DEFAULT_VERSION)
    parser.add_argument("--shot-indices", type=int, nargs="+", default=None)
    parser.add_argument("--window-size", type=int, nargs=2, default=DEFAULT_WINDOW_SIZE, metavar=("HEIGHT", "WIDTH"))
    parser.add_argument("--window-step", type=int, nargs=2, default=DEFAULT_WINDOW_STEP, metavar=("HEIGHT", "WIDTH"))
    parser.add_argument("--rows", type=int, default=PAGE_ROWS)
    parser.add_argument("--cols", type=int, default=PAGE_COLS)
    parser.add_argument("--cmap", default="seismic")
    parser.add_argument("--vmin", type=float, default=-1.0)
    parser.add_argument("--vmax", type=float, default=1.0)
    parser.add_argument("--dpi", type=int, default=220)
    return parser


def main() -> None:
    args = build_parser().parse_args()
    source = default_test_source()
    shot_indices = list(args.shot_indices) if args.shot_indices is not None else default_shot_indices(source)
    window_size = positive_pair(args.window_size, "window_size")
    window_step = positive_pair(args.window_step, "window_step")
    rows = int(args.rows)
    cols = int(args.cols)
    if rows <= 0 or cols <= 0:
        raise ValueError("rows and cols must be positive")

    segy_path = Path(args.segy_path)
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    version = int(args.version)
    version_tag = f"v{version:03d}"

    matrices = read_shot_matrices_from_segy(
        segy_path,
        shot_indices=shot_indices,
        samples=source.samples,
        traces=source.traces,
        normalize=True,
    )
    windows = enumerate_windows(
        matrices,
        shot_indices=shot_indices,
        source_name=source.name,
        window_size=window_size,
        window_step=window_step,
        rows=rows,
        cols=cols,
    )
    pages = paginate(windows, per_page=rows * cols)

    pdf_path = output_dir / f"atlas_shots0001_windows_{version_tag}.pdf"
    png_template = output_dir / f"atlas_shots0001_windows_{version_tag}_page_{{page:03d}}.png"
    index_path = output_dir / f"selection_index_{version_tag}.csv"
    manifest_path = output_dir / f"manifest_{version_tag}.json"

    write_selection_index(index_path, windows)
    page_paths = render_atlas(
        pages,
        matrices_by_shot=dict(zip(shot_indices, matrices)),
        pdf_path=pdf_path,
        png_template=png_template,
        rows=rows,
        cols=cols,
        cmap=str(args.cmap),
        vmin=float(args.vmin),
        vmax=float(args.vmax),
        dpi=int(args.dpi),
        source_name=source.name,
    )
    write_manifest(
        manifest_path,
        version=version,
        segy_path=segy_path,
        output_dir=output_dir,
        source=source,
        shot_indices=shot_indices,
        window_size=window_size,
        window_step=window_step,
        rows=rows,
        cols=cols,
        cmap=str(args.cmap),
        vmin=float(args.vmin),
        vmax=float(args.vmax),
        windows=windows,
        pages=pages,
        page_paths=page_paths,
        pdf_path=pdf_path,
        index_path=index_path,
    )

    print(
        "atlas_version={version_tag} source={source} shots={shots} windows={windows} pages={pages} pdf={pdf} index={index}".format(
            version_tag=version_tag,
            source=source.name,
            shots=",".join(str(index) for index in shot_indices),
            windows=len(windows),
            pages=len(pages),
            pdf=pdf_path,
            index=index_path,
        ),
        flush=True,
    )


def default_test_source() -> PaperTestSource:
    for source in PAPER_TEST_SOURCES:
        if source.name == "Shots0001":
            return source
    raise ValueError("PAPER_TEST_SOURCES does not contain Shots0001")


def default_shot_indices(source: PaperTestSource, *, count: int = DEFAULT_TEST_SHOT_COUNT) -> list[int]:
    start = int(source.train_shots_before_test)
    return list(range(start, start + int(count)))


def positive_pair(values: Sequence[int], name: str) -> tuple[int, int]:
    if len(values) != 2:
        raise ValueError(f"{name} must contain exactly two integers")
    first, second = int(values[0]), int(values[1])
    if first <= 0 or second <= 0:
        raise ValueError(f"{name} values must be positive")
    return first, second


def window_starts(length: int, window: int, step: int) -> list[int]:
    length = int(length)
    window = int(window)
    step = int(step)
    if length < window:
        raise ValueError(f"window={window} exceeds length={length}")
    if step <= 0:
        raise ValueError("step must be positive")
    end = length - window
    starts = list(range(0, end + 1, step))
    if not starts or starts[-1] != end:
        starts.append(end)
    return starts


def enumerate_windows(
    matrices: Sequence[np.ndarray],
    *,
    shot_indices: Sequence[int],
    source_name: str,
    window_size: tuple[int, int],
    window_step: tuple[int, int],
    rows: int,
    cols: int,
) -> list[dict[str, Any]]:
    if len(matrices) != len(shot_indices):
        raise ValueError("matrices and shot_indices must have the same length")
    windows: list[dict[str, Any]] = []
    windows_per_page = int(rows) * int(cols)
    for matrix, shot_index in zip(matrices, shot_indices):
        array = np.asarray(matrix, dtype=np.float32)
        if array.ndim != 2:
            raise ValueError(f"Expected 2D shot matrix, got shape {array.shape}")
        top_starts = window_starts(array.shape[0], window_size[0], window_step[0])
        left_starts = window_starts(array.shape[1], window_size[1], window_step[1])
        for top in top_starts:
            for left in left_starts:
                window = array[top : top + window_size[0], left : left + window_size[1]]
                page_index = len(windows) // windows_per_page
                offset = len(windows) % windows_per_page
                windows.append(
                    {
                        "source": source_name,
                        "shot_index": int(shot_index),
                        "window_index": len(windows),
                        "top": int(top),
                        "left": int(left),
                        "height": int(window_size[0]),
                        "width": int(window_size[1]),
                        "absmax": round(float(np.max(np.abs(window))), 8),
                        "std": round(float(np.std(window)), 8),
                        "visual_score": round(compute_visual_score(window), 8),
                        "page": page_index + 1,
                        "row": (offset // int(cols)) + 1,
                        "col": (offset % int(cols)) + 1,
                    }
                )
    return windows


def compute_visual_score(window: np.ndarray) -> float:
    array = np.asarray(window, dtype=np.float32)
    if array.size == 0 or not np.all(np.isfinite(array)):
        return 0.0
    absmax = float(np.max(np.abs(array)))
    std = float(np.std(array))
    dy = float(np.mean(np.abs(np.diff(array, axis=0)))) if array.shape[0] > 1 else 0.0
    dx = float(np.mean(np.abs(np.diff(array, axis=1)))) if array.shape[1] > 1 else 0.0
    return std + 0.25 * (dx + dy) + 0.05 * absmax


def paginate(items: Sequence[Any], *, per_page: int) -> list[list[Any]]:
    if per_page <= 0:
        raise ValueError("per_page must be positive")
    return [list(items[start : start + per_page]) for start in range(0, len(items), per_page)]


def selection_index_row(window: Mapping[str, Any]) -> dict[str, Any]:
    return {field: window.get(field, "") for field in SELECTION_INDEX_FIELDS}


def write_selection_index(path: str | Path, windows: Iterable[Mapping[str, Any]]) -> None:
    output_path = Path(path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=SELECTION_INDEX_FIELDS)
        writer.writeheader()
        for window in windows:
            writer.writerow(selection_index_row(window))


def render_atlas(
    pages: Sequence[Sequence[Mapping[str, Any]]],
    *,
    matrices_by_shot: Mapping[int, np.ndarray],
    pdf_path: Path,
    png_template: Path,
    rows: int,
    cols: int,
    cmap: str,
    vmin: float,
    vmax: float,
    dpi: int,
    source_name: str,
) -> list[Path]:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.backends.backend_pdf import PdfPages

    page_paths: list[Path] = []
    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    with PdfPages(pdf_path) as pdf:
        for page_index, page_windows in enumerate(pages, start=1):
            fig, axes = plt.subplots(rows, cols, figsize=(cols * 2.25, rows * 2.25), constrained_layout=True)
            flat_axes = list(np.asarray(axes).ravel())
            for axis, window in zip(flat_axes, page_windows):
                panel = extract_window(matrices_by_shot, window)
                axis.imshow(panel, cmap=cmap, vmin=vmin, vmax=vmax, aspect="auto")
                axis.set_title(panel_title(window), fontsize=6.5, pad=2)
                axis.set_xticks([])
                axis.set_yticks([])
            for axis in flat_axes[len(page_windows) :]:
                axis.axis("off")
            fig.suptitle(f"{source_name} clean shot windows - page {page_index:02d}/{len(pages):02d}", fontsize=12)

            page_path = Path(str(png_template).format(page=page_index))
            fig.savefig(page_path, dpi=dpi)
            pdf.savefig(fig)
            plt.close(fig)
            page_paths.append(page_path)
    return page_paths


def extract_window(matrices_by_shot: Mapping[int, np.ndarray], window: Mapping[str, Any]) -> np.ndarray:
    shot_index = int(window["shot_index"])
    matrix = np.asarray(matrices_by_shot[shot_index], dtype=np.float32)
    top = int(window["top"])
    left = int(window["left"])
    height = int(window["height"])
    width = int(window["width"])
    return matrix[top : top + height, left : left + width]


def panel_title(window: Mapping[str, Any]) -> str:
    return "shot={shot} top={top} left={left}\nscore={score:.4f}".format(
        shot=int(window.get("shot_index", 0)),
        top=int(window.get("top", 0)),
        left=int(window.get("left", 0)),
        score=float(window.get("visual_score", 0.0)),
    )


def write_manifest(
    path: str | Path,
    *,
    version: int,
    segy_path: Path,
    output_dir: Path,
    source: PaperTestSource,
    shot_indices: Sequence[int],
    window_size: tuple[int, int],
    window_step: tuple[int, int],
    rows: int,
    cols: int,
    cmap: str,
    vmin: float,
    vmax: float,
    windows: Sequence[Mapping[str, Any]],
    pages: Sequence[Sequence[Mapping[str, Any]]],
    page_paths: Sequence[Path],
    pdf_path: Path,
    index_path: Path,
) -> None:
    manifest = {
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "experiment_id": "ch4_common_exp02_shot_window_visualization",
        "version": f"v{version:03d}",
        "purpose": "clean_shot_window_visual_browsing",
        "source": source.name,
        "source_file": source.filename,
        "source_kind": source.kind,
        "samples": int(source.samples),
        "traces": int(source.traces),
        "train_shots_before_test": int(source.train_shots_before_test),
        "segy_path": relpath_or_str(segy_path),
        "shot_indices": [int(index) for index in shot_indices],
        "normalization": "shot_absmax_after_crop",
        "window_size": [int(window_size[0]), int(window_size[1])],
        "window_step": [int(window_step[0]), int(window_step[1])],
        "window_count": len(windows),
        "page_count": len(pages),
        "rows": int(rows),
        "cols": int(cols),
        "windows_per_page": int(rows) * int(cols),
        "last_page_count": len(pages[-1]) if pages else 0,
        "cmap": cmap,
        "vmin": float(vmin),
        "vmax": float(vmax),
        "output_dir": relpath_or_str(output_dir),
        "pdf": relpath_or_str(pdf_path),
        "png_pages": [relpath_or_str(page_path) for page_path in page_paths],
        "selection_index": relpath_or_str(index_path),
        "windows": [selection_index_row(window) for window in windows],
        "notes": [
            "This atlas is for manual window selection only and is not a final thesis figure.",
            "No low-energy patch filtering is applied when enumerating shot windows.",
            "The follow-up recovery figures must reuse shot_index, top, left, window_size, and degradation seed.",
        ],
    }
    output_path = Path(path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as handle:
        json.dump(manifest, handle, indent=2, ensure_ascii=False)
        handle.write("\n")


def relpath_or_str(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(REPO_ROOT))
    except ValueError:
        return str(path)


if __name__ == "__main__":
    main()
