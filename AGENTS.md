# Project Instructions for Antigravity Agents

## Repository Overview
- **Owner:** Scott Marks (`uncleskid`)
- **Purpose:** Personal chess opening study hub with interactive move-by-move HTML tools, repertoire notes, verified board diagrams, and importable PGN studies.
- **Repository:** `uncleskid/chess` (public, attached to the **Chess** project)
- **Live Hub (GitHub Pages):** `https://uncleskid.github.io/chess/` (deployed from `main /` with `.nojekyll`)

## Repository Conventions
Organize each opening under `openings/<opening-slug>/` (e.g., `openings/sicilian-alapin/`, `openings/caro-kann/`):

```text
chess/
├── index.html                     # Opening Study Hub linking to every opening's interactive tool
├── README.md                      # Repository index with clickable links to live tools, notes, and PGNs
├── openings/<opening-slug>/
│   ├── index.html                 # Self-contained interactive HTML board guide (committed in repo!)
│   ├── 01-<topic>.md              # Illustrated Markdown guide (GitHub-rendered SVG diagrams)
│   ├── <opening>.pgn              # Annotated PGN study (Lichess / Chess.com importable)
│   └── diagrams/                  # Crisp Staunton SVG diagrams generated via tools/render_boards.py
└── tools/
    └── render_boards.py           # Verified move-to-SVG diagram generator
```

Whenever adding a new opening (e.g., Caro-Kann Defense) or expanding an existing one:
1. Commit its self-contained interactive HTML tool at `openings/<opening-slug>/index.html`.
2. Add or update its opening card in root `index.html` (the Opening Study Hub).
3. Update the Openings Index table in root `README.md` with a live GitHub Pages launch link (`https://uncleskid.github.io/chess/openings/<opening-slug>/`).

## Required Presentation Standard for Opening Studies

> For the step-by-step build, move validation, screenshot verification, and GitHub Pages deployment runbook, activate the `chess-opening-study` skill.

Whenever creating or expanding a chess opening study (from White's perspective, Black's perspective, or both):

1. **Interactive HTML Board Guide (BOTH in Repo + Chat Artifact):**
   - **Repository file (`openings/<opening-slug>/index.html`):** Must be 100% self-contained with inline CSS (zero external CDN dependencies so it renders identically on GitHub Pages and locally offline), built-in Light/Dark/Auto theme toggle (`localStorage` key `chess_study_theme`), and a top navigation bar with a `← All Openings` link back to `../../index.html`, PGN download link, and Markdown notes link.
   - **Chat artifact:** Also provide an Antigravity standalone HTML artifact (following `generative_ui` conventions) for immediate side-pane preview during the session.
   - **Perspective Support:** When studying from Black's perspective, default the board orientation to Black at the bottom (and always include a **Flip** button). When studying an opening from **both** White and Black's perspectives (such as the Caro-Kann), provide top-level perspective/mode tabs and auto-orient the board accordingly.
   - **Every Line Must Be Steppable:** Every tab must have selectable **Continuation / Response Line** branches, and **100% of plans listed under Main Plans must have a clickable "Step through on board →" button** that loads that branch on the board. Never leave a mentioned variation or trap as text-only.
   - **Playback & Visuals:** Include `|<`, `<`, `>`, `>|` buttons, clickable move pills, keyboard `←`/`→` stepping, move-by-move commentary, and toggleable per-ply tactical arrows with a legend:
     - Green (`#15803d`): Main plan / positional idea
     - Blue (`#2563eb`): Opponent counterplay
     - Amber (`#d97706`): Alternative option
     - Red (`#dc2626`): Tactical threat / trap

2. **Chess Accuracy & Programmatic Validation:**
   - Never hand-type FEN strings; generate positions from verified UCI move sequences.
   - Before delivering any interactive HTML guide, programmatically validate every branch (e.g., via `node`) to confirm:
     - Every ply moves an existing piece of the correct side's color
     - No self-captures or missing castling rooks
     - Every Main Plan item links to a valid interactive branch
   - Handle special moves (castling, en passant, promotions) accurately in any move engine used.

3. **GitHub Repository Sync:**
   - Generate crisp SVG board illustrations using `tools/render_boards.py` (or extend it cleanly for new openings, including optional Black-perspective rendering when needed).
   - Keep `index.html`, `openings/<slug>/index.html`, `openings/<slug>/...md`, and `openings/<slug>/...pgn` completely synced with every interactive branch.
   - Commit with clear, structured messages, push to `origin main`, and confirm the GitHub Pages deployment reaches `status: "built"`.
