#!/usr/bin/env python3
"""Pure-stdlib WCAG 2.1 contrast ratio checker for hex pairs and CSS token files."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

HEX_RE = re.compile(r"^#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")
CSS_VAR_RE = re.compile(r"(--[a-zA-Z0-9_-]+)\s*:\s*(#[0-9a-fA-F]{3,6})\b")


def hex_to_rgb(value: str) -> tuple[int, int, int]:
    match = HEX_RE.match(value.strip())
    if not match:
        raise ValueError(f"Unsupported color format {value!r} (expected #RGB or #RRGGBB)")
    raw = match.group(1)
    if len(raw) == 3:
        raw = "".join(ch * 2 for ch in raw)
    return int(raw[0:2], 16), int(raw[2:4], 16), int(raw[4:6], 16)


def relative_luminance(hex_color: str) -> float:
    r, g, b = hex_to_rgb(hex_color)
    channels = []
    for c in (r, g, b):
        s = c / 255.0
        channels.append(s / 12.92 if s <= 0.03928 else ((s + 0.055) / 1.055) ** 2.4)
    return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2]


def contrast_ratio(fg: str, bg: str) -> float:
    l1 = relative_luminance(fg)
    l2 = relative_luminance(bg)
    hi, lo = (l1, l2) if l1 >= l2 else (l2, l1)
    return (hi + 0.05) / (lo + 0.05)


def grade(ratio: float) -> str:
    if ratio >= 7.0:
        return "AAA"
    if ratio >= 4.5:
        return "AA"
    if ratio >= 3.0:
        return "AA-Large/UI"
    return "FAIL"


def check_pair(label: str, fg: str, bg: str, min_ratio: float) -> tuple[str, bool]:
    ratio = contrast_ratio(fg, bg)
    ok = ratio >= min_ratio
    status = "PASS" if ok else "FAIL"
    return f"[{status}] {label} ({fg} on {bg}) -> {ratio:.2f}:1 [{grade(ratio)}]", ok


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit WCAG 2.1 contrast ratios for UI color tokens.")
    parser.add_argument("--pair", action="append", default=[], help="Color pair as '#fg:#bg'")
    parser.add_argument("--css", help="CSS file containing semantic --bg-* / --text-* / --accent-* hex vars")
    parser.add_argument("--min", type=float, default=4.5, help="Minimum required contrast ratio (default: 4.5)")
    args = parser.parse_args()

    if not args.pair and not args.css:
        parser.error("Provide at least one --pair '#fg:#bg' or --css <path>")

    failures = 0
    for item in args.pair:
        if ":" not in item:
            print(f"[ERROR] Invalid --pair {item!r} (expected '#fg:#bg')")
            return 2
        fg, bg = item.split(":", 1)
        line, ok = check_pair("pair", fg.strip(), bg.strip(), args.min)
        print(line)
        if not ok:
            failures += 1

    if args.css:
        css_path = Path(args.css).expanduser().resolve()
        if not css_path.exists():
            print(f"[ERROR] CSS file not found: {css_path}")
            return 2
        text = css_path.read_text(encoding="utf-8")
        tokens = dict(CSS_VAR_RE.findall(text))
        bgs = {k: v for k, v in tokens.items() if "bg-" in k or "canvas" in k or "surface" in k}
        fgs = {k: v for k, v in tokens.items() if "text-" in k or "fg-" in k or "accent" in k}
        if not bgs or not fgs:
            print(f"Found {len(tokens)} hex tokens in {css_path.name}; specify --pair manually if non-standard names are used.")
        for bg_name, bg_hex in sorted(bgs.items()):
            for fg_name, fg_hex in sorted(fgs.items()):
                threshold = 3.0 if "accent" in fg_name else args.min
                line, ok = check_pair(f"{fg_name} on {bg_name}", fg_hex, bg_hex, threshold)
                print(line)
                if not ok:
                    failures += 1

    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
