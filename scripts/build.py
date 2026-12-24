#!/usr/bin/env python3
"""
Ferrugem Theme Generator
========================
Single-source OKLCH color generator inspired by Oxide Computer's official
design system (@oxide/design-system) and structured for developer ergonomics
in the spirit of Tokyo Night.

Generates:
  - palette/ferrugem.json
  - themes/ghostty/{ferrugem,ferrugem-grass,ferrugem-rusty,ferrugem-light}
  - themes/rex/{ferrugem,ferrugem-grass,ferrugem-rusty,ferrugem-light}
  - themes/herdr/{ferrugem,ferrugem-grass,ferrugem-rusty,ferrugem-light}.toml
  - themes/herdr/{ferrugem,ferrugem-grass,ferrugem-rusty}-auto.toml
  - themes/zed/themes/ferrugem.json
  - lua/ferrugem/palette.lua
  - assets/palette.svg
"""

from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent

# ---------------------------------------------------------------------------
# Official Oxide Computer Design System OKLCH Scales
# Source: https://github.com/oxidecomputer/design-system (styles/main.css)
# Plus a perceptually matched Cyan scale (hue 198..214) for ANSI & syntax.
# ---------------------------------------------------------------------------

OXIDE_SCALES: dict[str, dict[int, tuple[float, float, float]]] = {
    # Phosphor-tinted dark neutral scale (Oxide CRT green-slate, hue 176°)
    "surface": {
        600:  (0.606, 0.0065, 176.0),
        500:  (0.483, 0.0080, 176.0),
        400:  (0.389, 0.0090, 176.0),
        300:  (0.316, 0.0105, 176.0),
        200:  (0.247, 0.0120, 176.0),
        100:  (0.216, 0.0135, 176.0),
        50:   (0.195, 0.0155, 176.0),
        0:    (0.162, 0.0170, 176.0),
    },
    # Lifted phosphor-slate surface scale for Ferrugem Grass
    "grass": {
        600:  (0.630, 0.0075, 176.0),
        500:  (0.520, 0.0090, 176.0),
        400:  (0.430, 0.0100, 176.0),
        300:  (0.365, 0.0110, 176.0),
        200:  (0.320, 0.0125, 176.0),
        100:  (0.295, 0.0135, 176.0),
        50:   (0.270, 0.0145, 176.0),
        0:    (0.238, 0.0155, 176.0),
        -50:  (0.205, 0.0160, 176.0),
    },
    # Iron-oxide rust-umber surface scale for Ferrugem Rusty (hue 38°)
    "rusty": {
        1200: (0.970, 0.0040, 38.0),
        1000: (0.925, 0.0110, 38.0),
        800:  (0.790, 0.0110, 38.0),
        700:  (0.715, 0.0125, 38.0),
        600:  (0.620, 0.0140, 38.0),
        500:  (0.505, 0.0155, 38.0),
        400:  (0.415, 0.0165, 38.0),
        300:  (0.340, 0.0175, 38.0),
        200:  (0.285, 0.0195, 38.0),
        100:  (0.255, 0.0205, 38.0),
        50:   (0.227, 0.0220, 38.0),
        0:    (0.195, 0.0240, 38.0),
        -50:  (0.165, 0.0240, 38.0),
    },
    # Forged copper-rust accent scale (hue 42°)
    "rust": {
        1000: (0.855, 0.1150, 42.0),
        900:  (0.810, 0.1450, 42.0),
        800:  (0.755, 0.1600, 42.0),
        700:  (0.670, 0.1450, 42.0),
        600:  (0.563, 0.1320, 42.0),
        500:  (0.474, 0.1150, 42.0),
        400:  (0.379, 0.0920, 42.0),
        300:  (0.308, 0.0750, 42.0),
        200:  (0.240, 0.0580, 42.0),
    },
    # Warm olive-linen paper surface scale for Ferrugem Light (hue 103°)
    "paper": {
        1300: (0.950, 0.0325, 103.0),
        1200: (0.928, 0.0340, 103.0),
        1100: (0.902, 0.0350, 103.0),
        1000: (0.874, 0.0355, 103.0),
        900:  (0.844, 0.0345, 103.0),
        800:  (0.748, 0.0310, 103.0),
    },
    "neutral": {
        1300: (0.995, 0.0001, 260.0),
        1200: (0.975, 0.0001, 260.0),
        1100: (0.950, 0.0001, 260.0),
        1000: (0.925, 0.0001, 260.0),
        900:  (0.900, 0.0001, 260.0),
        800:  (0.790, 0.0011, 260.0),
        700:  (0.717, 0.0021, 260.0),
        600:  (0.606, 0.0031, 260.0),
        500:  (0.483, 0.0041, 260.0),
        400:  (0.389, 0.0050, 260.0),
        300:  (0.316, 0.0060, 260.0),
        200:  (0.247, 0.0070, 260.0),
        100:  (0.216, 0.0080, 260.0),
        50:   (0.195, 0.0090, 260.0),
        0:    (0.162, 0.0100, 260.0),
    },
    "green": {
        1300: (0.950, 0.0292, 163.7),
        1200: (0.922, 0.0586, 163.7),
        1100: (0.892, 0.0899, 163.7),
        1000: (0.852, 0.1324, 163.7),
        900:  (0.825, 0.1640, 163.7),
        800:  (0.770, 0.1919, 163.7),  # Canonical Oxide Phosphor Green
        700:  (0.670, 0.1831, 167.0),
        600:  (0.563, 0.1714, 170.4),
        500:  (0.474, 0.1481, 173.7),
        400:  (0.379, 0.1169, 177.0),
        300:  (0.308, 0.0938, 180.4),
        200:  (0.240, 0.0722, 183.7),
    },
    # Derived OKLCH Cyan scale bridging Oxide Green (163.7) and Blue (272)
    "cyan": {
        1300: (0.950, 0.0240, 198.0),
        1200: (0.922, 0.0480, 198.0),
        1100: (0.892, 0.0740, 198.0),
        1000: (0.852, 0.1040, 198.0),
        900:  (0.825, 0.1220, 198.0),
        800:  (0.765, 0.1320, 198.0),
        700:  (0.670, 0.1240, 201.3),
        600:  (0.563, 0.1150, 204.7),
        500:  (0.474, 0.0990, 208.0),
        400:  (0.379, 0.0780, 211.3),
        300:  (0.308, 0.0620, 214.7),
        200:  (0.240, 0.0480, 218.0),
    },
    "blue": {
        1300: (0.950, 0.0194, 272.0),
        1200: (0.922, 0.0390, 272.0),
        1100: (0.892, 0.0598, 272.0),
        1000: (0.852, 0.0880, 272.0),
        900:  (0.825, 0.1090, 272.0),
        800:  (0.710, 0.1500, 272.0),
        700:  (0.670, 0.1216, 275.3),
        600:  (0.563, 0.1139, 278.7),
        500:  (0.474, 0.0984, 282.0),
        400:  (0.379, 0.0776, 285.3),
        300:  (0.308, 0.0623, 288.7),
        200:  (0.240, 0.0479, 292.0),
    },
    "purple": {
        1300: (0.950, 0.0226, 305.4),
        1200: (0.922, 0.0455, 305.4),
        1100: (0.892, 0.0697, 305.4),
        1000: (0.852, 0.1027, 305.4),
        900:  (0.825, 0.1271, 305.4),
        800:  (0.740, 0.1750, 305.4),
        700:  (0.670, 0.1419, 308.7),
        600:  (0.563, 0.1328, 312.1),
        500:  (0.474, 0.1148, 315.4),
        400:  (0.379, 0.0906, 318.7),
        300:  (0.308, 0.0727, 322.1),
        200:  (0.240, 0.0559, 325.4),
    },
    "red": {
        1300: (0.950, 0.0253, 11.3),
        1200: (0.922, 0.0509, 11.3),
        1100: (0.892, 0.0780, 11.3),
        1000: (0.852, 0.1149, 11.3),
        900:  (0.825, 0.1423, 11.3),
        800:  (0.712, 0.1850, 11.3),
        700:  (0.670, 0.1588, 14.7),
        600:  (0.563, 0.1487, 18.0),
        500:  (0.474, 0.1285, 21.3),
        400:  (0.379, 0.1014, 24.7),
        300:  (0.308, 0.0814, 28.0),
        200:  (0.240, 0.0626, 31.3),
    },
    "yellow": {
        1300: (0.950, 0.0213, 75.0),
        1200: (0.922, 0.0428, 75.0),
        1100: (0.892, 0.0656, 75.0),
        1000: (0.852, 0.0966, 75.0),
        900:  (0.825, 0.1196, 75.0),
        800:  (0.837, 0.1400, 75.0),
        700:  (0.670, 0.1336, 78.3),
        600:  (0.563, 0.1250, 81.7),
        500:  (0.474, 0.1081, 85.0),
        400:  (0.379, 0.0853, 88.3),
        300:  (0.308, 0.0685, 91.7),
        200:  (0.240, 0.0526, 95.0),
    },
}


