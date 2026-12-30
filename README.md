# Chess Opening Study & Repertoire

Personal chess opening study hub with interactive move-by-move board tools, illustrated Markdown notes, verified SVG diagrams, and importable PGN studies.

## Launch Interactive Tools (Live Web App)

- **[Open Chess Opening Study Hub →](https://uncleskid.github.io/chess/)** *(all openings, filters, and downloads)*
- **[Sicilian Defense: Alapin & Delayed Alapin Interactive Guide →](https://uncleskid.github.io/chess/openings/sicilian-alapin/)** *(10 tabs, 29 step-through lines)*
- **[Caro-Kann Defense: Exchange (`4.Bd3`), Fantasy & Black Interactive Guide →](https://uncleskid.github.io/chess/openings/caro-kann/)** *(22 tabs, 71 step-through lines, White & Black perspectives incl. dedicated Black vs. Fantasy)*
- **[Scotch Game & Scotch Gambit Interactive Guide →](https://uncleskid.github.io/chess/openings/scotch/)** *(13 tabs, 41 step-through lines, `4.Nxd4` & `4.Bc4`)*
- **[French Defense: Exchange Variation Interactive Guide →](https://uncleskid.github.io/chess/openings/french-exchange/)** *(9 tabs, 27 step-through lines, `4.c4`, `4.Nf3/Bd3` & `O-O-O`)*
- **[Modern Defense (vs `1.e4 g6`) Interactive Guide →](https://uncleskid.github.io/chess/openings/modern-defense/)** *(9 tabs, 27 step-through lines, 150 Attack `4.Be3`, Austrian `4.f4!` & Pterodactyl)*

## Openings Index

| Opening | Perspective | Interactive Board Tool | Illustrated Notes | Importable PGN |
| --- | --- | --- | --- | --- |
| **Sicilian: Alapin & Delayed Alapin** (`ECO B22`) | White | [**Launch Interactive Guide →**](https://uncleskid.github.io/chess/openings/sicilian-alapin/) | [`01-common-black-responses.md`](openings/sicilian-alapin/01-common-black-responses.md) | [`alapin-responses.pgn`](openings/sicilian-alapin/alapin-responses.pgn) |
| **Caro-Kann: Exchange (`4.Bd3`), Fantasy & Black** (`ECO B10–B19`) | White & Black | [**Launch Interactive Guide →**](https://uncleskid.github.io/chess/openings/caro-kann/) | [`01-fantasy-and-caro-kann-guide.md`](openings/caro-kann/01-fantasy-and-caro-kann-guide.md) | [`caro-kann.pgn`](openings/caro-kann/caro-kann.pgn) |
| **Scotch Game & Scotch Gambit** (`ECO C44–C45`) | White | [**Launch Interactive Guide →**](https://uncleskid.github.io/chess/openings/scotch/) | [`01-scotch-game-and-gambit.md`](openings/scotch/01-scotch-game-and-gambit.md) | [`scotch-repertoire.pgn`](openings/scotch/scotch-repertoire.pgn) |
| **French Defense: Exchange Variation** (`ECO C01`) | White | [**Launch Interactive Guide →**](https://uncleskid.github.io/chess/openings/french-exchange/) | [`01-exchange-french-guide.md`](openings/french-exchange/01-exchange-french-guide.md) | [`french-exchange.pgn`](openings/french-exchange/french-exchange.pgn) |
| **Modern Defense (150 Attack & Austrian)** (`ECO B06 / B09`) | White | [**Launch Interactive Guide →**](https://uncleskid.github.io/chess/openings/modern-defense/) | [`01-modern-defense-white-guide.md`](openings/modern-defense/01-modern-defense-white-guide.md) | [`modern-defense.pgn`](openings/modern-defense/modern-defense.pgn) |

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
│   │   ├── index.html                         # Both-perspectives interactive guide (22 tabs, 71 lines)
│   │   ├── 01-fantasy-and-caro-kann-guide.md  # Illustrated Markdown guide (White 4.Bd3 & 3.f3 + Black & vs. Fantasy)
│   │   ├── caro-kann.pgn                      # Annotated 22-chapter PGN for Lichess / Chess.com import
│   │   └── diagrams/                          # 21 verified SVG diagrams (White & Black perspectives)
│   ├── scotch/
│   │   ├── index.html                         # Self-contained interactive board guide (13 tabs, 41 lines)
│   │   ├── 01-scotch-game-and-gambit.md       # Illustrated Markdown guide (4.Nxd4 & 4.Bc4)
│   │   ├── scotch-repertoire.pgn              # Annotated 13-chapter PGN for Lichess / Chess.com import
│   │   └── diagrams/                          # 13 verified SVG diagrams (Scotch Game & Gambit)
│   ├── french-exchange/
│   │   ├── index.html                         # Self-contained interactive board guide (9 tabs, 27 lines)
│   │   ├── 01-exchange-french-guide.md        # Illustrated Markdown guide (4.c4, 4.Nf3/Bd3 & O-O-O)
│   │   ├── french-exchange.pgn                # Annotated 9-chapter PGN for Lichess / Chess.com import
│   │   └── diagrams/                          # 9 verified SVG diagrams (Exchange French)
│   └── modern-defense/
│       ├── index.html                         # Self-contained interactive board guide (9 tabs, 27 lines)
│       ├── 01-modern-defense-white-guide.md   # Illustrated Markdown guide (150 Attack, Austrian & Pterodactyl)
│       ├── modern-defense.pgn                 # Annotated 9-chapter PGN for Lichess / Chess.com import
│       └── diagrams/                          # 9 verified SVG diagrams (Modern Defense White)
└── tools/
    └── render_boards.py                       # Verified move-to-SVG diagram generator
```

## Regenerating Board Diagrams

All SVG diagrams are generated directly from verified UCI move sequences (no hand-typed FENs):

```bash
python3 tools/render_boards.py
```
