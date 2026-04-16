# AIDocAnalyst — Design Spec

Date: 2026-04-09

## Overview

Workflow for solving Electrical Engineering research and analysis tasks directly in Claude Code. Tasks involve searching and processing information from PDFs, Word documents, web sources, and CAD drawings (PDF or screenshots of .dwg files).

## Workflow

1. User initiates a task — either types the request in Claude Code chat, or places `Input/Request.md` in the task folder
2. Claude reads the request, processes all files in `Input/`, searches the web if needed, analyzes CAD screenshots visually
3. Claude saves `Output/report.md` with findings
4. Claude runs `md_to_docx.py` to produce `Output/report.docx`
5. If a reusable pattern is spotted, Claude proposes a marker → added to `markers.md`

## Folder Structure

```
AIDocAnalyst/
├── Task N/
│   ├── Input/
│   │   ├── Request.md       ← optional written request
│   │   └── <files>          ← PDF, Word, DWG screenshots, etc.
│   └── Output/
│       ├── report.md
│       └── report.docx
├── markers.md               ← growing collection of output markers
├── md_to_docx.py            ← md → docx converter script
└── CLAUDE.md
```

## Input Sources

| Source | How |
|--------|-----|
| PDF | `pdfplumber` |
| Word (.docx) | `python-docx` |
| CAD (.dwg) | User provides screenshot → Claude analyzes visually |
| Web | Claude searches freely or follows user-provided URLs |

## Output Format

- Primary: `report.md` — readable in any editor
- Secondary: `report.docx` — generated via `md_to_docx.py` using `python-docx`
- Report structure adapts to task type (lookup, comparison, extraction, compliance check, drawing explanation, etc.)

## Markers System

- Markers are optional tags added to the request to help Claude structure the output
- Discovered organically during real tasks — Claude proposes, user approves
- Stored in `markers.md` at project root
- Example future markers: `[сравнение]`, `[норматив]`, `[чертёж]`, `[спецификация]`

## Task Types (known so far)

- Find a specific value / parameter
- Compare data across multiple sources
- Extract a table or specification from a document
- Check compliance with standards (ГОСТ, IEC, IEEE)
- Explain what is shown on a drawing
- (More to be discovered during work)