# ---------------------------------------------------------------------------
# Color math: OKLCH -> Gamut-Mapped sRGB & WCAG 2.1 Contrast
# ---------------------------------------------------------------------------

def oklch_to_lin_srgb(L: float, C: float, H: float) -> tuple[float, float, float]:
    h_rad = math.radians(H)
    a = C * math.cos(h_rad)
    b = C * math.sin(h_rad)

    l_ = L + 0.3963377774 * a + 0.2158037573 * b
    m_ = L - 0.1055613458 * a - 0.0638541728 * b
    s_ = L - 0.0894841775 * a - 1.2914855480 * b

    l, m, s = l_ ** 3, m_ ** 3, s_ ** 3
    r = +4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s
    g = -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s
    b_ = -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s
    return r, g, b_


def _in_gamut(r: float, g: float, b: float) -> bool:
    eps = 1e-6
    return -eps <= r <= 1.0 + eps and -eps <= g <= 1.0 + eps and -eps <= b <= 1.0 + eps


def _compand(c: float) -> float:
    c = max(0.0, min(1.0, c))
    return 12.92 * c if c <= 0.0031308 else 1.055 * (c ** (1.0 / 2.4)) - 0.055


def oklch_to_hex(L: float, C: float, H: float) -> str:
    r, g, b = oklch_to_lin_srgb(L, C, H)
    if not _in_gamut(r, g, b):
        lo, hi = 0.0, C
        for _ in range(32):
            mid = (lo + hi) / 2.0
            rm, gm, bm = oklch_to_lin_srgb(L, mid, H)
            if _in_gamut(rm, gm, bm):
                lo = mid
            else:
                hi = mid
        r, g, b = oklch_to_lin_srgb(L, lo, H)
    return f"#{round(_compand(r) * 255):02x}{round(_compand(g) * 255):02x}{round(_compand(b) * 255):02x}"


def blend(hex1: str, hex2: str, alpha: float) -> str:
    """Blend hex1 over hex2 with weight alpha (0..1)."""
    r1, g1, b1 = int(hex1[1:3], 16), int(hex1[3:5], 16), int(hex1[5:7], 16)
    r2, g2, b2 = int(hex2[1:3], 16), int(hex2[3:5], 16), int(hex2[5:7], 16)
    r = round(r1 * alpha + r2 * (1.0 - alpha))
    g = round(g1 * alpha + g2 * (1.0 - alpha))
    b = round(b1 * alpha + b2 * (1.0 - alpha))
    return f"#{r:02x}{g:02x}{b:02x}"


def with_alpha(hex_color: str, alpha_hex: str) -> str:
    return f"{hex_color}{alpha_hex}"


