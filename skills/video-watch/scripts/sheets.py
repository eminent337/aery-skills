#!/usr/bin/env python3
"""Build timestamp-labeled contact sheets from extracted video frames.

Uses Python stdlib + ffmpeg only so an agent can scan an entire video in 1-3
image reads before zooming into high-resolution individual cue frames.
"""
from __future__ import annotations

import math
import re
import shutil
import subprocess
from functools import lru_cache
from pathlib import Path

from frames import format_time


def parse_grid(grid: str) -> tuple[int, int]:
    m = re.fullmatch(r"\s*(\d+)\s*[xX]\s*(\d+)\s*", grid or "")
    if not m:
        raise ValueError(f"Invalid --sheet grid '{grid}'; expected CxR like 4x3 or 5x3.")
    cols, rows = int(m.group(1)), int(m.group(2))
    if not (1 <= cols <= 8 and 1 <= rows <= 8):
        raise ValueError(f"Grid {cols}x{rows} out of bounds; keep both dimensions between 1 and 8.")
    return cols, rows


@lru_cache(maxsize=2)
def has_drawtext() -> bool:
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        return False
    try:
        res = subprocess.run([ffmpeg, "-hide_banner", "-filters"], capture_output=True, text=True, timeout=15)
        return res.returncode == 0 and bool(re.search(r"\bdrawtext\b", res.stdout + res.stderr))
    except (OSError, subprocess.SubprocessError):
        return False


def _probe_dimensions(path: str) -> tuple[int, int]:
    ffprobe = shutil.which("ffprobe")
    if not ffprobe:
        return 16, 9
    try:
        res = subprocess.run(
            [ffprobe, "-v", "error", "-select_streams", "v:0",
             "-show_entries", "stream=width,height", "-of", "csv=p=0:s=x", path],
            capture_output=True, text=True, timeout=10,
        )
        if res.returncode == 0 and "x" in res.stdout:
            w, h = res.stdout.strip().splitlines()[0].split("x", 1)
            wi, hi = int(w), int(h)
            if wi > 0 and hi > 0:
                return wi, hi
    except (OSError, ValueError, subprocess.SubprocessError):
        pass
    return 16, 9


def _escape_drawtext(text: str) -> str:
    return text.replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")


def build_contact_sheets(
    frames: list[dict],
    out_dir: Path,
    grid: str = "4x3",
    tile_width: int = 360,
) -> list[dict]:
    """Tile frames chronologically into uniform contact-sheet PNGs.

    Returns metadata for each generated sheet including exact row/col -> timestamp mapping.
    """
    if not frames:
        return []
    cols, rows = parse_grid(grid)
    tile_width = max(160, min(960, int(tile_width)))
    out_dir.mkdir(parents=True, exist_ok=True)
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise SystemExit("ffmpeg is required to build contact sheets.")

    src_w, src_h = _probe_dimensions(frames[0]["path"])
    # Preserve aspect ratio across tiles with even pixel dimensions.
    tile_h = max(120, int(round(tile_width * (src_h / src_w) / 2) * 2))
    # Guard against ultra-tall portrait sheets blowing past viewer dimensions.
    if tile_h > 640:
        tile_h = 640

    use_label = has_drawtext()
    per_sheet = cols * rows
    sheets: list[dict] = []

    for s_idx in range(math.ceil(len(frames) / per_sheet)):
        batch = frames[s_idx * per_sheet : (s_idx + 1) * per_sheet]
        sheet_path = out_dir / f"sheet_{s_idx + 1:02d}.png"
        pad = 6

        cmd = [ffmpeg, "-y", "-hide_banner", "-loglevel", "error"]
        filters: list[str] = []
        layout_parts: list[str] = []
        tiles_meta: list[dict] = []

        for idx, frame in enumerate(batch):
            cmd += ["-i", frame["path"]]
            r, c = divmod(idx, cols)
            ts = format_time(frame["timestamp_seconds"])
            scale_pad = (
                f"[{idx}:v]scale={tile_width}:{tile_h}:force_original_aspect_ratio=decrease,"
                f"pad={tile_width}:{tile_h}:(ow-iw)/2:(oh-ih)/2:color=#111318,setsar=1"
            )
            if use_label:
                label = _escape_drawtext(ts)
                scale_pad += (
                    f",drawtext=text='{label}':x=8:y=8:fontsize=18:fontcolor=white:"
                    "box=1:boxcolor=black@0.72:boxborderw=5"
                )
            filters.append(f"{scale_pad}[v{idx}]")
            x = c * (tile_width + pad)
            y = r * (tile_h + pad)
            layout_parts.append(f"{x}_{y}")
            tiles_meta.append({
                "row": r + 1,
                "col": c + 1,
                "timestamp": ts,
                "timestamp_seconds": frame["timestamp_seconds"],
                "frame_path": frame["path"],
                "reason": frame.get("reason", "selected"),
            })

        # xstack requires >= 2 inputs; a single frame just uses the styled output directly.
        if len(batch) == 1:
            fc = filters[0]
            map_label = "[v0]"
        else:
            inputs_str = "".join(f"[v{i}]" for i in range(len(batch)))
            layout_str = "|".join(layout_parts)
            fc = ";".join(filters) + f";{inputs_str}xstack=inputs={len(batch)}:layout={layout_str}:fill=#0b0d12[out]"
            map_label = "[out]"

        cmd += ["-filter_complex", fc, "-map", map_label, "-frames:v", "1", str(sheet_path)]
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        if res.returncode != 0 or not sheet_path.is_file():
            raise SystemExit(f"ffmpeg contact sheet failed: {res.stderr.strip()[:400]}")

        sheets.append({
            "sheet_index": s_idx + 1,
            "path": str(sheet_path),
            "grid": f"{cols}x{rows}",
            "tile_width": tile_width,
            "tile_height": tile_h,
            "tile_count": len(batch),
            "labeled": use_label,
            "tiles": tiles_meta,
        })

    return sheets
