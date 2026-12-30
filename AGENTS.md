# Project Instructions for Antigravity Agents

## Repository Overview
- **Owner:** Scott Marks (`uncleskid`)
- **Purpose:** Personal chess opening study, repertoire notes, verified board diagrams, and importable PGN studies.
- **Repository:** `uncleskid/chess` (private, attached to the **Chess** project)

## Repository Conventions
Organize each opening under `openings/<opening-slug>/` (e.g., `openings/sicilian-alapin/`, `openings/caro-kann/`):

```text
openings/<opening-slug>/
├── 01-<topic>.md          # Illustrated Markdown guide (GitHub-rendered SVG diagrams)
├── <opening>.pgn          # Annotated PGN study (Lichess / Chess.com importable)
└── diagrams/              # Crisp Staunton SVG diagrams generated via tools/render_boards.py
```

Update root `README.md` whenever a new opening or major guide is added.

## Required Presentation Standard for Opening Studies

Whenever creating or expanding a chess opening study (from White's perspective, Black's perspective, or both):

1. **Interactive Standalone HTML Board Guide (`generative_ui`):**
   - Deliver a standalone HTML artifact styled with semantic theme variables (light/dark compatible) and crisp vector Staunton pieces.
   - **Perspective Support:** When studying from Black's perspective, default the board orientation to Black at the bottom (and always include a **Flip** button). When studying an opening from **both** White and Black's perspectives, provide top-level perspective/mode tabs and auto-orient the board accordingly.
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
   - Keep the opening's Markdown guide (`openings/<slug>/...md`) and annotated `.pgn` file completely synced with every interactive branch shown in the HTML guide.
   - Commit with clear, structured messages and push to `origin main`.