def rel_luminance(hx: str) -> float:
    r, g, b = int(hx[1:3], 16) / 255.0, int(hx[3:5], 16) / 255.0, int(hx[5:7], 16) / 255.0
    def lin(c: float) -> float:
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def contrast_ratio(h1: str, h2: str) -> float:
    l1, l2 = rel_luminance(h1), rel_luminance(h2)
    if l1 < l2:
        l1, l2 = l2, l1
    return (l1 + 0.05) / (l2 + 0.05)


# Resolve all scales to sRGB hex
HEX_SCALES: dict[str, dict[int, str]] = {
    hue: {step: oklch_to_hex(*lch) for step, lch in steps.items()}
    for hue, steps in OXIDE_SCALES.items()
}


def c(hue: str, step: int) -> str:
    return HEX_SCALES[hue][step]


# ---------------------------------------------------------------------------
# Semantic Theme Definitions (Dark, Grass, Rusty, Light)
# ---------------------------------------------------------------------------

def build_variant(name: str) -> dict[str, Any]:
    if name in ("dark", "grass", "rusty"):
        is_grass = name == "grass"
        is_rusty = name == "rusty"
        surf = "rusty" if is_rusty else ("grass" if is_grass else "surface")
        bg = c(surf, 0)
        bg_dark = c(surf, -50) if (is_grass or is_rusty) else "#040a08"
        bg_raise = c(surf, 50)
        bg_secondary = c(surf, 100)
        bg_hover = c(surf, 200)
        bg_highlight = blend(c(surf, 300), bg, 0.45)
        bg_visual = blend(c("rust", 500) if is_rusty else c("green", 500), bg, 0.30)
        bg_search = blend(c("yellow", 600), bg, 0.35)
        bg_incsearch = c("rust", 800) if is_rusty else c("green", 800)

        border = c(surf, 300)
        border_subtle = c(surf, 100)
        border_raise = c(surf, 400)

        fg = c("rusty", 1000) if is_rusty else c("neutral", 1000)
        fg_raise = c("rusty", 1200) if is_rusty else c("neutral", 1200)
        fg_default = c("rusty", 800) if is_rusty else c("neutral", 800)
        fg_secondary = c("rusty", 700) if is_rusty else c("neutral", 700)
        fg_muted = c(surf, 600)
        fg_subtle = c(surf, 500)
        fg_gutter = c(surf, 400)

        # Signature Accent (Phosphor Green for Dark/Grass, Forged Copper-Rust for Rusty)
        accent_hue = "rust" if is_rusty else "green"
        accent = c(accent_hue, 800)
        accent_bright = c(accent_hue, 900)
        accent_soft = c(accent_hue, 1000)
        accent_dim = c(accent_hue, 600)
        accent_bg = c(accent_hue, 200)
        accent_bg_hover = c(accent_hue, 300)

        # Syntax Roles (faithful to Oxide dark.css + enriched for full IDE)
        syn_comment = c(surf, 600)
        syn_string = c("green", 1000)     # Luminous phosphor mint (#70eab7)
        syn_string_escape = c("cyan", 900)
        syn_keyword = c("purple", 900)    # Oxide --syntax-keyword (#d7b3ff)
        syn_operator = c("purple", 800)   # Oxide --syntax-purple (#c58cff)
        syn_function = c("blue", 900)     # Oxide --syntax-function (#b2c3ff)
        syn_method = c("blue", 800)       # Oxide --syntax-blue (#8199fe)
        syn_type = c("cyan", 800)         # Phosphor cyan-teal
        syn_constant = c("yellow", 800)   # Oxide --syntax-amber (#febb55)
        syn_number = c("yellow", 1100)    # Oxide --syntax-number (#f5d6ac)
        syn_builtin = c("red", 900)       # Oxide --syntax-builtin (#ffabb5)
        syn_parameter = c("red", 1000)    # Oxide --syntax-parameter (#ffb9c1)
        syn_property = c("blue", 1000)    # Oxide --syntax-blue-pale (#bdccff)
        syn_tag = c("red", 800)           # Oxide --color-red-800 (#ff6785)
        syn_punctuation = c("neutral", 700)

        # Diagnostics & Git
        error = c("red", 800)
        error_bg = c("red", 200)
        warning = c("yellow", 800)
        warning_bg = c("yellow", 200)
        info = c("blue", 800)
        info_bg = c("blue", 200)
        hint = c("green", 800)
        hint_bg = c("green", 200)

        git_add = c("green", 800)
        git_change = c("blue", 800)
        git_delete = c("red", 800)
        git_ignored = c("neutral", 500)

        diff_add = blend(c("green", 600), bg, 0.22)
        diff_delete = blend(c("red", 600), bg, 0.22)
        diff_change = blend(c("blue", 600), bg, 0.20)
        diff_text = blend(c("blue", 700), bg, 0.38)

        # ANSI 16 colors (tuned for legibility & phosphor pop)
        ansi = [
            c(surf, 200),        # 0  black
            c("red", 800),       # 1  red
            c("green", 800),     # 2  green (Oxide signature!)
            c("yellow", 800),    # 3  yellow
            c("blue", 800),      # 4  blue
            c("purple", 800),    # 5  magenta
            c("cyan", 800),      # 6  cyan
            c("neutral", 800),   # 7  white
            c(surf, 500),        # 8  bright black
            c("red", 900),       # 9  bright red
            c("green", 1000),    # 10 bright green
            c("yellow", 1000),   # 11 bright yellow
            c("blue", 900),      # 12 bright blue
            c("purple", 900),    # 13 bright magenta
            c("cyan", 900),      # 14 bright cyan
            c("neutral", 1100),  # 15 bright white
        ]
        appearance = "dark"
        display_name = (
            "Ferrugem Rusty" if is_rusty else ("Ferrugem Grass" if is_grass else "Ferrugem")
        )
        cursor_fg = bg
    else:
        # Light variant (warm olive-linen paper surfaces + Oxide light ink/accents)
        bg = c("paper", 1300)             # #f2f0d7
        bg_dark = c("paper", 1200)        # #ebe9cf
        bg_raise = c("paper", 1200)       # #ebe9cf
        bg_secondary = c("paper", 1100)   # #e2e0c6
        bg_hover = c("paper", 1000)       # #d9d7bd
        bg_highlight = blend(c("paper", 900), bg, 0.45)
        bg_visual = blend(c("green", 800), bg, 0.22)
        bg_search = blend(c("yellow", 800), bg, 0.32)
        bg_incsearch = c("green", 600)

        border = c("paper", 900)
        border_subtle = c("paper", 1000)
        border_raise = c("paper", 800)

        fg = c("neutral", 200)            # Crisp ink (#1f2124)
        fg_raise = c("neutral", 0)        # Deep obsidian (#0b0e12)
        fg_default = c("neutral", 300)    # Oxide light --content-default
        fg_secondary = c("neutral", 500)
        fg_muted = c("neutral", 600)      # Comments
        fg_subtle = c("neutral", 700)
        fg_gutter = c("neutral", 700)

        accent = c("green", 500)          # Oxide light --content-accent (#006c58)
        accent_bright = c("green", 600)
        accent_soft = c("green", 700)
        accent_dim = c("green", 400)
        accent_bg = c("green", 1200)
        accent_bg_hover = c("green", 1100)

        syn_comment = c("neutral", 500)
        syn_string = c("green", 500)
        syn_string_escape = c("cyan", 500)
        syn_keyword = c("purple", 500)
        syn_operator = c("purple", 600)
        syn_function = c("blue", 500)
        syn_method = c("blue", 600)
        syn_type = c("cyan", 500)
        syn_constant = c("yellow", 500)
        syn_number = c("yellow", 600)
        syn_builtin = c("red", 500)
        syn_parameter = c("red", 600)
        syn_property = c("blue", 400)
        syn_tag = c("red", 500)
        syn_punctuation = c("neutral", 500)

        error = c("red", 500)
        error_bg = c("red", 1200)
        warning = c("yellow", 500)
        warning_bg = c("yellow", 1200)
        info = c("blue", 500)
        info_bg = c("blue", 1200)
        hint = c("green", 500)
        hint_bg = c("green", 1200)

        git_add = c("green", 500)
        git_change = c("blue", 500)
        git_delete = c("red", 500)
        git_ignored = c("neutral", 700)

        diff_add = blend(c("green", 800), bg, 0.16)
        diff_delete = blend(c("red", 800), bg, 0.14)
        diff_change = blend(c("blue", 800), bg, 0.14)
        diff_text = blend(c("blue", 700), bg, 0.28)

        ansi = [
            c("neutral", 200),   # 0  black
            c("red", 500),       # 1  red
            c("green", 500),     # 2  green
            c("yellow", 500),    # 3  yellow
            c("blue", 500),      # 4  blue
            c("purple", 500),    # 5  magenta
            c("cyan", 500),      # 6  cyan
            c("neutral", 600),   # 7  white
            c("neutral", 400),   # 8  bright black
            c("red", 600),       # 9  bright red
            c("green", 600),     # 10 bright green
            c("yellow", 600),    # 11 bright yellow
            c("blue", 600),      # 12 bright blue
            c("purple", 600),    # 13 bright magenta
            c("cyan", 600),      # 14 bright cyan
            c("neutral", 0),     # 15 bright white (dark ink)
        ]
        appearance = "light"
        display_name = "Ferrugem Light"
        cursor_fg = bg

    return {
        "name": display_name,
        "id": f"ferrugem-{name}" if name != "dark" else "ferrugem",
        "variant": name,
        "appearance": appearance,
        "ui": {
            "bg": bg,
            "bg_dark": bg_dark,
            "bg_raise": bg_raise,
            "bg_secondary": bg_secondary,
            "bg_hover": bg_hover,
            "bg_highlight": bg_highlight,
            "bg_visual": bg_visual,
            "bg_search": bg_search,
            "bg_incsearch": bg_incsearch,
            "border": border,
            "border_subtle": border_subtle,
            "border_raise": border_raise,
            "fg": fg,
            "fg_raise": fg_raise,
            "fg_default": fg_default,
            "fg_secondary": fg_secondary,
            "fg_muted": fg_muted,
            "fg_subtle": fg_subtle,
            "fg_gutter": fg_gutter,
            "accent": accent,
            "accent_bright": accent_bright,
            "accent_soft": accent_soft,
            "accent_dim": accent_dim,
            "accent_bg": accent_bg,
            "accent_bg_hover": accent_bg_hover,
            "cursor": accent,
            "cursor_fg": cursor_fg,
        },
        "syntax": {
            "comment": syn_comment,
            "string": syn_string,
            "string_escape": syn_string_escape,
            "keyword": syn_keyword,
            "operator": syn_operator,
            "function": syn_function,
            "method": syn_method,
            "type": syn_type,
            "constant": syn_constant,
            "number": syn_number,
            "builtin": syn_builtin,
            "parameter": syn_parameter,
            "property": syn_property,
            "tag": syn_tag,
            "punctuation": syn_punctuation,
        },
        "diagnostic": {
            "error": error,
            "error_bg": error_bg,
            "warning": warning,
            "warning_bg": warning_bg,
            "info": info,
            "info_bg": info_bg,
            "hint": hint,
            "hint_bg": hint_bg,
        },
        "git": {
            "add": git_add,
            "change": git_change,
            "delete": git_delete,
            "ignored": git_ignored,
            "diff_add": diff_add,
            "diff_delete": diff_delete,
            "diff_change": diff_change,
            "diff_text": diff_text,
        },
        "ansi": ansi,
    }


