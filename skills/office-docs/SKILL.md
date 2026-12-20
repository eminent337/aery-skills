---
name: office-docs
description: Use when creating, editing, converting, extracting, or visually verifying Office deliverables (.docx, .pptx, .xlsx) or PDFs (.pdf).
---

# Office & Document Engineering (`office-docs`)

High-craft workflow for producing client-ready `.docx`, `.pptx`, `.xlsx`, and `.pdf` deliverables without broken layout, clipped text, hardcoded formulas, or unverified pages.

## 1. Library Selection
- **Word (`.docx`)**: `python-docx` for generation and structured edits; `pandoc` for Markdown/HTML conversion.
- **PowerPoint (`.pptx`)**: `python-pptx` using explicit 16:9 widescreen dimensions (`13.333 x 7.5 in`), consistent grid margins (`0.6 in`), clear visual hierarchy, and max 2–3 content zones per slide.
- **Excel (`.xlsx`)**: `openpyxl` with **live Excel formulas** (`=SUM(...)`, `=AVERAGE(...)`, `=IFERROR(...)`) instead of hardcoded calculated outputs, explicit number formats (`$#,##0.00`, `0.0%`), frozen headers, auto-fitted column widths, and print-fit page setup.
- **PDF (`.pdf`)**: `pypdf` / `pdfplumber` / `pymupdf` (`fitz`) for extraction/merging; `pdftoppm` for rasterizing pages to PNG for visual QA.

## 2. Authoring Standards

### Word (`.docx`)
- Use real Heading styles (`Heading 1`, `Heading 2`, `Normal`) so Table of Contents and outline navigation work.
- Set explicit table column widths, cell padding, header repeat across page breaks (`cantSplit` / `tblHeader`), and `keep_with_next` on headings.
- Embed high-DPI figures (`>= 150–300 DPI`) sized strictly inside page content width (`<= 6.5 in` on Letter with 1 in margins).

### PowerPoint (`.pptx`)
- Keep slide titles action-oriented and concise (<= 1–2 lines, `24–28 pt`).
- Body copy `>= 14 pt`, captions/footnotes `>= 10 pt`, line spacing `1.15–1.25`.
- Never place dark text on dark shapes or overlap chart legends with axis labels.

### Excel (`.xlsx`)
- Separate raw **Inputs**, **Calculations**, and **Summary/Output** tabs where complexity warrants it.
- Color-code conventions (optional financial/engineering standard): blue font for hardcoded inputs, black for same-sheet formulas, green for cross-sheet links.
- Set explicit column widths with safety buffer (`max_len + 4`) to prevent `###` truncation.

### PDF (`.pdf`)
- Verify embedded fonts, page count, non-blank pages, and selectable text after conversion.

## 3. Automated Structural Verification (`scripts/verify_office_doc.py`)
Always run the bundled verifier (works with Python stdlib alone, plus optional `openpyxl`/`pypdf` and `soffice`/`pdftoppm`):

```sh
python3 /home/aryee/aery/ai_agent/.agents/skills/office-docs/scripts/verify_office_doc.py path/to/deliverable.pptx
```

To also convert Office files to PDF and rasterize pages for visual QA:

```sh
python3 /home/aryee/aery/ai_agent/.agents/skills/office-docs/scripts/verify_office_doc.py path/to/deliverable.docx --render-dir /tmp/office-qa
```

The verifier reports:
- File size and non-empty check
- `.pptx`: slide count, empty slides, text character count per slide
- `.docx`: paragraph count, table count, embedded media count, total word estimate
- `.xlsx`: sheet names, row/cell counts, formula count, and Excel error tokens (`#REF!`, `#VALUE!`, `#DIV/0!`, `#NAME?`, `#N/A`, `#NUM!`)
- `.pdf`: page count (via `pypdf`/`pdfinfo` when installed) and raw `/Type /Page` estimate fallback

## 4. Mandatory Visual QA Gate
Before handing back any generated deliverable:
1. Run `verify_office_doc.py` with `--render-dir /tmp/office-qa` when LibreOffice (`soffice`) and `pdftoppm` are installed.
2. Visually inspect the rendered PNG pages (`inspect_image`) to catch text overflow, overlapping charts/shapes, clipped table columns, `#REF!`/`#VALUE!`, or blank trailing pages.
3. Fix any layout/formula defect and re-run verification.
4. Remove temporary `/tmp/office-qa/` artifacts once QA passes.

## 5. Pre-Delivery Checklist
- [ ] Real styles/formulas used (no fake bold headings, no hardcoded totals).
- [ ] `verify_office_doc.py` exited `0` with zero formula errors and zero empty slides/sheets.
- [ ] Rendered PNG pages checked visually (or explicitly noted if `soffice`/`pdftoppm` is unavailable).
- [ ] Output path is exact, readable, and free of stray temp files.
