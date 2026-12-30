# Chess Opening Study & Repertoire

Personal chess study repository for building opening repertoires, annotated position guides, PGN studies, and verified board diagrams.

## Current Focus: Sicilian Defense — Alapin & Delayed Alapin (White)

- **Guide 1:** [Common Black Responses to the Alapin & Delayed Alapin](openings/sicilian-alapin/01-common-black-responses.md)
- **Importable PGN:** [alapin-responses.pgn](openings/sicilian-alapin/alapin-responses.pgn)
- **Board Diagrams:** [`openings/sicilian-alapin/diagrams/`](openings/sicilian-alapin/diagrams/)
- **Reference Video:** [Mastering the Alapin Sicilian — GM Daniel Naroditsky's Theory Speed Run](https://youtu.be/nkDlJMpLezk)

## Repository Layout

```text
chess/
├── README.md
├── openings/
│   └── sicilian-alapin/
│       ├── 01-common-black-responses.md   # Illustrated opening guide
│       ├── alapin-responses.pgn           # Annotated PGN for Lichess / Chess.com import
│       └── diagrams/                      # Crisp SVG board diagrams
└── tools/
    └── render_boards.py                   # Verified move-to-SVG diagram generator
```

## Regenerating Board Diagrams

All SVG diagrams are generated directly from verified UCI move sequences (no hand-typed FENs):

```bash
python3 tools/render_boards.py
```
