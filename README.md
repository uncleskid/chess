# Chess Opening Study & Repertoire

Personal chess opening study hub with interactive move-by-move board tools, illustrated Markdown notes, verified SVG diagrams, and importable PGN studies.

## Launch Interactive Tools (Live Web App)

- **[Open Chess Opening Study Hub →](https://uncleskid.github.io/chess/)** *(all openings, filters, and downloads)*
- **[Sicilian Defense: Alapin & Delayed Alapin Interactive Guide →](https://uncleskid.github.io/chess/openings/sicilian-alapin/)** *(10 tabs, 29 step-through lines)*
- **[Caro-Kann Defense: Exchange (`4.Bd3`), Fantasy & Black Interactive Guide →](https://uncleskid.github.io/chess/openings/caro-kann/)** *(17 tabs, 55 step-through lines, White & Black perspectives)*
- **[Scotch Game & Scotch Gambit Interactive Guide →](https://uncleskid.github.io/chess/openings/scotch/)** *(12 tabs, 36 step-through lines, `4.Nxd4` & `4.Bc4`)*

## Openings Index

| Opening | Perspective | Interactive Board Tool | Illustrated Notes | Importable PGN |
| --- | --- | --- | --- | --- |
| **Sicilian: Alapin & Delayed Alapin** (`ECO B22`) | White | [**Launch Interactive Guide →**](https://uncleskid.github.io/chess/openings/sicilian-alapin/) | [`01-common-black-responses.md`](openings/sicilian-alapin/01-common-black-responses.md) | [`alapin-responses.pgn`](openings/sicilian-alapin/alapin-responses.pgn) |
| **Caro-Kann: Exchange (`4.Bd3`), Fantasy & Black** (`ECO B10–B19`) | White & Black | [**Launch Interactive Guide →**](https://uncleskid.github.io/chess/openings/caro-kann/) | [`01-fantasy-and-caro-kann-guide.md`](openings/caro-kann/01-fantasy-and-caro-kann-guide.md) | [`caro-kann.pgn`](openings/caro-kann/caro-kann.pgn) |
| **Scotch Game & Scotch Gambit** (`ECO C44–C45`) | White | [**Launch Interactive Guide →**](https://uncleskid.github.io/chess/openings/scotch/) | [`01-scotch-game-and-gambit.md`](openings/scotch/01-scotch-game-and-gambit.md) | [`scotch-repertoire.pgn`](openings/scotch/scotch-repertoire.pgn) |

*(All HTML tools also work 100% offline—just clone/pull the repo and open [`index.html`](index.html) locally in any browser.)*

## Repository Layout

```text
chess/
├── index.html                                 # Opening Study Hub (published at uncleskid.github.io/chess/)
├── README.md
├── AGENTS.md                                  # Project rules for Antigravity agents
├── .nojekyll                                  # Direct static serving on GitHub Pages
├── openings/
│   ├── sicilian-alapin/
│   │   ├── index.html                         # Self-contained interactive board guide (10 tabs, 29 lines)
│   │   ├── 01-common-black-responses.md       # Illustrated Markdown guide
│   │   ├── alapin-responses.pgn               # Annotated PGN for Lichess / Chess.com import
│   │   └── diagrams/                          # Crisp SVG board diagrams
│   ├── caro-kann/
│   │   ├── index.html                         # Both-perspectives interactive guide (17 tabs, 55 lines)
│   │   ├── 01-fantasy-and-caro-kann-guide.md  # Illustrated Markdown guide (White 4.Bd3 & 3.f3 + Black)
│   │   ├── caro-kann.pgn                      # Annotated 17-chapter PGN for Lichess / Chess.com import
│   │   └── diagrams/                          # 17 verified SVG diagrams (White & Black perspectives)
│   └── scotch/
│       ├── index.html                         # Self-contained interactive board guide (12 tabs, 36 lines)
│       ├── 01-scotch-game-and-gambit.md       # Illustrated Markdown guide (4.Nxd4 & 4.Bc4)
│       ├── scotch-repertoire.pgn              # Annotated 12-chapter PGN for Lichess / Chess.com import
│       └── diagrams/                          # 12 verified SVG diagrams (Scotch Game & Gambit)
└── tools/
    └── render_boards.py                       # Verified move-to-SVG diagram generator
```

## Regenerating Board Diagrams

All SVG diagrams are generated directly from verified UCI move sequences (no hand-typed FENs):

```bash
python3 tools/render_boards.py
```