# ---------------------------------------------------------------------------
# Writers for each target
# ---------------------------------------------------------------------------

def write_ghostty_theme(variant: dict[str, Any], path: Path) -> None:
    u = variant["ui"]
    ansi = variant["ansi"]
    lines = [
        f"# {variant['name']} — Oxide Computer-inspired theme",
        f"# Generated by scripts/build.py from OKLCH scales",
        "",
        f"background = {u['bg']}",
        f"foreground = {u['fg']}",
        f"cursor-color = {u['cursor']}",
        f"cursor-text = {u['cursor_fg']}",
        f"selection-background = {u['bg_visual']}",
        f"selection-foreground = {u['fg_raise']}",
        "",
        "# ANSI 16-color palette",
    ]
    for idx, hx in enumerate(ansi):
        lines.append(f"palette = {idx}={hx}")
    lines.append("")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")


def build_herdr_tokens(variant: dict[str, Any]) -> dict[str, str]:
    u = variant["ui"]
    s = variant["syntax"]
    d = variant["diagnostic"]
    is_light = variant["appearance"] == "light"
    return {
        "panel_bg": u["bg"],
        "sidebar_bg": u["bg_dark"],
        "active_row_bg": u["bg_secondary"],
        "selection_bg": u["bg_visual"],
        "surface_dim": u["border"],
        "surface0": u["bg_secondary"] if is_light else u["bg_raise"],
        "surface1": u["bg_hover"],
        "overlay0": u["fg_muted"] if is_light else u["fg_subtle"],
        "overlay1": u["fg_secondary"] if is_light else u["fg_muted"],
        "text": u["fg"],
        "subtext0": u["fg_secondary"],
        "accent": u["accent"],
        "red": d["error"],
        "green": d["hint"],
        "yellow": d["warning"],
        "blue": d["info"],
        "mauve": s["keyword"] if is_light else s["operator"],
        "teal": s["type"],
        "peach": c("rust", 500) if is_light else c("rust", 800),
    }


