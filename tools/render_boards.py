#!/usr/bin/env python3
"""
Generate publication-quality SVG chess board diagrams from verified move sequences.

Usage:
    python3 tools/render_boards.py
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Tuple

FILES = "abcdefgh"
RANKS = "87654321"

# Standard Staunton-inspired crisp vector silhouettes in a 45x45 viewBox
PIECE_SVG: Dict[str, str] = {
    "wP": """
      <path d="M22.5 9c-2.21 0-4 1.79-4 4 0 .89.29 1.71.78 2.38C17.33 16.5 16 18.59 16 21c0 2.03.94 3.84 2.41 5.03-3 1.06-7.41 5.55-7.41 13.47h23c0-7.92-4.41-12.41-7.41-13.47 1.47-1.19 2.41-3 2.41-5.03 0-2.41-1.33-4.5-3.28-5.62.49-.67.78-1.49.78-2.38 0-2.21-1.79-4-4-4z"
            fill="#ffffff" stroke="#1c1917" stroke-width="1.6" stroke-linecap="round"/>
    """,
    "bP": """
      <path d="M22.5 9c-2.21 0-4 1.79-4 4 0 .89.29 1.71.78 2.38C17.33 16.5 16 18.59 16 21c0 2.03.94 3.84 2.41 5.03-3 1.06-7.41 5.55-7.41 13.47h23c0-7.92-4.41-12.41-7.41-13.47 1.47-1.19 2.41-3 2.41-5.03 0-2.41-1.33-4.5-3.28-5.62.49-.67.78-1.49.78-2.38 0-2.21-1.79-4-4-4z"
            fill="#1c1917" stroke="#1c1917" stroke-width="1.5" stroke-linecap="round"/>
    """,
    "wR": """
      <g fill="#ffffff" stroke="#1c1917" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
        <path d="M9 39h27v-3H9v3zM12 36v-4h21v4H12zM11 14V9h4v2h5V9h5v2h5V9h4v5"/>
        <path d="M34 14l-3 3H14l-3-3"/>
        <path d="M31 17v12.5H14V17"/>
        <path d="M31 29.5l1.5 2.5h-20l1.5-2.5"/>
        <path d="M11 14h23" fill="none"/>
      </g>
    """,
    "bR": """
      <g fill="#1c1917" stroke="#1c1917" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
        <path d="M9 39h27v-3H9v3zM12.5 32l1.5-2.5h17l1.5 2.5h-20zM12 36v-4h21v4H12z"/>
        <path d="M14 29.5v-13h17v13H14z"/>
        <path d="M14 16.5L11 14h23l-3 2.5H14zM11 14V9h4v2h5V9h5v2h5V9h4v5H11z"/>
        <path d="M12 35.5h21M13 31.5h19M14 29.5h17M14 16.5h17M11 14h23" fill="none" stroke="#f5f5f4" stroke-width="1"/>
      </g>
    """,
    "wN": """
      <g fill="none" stroke="#1c1917" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
        <path d="M22 10c10.5 1 16.5 8 16 29H15c0-9 10-6.5 8-21" fill="#ffffff"/>
        <path d="M24 18c.38 2.91-5.55 7.37-8 9-3 2-2.82 4.34-5 4-1.042-.94 1.41-3.04 0-3-1 0 .19 1.23-1 2-1 0-4.003 1-4-4 0-2 6-12 6-12s1.89-1.9 2-3.5c-.73-.994-.5-2-.5-3 1-1 3 2.5 3 2.5h2s.78-1.992 2.5-3c1 0 1 3 1 3" fill="#ffffff"/>
        <circle cx="15" cy="15.5" r="0.8" fill="#1c1917"/>
        <path d="M9.5 25.5a0.5 0.5 0 1 1-1 0 0.5 0.5 0 1 1 1 0z" fill="#1c1917"/>
      </g>
    """,
    "bN": """
      <g fill="none" stroke="#1c1917" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
        <path d="M22 10c10.5 1 16.5 8 16 29H15c0-9 10-6.5 8-21" fill="#1c1917"/>
        <path d="M24 18c.38 2.91-5.55 7.37-8 9-3 2-2.82 4.34-5 4-1.042-.94 1.41-3.04 0-3-1 0 .19 1.23-1 2-1 0-4.003 1-4-4 0-2 6-12 6-12s1.89-1.9 2-3.5c-.73-.994-.5-2-.5-3 1-1 3 2.5 3 2.5h2s.78-1.992 2.5-3c1 0 1 3 1 3" fill="#1c1917"/>
        <circle cx="15" cy="15.5" r="0.9" fill="#f5f5f4" stroke="none"/>
        <path d="M24.55 10.4l-.45 1.45.5.15c3.15 1 5.65 2.49 7.9 6.75S35.75 29.06 35.25 39l-.05.5h2.25l.05-.5c.5-10.06-.88-16.85-3.25-21.34-2.37-4.49-5.79-6.64-9.19-7.16l-.51-.1z" fill="#f5f5f4" stroke="none"/>
      </g>
    """,
    "wB": """
      <g fill="none" stroke="#1c1917" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
        <g fill="#ffffff">
          <path d="M9 36c3.39-.97 10.11.43 13.5-2 3.39 2.43 10.11 1.03 13.5 2 0 0 1.65.54 3 2-.68.97-1.65.99-3 .5-3.39-.97-10.11.46-13.5-1-3.39 1.46-10.11.03-13.5 1-1.354.49-2.323.47-3-.5 1.354-1.94 3-2 3-2z"/>
          <path d="M15 32c2.5 2.5 12.5 2.5 15 0 .5-1.5 0-2 0-2 0-2.5-2.5-4-2.5-4 5.5-1.5 6-11.5-5-15.5-11 4-10.5 14-5 15.5 0 0-2.5 1.5-2.5 4 0 0-.5.5 0 2z"/>
          <circle cx="22.5" cy="8" r="2.5"/>
        </g>
        <path d="M17.5 26h10M15 30h15m-7.5-14.5v5M20 18h5"/>
      </g>
    """,
    "bB": """
      <g fill="none" stroke="#1c1917" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
        <g fill="#1c1917">
          <path d="M9 36c3.39-.97 10.11.43 13.5-2 3.39 2.43 10.11 1.03 13.5 2 0 0 1.65.54 3 2-.68.97-1.65.99-3 .5-3.39-.97-10.11.46-13.5-1-3.39 1.46-10.11.03-13.5 1-1.354.49-2.323.47-3-.5 1.354-1.94 3-2 3-2z"/>
          <path d="M15 32c2.5 2.5 12.5 2.5 15 0 .5-1.5 0-2 0-2 0-2.5-2.5-4-2.5-4 5.5-1.5 6-11.5-5-15.5-11 4-10.5 14-5 15.5 0 0-2.5 1.5-2.5 4 0 0-.5.5 0 2z"/>
          <circle cx="22.5" cy="8" r="2.5"/>
        </g>
        <path d="M17.5 26h10M15 30h15m-7.5-14.5v5M20 18h5" stroke="#f5f5f4" stroke-width="1.2"/>
      </g>
    """,
    "wQ": """
      <g fill="#ffffff" stroke="#1c1917" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
        <circle cx="6" cy="12" r="2.3"/>
        <circle cx="14" cy="9" r="2.3"/>
        <circle cx="22.5" cy="8" r="2.3"/>
        <circle cx="31" cy="9" r="2.3"/>
        <circle cx="39" cy="12" r="2.3"/>
        <path d="M9 26c8.5-1.5 21-1.5 27 0l2.5-12.5L31 25l-.3-14.1-5.2 13.6-3-14.5-3 14.5-5.2-13.6L14 25 6.5 13.5 9 26z"/>
        <path d="M9 26c0 2 1.5 2 2.5 4 1 1.5 1 1 .5 3.5-1.5 1-1.5 2.5-1.5 2.5-1.5 1.5.5 2.5.5 2.5 6.5 1 16.5 1 23 0 0 0 1.5-1 0-2.5 0 0 .5-1.5-1-2.5-.5-2.5-.5-2 .5-3.5 1-2 2.5-2 2.5-4-8.5-1.5-18.5-1.5-27 0z"/>
        <path d="M11.5 30c3.5-1 18.5-1 22 0M12 33.5c6-1 15-1 21 0" fill="none"/>
      </g>
    """,
    "bQ": """
      <g fill="#1c1917" stroke="#1c1917" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
        <circle cx="6" cy="12" r="2.3"/>
        <circle cx="14" cy="9" r="2.3"/>
        <circle cx="22.5" cy="8" r="2.3"/>
        <circle cx="31" cy="9" r="2.3"/>
        <circle cx="39" cy="12" r="2.3"/>
        <path d="M9 26c8.5-1.5 21-1.5 27 0l2.5-12.5L31 25l-.3-14.1-5.2 13.6-3-14.5-3 14.5-5.2-13.6L14 25 6.5 13.5 9 26z"/>
        <path d="M9 26c0 2 1.5 2 2.5 4 1 1.5 1 1 .5 3.5-1.5 1-1.5 2.5-1.5 2.5-1.5 1.5.5 2.5.5 2.5 6.5 1 16.5 1 23 0 0 0 1.5-1 0-2.5 0 0 .5-1.5-1-2.5-.5-2.5-.5-2 .5-3.5 1-2 2.5-2 2.5-4-8.5-1.5-18.5-1.5-27 0z"/>
        <path d="M11.5 30c3.5-1 18.5-1 22 0M12 33.5c6-1 15-1 21 0M11 38.5a35 35 1 0 0 23 0" fill="none" stroke="#f5f5f4" stroke-width="1.1"/>
      </g>
    """,
    "wK": """
      <g fill="none" stroke="#1c1917" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
        <path d="M22.5 11.63V6M20 8h5"/>
        <path d="M22.5 25s4.5-7.5 3-10.5c0 0-1-2.5-3-2.5s-3 2.5-3 2.5c-1.5 3 3 10.5 3 10.5" fill="#ffffff"/>
        <path d="M11.5 37c5.5 3.5 15.5 3.5 21 0v-7s9-4.5 6-10.5c-4-6.5-13.5-3.5-16 4V27v-3.5c-3.5-7.5-13-10.5-16-4-3 6 5 10 5 10V37z" fill="#ffffff"/>
        <path d="M11.5 30c5.5-3 15.5-3 21 0M11.5 33.5c5.5-3 15.5-3 21 0M11.5 37c5.5-3 15.5-3 21 0"/>
      </g>
    """,
    "bK": """
      <g fill="none" stroke="#1c1917" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
        <path d="M22.5 11.63V6M20 8h5"/>
        <path d="M22.5 25s4.5-7.5 3-10.5c0 0-1-2.5-3-2.5s-3 2.5-3 2.5c-1.5 3 3 10.5 3 10.5" fill="#1c1917"/>
        <path d="M11.5 37c5.5 3.5 15.5 3.5 21 0v-7s9-4.5 6-10.5c-4-6.5-13.5-3.5-16 4V27v-3.5c-3.5-7.5-13-10.5-16-4-3 6 5 10 5 10V37z" fill="#1c1917"/>
        <path d="M11.5 30c5.5-3 15.5-3 21 0M11.5 33.5c5.5-3 15.5-3 21 0M11.5 37c5.5-3 15.5-3 21 0" stroke="#f5f5f4" stroke-width="1.1"/>
        <path d="M22.5 25v-1.5" stroke="#f5f5f4" stroke-width="1.1"/>
      </g>
    """,
}

ARROW_COLORS = {
    "green": "#15803d",
    "red": "#dc2626",
    "blue": "#2563eb",
    "amber": "#d97706",
}


class Board:
    """Minimal verified chessboard for applying UCI moves from the starting position."""

    def __init__(self) -> None:
        self.grid: Dict[str, str] = {}
        back = ["R", "N", "B", "Q", "K", "B", "N", "R"]
        for i, f in enumerate(FILES):
            self.grid[f"{f}1"] = f"w{back[i]}"
            self.grid[f"{f}2"] = "wP"
            self.grid[f"{f}7"] = "bP"
            self.grid[f"{f}8"] = f"b{back[i]}"
        self.last_move: Optional[Tuple[str, str]] = None

    def move_uci(self, uci: str) -> None:
        src, dst = uci[:2], uci[2:4]
        if src not in self.grid:
            raise ValueError(f"Illegal move {uci}: no piece on {src}")
        piece = self.grid.pop(src)
        # Handle castling
        if piece == "wK" and src == "e1" and dst == "g1":
            self.grid["f1"] = self.grid.pop("h1")
        elif piece == "wK" and src == "e1" and dst == "c1":
            self.grid["d1"] = self.grid.pop("a1")
        elif piece == "bK" and src == "e8" and dst == "g8":
            self.grid["f8"] = self.grid.pop("h8")
        elif piece == "bK" and src == "e8" and dst == "c8":
            self.grid["d8"] = self.grid.pop("a8")
        self.grid[dst] = piece
        self.last_move = (src, dst)

    def to_fen_placement(self) -> str:
        rows = []
        for r in RANKS:
            empty = 0
            row = []
            for f in FILES:
                piece = self.grid.get(f"{f}{r}")
                if not piece:
                    empty += 1
                else:
                    if empty:
                        row.append(str(empty))
                        empty = 0
                    ch = piece[1]
                    row.append(ch.upper() if piece[0] == "w" else ch.lower())
            if empty:
                row.append(str(empty))
            rows.append("".join(row))
        return "/".join(rows)


def sq_to_xy(sq: str, sq_size: int, flipped: bool = False) -> Tuple[int, int]:
    col = FILES.index(sq[0])
    row = RANKS.index(sq[1])
    if flipped:
        col = 7 - col
        row = 7 - row
    return col * sq_size, row * sq_size


def render_arrow(
    src: str, dst: str, color: str, sq_size: int, ox: int, oy: int, flipped: bool = False
) -> str:
    x1, y1 = sq_to_xy(src, sq_size, flipped)
    x2, y2 = sq_to_xy(dst, sq_size, flipped)
    cx1, cy1 = ox + x1 + sq_size / 2, oy + y1 + sq_size / 2
    cx2, cy2 = ox + x2 + sq_size / 2, oy + y2 + sq_size / 2

    dx, dy = cx2 - cx1, cy2 - cy1
    dist = math.hypot(dx, dy)
    if dist < 1e-6:
        return ""
    ux, uy = dx / dist, dy / dist

    start_pad = sq_size * 0.22
    head_len = sq_size * 0.34
    head_half_w = sq_size * 0.22
    shaft_half_w = sq_size * 0.085

    sx, sy = cx1 + ux * start_pad, cy1 + uy * start_pad
    ex, ey = cx2 - ux * (sq_size * 0.08), cy2 - uy * (sq_size * 0.08)
    bx, by = ex - ux * head_len, ey - uy * head_len

    px, py = -uy, ux  # perpendicular unit vector

    pts = [
        (sx + px * shaft_half_w, sy + py * shaft_half_w),
        (bx + px * shaft_half_w, by + py * shaft_half_w),
        (bx + px * head_half_w, by + py * head_half_w),
        (ex, ey),
        (bx - px * head_half_w, by - py * head_half_w),
        (bx - px * shaft_half_w, by - py * shaft_half_w),
        (sx - px * shaft_half_w, sy - py * shaft_half_w),
    ]
    pts_str = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    hex_color = ARROW_COLORS.get(color, color)
    return f'<polygon points="{pts_str}" fill="{hex_color}" fill-opacity="0.78"/>'


def render_svg(
    board: Board,
    title: str,
    subtitle: str,
    arrows: List[Tuple[str, str, str]],
    flipped: bool = False,
) -> str:
    sq = 52
    pad = 12
    header_h = 46
    board_px = sq * 8
    width = board_px + pad * 2
    height = header_h + board_px + pad
    ox, oy = pad, header_h

    light = "#f0d9b5"
    dark = "#b58863"
    hi_light = "#cdd26a"
    hi_dark = "#aaa23a"
    last_sqs = set(board.last_move) if board.last_move else set()

    parts: List[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="{title}">',
        f'  <rect width="{width}" height="{height}" rx="10" fill="#fafaf9" stroke="#d6d3d1" stroke-width="1"/>',
        f'  <text x="{pad}" y="20" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, sans-serif" font-size="14" font-weight="700" fill="#1c1917">{title}</text>',
        f'  <text x="{pad}" y="37" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11.5" fill="#57534e">{subtitle}</text>',
        f'  <rect x="{ox - 1}" y="{oy - 1}" width="{board_px + 2}" height="{board_px + 2}" fill="#785a3c" rx="2"/>',
    ]

    # Squares + edge coordinates
    for r_idx in range(8):
        for c_idx in range(8):
            board_r = 7 - r_idx if flipped else r_idx
            board_c = 7 - c_idx if flipped else c_idx
            f = FILES[board_c]
            r = RANKS[board_r]
            sq_name = f"{f}{r}"
            is_light = (board_r + board_c) % 2 == 0
            if sq_name in last_sqs:
                fill = hi_light if is_light else hi_dark
            else:
                fill = light if is_light else dark
            x = ox + c_idx * sq
            y = oy + r_idx * sq
            parts.append(f'  <rect x="{x}" y="{y}" width="{sq}" height="{sq}" fill="{fill}"/>')

            label_color = "#7c5b3e" if is_light else "#f3e3c6"
            if c_idx == 0:
                parts.append(
                    f'  <text x="{x + 3}" y="{y + 12}" font-family="-apple-system, sans-serif" font-size="10.5" font-weight="700" fill="{label_color}">{r}</text>'
                )
            if r_idx == 7:
                parts.append(
                    f'  <text x="{x + sq - 9}" y="{y + sq - 3}" font-family="-apple-system, sans-serif" font-size="10.5" font-weight="700" fill="{label_color}">{f}</text>'
                )

    # Pieces
    scale = sq / 45.0
    for sq_name, piece in board.grid.items():
        x, y = sq_to_xy(sq_name, sq, flipped)
        parts.append(
            f'  <g transform="translate({ox + x},{oy + y}) scale({scale:.4f})">{PIECE_SVG[piece]}</g>'
        )

    # Arrows on top
    for src, dst, color in arrows:
        parts.append("  " + render_arrow(src, dst, color, sq, ox, oy, flipped))

    parts.append("</svg>")
    return "\n".join(parts) + "\n"


@dataclass
class DiagramSpec:
    filename: str
    title: str
    subtitle: str
    uci_moves: List[str]
    arrows: List[Tuple[str, str, str]] = field(default_factory=list)
    flipped: bool = False


ALAPIN_DIAGRAMS: List[DiagramSpec] = [
    DiagramSpec(
        filename="01-alapin-start.svg",
        title="The Immediate Alapin Sicilian",
        subtitle="1.e4 c5 2.c3 (White prepares 3.d4)",
        uci_moves=["e2e4", "c7c5", "c2c3"],
        arrows=[("d2", "d4", "green"), ("c3", "d4", "green")],
    ),
    DiagramSpec(
        filename="02-alapin-2-Nf6.svg",
        title="Main Line #1: 2...Nf6",
        subtitle="1.e4 c5 2.c3 Nf6 3.e5 Nd5",
        uci_moves=["e2e4", "c7c5", "c2c3", "g8f6", "e4e5", "f6d5"],
        arrows=[("d2", "d4", "green"), ("d7", "d6", "blue")],
    ),
    DiagramSpec(
        filename="03-alapin-2-d5.svg",
        title="Main Line #2: 2...d5",
        subtitle="1.e4 c5 2.c3 d5 3.exd5 Qxd5 4.d4",
        uci_moves=["e2e4", "c7c5", "c2c3", "d7d5", "e4d5", "d8d5", "d2d4"],
        arrows=[("g1", "f3", "green"), ("c5", "d4", "blue")],
    ),
    DiagramSpec(
        filename="04-alapin-2-e6.svg",
        title="Solid Response: 2...e6",
        subtitle="1.e4 c5 2.c3 e6 3.d4 d5",
        uci_moves=["e2e4", "c7c5", "c2c3", "e7e6", "d2d4", "d7d5"],
        arrows=[("e4", "e5", "green"), ("e4", "d5", "amber")],
    ),
    DiagramSpec(
        filename="05-alapin-2-d6.svg",
        title="Flexible Response: 2...d6",
        subtitle="1.e4 c5 2.c3 d6 3.d4 Nf6 4.Bd3",
        uci_moves=["e2e4", "c7c5", "c2c3", "d7d6", "d2d4", "g8f6", "f1d3"],
        arrows=[("d3", "e4", "green"), ("g1", "f3", "green")],
    ),
    DiagramSpec(
        filename="06-alapin-2-Nc6.svg",
        title="Club Response: 2...Nc6",
        subtitle="1.e4 c5 2.c3 Nc6 3.d4 cxd4 4.cxd4 d5",
        uci_moves=["e2e4", "c7c5", "c2c3", "b8c6", "d2d4", "c5d4", "c3d4", "d7d5"],
        arrows=[("e4", "d5", "green"), ("b1", "c3", "green")],
    ),
    DiagramSpec(
        filename="07-alapin-2-g6.svg",
        title="Fianchetto Sideline: 2...g6",
        subtitle="1.e4 c5 2.c3 g6 3.d4 cxd4 4.cxd4 Bg7 5.Nf3",
        uci_moves=[
            "e2e4",
            "c7c5",
            "c2c3",
            "g7g6",
            "d2d4",
            "c5d4",
            "c3d4",
            "f8g7",
            "g1f3",
        ],
        arrows=[("b1", "c3", "green"), ("d7", "d5", "blue")],
    ),
    DiagramSpec(
        filename="08-delayed-alapin-2-d6.svg",
        title="Delayed Alapin vs 2...d6 (4.Be2 Trap)",
        subtitle="1.e4 c5 2.Nf3 d6 3.c3 Nf6 4.Be2",
        uci_moves=["e2e4", "c7c5", "g1f3", "d7d6", "c2c3", "g8f6", "f1e2"],
        arrows=[("d1", "a4", "red"), ("a4", "e8", "red"), ("a4", "e4", "red")],
    ),
    DiagramSpec(
        filename="09-delayed-alapin-2-Nc6.svg",
        title="Delayed Alapin vs 2...Nc6",
        subtitle="1.e4 c5 2.Nf3 Nc6 3.c3 Nf6 4.e5 Nd5",
        uci_moves=[
            "e2e4",
            "c7c5",
            "g1f3",
            "b8c6",
            "c2c3",
            "g8f6",
            "e4e5",
            "f6d5",
        ],
        arrows=[("d2", "d4", "green"), ("f1", "c4", "amber")],
    ),
    DiagramSpec(
        filename="10-delayed-alapin-2-e6.svg",
        title="Delayed Alapin vs 2...e6",
        subtitle="1.e4 c5 2.Nf3 e6 3.c3 d5 4.exd5 exd5 5.d4",
        uci_moves=[
            "e2e4",
            "c7c5",
            "g1f3",
            "e7e6",
            "c2c3",
            "d7d5",
            "e4d5",
            "e6d5",
            "d2d4",
        ],
        arrows=[("f1", "b5", "green"), ("g8", "f6", "blue")],
    ),
]


CARO_KANN_DIAGRAMS: List[DiagramSpec] = [
    # Part 1: White Perspective — GM Naroditsky's Fantasy Variation (3.f3)
    DiagramSpec(
        filename="01-fantasy-start.svg",
        title="Caro-Kann: Fantasy Variation (3.f3)",
        subtitle="1.e4 c6 2.d4 d5 3.f3 (Dream Center + f-File)",
        uci_moves=["e2e4", "c7c6", "d2d4", "d7d5", "f2f3"],
        arrows=[("f3", "e4", "green"), ("d5", "e4", "blue")],
        flipped=False,
    ),
    DiagramSpec(
        filename="02-fantasy-e5-trap.svg",
        title="Fantasy Main Line: 5...exd4? 6.Bc4! Trap",
        subtitle="1.e4 c6 2.d4 d5 3.f3 dxe4 4.fxe4 e5 5.Nf3 exd4 6.Bc4",
        uci_moves=[
            "e2e4", "c7c6", "d2d4", "d7d5", "f2f3", "d5e4",
            "f3e4", "e7e5", "g1f3", "e5d4", "f1c4",
        ],
        arrows=[("c4", "f7", "red"), ("f3", "g5", "amber"), ("d1", "d8", "red")],
        flipped=False,
    ),
    DiagramSpec(
        filename="03-fantasy-e6.svg",
        title="Fantasy vs 3...e6 (Solid Anti-Fantasy)",
        subtitle="1.e4 c6 2.d4 d5 3.f3 e6 4.Nc3 Bb4 5.Bf4",
        uci_moves=[
            "e2e4", "c7c6", "d2d4", "d7d5", "f2f3", "e7e6",
            "b1c3", "f8b4", "c1f4",
        ],
        arrows=[("d1", "d3", "green"), ("g1", "e2", "green"), ("c6", "c5", "blue")],
        flipped=False,
    ),
    DiagramSpec(
        filename="04-fantasy-qb6.svg",
        title="Fantasy vs 3...Qb6 (Dark-Square Test)",
        subtitle="1.e4 c6 2.d4 d5 3.f3 Qb6 4.Nc3 dxe4 5.fxe4 e5 6.Nf3 exd4 7.Nxd4",
        uci_moves=[
            "e2e4", "c7c6", "d2d4", "d7d5", "f2f3", "d8b6",
            "b1c3", "d5e4", "f3e4", "e7e5", "g1f3", "e5d4", "f3d4",
        ],
        arrows=[("f1", "e2", "green"), ("b6", "b2", "blue"), ("b8", "d7", "blue")],
        flipped=False,
    ),
    DiagramSpec(
        filename="05-fantasy-sidelines.svg",
        title="Twisted Fantasy Sideline: 3...e5",
        subtitle="1.e4 c6 2.d4 d5 3.f3 e5 4.dxe5 Bc5 5.Nc3",
        uci_moves=[
            "e2e4", "c7c6", "d2d4", "d7d5", "f2f3", "e7e5",
            "d4e5", "f8c5", "b1c3",
        ],
        arrows=[("c3", "a4", "green"), ("d8", "b6", "blue")],
        flipped=False,
    ),
    # Part 2: Black Perspective — Complete Caro-Kann Defense (1...c6)
    DiagramSpec(
        filename="06-caro-advance.svg",
        title="Black vs Advance Variation (3.e5)",
        subtitle="1.e4 c6 2.d4 d5 3.e5 Bf5 4.Nf3 e6 5.Be2 c5",
        uci_moves=[
            "e2e4", "c7c6", "d2d4", "d7d5", "e4e5", "c8f5",
            "g1f3", "e7e6", "f1e2", "c6c5",
        ],
        arrows=[("c5", "d4", "green"), ("b8", "c6", "green"), ("g8", "e7", "amber")],
        flipped=True,
    ),
    DiagramSpec(
        filename="07-caro-classical.svg",
        title="Black vs Classical Variation (3.Nc3)",
        subtitle="1.e4 c6 2.d4 d5 3.Nc3 dxe4 4.Nxe4 Bf5 5.Ng3 Bg6 6.h4 h6",
        uci_moves=[
            "e2e4", "c7c6", "d2d4", "d7d5", "b1c3", "d5e4",
            "c3e4", "c8f5", "e4g3", "f5g6", "h2h4", "h7h6",
        ],
        arrows=[("g6", "h7", "green"), ("b8", "d7", "green"), ("h4", "h5", "blue")],
        flipped=True,
    ),
    DiagramSpec(
        filename="08-caro-exchange.svg",
        title="Black vs Exchange Variation (3.exd5)",
        subtitle="1.e4 c6 2.d4 d5 3.exd5 cxd5 4.Bd3 Nc6 5.c3 Nf6 6.Bf4 Bg4 7.Qb3 Qd7",
        uci_moves=[
            "e2e4", "c7c6", "d2d4", "d7d5", "e4d5", "c6d5",
            "f1d3", "b8c6", "c2c3", "g8f6", "c1f4", "c8g4", "d1b3", "d8d7",
        ],
        arrows=[("e7", "e6", "green"), ("b7", "b5", "amber"), ("b3", "b7", "blue")],
        flipped=True,
    ),
    DiagramSpec(
        filename="09-caro-panov.svg",
        title="Black vs Panov Attack (4.c4)",
        subtitle="1.e4 c6 2.d4 d5 3.exd5 cxd5 4.c4 Nf6 5.Nc3 e6 6.Nf3 Bb4 7.cxd5 Nxd5",
        uci_moves=[
            "e2e4", "c7c6", "d2d4", "d7d5", "e4d5", "c6d5",
            "c2c4", "g8f6", "b1c3", "e7e6", "g1f3", "f8b4", "c4d5", "f6d5",
        ],
        arrows=[("d5", "c3", "green"), ("b8", "c6", "green"), ("d4", "d5", "blue")],
        flipped=True,
    ),
    DiagramSpec(
        filename="10-caro-two-knights.svg",
        title="Black vs Two Knights Attack (2.Nc3 / 3.Nf3)",
        subtitle="1.e4 c6 2.Nc3 d5 3.Nf3 Bg4 4.h3 Bxf3 5.Qxf3 e6 6.d3 Nf6",
        uci_moves=[
            "e2e4", "c7c6", "b1c3", "d7d5", "g1f3", "c8g4",
            "h2h3", "g4f3", "d1f3", "e7e6", "d2d3", "g8f6",
        ],
        arrows=[("f8", "b4", "green"), ("b8", "d7", "green"), ("f3", "g3", "blue")],
        flipped=True,
    ),
    DiagramSpec(
        filename="11-caro-vs-fantasy.svg",
        title="Black vs Fantasy Variation (5...Be6!)",
        subtitle="1.e4 c6 2.d4 d5 3.f3 dxe4 4.fxe4 e5 5.Nf3 Be6",
        uci_moves=[
            "e2e4", "c7c6", "d2d4", "d7d5", "f2f3", "d5e4",
            "f3e4", "e7e5", "g1f3", "c8e6",
        ],
        arrows=[("e6", "c4", "green"), ("b8", "d7", "green"), ("f1", "d3", "blue")],
        flipped=True,
    ),
    # Part 3: White Perspective — Exchange Variation (4.Bd3)
    DiagramSpec(
        filename="12-exchange-w-start.svg",
        title="White Exchange Variation: 4.Bd3 Setup",
        subtitle="1.e4 c6 2.d4 d5 3.exd5 cxd5 4.Bd3",
        uci_moves=["e2e4", "c7c6", "d2d4", "d7d5", "e4d5", "c6d5", "f1d3"],
        arrows=[("c2", "c3", "green"), ("c1", "f4", "green"), ("b8", "c6", "blue")],
        flipped=False,
    ),
    DiagramSpec(
        filename="13-exchange-w-qb3.svg",
        title="White 4.Bd3 Main Test: 7.Qb3!",
        subtitle="4.Bd3 Nc6 5.c3 Nf6 6.Bf4 Bg4 7.Qb3",
        uci_moves=[
            "e2e4", "c7c6", "d2d4", "d7d5", "e4d5", "c6d5",
            "f1d3", "b8c6", "c2c3", "g8f6", "c1f4", "c8g4", "d1b3",
        ],
        arrows=[("b3", "b7", "green"), ("b1", "d2", "green"), ("d8", "d7", "blue")],
        flipped=False,
    ),
    DiagramSpec(
        filename="14-exchange-w-qc7.svg",
        title="White 4.Bd3 vs 5...Qc7! (Anti-Bf4)",
        subtitle="4.Bd3 Nc6 5.c3 Qc7 6.h3",
        uci_moves=[
            "e2e4", "c7c6", "d2d4", "d7d5", "e4d5", "c6d5",
            "f1d3", "b8c6", "c2c3", "d8c7", "h2h3",
        ],
        arrows=[("g1", "f3", "green"), ("e1", "g1", "green"), ("c8", "g4", "red")],
        flipped=False,
    ),
    DiagramSpec(
        filename="15-exchange-w-nf6.svg",
        title="White 4.Bd3 vs Early 4...Nf6 5.c3 Bg4",
        subtitle="4.Bd3 Nf6 5.c3 Bg4 6.Qb3 Qc7 7.Ne2",
        uci_moves=[
            "e2e4", "c7c6", "d2d4", "d7d5", "e4d5", "c6d5",
            "f1d3", "g8f6", "c2c3", "c8g4", "d1b3", "d8c7", "g1e2",
        ],
        arrows=[("c1", "f4", "green"), ("b1", "d2", "green"), ("e7", "e6", "blue")],
        flipped=False,
    ),
    DiagramSpec(
        filename="16-exchange-w-g6.svg",
        title="White 4.Bd3 vs ...g6 Fianchetto",
        subtitle="4.Bd3 Nc6 5.c3 Nf6 6.Bf4 g6 7.Nd2 Bg7 8.Ngf3",
        uci_moves=[
            "e2e4", "c7c6", "d2d4", "d7d5", "e4d5", "c6d5",
            "f1d3", "b8c6", "c2c3", "g8f6", "c1f4", "g7g6",
            "b1d2", "f8g7", "g1f3",
        ],
        arrows=[("e1", "g1", "green"), ("f3", "e5", "amber"), ("f6", "h5", "blue")],
        flipped=False,
    ),
    # Part 4: Black Perspective — Sharp Advance (Shirov 4.Nc3 / 5.g4)
    DiagramSpec(
        filename="17-caro-advance-sharp.svg",
        title="Black vs Shirov Attack (4.Nc3 e6 5.g4)",
        subtitle="3.e5 Bf5 4.Nc3 e6 5.g4 Bg6 6.Nge2 c5!",
        uci_moves=[
            "e2e4", "c7c6", "d2d4", "d7d5", "e4e5", "c8f5",
            "b1c3", "e7e6", "g2g4", "f5g6", "g1e2", "c6c5",
        ],
        arrows=[("c5", "d4", "green"), ("h7", "h5", "green"), ("h2", "h4", "red")],
        flipped=True,
    ),
    # Part 5: Black Perspective — Dedicated vs. Fantasy Variation (3.f3)
    DiagramSpec(
        filename="18-caro-vs-fantasy-bg4.svg",
        title="Black vs Fantasy: 5...Bg4 Active Pin",
        subtitle="3.f3 dxe4 4.fxe4 e5 5.Nf3 Bg4 6.Bc4 Nd7",
        uci_moves=[
            "e2e4", "c7c6", "d2d4", "d7d5", "f2f3", "d5e4",
            "f3e4", "e7e5", "g1f3", "c8g4", "f1c4", "b8d7",
        ],
        arrows=[("g8", "f6", "green"), ("f8", "d6", "green"), ("c4", "f7", "red")],
        flipped=True,
    ),
    DiagramSpec(
        filename="19-caro-vs-fantasy-e6.svg",
        title="Black vs Fantasy: Solid 3...e6 & 4...Bb4",
        subtitle="3.f3 e6 4.Nc3 Bb4 5.Bd2 Ne7",
        uci_moves=[
            "e2e4", "c7c6", "d2d4", "d7d5", "f2f3", "e7e6",
            "b1c3", "f8b4", "c1d2", "g8e7",
        ],
        arrows=[("c6", "c5", "green"), ("e8", "g8", "green"), ("a2", "a3", "blue")],
        flipped=True,
    ),
    DiagramSpec(
        filename="20-caro-vs-fantasy-qb6.svg",
        title="Black vs Fantasy: 3...Qb6 Counterpunch",
        subtitle="3.f3 Qb6 4.Nc3 dxe4 5.fxe4 e5 6.Nf3 exd4 7.Nxd4 Nd7 8.Bc4? Ne5!",
        uci_moves=[
            "e2e4", "c7c6", "d2d4", "d7d5", "f2f3", "d8b6",
            "b1c3", "d5e4", "f3e4", "e7e5", "g1f3", "e5d4",
            "f3d4", "b8d7", "f1c4", "d7e5",
        ],
        arrows=[("e5", "c4", "green"), ("c8", "g4", "green"), ("b6", "d4", "amber")],
        flipped=True,
    ),
    DiagramSpec(
        filename="21-caro-vs-fantasy-g6.svg",
        title="Black vs Fantasy: Hypermodern 3...g6",
        subtitle="3.f3 g6 4.Nc3 Bg7 5.Be3 dxe4 6.fxe4 Nf6 7.Nf3 O-O 8.Qd2 c5!",
        uci_moves=[
            "e2e4", "c7c6", "d2d4", "d7d5", "f2f3", "g7g6",
            "b1c3", "f8g7", "c1e3", "d5e4", "f3e4", "g8f6",
            "g1f3", "e8g8", "d1d2", "c6c5",
        ],
        arrows=[("c5", "d4", "green"), ("g7", "d4", "green"), ("e3", "h6", "blue")],
        flipped=True,
    ),
]


SCOTCH_DIAGRAMS: List[DiagramSpec] = [
    # Part 1: Scotch Game (1.e4 e5 2.Nf3 Nc6 3.d4 exd4 4.Nxd4)
    DiagramSpec(
        filename="01-scotch-4-Nf6.svg",
        title="Scotch Game Main Line: 4...Nf6 (Mieses)",
        subtitle="1.e4 e5 2.Nf3 Nc6 3.d4 exd4 4.Nxd4 Nf6 5.Nxc6 bxc6 6.e5 Qe7 7.Qe2 Nd5 8.c4",
        uci_moves=[
            "e2e4", "e7e5", "g1f3", "b8c6", "d2d4", "e5d4",
            "f3d4", "g8f6", "d4c6", "b7c6", "e4e5", "d8e7",
            "d1e2", "f6d5", "c2c4",
        ],
        arrows=[("c4", "d5", "green"), ("c8", "a6", "blue"), ("b2", "b3", "green")],
        flipped=False,
    ),
    DiagramSpec(
        filename="02-scotch-4-Bc5.svg",
        title="Scotch Classical: 4...Bc5 5.Be3 Qf6",
        subtitle="4.Nxd4 Bc5 5.Be3 Qf6 6.c3 Nge7 7.Bc4",
        uci_moves=[
            "e2e4", "e7e5", "g1f3", "b8c6", "d2d4", "e5d4",
            "f3d4", "f8c5", "c1e3", "d8f6", "c2c3", "g8e7", "f1c4",
        ],
        arrows=[("e1", "g1", "green"), ("c6", "e5", "blue"), ("f2", "f4", "amber")],
        flipped=False,
    ),
    DiagramSpec(
        filename="03-scotch-4-Qh4.svg",
        title="Scotch Steinitz: 4...Qh4 5.Nc3 Bb4",
        subtitle="4.Nxd4 Qh4 5.Nc3 Bb4 6.Be2 Qxe4 7.Nb5",
        uci_moves=[
            "e2e4", "e7e5", "g1f3", "b8c6", "d2d4", "e5d4",
            "f3d4", "d8h4", "b1c3", "f8b4", "f1e2", "h4e4", "d4b5",
        ],
        arrows=[("b5", "c7", "red"), ("b4", "c3", "blue"), ("e1", "g1", "green")],
        flipped=False,
    ),
    DiagramSpec(
        filename="04-scotch-4-Nxd4.svg",
        title="Scotch 4...Nxd4 Best Line: 7.Bg5 & 9.e5!",
        subtitle="5.Qxd4 d6 6.Nc3 Nf6 7.Bg5 Be7 8.O-O-O O-O 9.e5!",
        uci_moves=[
            "e2e4", "e7e5", "g1f3", "b8c6", "d2d4", "e5d4",
            "f3d4", "c6d4", "d1d4", "d7d6", "b1c3", "g8f6",
            "c1g5", "f8e7", "e1c1", "e8g8", "e4e5",
        ],
        arrows=[("e5", "d6", "green"), ("d1", "d8", "red"), ("g5", "f6", "green")],
        flipped=False,
    ),
    DiagramSpec(
        filename="13-scotch-4-Nxd4-traps.svg",
        title="Scotch 4...Nxd4 Trap: 5...Nf6?? 6.e5! Nh5? 7.g4!",
        subtitle="5.Qxd4 Nf6?? 6.e5! Nh5? 7.g4! (Knight Trapped)",
        uci_moves=[
            "e2e4", "e7e5", "g1f3", "b8c6", "d2d4", "e5d4",
            "f3d4", "c6d4", "d1d4", "g8f6", "e4e5", "f6h5", "g2g4",
        ],
        arrows=[("g4", "h5", "red"), ("c1", "f4", "green"), ("d4", "f4", "green")],
        flipped=False,
    ),
    DiagramSpec(
        filename="05-scotch-sidelines.svg",
        title="Scotch vs 4...Bb4+ (5.c3 & 7.Nf5!)",
        subtitle="4.Nxd4 Bb4+ 5.c3 Bc5 6.Be3 Bb6 7.Nf5",
        uci_moves=[
            "e2e4", "e7e5", "g1f3", "b8c6", "d2d4", "e5d4",
            "f3d4", "f8b4", "c2c3", "b4c5", "c1e3", "c5b6", "d4f5",
        ],
        arrows=[("f5", "g7", "red"), ("e3", "b6", "green"), ("d8", "f6", "blue")],
        flipped=False,
    ),
    DiagramSpec(
        filename="06-scotch-declined.svg",
        title="Scotch Declined: 3...d6 / 3...Nf6",
        subtitle="1.e4 e5 2.Nf3 Nc6 3.d4 d6 4.dxe5 dxe5 5.Qxd8+ Kxd8 6.Bc4",
        uci_moves=[
            "e2e4", "e7e5", "g1f3", "b8c6", "d2d4", "d7d6",
            "d4e5", "d6e5", "d1d8", "e8d8", "f1c4",
        ],
        arrows=[("c4", "f7", "red"), ("b1", "c3", "green"), ("f7", "f6", "blue")],
        flipped=False,
    ),
    # Part 2: Scotch Gambit (1.e4 e5 2.Nf3 Nc6 3.d4 exd4 4.Bc4)
    DiagramSpec(
        filename="07-gambit-4-Nf6.svg",
        title="Scotch Gambit: 4...Nf6 5.O-O! Nxe4 6.Re1",
        subtitle="4.Bc4 Nf6 5.O-O Nxe4 6.Re1 d5 7.Bxd5 Qxd5 8.Nc3",
        uci_moves=[
            "e2e4", "e7e5", "g1f3", "b8c6", "d2d4", "e5d4",
            "f1c4", "g8f6", "e1g1", "f6e4", "f1e1", "d7d5",
            "c4d5", "d8d5", "b1c3",
        ],
        arrows=[("c3", "d5", "red"), ("c3", "e4", "red"), ("e1", "e8", "green")],
        flipped=False,
    ),
    DiagramSpec(
        filename="08-gambit-4-Bc5.svg",
        title="Scotch Gambit vs 4...Bc5 (5.c3 dxc3? 6.Bxf7+!)",
        subtitle="4.Bc4 Bc5 5.c3 dxc3 6.Bxf7+ Kxf7 7.Qd5+",
        uci_moves=[
            "e2e4", "e7e5", "g1f3", "b8c6", "d2d4", "e5d4",
            "f1c4", "f8c5", "c2c3", "d4c3", "c4f7", "e8f7", "d1d5",
        ],
        arrows=[("d5", "f7", "red"), ("d5", "c5", "red")],
        flipped=False,
    ),
    DiagramSpec(
        filename="09-gambit-4-Bb4.svg",
        title="Scotch Gambit vs 4...Bb4+ (6.O-O! Double Gambit)",
        subtitle="4.Bc4 Bb4+ 5.c3 dxc3 6.O-O cxb2 7.Bxb2",
        uci_moves=[
            "e2e4", "e7e5", "g1f3", "b8c6", "d2d4", "e5d4",
            "f1c4", "f8b4", "c2c3", "d4c3", "e1g1", "c3b2", "c1b2",
        ],
        arrows=[("b2", "g7", "red"), ("c4", "f7", "green"), ("g8", "f6", "blue")],
        flipped=False,
    ),
    DiagramSpec(
        filename="10-gambit-4-d6.svg",
        title="Scotch Gambit vs 4...d6 (Clean Recapture)",
        subtitle="4.Bc4 d6 5.Nxd4 Nf6 6.Nc3 Be7 7.O-O O-O",
        uci_moves=[
            "e2e4", "e7e5", "g1f3", "b8c6", "d2d4", "e5d4",
            "f1c4", "d7d6", "f3d4", "g8f6", "b1c3", "f8e7", "e1g1", "e8g8",
        ],
        arrows=[("f1", "e1", "green"), ("c1", "f4", "green"), ("c6", "e5", "blue")],
        flipped=False,
    ),
    DiagramSpec(
        filename="11-gambit-sidelines.svg",
        title="Scotch Gambit Trap: 4...Be7 5.c3 dxc3 6.Qd5!",
        subtitle="4.Bc4 Be7 5.c3 dxc3 6.Qd5 Nh6 7.Bxh6",
        uci_moves=[
            "e2e4", "e7e5", "g1f3", "b8c6", "d2d4", "e5d4",
            "f1c4", "f8e7", "c2c3", "d4c3", "d1d5", "g8h6", "c1h6",
        ],
        arrows=[("d5", "f7", "red"), ("e8", "g8", "blue"), ("h6", "c1", "green")],
        flipped=False,
    ),
    DiagramSpec(
        filename="12-gambit-max-lange.svg",
        title="Max Lange Attack (5.O-O Bc5 6.e5!)",
        subtitle="4.Bc4 Nf6 5.O-O Bc5 6.e5 d5 7.exf6 dxc4 8.Re1+ Be6 9.Ng5 Qd5 10.Nc3",
        uci_moves=[
            "e2e4", "e7e5", "g1f3", "b8c6", "d2d4", "e5d4",
            "f1c4", "g8f6", "e1g1", "f8c5", "e4e5", "d7d5",
            "e5f6", "d5c4", "f1e1", "c8e6", "f3g5", "d8d5", "b1c3",
        ],
        arrows=[("c3", "d5", "red"), ("e1", "e8", "red"), ("g5", "e6", "green")],
        flipped=False,
    ),
]


FRENCH_EXCHANGE_DIAGRAMS: List[DiagramSpec] = [
    # Part 1: 4.c4 Monte Carlo Variation (Breaking Symmetry Immediately)
    DiagramSpec(
        filename="01-monte-carlo-nf6.svg",
        title="Monte Carlo (4.c4): 4...Nf6 5.Nc3 Bb4 6.Bd3 O-O 7.Nge2",
        subtitle="1.e4 e6 2.d4 d5 3.exd5 exd5 4.c4 Nf6 5.Nc3 Bb4 6.Bd3 O-O 7.Nge2",
        uci_moves=[
            "e2e4", "e7e6", "d2d4", "d7d5", "e4d5", "e6d5",
            "c2c4", "g8f6", "b1c3", "f8b4", "f1d3", "e8g8", "g1e2",
        ],
        arrows=[("e1", "g1", "green"), ("c1", "g5", "green"), ("d5", "c4", "blue")],
        flipped=False,
    ),
    DiagramSpec(
        filename="02-monte-carlo-bb4.svg",
        title="Monte Carlo vs 4...Bb4+ (5.Nc3 Qe7+ 6.Be2)",
        subtitle="4.c4 Bb4+ 5.Nc3 Qe7+ 6.Be2 dxc4 7.Nf3 Nf6 8.O-O",
        uci_moves=[
            "e2e4", "e7e6", "d2d4", "d7d5", "e4d5", "e6d5",
            "c2c4", "f8b4", "b1c3", "d8e7", "f1e2", "d5c4",
            "g1f3", "g8f6", "e1g1",
        ],
        arrows=[("f1", "e1", "green"), ("e2", "c4", "green"), ("e8", "g8", "blue")],
        flipped=False,
    ),
    DiagramSpec(
        filename="03-monte-carlo-dxc4.svg",
        title="Monte Carlo Accepted: 4...dxc4 5.Bxc4 Nf6 6.Qb3!",
        subtitle="4.c4 dxc4 5.Bxc4 Nf6 6.Qb3 Qe7+ 7.Ne2",
        uci_moves=[
            "e2e4", "e7e6", "d2d4", "d7d5", "e4d5", "e6d5",
            "c2c4", "d5c4", "f1c4", "g8f6", "d1b3", "d8e7", "g1e2",
        ],
        arrows=[("b3", "f7", "red"), ("b3", "b7", "green"), ("e1", "g1", "green")],
        flipped=False,
    ),
    DiagramSpec(
        filename="04-monte-carlo-sidelines.svg",
        title="Monte Carlo vs 4...c6 (7.c5! Space Clamp)",
        subtitle="4.c4 c6 5.Nc3 Nf6 6.Nf3 Be7 7.c5 O-O 8.Bd3",
        uci_moves=[
            "e2e4", "e7e6", "d2d4", "d7d5", "e4d5", "e6d5",
            "c2c4", "c7c6", "b1c3", "g8f6", "g1f3", "f8e7",
            "c4c5", "e8g8", "f1d3",
        ],
        arrows=[("e1", "g1", "green"), ("c1", "f4", "green"), ("b7", "b6", "blue")],
        flipped=False,
    ),
    # Part 2: 4.Nf3, 4.Bd3 & Opposite-Side Castling (O-O-O) Attacks
    DiagramSpec(
        filename="05-nf3-bd6-trap.svg",
        title="4.Nf3 Bd6 5.c4! Trap (5...Ne7? 6.c5!)",
        subtitle="4.Nf3 Bd6 5.c4 Ne7? 6.c5! (Bishop Trapped on d6)",
        uci_moves=[
            "e2e4", "e7e6", "d2d4", "d7d5", "e4d5", "e6d5",
            "g1f3", "f8d6", "c2c4", "g8e7", "c4c5",
        ],
        arrows=[("c5", "d6", "red"), ("f3", "e5", "green"), ("c1", "f4", "green")],
        flipped=False,
    ),
    DiagramSpec(
        filename="06-nf3-nf6-classical.svg",
        title="Classical Piece Play: 4.Nf3 Nf6 5.Bd3 Bd6 6.O-O",
        subtitle="4.Nf3 Nf6 5.Bd3 Bd6 6.O-O O-O 7.Bg5 Bg4 8.Nbd2 Nbd7 9.c3",
        uci_moves=[
            "e2e4", "e7e6", "d2d4", "d7d5", "e4d5", "e6d5",
            "g1f3", "g8f6", "f1d3", "f8d6", "e1g1", "e8g8",
            "c1g5", "c8g4", "b1d2", "b8d7", "c2c3",
        ],
        arrows=[("d1", "c2", "green"), ("f1", "e1", "green"), ("f3", "e5", "amber")],
        flipped=False,
    ),
    DiagramSpec(
        filename="07-nf3-nc6-bb5.svg",
        title="4.Nf3 Nc6 5.Bb5! Pin + c4 Break",
        subtitle="4.Nf3 Nc6 5.Bb5 Bd6 6.O-O Nge7 7.c4",
        uci_moves=[
            "e2e4", "e7e6", "d2d4", "d7d5", "e4d5", "e6d5",
            "g1f3", "b8c6", "f1b5", "f8d6", "e1g1", "g8e7", "c2c4",
        ],
        arrows=[("c4", "d5", "green"), ("b5", "c6", "green"), ("d5", "c4", "blue")],
        flipped=False,
    ),
    DiagramSpec(
        filename="08-queenside-castle-attack.svg",
        title="Opposite-Side Castling Attack (4.Nc3 + Bf4 + O-O-O)",
        subtitle="4.Nc3 Nf6 5.Bf4 Bd6 6.Qd2 O-O 7.O-O-O c6 8.f3",
        uci_moves=[
            "e2e4", "e7e6", "d2d4", "d7d5", "e4d5", "e6d5",
            "b1c3", "g8f6", "c1f4", "f8d6", "d1d2", "e8g8",
            "e1c1", "c7c6", "f2f3",
        ],
        arrows=[("g2", "g4", "green"), ("h2", "h4", "green"), ("b7", "b5", "blue")],
        flipped=False,
    ),
    DiagramSpec(
        filename="09-bd3-qf3-setup.svg",
        title="Flexible 4.Bd3 & GM 6.Qf3! Setup",
        subtitle="4.Bd3 Nc6 5.c3 Bd6 6.Qf3 Nf6 7.h3 O-O 8.Ne2",
        uci_moves=[
            "e2e4", "e7e6", "d2d4", "d7d5", "e4d5", "e6d5",
            "f1d3", "b8c6", "c2c3", "f8d6", "d1f3", "g8f6",
            "h2h3", "e8g8", "g1e2",
        ],
        arrows=[("c1", "f4", "green"), ("e1", "g1", "green"), ("f8", "e8", "blue")],
        flipped=False,
    ),
]


MODERN_DEFENSE_DIAGRAMS: List[DiagramSpec] = [
    # Part 1: 150 Attack (1.e4 g6 2.d4 Bg7 3.Nc3 d6 4.Be3) + Move-3 Sidelines
    DiagramSpec(
        filename="01-150-attack-nf6.svg",
        title="150 Attack Main Line: 4...Nf6 5.Qd2 O-O 6.O-O-O",
        subtitle="1.e4 g6 2.d4 Bg7 3.Nc3 d6 4.Be3 Nf6 5.Qd2 O-O 6.O-O-O c6 7.f3 b5 8.h4",
        uci_moves=[
            "e2e4", "g7g6", "d2d4", "f8g7", "b1c3", "d7d6",
            "c1e3", "g8f6", "d1d2", "e8g8", "e1c1", "c7c6",
            "f2f3", "b7b5", "h2h4",
        ],
        arrows=[("e3", "h6", "green"), ("h4", "h5", "green"), ("b5", "b4", "blue")],
        flipped=False,
    ),
    DiagramSpec(
        filename="02-150-attack-a6.svg",
        title="150 Attack vs Tiger's Modern (4...a6 5.Qd2 b5 6.h4!)",
        subtitle="3.Nc3 d6 4.Be3 a6 5.Qd2 b5 6.h4 h5 7.f3 Bb7 8.O-O-O",
        uci_moves=[
            "e2e4", "g7g6", "d2d4", "f8g7", "b1c3", "d7d6",
            "c1e3", "a7a6", "d1d2", "b7b5", "h2h4", "h7h5",
            "f2f3", "c8b7", "e1c1",
        ],
        arrows=[("g1", "h3", "green"), ("e3", "g5", "amber"), ("b8", "d7", "blue")],
        flipped=False,
    ),
    DiagramSpec(
        filename="03-150-attack-c6.svg",
        title="150 Attack vs 4...c6 (5.Qd2 b5 6.Bd3!)",
        subtitle="3.Nc3 d6 4.Be3 c6 5.Qd2 b5 6.Bd3 Nd7 7.Nf3 Nb6 8.O-O",
        uci_moves=[
            "e2e4", "g7g6", "d2d4", "f8g7", "b1c3", "d7d6",
            "c1e3", "c7c6", "d1d2", "b7b5", "f1d3", "b8d7",
            "g1f3", "d7b6", "e1g1",
        ],
        arrows=[("a2", "a4", "green"), ("f1", "e1", "green"), ("b6", "c4", "blue")],
        flipped=False,
    ),
    DiagramSpec(
        filename="04-150-attack-nc6.svg",
        title="150 Attack vs 4...Nc6 (5.Qd2 e5 6.d5!)",
        subtitle="3.Nc3 d6 4.Be3 Nc6 5.Qd2 e5 6.d5 Nce7 7.O-O-O",
        uci_moves=[
            "e2e4", "g7g6", "d2d4", "f8g7", "b1c3", "d7d6",
            "c1e3", "b8c6", "d1d2", "e7e5", "d4d5", "c6e7", "e1c1",
        ],
        arrows=[("f2", "f3", "green"), ("h2", "h4", "green"), ("f7", "f5", "blue")],
        flipped=False,
    ),
    DiagramSpec(
        filename="05-modern-pterodactyl.svg",
        title="Crushing the Pterodactyl (3...c5 4.dxc5! ... 7.Qb4!)",
        subtitle="3.Nc3 c5 4.dxc5 Bxc3+ 5.bxc3 Qa5 6.Qd4 Nf6 7.Qb4!",
        uci_moves=[
            "e2e4", "g7g6", "d2d4", "f8g7", "b1c3", "c7c5",
            "d4c5", "g7c3", "b2c3", "d8a5", "d1d4", "g8f6", "d4b4",
        ],
        arrows=[("b4", "a5", "red"), ("b4", "c5", "green"), ("g1", "f3", "amber")],
        flipped=False,
    ),
    # Part 2: Austrian Attack (1.e4 g6 2.d4 Bg7 3.Nc3 d6 4.f4!)
    DiagramSpec(
        filename="06-austrian-nf6.svg",
        title="Austrian Attack Main Line (4.f4 Nf6 5.Nf3 O-O 6.Bd3)",
        subtitle="4.f4 Nf6 5.Nf3 O-O 6.Bd3 Nc6 7.e5! dxe5 8.fxe5 Nd5",
        uci_moves=[
            "e2e4", "g7g6", "d2d4", "f8g7", "b1c3", "d7d6",
            "f2f4", "g8f6", "g1f3", "e8g8", "f1d3", "b8c6",
            "e4e5", "d6e5", "f4e5", "f6d5",
        ],
        arrows=[("d3", "e4", "green"), ("e1", "g1", "green"), ("d5", "c3", "blue")],
        flipped=False,
    ),
    DiagramSpec(
        filename="07-austrian-c6.svg",
        title="Austrian vs 4...c6 (7.Qd2! Poisoned b2 Pawn)",
        subtitle="4.f4 c6 5.Nf3 Bg4 6.Be3 Qb6 7.Qd2! Qxb2 8.Rb1 Qa3 9.Rxb7",
        uci_moves=[
            "e2e4", "g7g6", "d2d4", "f8g7", "b1c3", "d7d6",
            "f2f4", "c7c6", "g1f3", "c8g4", "c1e3", "d8b6",
            "d1d2", "b6b2", "a1b1", "b2a3", "b1b7",
        ],
        arrows=[("f1", "c4", "green"), ("e1", "g1", "green"), ("g4", "f3", "blue")],
        flipped=False,
    ),
    DiagramSpec(
        filename="08-austrian-a6.svg",
        title="Austrian vs Tiger's Modern (4...a6 5.Nf3 b5 6.Bd3 Nd7 7.e5!)",
        subtitle="4.f4 a6 5.Nf3 b5 6.Bd3 Nd7 7.e5! Bb7 8.O-O",
        uci_moves=[
            "e2e4", "g7g6", "d2d4", "f8g7", "b1c3", "d7d6",
            "f2f4", "a7a6", "g1f3", "b7b5", "f1d3", "b8d7",
            "e4e5", "c8b7", "e1g1",
        ],
        arrows=[("d3", "e4", "green"), ("d1", "e2", "green"), ("c7", "c5", "blue")],
        flipped=False,
    ),
    DiagramSpec(
        filename="09-austrian-hippo.svg",
        title="Austrian vs Hippo / 4...e6 (8.Qe1! + f5 Storm)",
        subtitle="4.f4 e6 5.Nf3 Ne7 6.Bd3 O-O 7.O-O b6 8.Qe1",
        uci_moves=[
            "e2e4", "g7g6", "d2d4", "f8g7", "b1c3", "d7d6",
            "f2f4", "e7e6", "g1f3", "g8e7", "f1d3", "e8g8",
            "e1g1", "b7b6", "d1e1",
        ],
        arrows=[("e1", "h4", "green"), ("f4", "f5", "red"), ("c8", "b7", "blue")],
        flipped=False,
    ),
]


OPENING_SUITES: Dict[str, List[DiagramSpec]] = {
    "sicilian-alapin": ALAPIN_DIAGRAMS,
    "caro-kann": CARO_KANN_DIAGRAMS,
    "scotch": SCOTCH_DIAGRAMS,
    "french-exchange": FRENCH_EXCHANGE_DIAGRAMS,
    "modern-defense": MODERN_DEFENSE_DIAGRAMS,
}


def main() -> None:
    repo_root = Path(__file__).resolve().parent.parent
    for slug, specs in OPENING_SUITES.items():
        out_dir = repo_root / "openings" / slug / "diagrams"
        out_dir.mkdir(parents=True, exist_ok=True)

        for spec in specs:
            board = Board()
            for uci in spec.uci_moves:
                board.move_uci(uci)
            svg = render_svg(board, spec.title, spec.subtitle, spec.arrows, flipped=spec.flipped)
            target = out_dir / spec.filename
            target.write_text(svg, encoding="utf-8")
            orient = "Black" if spec.flipped else "White"
            print(f"[{slug}] Generated {spec.filename} ({orient}): {board.to_fen_placement()}")


if __name__ == "__main__":
    main()
