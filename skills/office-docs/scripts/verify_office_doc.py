#!/usr/bin/env python3
"""Inspect and optionally render Office deliverables (.docx, .pptx, .xlsx, .pdf).

Uses Python stdlib only for core inspection (zipfile + ElementTree), with
optional LibreOffice (`soffice`) + `pdftoppm` rendering via --render-dir.
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

EXCEL_ERRORS = ("#REF!", "#VALUE!", "#DIV/0!", "#NAME?", "#N/A", "#NUM!")


def local_name(tag: str) -> str:
    return tag.rsplit("}", 1)[-1] if "}" in tag else tag


def inspect_docx(path: Path) -> tuple[list[str], int]:
    lines: list[str] = []
    errors = 0
    with zipfile.ZipFile(path) as zf:
        names = zf.namelist()
        if "word/document.xml" not in names:
            return ["ERROR: missing word/document.xml"], 1
        root = ET.fromstring(zf.read("word/document.xml"))
        paragraphs = [el for el in root.iter() if local_name(el.tag) == "p"]
        tables = [el for el in root.iter() if local_name(el.tag) == "tbl"]
        texts = [el.text for el in root.iter() if local_name(el.tag) == "t" and el.text]
        word_count = len(" ".join(texts).split())
        media = [n for n in names if n.startswith("word/media/")]
        lines.append(f"DOCX paragraphs: {len(paragraphs)} | tables: {len(tables)} | media: {len(media)} | words: ~{word_count}")
        if word_count == 0 and len(media) == 0:
            lines.append("ERROR: document appears empty (0 words, 0 media)")
            errors += 1
    return lines, errors


def inspect_pptx(path: Path) -> tuple[list[str], int]:
    lines: list[str] = []
    errors = 0
    with zipfile.ZipFile(path) as zf:
        slides = sorted(
            n for n in zf.namelist() if re.fullmatch(r"ppt/slides/slide\d+\.xml", n)
        )
        if not slides:
            return ["ERROR: no slides found in ppt/slides/"], 1
        empty_slides: list[str] = []
        for s in slides:
            root = ET.fromstring(zf.read(s))
            chars = sum(len(el.text.strip()) for el in root.iter() if local_name(el.tag) == "t" and el.text)
            if chars == 0:
                empty_slides.append(Path(s).stem)
        lines.append(f"PPTX slides: {len(slides)} | empty: {len(empty_slides)}")
        if empty_slides:
            lines.append(f"WARN: empty text slides: {', '.join(empty_slides)}")
    return lines, errors


def inspect_xlsx(path: Path) -> tuple[list[str], int]:
    lines: list[str] = []
    errors = 0
    with zipfile.ZipFile(path) as zf:
        names = zf.namelist()
        sheets = sorted(
            n for n in names if re.fullmatch(r"xl/worksheets/sheet\d+\.xml", n)
        )
        if not sheets:
            return ["ERROR: no worksheets found in xl/worksheets/"], 1

        sheet_names: list[str] = []
        if "xl/workbook.xml" in names:
            wb = ET.fromstring(zf.read("xl/workbook.xml"))
            sheet_names = [
                el.attrib.get("name", f"sheet{i + 1}")
                for i, el in enumerate(el for el in wb.iter() if local_name(el.tag) == "sheet")
            ]

        formula_count = 0
        found_errors: dict[str, int] = {}
        total_cells = 0
        for s in sheets:
            root = ET.fromstring(zf.read(s))
            for el in root.iter():
                tag = local_name(el.tag)
                if tag == "c":
                    total_cells += 1
                elif tag == "f":
                    formula_count += 1
                elif el.text:
                    for token in EXCEL_ERRORS:
                        if token in el.text:
                            found_errors[token] = found_errors.get(token, 0) + 1

        if "xl/sharedStrings.xml" in names:
            ss_text = zf.read("xl/sharedStrings.xml").decode("utf-8", errors="ignore")
            for token in EXCEL_ERRORS:
                cnt = ss_text.count(token)
                if cnt:
                    found_errors[token] = found_errors.get(token, 0) + cnt

        label = ", ".join(sheet_names) if sheet_names else f"{len(sheets)} sheets"
        lines.append(f"XLSX sheets ({len(sheets)}): {label} | cells: {total_cells} | formulas: {formula_count}")
        if found_errors:
            summary = ", ".join(f"{k}={v}" for k, v in sorted(found_errors.items()))
            lines.append(f"ERROR: Excel formula errors detected: {summary}")
            errors += 1
    return lines, errors


def inspect_pdf(path: Path) -> tuple[list[str], int]:
    lines: list[str] = []
    errors = 0
    pages: int | None = None
    try:
        from pypdf import PdfReader  # type: ignore

        reader = PdfReader(str(path))
        pages = len(reader.pages)
    except Exception:
        data = path.read_bytes()
        matches = re.findall(rb"/Type\s*/Page\b", data)
        pages = len(matches) if matches else None

    if pages is None or pages == 0:
        lines.append("ERROR: could not detect any PDF pages")
        errors += 1
    else:
        lines.append(f"PDF pages: {pages}")
    return lines, errors


def render_to_pngs(path: Path, render_dir: Path) -> list[str]:
    notes: list[str] = []
    render_dir.mkdir(parents=True, exist_ok=True)
    pdf_path = path
    if path.suffix.lower() != ".pdf":
        soffice = shutil.which("soffice") or shutil.which("libreoffice")
        if not soffice:
            return ["SKIP render: LibreOffice (`soffice`) not installed"]
        proc = subprocess.run(
            [soffice, "--headless", "--convert-to", "pdf", str(path), "--outdir", str(render_dir)],
            capture_output=True,
            text=True,
            timeout=120,
        )
        if proc.returncode != 0:
            return [f"WARN render: soffice failed ({proc.returncode}): {proc.stderr.strip()}"]
        pdf_path = render_dir / f"{path.stem}.pdf"

    pdftoppm = shutil.which("pdftoppm")
    if not pdftoppm:
        return [f"SKIP PNG rasterization: `pdftoppm` not installed (PDF ready at {pdf_path})"]
    prefix = render_dir / path.stem
    proc = subprocess.run(
        [pdftoppm, "-png", "-r", "150", str(pdf_path), str(prefix)],
        capture_output=True,
        text=True,
        timeout=120,
    )
    if proc.returncode != 0:
        return [f"WARN rasterize: pdftoppm failed ({proc.returncode}): {proc.stderr.strip()}"]
    pngs = sorted(render_dir.glob(f"{path.stem}-*.png"))
    notes.append(f"Rendered {len(pngs)} PNG page(s) to {render_dir}")
    return notes


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify Office (.docx, .pptx, .xlsx) or PDF deliverables.")
    parser.add_argument("file", help="Path to the .docx, .pptx, .xlsx, or .pdf file")
    parser.add_argument("--render-dir", help="Optional output directory to render PDF/PNG pages via LibreOffice + pdftoppm")
    args = parser.parse_args()

    target = Path(args.file).expanduser().resolve()
    if not target.exists():
        print(f"ERROR: file not found: {target}")
        return 2
    size = target.stat().st_size
    print(f"Inspecting: {target.name} ({size:,} bytes)")
    if size == 0:
        print("ERROR: file is 0 bytes")
        return 1

    ext = target.suffix.lower()
    if ext == ".docx":
        lines, errors = inspect_docx(target)
    elif ext == ".pptx":
        lines, errors = inspect_pptx(target)
    elif ext == ".xlsx":
        lines, errors = inspect_xlsx(target)
    elif ext == ".pdf":
        lines, errors = inspect_pdf(target)
    else:
        print(f"ERROR: unsupported extension {ext!r} (expected .docx, .pptx, .xlsx, .pdf)")
        return 2

    for line in lines:
        print(line)

    if args.render_dir:
        for note in render_to_pngs(target, Path(args.render_dir).expanduser().resolve()):
            print(note)

    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
