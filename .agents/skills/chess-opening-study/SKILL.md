---
name: chess-opening-study
description: >-
  End-to-end workflow for adding or expanding a chess opening study in
  uncleskid/chess — generating verified SVG diagrams, building self-contained
  interactive HTML board guides (White, Black, or both perspectives),
  programmatically validating every move and branch, visually checking rendered
  pages, syncing Markdown/PGN/hub files, and verifying GitHub Pages deployment.
  Use when creating or updating any opening study in the Chess project.
---

# Chess Opening Study Runbook

Follow this procedure whenever creating a new opening study (e.g., Caro-Kann
Defense) or adding new lines to an existing opening in `uncleskid/chess`.

## Step 1: Plan Tabs, Perspectives, and Branches
1. Identify the studied perspective(s): **White**, **Black**, or **Both**.
   - Default board orientation to the studied side (`flipped: true` for Black,
     auto-switching per top-level perspective tab when studying both sides).
2. Map out all major opponent responses as tabs and **every** named plan,
   sideline, or trap as an explicit continuation branch with UCI + SAN moves,
   per-ply commentary, and optional tactical arrows (`green` = main plan,
   `blue` = opponent counterplay, `amber` = alternative, `red` = threat/trap).
3. Ensure **100% of bullets in Main Plans** link to a `branchIdx` so zero lines
   are text-only.

## Step 2: Generate Verified SVG Diagrams
1. Extend `tools/render_boards.py` with the new opening's verified UCI move
   sequences (never hand-type FENs; add Black-perspective board rendering if
   studying from Black's side).
2. Run `python3 tools/render_boards.py` to emit crisp SVG diagrams into
   `openings/<slug>/diagrams/`.

## Step 3: Build Standalone Repo HTML + Chat Artifact
1. **Repository tool (`openings/<slug>/index.html`):**
   - 100% self-contained with inline CSS (zero external CDNs).
   - Built-in Light/Dark/Auto theme toggle (`localStorage` key
     `chess_study_theme`).
   - Top nav bar: `← All Openings` (`../../index.html`), PGN download, and
     Markdown notes link on GitHub.
   - Full playback (`|<`, `<`, `>`, `>|`, clickable move pills, `←`/`→` keys),
     Flip button, and toggleable per-ply arrows.
2. **Chat artifact (`<slug>_guide.html`):**
   - Follow `generative_ui` conventions (semantic host theme variables, no
     `:root` fallbacks) for immediate side-pane preview in chat.

## Step 4: Validate Moves & Visually Verify
1. Run a Node.js validation script against `openings/<slug>/index.html` (and
   the chat artifact) verifying:
   - Every ply moves an existing piece of the active turn's color
   - No self-captures and valid castling rook moves (plus en passant/promotion
     handling if present)
   - Every `whitePlans` / `mainPlans` entry references a valid `branchIdx`
2. Render screenshots with headless Chrome (`google-chrome --headless=new
   --disable-gpu --no-sandbox --window-size=1100,860 --screenshot=...`) and
   inspect them with `view_file` to confirm clean layout, typography, and SVG
   pieces.

## Step 5: Sync Study Notes, PGN, Hub, and README
1. Write/update `openings/<slug>/01-<topic>.md` embedding the generated SVGs.
2. Write/update `openings/<slug>/<slug>.pgn` containing every interactive
   branch for Lichess / Chess.com import.
3. Add or update the opening's card in root `index.html` (Opening Study Hub)
   with accurate tab/line/diagram counts and side filter (`white`, `black`, or
   `both`).
4. Update the Openings Index table in root `README.md` with the live GitHub
   Pages launch link (`https://uncleskid.github.io/chess/openings/<slug>/`).

## Step 6: Push & Verify GitHub Pages Deployment
1. Commit all files cleanly and push to `origin main`.
2. Check deployment status:
   ```bash
   gh run list --limit 3
   gh api repos/uncleskid/chess/pages --jq '{status: .status, html_url: .html_url}'
   ```
3. Confirm the latest `pages-build-deployment` run succeeds and `status` is
   `"built"` before sharing the live link.