def _format_herdr_token_lines(tokens: dict[str, str]) -> list[str]:
    return [f'{k} = "{v}"' for k, v in tokens.items()]


def write_herdr_theme(variant: dict[str, Any], path: Path) -> None:
    base_name = "catppuccin-latte" if variant["appearance"] == "light" else "catppuccin"
    tokens = build_herdr_tokens(variant)
    lines = [
        f"# {variant['name']} for Herdr — Oxide Computer-inspired theme",
        "# Generated by scripts/build.py from OKLCH scales",
        "# Paste into ~/.config/herdr/config.toml or run: ./themes/herdr/install.sh " + variant["id"],
        "",
        "[theme]",
        f'name = "{base_name}"',
        "auto_switch = false",
        "",
        "[theme.custom]",
        *_format_herdr_token_lines(tokens),
        "",
    ]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")


def write_herdr_auto_theme(dark_variant: dict[str, Any], light_variant: dict[str, Any], path: Path) -> None:
    auto_id = f"{dark_variant['id']}-auto"
    lines = [
        f"# {dark_variant['name']} + {light_variant['name']} (Auto-Switch) for Herdr",
        "# Generated by scripts/build.py from OKLCH scales",
        f"# Paste into ~/.config/herdr/config.toml or run: ./themes/herdr/install.sh {auto_id}",
        "",
        "[theme]",
        'name = "catppuccin"',
        "auto_switch = true",
        'dark_name = "catppuccin"',
        'light_name = "catppuccin-latte"',
        "",
        "[theme.custom.dark]",
        *_format_herdr_token_lines(build_herdr_tokens(dark_variant)),
        "",
        "[theme.custom.light]",
        *_format_herdr_token_lines(build_herdr_tokens(light_variant)),
        "",
    ]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")


