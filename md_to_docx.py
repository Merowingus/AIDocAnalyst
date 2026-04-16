"""
md_to_docx.py — Convert a Markdown report to Word (.docx)

Usage:
    python md_to_docx.py <input.md> [output.docx]

If output path is omitted, saves next to the input file with .docx extension.
"""

import sys
from pathlib import Path
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH


def _apply_table_style(table):
    """Built-in Word table style + bold header row."""
    for name in (
        "Medium Shading 1 Accent 1",
        "Light Grid Accent 1",
        "Light Shading Accent 1",
        "Table Grid",
    ):
        try:
            table.style = name
            break
        except KeyError:
            continue
    header = table.rows[0]
    for cell in header.cells:
        for paragraph in cell.paragraphs:
            for run in paragraph.runs:
                run.font.bold = True


def md_to_docx(md_path: Path, docx_path: Path):
    doc = Document()

    # Default style tweaks
    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(11)

    lines = md_path.read_text(encoding="utf-8").splitlines()

    i = 0
    while i < len(lines):
        line = lines[i]

        # Headings
        if line.startswith("### "):
            doc.add_heading(line[4:].strip(), level=3)
        elif line.startswith("## "):
            doc.add_heading(line[3:].strip(), level=2)
        elif line.startswith("# "):
            doc.add_heading(line[2:].strip(), level=1)

        # Horizontal rule
        elif line.strip() in ("---", "***", "___"):
            doc.add_paragraph("─" * 60)

        # Unordered list
        elif line.startswith("- ") or line.startswith("* "):
            doc.add_paragraph(line[2:].strip(), style="List Bullet")

        # Ordered list
        elif len(line) > 2 and line[0].isdigit() and line[1] in ".)" and line[2] == " ":
            doc.add_paragraph(line[3:].strip(), style="List Number")

        # Code block (fenced)
        elif line.startswith("```"):
            code_lines = []
            i += 1
            while i < len(lines) and not lines[i].startswith("```"):
                code_lines.append(lines[i])
                i += 1
            p = doc.add_paragraph("\n".join(code_lines))
            p.style = doc.styles["Normal"]
            run = p.runs[0] if p.runs else p.add_run()
            run.font.name = "Courier New"
            run.font.size = Pt(9)

        # Table (simple | col | col | format)
        elif line.startswith("|"):
            table_lines = []
            while i < len(lines) and lines[i].startswith("|"):
                if not set(lines[i].replace("|", "").replace("-", "").replace(" ", "")) == set():
                    table_lines.append(lines[i])
                i += 1
            if table_lines:
                headers = [c.strip() for c in table_lines[0].split("|")[1:-1]]
                table = doc.add_table(rows=1, cols=len(headers))
                table.style = "Table Grid"
                hdr_cells = table.rows[0].cells
                for j, h in enumerate(headers):
                    hdr_cells[j].text = h
                for row_line in table_lines[1:]:
                    cells = [c.strip() for c in row_line.split("|")[1:-1]]
                    row_cells = table.add_row().cells
                    for j, c in enumerate(cells):
                        if j < len(row_cells):
                            row_cells[j].text = c
                _apply_table_style(table)
            continue

        # Empty line → paragraph break
        elif line.strip() == "":
            doc.add_paragraph("")

        # Regular paragraph
        else:
            doc.add_paragraph(line.strip())

        i += 1

    doc.save(docx_path)
    print(f"Saved: {docx_path}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python md_to_docx.py <input.md> [output.docx]")
        sys.exit(1)

    md_path = Path(sys.argv[1])
    if not md_path.exists():
        print(f"Error: file not found: {md_path}")
        sys.exit(1)

    docx_path = Path(sys.argv[2]) if len(sys.argv) >= 3 else md_path.with_suffix(".docx")
    md_to_docx(md_path, docx_path)
