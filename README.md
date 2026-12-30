# Chess Opening Study & Repertoire

Personal chess opening study hub with interactive move-by-move board tools, illustrated Markdown notes, verified SVG diagrams, and importable PGN studies.

## Interactive Opening Study Hub

- **Hub Page (all openings):** [`index.html`](index.html)
- **Alapin & Delayed Alapin Board Tool:** [`openings/sicilian-alapin/index.html`](openings/sicilian-alapin/index.html)

> **How to use the interactive `.html` tools:**
> - **In your browser via GitHub Pages:** Once GitHub Pages is enabled for this repository (see below), open the live hub at `https://uncleskid.github.io/chess/` or go directly to `https://uncleskid.github.io/chess/openings/sicilian-alapin/`.
> - **Locally (works 100% offline):** Clone or pull this repository and open `index.html` (or any `openings/<slug>/index.html`) directly in any browser—zero build step or internet connection required.

## Openings Index

| Opening | Perspective | Interactive Tool | Illustrated Notes | Importable PGN |
| --- | --- | --- | --- | --- |
| **Sicilian: Alapin & Delayed Alapin** (`ECO B22`) | White | [`index.html`](openings/sicilian-alapin/index.html) | [`01-common-black-responses.md`](openings/sicilian-alapin/01-common-black-responses.md) | [`alapin-responses.pgn`](openings/sicilian-alapin/alapin-responses.pgn) |
| **Caro-Kann Defense** (`ECO B10–B19`) | White & Black | *Planned* | *Planned* | *Planned* |

## Repository Layout

```text
chess/
├── index.html                                 # Opening Study Hub (links to all interactive tools)
├── README.md
├── AGENTS.md                                  # Project rules for Antigravity agents
├── openings/
│   └── sicilian-alapin/
│       ├── index.html                         # Self-contained interactive board guide (10 tabs, 29 lines)
│       ├── 01-common-black-responses.md       # Illustrated Markdown guide
│       ├── alapin-responses.pgn               # Annotated PGN for Lichess / Chess.com import
│       └── diagrams/                          # Crisp SVG board diagrams
└── tools/
    └── render_boards.py                       # Verified move-to-SVG diagram generator
```

## Regenerating Board Diagrams

All SVG diagrams are generated directly from verified UCI move sequences (no hand-typed FENs):

```bash
python3 tools/render_boards.py
```