def build_zed_theme_entry(v: dict[str, Any]) -> dict[str, Any]:
    u = v["ui"]
    s = v["syntax"]
    d = v["diagnostic"]
    g = v["git"]
    a = v["ansi"]
    is_dark = v["appearance"] == "dark"

    def alpha(hx: str, a_hex: str) -> str:
        return f"{hx}{a_hex}"

    # Players (multiplayer / collaborative cursors)
    player_colors = [
        u["accent"],
        s["method"],
        s["operator"],
        s["constant"],
        s["tag"],
        s["type"],
    ]
    players = [
        {
            "cursor": col,
            "background": col,
            "selection": alpha(col, "33" if is_dark else "28"),
        }
        for col in player_colors
    ]

    return {
        "name": v["name"],
        "appearance": v["appearance"],
        "style": {
            "border": u["border"],
            "border.variant": u["border_subtle"],
            "border.focused": u["accent"],
            "border.selected": u["accent_dim"],
            "border.transparent": "#00000000",
            "border.disabled": u["border_subtle"],
            "elevated_surface.background": u["bg_raise"],
            "surface.background": u["bg_dark"],
            "background": u["bg"],
            "element.background": u["bg_secondary"],
            "element.hover": u["bg_hover"],
            "element.active": u["accent_bg"],
            "element.selected": u["accent_bg_hover"],
            "element.disabled": u["bg_secondary"],
            "drop_target.background": alpha(u["accent"], "26"),
            "ghost_element.background": "#00000000",
            "ghost_element.hover": u["bg_hover"],
            "ghost_element.active": u["accent_bg"],
            "ghost_element.selected": u["bg_secondary"],
            "ghost_element.disabled": "#00000000",
            "text": u["fg"],
            "text.muted": u["fg_secondary"],
            "text.placeholder": u["fg_muted"],
            "text.disabled": u["fg_subtle"],
            "text.accent": u["accent"],
            "icon": u["fg_default"],
            "icon.muted": u["fg_muted"],
            "icon.disabled": u["fg_subtle"],
            "icon.placeholder": u["fg_muted"],
            "icon.accent": u["accent"],
            "status_bar.background": u["bg_dark"],
            "title_bar.background": u["bg_dark"],
            "title_bar.inactive_background": u["bg_dark"],
            "toolbar.background": u["bg"],
            "tab_bar.background": u["bg_dark"],
            "tab.inactive_background": u["bg_dark"],
            "tab.active_background": u["bg"],
            "search.match_background": alpha(d["warning"], "44"),
            "panel.background": u["bg_dark"],
            "panel.focused_border": u["accent"],
            "pane.focused_border": u["accent"],
            "scrollbar.thumb.background": alpha(u["fg_subtle"], "55"),
            "scrollbar.thumb.hover_background": alpha(u["fg_muted"], "88"),
            "scrollbar.thumb.border": "#00000000",
            "scrollbar.track.background": "#00000000",
            "scrollbar.track.border": u["border_subtle"],
            "editor.foreground": u["fg"],
            "editor.background": u["bg"],
            "editor.gutter.background": u["bg"],
            "editor.subheader.background": u["bg_raise"],
            "editor.active_line.background": alpha(u["bg_hover"], "66"),
            "editor.highlighted_line.background": alpha(u["accent"], "18"),
            "editor.line_number": u["fg_gutter"],
            "editor.active_line_number": u["accent"],
            "editor.hover_line_number": u["fg_default"],
            "editor.invisible": u["fg_subtle"],
            "editor.wrap_guide": alpha(u["border"], "66"),
            "editor.active_wrap_guide": u["border_raise"],
            "editor.document_highlight.read_background": alpha(u["accent"], "22"),
            "editor.document_highlight.write_background": alpha(s["method"], "2e"),
            "editor.indent_guide": alpha(u["border"], "66"),
            "editor.indent_guide_active": u["accent_dim"],
            "terminal.background": u["bg"],
            "terminal.foreground": u["fg"],
            "terminal.bright_foreground": u["fg_raise"],
            "terminal.dim_foreground": u["fg_muted"],
            "terminal.ansi.black": a[0],
            "terminal.ansi.red": a[1],
            "terminal.ansi.green": a[2],
            "terminal.ansi.yellow": a[3],
            "terminal.ansi.blue": a[4],
            "terminal.ansi.magenta": a[5],
            "terminal.ansi.cyan": a[6],
            "terminal.ansi.white": a[7],
            "terminal.ansi.bright_black": a[8],
            "terminal.ansi.bright_red": a[9],
            "terminal.ansi.bright_green": a[10],
            "terminal.ansi.bright_yellow": a[11],
            "terminal.ansi.bright_blue": a[12],
            "terminal.ansi.bright_magenta": a[13],
            "terminal.ansi.bright_cyan": a[14],
            "terminal.ansi.bright_white": a[15],
            "link_text.hover": u["accent_bright"],
            "conflict": d["warning"],
            "conflict.background": d["warning_bg"],
            "conflict.border": d["warning"],
            "created": g["add"],
            "created.background": g["diff_add"],
            "created.border": g["add"],
            "deleted": g["delete"],
            "deleted.background": g["diff_delete"],
            "deleted.border": g["delete"],
            "error": d["error"],
            "error.background": d["error_bg"],
            "error.border": d["error"],
            "hidden": g["ignored"],
            "hidden.background": u["bg_secondary"],
            "hidden.border": u["border_subtle"],
            "hint": d["hint"],
            "hint.background": d["hint_bg"],
            "hint.border": d["hint"],
            "ignored": g["ignored"],
            "ignored.background": u["bg_secondary"],
            "ignored.border": u["border_subtle"],
            "info": d["info"],
            "info.background": d["info_bg"],
            "info.border": d["info"],
            "modified": g["change"],
            "modified.background": g["diff_change"],
            "modified.border": g["change"],
            "predictive": u["fg_muted"],
            "predictive.background": u["bg_raise"],
            "predictive.border": u["border"],
            "renamed": s["type"],
            "renamed.background": u["bg_raise"],
            "renamed.border": s["type"],
            "success": u["accent"],
            "success.background": u["accent_bg"],
            "success.border": u["accent"],
            "unreachable": u["fg_subtle"],
            "unreachable.background": u["bg_secondary"],
            "unreachable.border": u["border_subtle"],
            "warning": d["warning"],
            "warning.background": d["warning_bg"],
            "warning.border": d["warning"],
            "players": players,
            "syntax": {
                "attribute": {"color": s["constant"], "font_style": None, "font_weight": None},
                "boolean": {"color": s["constant"], "font_style": None, "font_weight": None},
                "comment": {"color": s["comment"], "font_style": "italic", "font_weight": None},
                "comment.doc": {"color": u["fg_secondary"], "font_style": "italic", "font_weight": None},
                "constant": {"color": s["constant"], "font_style": None, "font_weight": None},
                "constructor": {"color": s["type"], "font_style": None, "font_weight": None},
                "embedded": {"color": u["fg"], "font_style": None, "font_weight": None},
                "emphasis": {"color": s["builtin"], "font_style": "italic", "font_weight": None},
                "emphasis.strong": {"color": s["constant"], "font_style": None, "font_weight": 700},
                "enum": {"color": s["type"], "font_style": None, "font_weight": None},
                "function": {"color": s["function"], "font_style": None, "font_weight": None},
                "function.method": {"color": s["method"], "font_style": None, "font_weight": None},
                "function.builtin": {"color": s["builtin"], "font_style": None, "font_weight": None},
                "hint": {"color": u["fg_muted"], "font_style": "italic", "font_weight": None},
                "keyword": {"color": s["keyword"], "font_style": None, "font_weight": None},
                "label": {"color": u["accent"], "font_style": None, "font_weight": None},
                "link_text": {"color": u["accent"], "font_style": None, "font_weight": None},
                "link_uri": {"color": s["method"], "font_style": "italic", "font_weight": None},
                "number": {"color": s["number"], "font_style": None, "font_weight": None},
                "operator": {"color": s["operator"], "font_style": None, "font_weight": None},
                "predictive": {"color": u["fg_muted"], "font_style": "italic", "font_weight": None},
                "preproc": {"color": s["operator"], "font_style": None, "font_weight": None},
                "primary": {"color": u["fg"], "font_style": None, "font_weight": None},
                "property": {"color": s["property"], "font_style": None, "font_weight": None},
                "punctuation": {"color": s["punctuation"], "font_style": None, "font_weight": None},
                "punctuation.bracket": {"color": s["punctuation"], "font_style": None, "font_weight": None},
                "punctuation.delimiter": {"color": s["punctuation"], "font_style": None, "font_weight": None},
                "punctuation.list_marker": {"color": u["accent"], "font_style": None, "font_weight": None},
                "punctuation.special": {"color": s["operator"], "font_style": None, "font_weight": None},
                "string": {"color": s["string"], "font_style": None, "font_weight": None},
                "string.escape": {"color": s["string_escape"], "font_style": None, "font_weight": None},
                "string.regex": {"color": s["string_escape"], "font_style": None, "font_weight": None},
                "string.special": {"color": u["accent"], "font_style": None, "font_weight": None},
                "string.special.symbol": {"color": s["builtin"], "font_style": None, "font_weight": None},
                "tag": {"color": s["tag"], "font_style": None, "font_weight": None},
                "text.literal": {"color": s["string"], "font_style": None, "font_weight": None},
                "title": {"color": u["accent"], "font_style": None, "font_weight": 700},
                "type": {"color": s["type"], "font_style": None, "font_weight": None},
                "type.builtin": {"color": s["type"], "font_style": None, "font_weight": None},
                "variable": {"color": u["fg"], "font_style": None, "font_weight": None},
                "variable.member": {"color": s["property"], "font_style": None, "font_weight": None},
                "variable.parameter": {"color": s["parameter"], "font_style": "italic", "font_weight": None},
                "variable.special": {"color": s["builtin"], "font_style": None, "font_weight": None},
                "variant": {"color": s["constant"], "font_style": None, "font_weight": None},
            },
        },
    }


