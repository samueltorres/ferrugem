#!/usr/bin/env python3
"""
Terminal truecolor swatch preview for Ferrugem.
Run in Ghostty, Rex, or any 24-bit color terminal:
  python3 scripts/preview.py [dark|grass|rusty|light]
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def hex_to_rgb(hx: str) -> tuple[int, int, int]:
    hx = hx.lstrip("#")
    return int(hx[0:2], 16), int(hx[2:4], 16), int(hx[4:6], 16)


def fg(hx: str) -> str:
    r, g, b = hex_to_rgb(hx)
    return f"\033[38;2;{r};{g};{b}m"


def bg(hx: str) -> str:
    r, g, b = hex_to_rgb(hx)
    return f"\033[48;2;{r};{g};{b}m"


RESET = "\033[0m"
BOLD = "\033[1m"
ITALIC = "\033[3m"


def main() -> None:
    variant_key = sys.argv[1] if len(sys.argv) > 1 else "dark"
    data = json.loads((ROOT / "palette" / "ferrugem.json").read_text(encoding="utf-8"))
    if variant_key not in data["variants"]:
        print(f"Unknown variant '{variant_key}'. Choose from: dark, grass, rusty, light")
        sys.exit(1)

    v = data["variants"][variant_key]
    u = v["ui"]
    s = v["syntax"]
    ansi = v["ansi"]
    canvas = bg(u["bg"])

    print(f"\n{canvas}{fg(u['accent'])}{BOLD}  ┌──────────────────────────────────────────────────────────┐  {RESET}")
    print(f"{canvas}{fg(u['accent'])}{BOLD}  │  FERRUGEM  //  {v['name']:<16s}  [OXIDE OKLCH PALETTE]   │  {RESET}")
    print(f"{canvas}{fg(u['accent'])}{BOLD}  └──────────────────────────────────────────────────────────┘  {RESET}")

    # Surfaces
    print(f"{canvas}  {fg(u['fg_secondary'])}SURFACES{RESET}{canvas}{' ' * 52}{RESET}")
    row = f"{canvas}  "
    for label, key in [("bg", "bg"), ("raise", "bg_raise"), ("sec", "bg_secondary"), ("hover", "bg_hover"), ("border", "border"), ("accent", "accent")]:
        col = u[key]
        row += f"{bg(col)}  {RESET}{canvas} {fg(u['fg'])}{label:<6s}{fg(u['fg_muted'])}{col} "
    print(row + RESET)

    # ANSI 0-15
    print(f"{canvas}  {fg(u['fg_secondary'])}ANSI 0–15{RESET}{canvas}{' ' * 51}{RESET}")
    for start in (0, 8):
        line = f"{canvas}  "
        for i in range(start, start + 8):
            line += f"{bg(ansi[i])}   {RESET}{canvas} "
        line += " " * 26 + RESET
        print(line)

    # Syntax specimen (Rust / Oxide-style)
    print(f"{canvas}  {fg(u['fg_secondary'])}SYNTAX SPECIMEN{RESET}{canvas}{' ' * 45}{RESET}")
    code_lines = [
        f"{fg(s['comment'])}{ITALIC}// Oxide rack sled telemetry — Ferrugem ({variant_key}){RESET}",
        f"{fg(s['keyword'])}pub struct {fg(s['type'])}SledState {fg(s['punctuation'])}{{",
        f"    {fg(s['keyword'])}pub {fg(s['property'])}slot{fg(s['punctuation'])}: {fg(s['type'])}u8{fg(s['punctuation'])},",
        f"    {fg(s['keyword'])}pub {fg(s['property'])}label{fg(s['punctuation'])}: {fg(s['type'])}&'static str{fg(s['punctuation'])},",
        f"    {fg(s['keyword'])}pub {fg(s['property'])}healthy{fg(s['punctuation'])}: {fg(s['type'])}bool{fg(s['punctuation'])},",
        f"{fg(s['punctuation'])}}}",
        f"{fg(s['keyword'])}pub fn {fg(s['function'])}boot_sled{fg(s['punctuation'])}({fg(s['parameter'])}{ITALIC}slot{RESET}{canvas}{fg(s['punctuation'])}: {fg(s['type'])}u8{fg(s['punctuation'])}) {fg(s['operator'])}-> {fg(s['type'])}SledState {fg(s['punctuation'])}{{",
        f"    {fg(s['type'])}SledState {fg(s['punctuation'])}{{ {fg(s['property'])}slot{fg(s['punctuation'])}, {fg(s['property'])}label{fg(s['punctuation'])}: {fg(s['string'])}\"gimlet-0x01\"{fg(s['punctuation'])}, {fg(s['property'])}healthy{fg(s['punctuation'])}: {fg(s['constant'])}true {fg(s['punctuation'])}}}",
        f"{fg(s['punctuation'])}}}",
    ]
    for cl in code_lines:
        print(f"{canvas}  {cl}{RESET}")
    print(f"{canvas}{' ' * 62}{RESET}\n")


if __name__ == "__main__":
    main()