def write_zed_family(variants: list[dict[str, Any]], path: Path) -> None:
    family = {
        "$schema": "https://zed.dev/schema/themes/v0.2.0.json",
        "name": "Ferrugem",
        "author": "Samuel Torres",
        "themes": [build_zed_theme_entry(v) for v in variants],
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(family, indent=2) + "\n", encoding="utf-8")


def _lua_table(obj: Any, indent: int = 0) -> str:
    pad = "  " * indent
    if isinstance(obj, dict):
        items = []
        for k, v in obj.items():
            key = f'["{k}"]' if not str(k).isidentifier() else str(k)
            items.append(f"{pad}  {key} = {_lua_table(v, indent + 1)},")
        return "{\n" + "\n".join(items) + f"\n{pad}}}"
    if isinstance(obj, list):
        items = [f"{pad}  {_lua_table(v, indent + 1)}," for v in obj]
        return "{\n" + "\n".join(items) + f"\n{pad}}}"
    if isinstance(obj, str):
        return f'"{obj}"'
    if isinstance(obj, bool):
        return "true" if obj else "false"
    return str(obj)


def write_nvim_palette(variants: dict[str, dict[str, Any]], path: Path) -> None:
    lua_data = {}
    for key, v in variants.items():
        # Flatten into an ergonomic Neovim palette table
        flat: dict[str, Any] = {
            "none": "NONE",
            "appearance": v["appearance"],
        }
        flat.update(v["ui"])
        for sk, sv in v["syntax"].items():
            flat[f"syn_{sk}"] = sv
        flat.update(v["diagnostic"])
        flat["git"] = v["git"]
        flat["ansi"] = v["ansi"]
        lua_data[key] = flat

    content = (
        "-- Auto-generated by scripts/build.py — do not edit by hand.\n"
        "-- Source: Oxide Computer Design System OKLCH scales.\n\n"
        "local M = {}\n\n"
        f"M.palettes = {_lua_table(lua_data, 0)}\n\n"
        "function M.get(style)\n"
        '  return vim.deepcopy(M.palettes[style] or M.palettes.dark)\n'
        "end\n\n"
        "return M\n"
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def write_palette_svg(variants: dict[str, dict[str, Any]], path: Path) -> None:
    """Generate an Oxide-style 2x2 SVG palette card for all 4 variants."""
    cards = []
    order = ["dark", "grass", "rusty", "light"]
    card_w, card_h, gap, pad = 340, 300, 16, 16
    total_w = pad * 2 + card_w * 2 + gap
    total_h = pad * 2 + card_h * 2 + gap

    for idx, key in enumerate(order):
        v = variants[key]
        u = v["ui"]
        s = v["syntax"]
        col_grid = idx % 2
        row_grid = idx // 2
        x = pad + col_grid * (card_w + gap)
        y = pad + row_grid * (card_h + gap)

        swatches = [
            u["bg"], u["bg_raise"], u["bg_secondary"], u["border"],
            u["accent"], s["string"], s["type"], s["function"],
            s["keyword"], s["constant"], s["builtin"], s["tag"],
        ]
        swatch_rects = []
        for si, col in enumerate(swatches):
            col_i = si % 6
            row_i = si // 6
            sx = x + 16 + col_i * 52
            sy = y + 60 + row_i * 26
            swatch_rects.append(
                f'<rect x="{sx}" y="{sy}" width="46" height="19" rx="2" fill="{col}" stroke="{u["border"]}" stroke-width="0.75"/>'
            )

        # Mini Rust specimen
        cy = y + 138
        code_svg = f"""
  <rect x="{x+16}" y="{cy-16}" width="{card_w-32}" height="148" rx="2" fill="{u['bg_dark']}" stroke="{u['border']}" stroke-width="1"/>
  <text x="{x+26}" y="{cy+4}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11" fill="{s['comment']}" font-style="italic">// sled telemetry [{key}]</text>
  <text x="{x+26}" y="{cy+24}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11">
    <tspan fill="{s['keyword']}">pub struct</tspan><tspan fill="{u['fg']}"> </tspan><tspan fill="{s['type']}">Sled</tspan><tspan fill="{s['punctuation']}"> {{</tspan>
  </text>
  <text x="{x+26}" y="{cy+42}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11">
    <tspan fill="{s['property']}">  slot</tspan><tspan fill="{s['punctuation']}">: </tspan><tspan fill="{s['type']}">u8</tspan><tspan fill="{s['punctuation']}">,</tspan>
  </text>
  <text x="{x+26}" y="{cy+60}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11">
    <tspan fill="{s['property']}">  rev</tspan><tspan fill="{s['punctuation']}">: </tspan><tspan fill="{s['type']}">&amp;str</tspan><tspan fill="{s['punctuation']}">,</tspan>
  </text>
  <text x="{x+26}" y="{cy+78}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11">
    <tspan fill="{s['punctuation']}">}}</tspan>
  </text>
  <text x="{x+26}" y="{cy+98}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11">
    <tspan fill="{s['keyword']}">fn</tspan><tspan fill="{u['fg']}"> </tspan><tspan fill="{s['function']}">boot</tspan><tspan fill="{s['punctuation']}">(</tspan><tspan fill="{s['parameter']}" font-style="italic">n</tspan><tspan fill="{s['punctuation']}">: </tspan><tspan fill="{s['type']}">u8</tspan><tspan fill="{s['punctuation']}">) </tspan><tspan fill="{s['operator']}">-&gt;</tspan><tspan fill="{u['fg']}"> </tspan><tspan fill="{s['type']}">bool</tspan><tspan fill="{s['punctuation']}"> {{</tspan>
  </text>
  <text x="{x+26}" y="{cy+116}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11">
    <tspan fill="{s['builtin']}">  println!</tspan><tspan fill="{s['punctuation']}">(</tspan><tspan fill="{s['string']}">"gimlet-{{n}}"</tspan><tspan fill="{s['punctuation']}">); </tspan><tspan fill="{s['constant']}">true</tspan>
  </text>"""

        cards.append(f"""
  <g>
    <rect x="{x}" y="{y}" width="{card_w}" height="{card_h}" rx="4" fill="{u['bg']}" stroke="{u['border']}" stroke-width="1.25"/>
    <rect x="{x+16}" y="{y+18}" width="8" height="8" rx="1" fill="{u['accent']}"/>
    <text x="{x+32}" y="{y+26}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="12" font-weight="700" fill="{u['fg_raise']}" letter-spacing="0.06em">{v['name'].upper()}</text>
    <text x="{x+card_w-16}" y="{y+26}" text-anchor="end" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" fill="{u['fg_muted']}">{u['bg']}</text>
    <line x1="{x+16}" y1="{y+42}" x2="{x+card_w-16}" y2="{y+42}" stroke="{u['border']}" stroke-width="1"/>
    {''.join(swatch_rects)}
    {code_svg}
  </g>""")

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{total_w}" height="{total_h}" viewBox="0 0 {total_w} {total_h}">
  <rect width="{total_w}" height="{total_h}" rx="6" fill="#040a08"/>
  {''.join(cards)}
</svg>
"""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(svg, encoding="utf-8")


def main() -> None:
    variants = {name: build_variant(name) for name in ("dark", "grass", "rusty", "light")}

    # 1. Canonical palette JSON
    palette_doc = {
        "name": "Ferrugem",
        "description": "Oxide Computer-inspired OKLCH color palette with Tokyo Night ergonomics",
        "source": "https://github.com/oxidecomputer/design-system",
        "scales_hex": {
            hue: {str(step): hx for step, hx in sorted(steps.items())}
            for hue, steps in HEX_SCALES.items()
        },
        "variants": variants,
    }
    palette_path = ROOT / "palette" / "ferrugem.json"
    palette_path.parent.mkdir(parents=True, exist_ok=True)
    palette_path.write_text(json.dumps(palette_doc, indent=2) + "\n", encoding="utf-8")

    # 2. Ghostty & Rex themes (Rex natively imports Ghostty theme files)
    for key, v in variants.items():
        filename = v["id"]
        write_ghostty_theme(v, ROOT / "themes" / "ghostty" / filename)
        write_ghostty_theme(v, ROOT / "themes" / "rex" / filename)

    # 2b. Herdr themes (per-variant + light/dark auto-switch presets)
    for key, v in variants.items():
        write_herdr_theme(v, ROOT / "themes" / "herdr" / f"{v['id']}.toml")
    for dark_key in ("dark", "grass", "rusty"):
        dv = variants[dark_key]
        write_herdr_auto_theme(dv, variants["light"], ROOT / "themes" / "herdr" / f"{dv['id']}-auto.toml")

    # 3. Zed theme family
    write_zed_family(
        [variants["dark"], variants["grass"], variants["rusty"], variants["light"]],
        ROOT / "themes" / "zed" / "themes" / "ferrugem.json",
    )

    # 4. Neovim palette
    write_nvim_palette(variants, ROOT / "lua" / "ferrugem" / "palette.lua")

    # 5. SVG palette preview, docs JSON & JS bundle (works over file:// and GitHub Pages)
    write_palette_svg(variants, ROOT / "assets" / "palette.svg")
    docs_dir = ROOT / "docs"
    docs_dir.mkdir(parents=True, exist_ok=True)
    palette_json_str = json.dumps(palette_doc, indent=2) + "\n"
    (docs_dir / "palette.json").write_text(palette_json_str, encoding="utf-8")
    (docs_dir / "palette-data.js").write_text(
        "// Auto-generated by scripts/build.py\nwindow.FERRUGEM_PALETTE = " + palette_json_str.strip() + ";\n",
        encoding="utf-8",
    )

    # Contrast verification summary
    print("Generated Ferrugem themes successfully!\n")
    for key, v in variants.items():
        bg = v["ui"]["bg"]
        fg = v["ui"]["fg"]
        accent = v["ui"]["accent"]
        comment = v["syntax"]["comment"]
        print(
            f"  [{v['name']:14s}] bg={bg}  fg={fg} ({contrast_ratio(fg, bg):.2f}:1)  "
            f"accent={accent} ({contrast_ratio(accent, bg):.2f}:1)  "
            f"comment={comment} ({contrast_ratio(comment, bg):.2f}:1)"
        )


if __name__ == "__main__":
    main()
