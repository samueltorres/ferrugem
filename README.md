<div align="center">

# FERRUGEM

**An [Oxide Computer](https://oxide.computer)-inspired OKLCH color theme family with [Tokyo Night](https://github.com/folke/tokyonight.nvim) ergonomics.**

*Built for **Ghostty**, **Rex**, **Herdr**, **Neovim**, and **Zed** · **[Live Interactive Showcase →](https://samueltorres.github.io/ferrugem/)***

![Ferrugem Palette Preview](assets/palette.svg)

</div>

---

## Philosophy

*Ferrugem* (Portuguese for *rust* / *oxide*) is derived directly from Oxide Computer Company's open-source [`@oxide/design-system`](https://github.com/oxidecomputer/design-system) OKLCH scales:

- **Phosphor-tinted obsidian surfaces** (`hue 176°`) — deep CRT-inspired dark canvases without clipping to pure `#000000`
- **Signature Oxide Phosphor Green** (`oklch(0.77 0.1919 163.7)` → `#00d497`) rationed for cursors, focus rings, active chrome, and signal states
- **Perceptually uniform syntax hues** — Oxide's blue, purple, red, and yellow scales plus a matched OKLCH cyan (`hue 198°`), all WCAG AA/AAA verified
- **Single source of truth** — every theme file, Lua palette, SVG card, and showcase website asset is generated from [`scripts/build.py`](scripts/build.py)

---

## Variants

| Variant | Canvas (`bg`) | Sidebar (`bg_dark`) | Foreground (`fg`) | Accent | Comments | Character |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Ferrugem** *(Dark)* | `#06100d` | `#040a08` | `#e6e6e6` *(15.5:1)* | `#00d497` *(10.0:1)* | `#7e8382` *(5.0:1)* | Deep phosphor-tinted obsidian |
| **Ferrugem Grass** | `#17211e` | `#0f1a17` | `#e6e6e6` *(13.2:1)* | `#00d497` *(8.5:1)* | `#858b89` *(4.8:1)* | Balanced lifted emerald-slate |
| **Ferrugem Rusty** | `#1e110d` | `#170b07` | `#ede5e0` *(14.8:1)* | `#ff8b5d` *(8.0:1)* | `#8e8380` *(5.0:1)* | Warm iron-oxide rust-umber & forged copper |
| **Ferrugem Light** | `#fdfdfd` | `#f7f7f7` | `#1f2124` *(15.9:1)* | `#006c58` *(6.3:1)* | `#5d5e61` *(6.4:1)* | Crisp Oxide `[data-theme="light"]` |

---

## Color Palette Reference

### Surfaces & UI

| Role | Ferrugem (Dark) | Ferrugem Grass | Ferrugem Rusty | Ferrugem Light | Usage |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `bg` | `#06100d` | `#17211e` | `#1e110d` | `#fdfdfd` | Primary editor & terminal canvas |
| `bg_dark` | `#040a08` | `#0f1a17` | `#170b07` | `#f7f7f7` | Sidebars, status bar, tab bar |
| `bg_raise` | `#0d1715` | `#1f2926` | `#251915` | `#f7f7f7` | Floats, popovers, command palettes |
| `bg_secondary` | `#131c19` | `#252f2c` | `#2c201c` | `#eeeeee` | Cursor line, inputs, secondary panels |
| `bg_hover` | `#1b2321` | `#2b3532` | `#342824` | `#e6e6e6` | Interactive hover states |
| `border` | `#2c3432` | `#37413e` | `#403532` | `#dedede` | 1px hairline borders & splits |
| `fg` | `#e6e6e6` | `#e6e6e6` | `#ede5e0` | `#1f2124` | Primary code foreground |
| `accent` | `#00d497` | `#00d497` | `#ff8b5d` | `#006c58` | Cursor, active line nr, focus, primary signal |

### Syntax Roles

| Role | Dark / Grass | Light | Oxide Scale |
| :--- | :---: | :---: | :--- |
| Comments | `#7e8382` / `#858b89` | `#5d5e61` | `surface-600` / `grass-600` / `neutral-500` |
| Strings | `#70eab7` | `#006c58` | `green-1000` / `green-500` |
| Types / Structs | `#00cbd0` | `#006572` | `cyan-800` / `cyan-500` |
| Functions | `#b2c3ff` | `#545491` | `blue-900` / `blue-500` |
| Methods / Info | `#8199fe` | `#676db7` | `blue-800` / `blue-600` |
| Keywords | `#d7b3ff` | `#744587` | `purple-900` / `purple-500` |
| Operators | `#c58cff` | `#8f5cad` | `purple-800` / `purple-600` |
| Constants / Warn | `#febb55` | `#755700` | `yellow-800` / `yellow-500` |
| Numbers | `#f5d6ac` | `#976d00` | `yellow-1100` / `yellow-600` |
| Builtins | `#ffabb5` | `#97373b` | `red-900` / `red-500` |
| Parameters *(italic)* | `#ffb9c1` | `#bc4953` | `red-1000` / `red-600` |
| Errors / Tags | `#ff6785` | `#97373b` | `red-800` / `red-500` |

---

## Interactive Website & Terminal Preview

- **Website**: Open [`docs/index.html`](docs/index.html) directly in a browser (or enable GitHub Pages on `/docs`) for live Dark / Grass / Light switching, Rust/Go/TS/Terminal specimens, click-to-copy tokens, and the full OKLCH scale matrix.
- **Terminal Preview**:
  ```bash
  python3 scripts/preview.py dark   # or: grass | light
  ```

---

## Installation

### Ghostty

```bash
mkdir -p ~/.config/ghostty/themes
cp themes/ghostty/* ~/.config/ghostty/themes/
```

Add to `~/.config/ghostty/config`:

```ini
theme = light:ferrugem-light,dark:ferrugem
# or for Grass:
# theme = light:ferrugem-light,dark:ferrugem-grass
```

### Rex

```bash
mkdir -p ~/.config/rex/themes
cp themes/rex/ferrugem       ~/.config/rex/themes/Ferrugem
cp themes/rex/ferrugem-grass ~/.config/rex/themes/"Ferrugem Grass"
cp themes/rex/ferrugem-light ~/.config/rex/themes/"Ferrugem Light"
```

Or run `./themes/rex/install.sh`, then select **Ferrugem**, **Ferrugem Grass**, or **Ferrugem Light** in **Settings → Themes**.

### Herdr

Install directly into `~/.config/herdr/config.toml` (backs up your existing config, preserves all non-theme settings, validates with `herdr config check`, and reloads the running server):

```bash
./themes/herdr/install.sh ferrugem            # Ferrugem (Dark)
# or:
./themes/herdr/install.sh ferrugem-grass      # Ferrugem Grass
./themes/herdr/install.sh ferrugem-rusty      # Ferrugem Rusty
./themes/herdr/install.sh ferrugem-light      # Ferrugem Light
./themes/herdr/install.sh ferrugem-auto       # Auto-switch Dark / Light
./themes/herdr/install.sh ferrugem-grass-auto # Auto-switch Grass / Light
./themes/herdr/install.sh ferrugem-rusty-auto # Auto-switch Rusty / Light
```

Or copy the `[theme]` and `[theme.custom]` blocks manually from any file in [`themes/herdr/`](themes/herdr/) into `~/.config/herdr/config.toml` and run `herdr server reload-config`.

### Neovim

With [`lazy.nvim`](https://github.com/folke/lazy.nvim):

```lua
{
  "samueltorres/ferrugem",
  lazy = false,
  priority = 1000,
  opts = {
    style = "dark", -- "dark" | "grass" | "light"
    transparent = false,
    terminal_colors = true,
  },
  config = function(_, opts)
    require("ferrugem").setup(opts)
    vim.cmd.colorscheme("ferrugem")
  end,
}
```

Or with Neovim 0.12's `vim.opt.rtp` / `vim.pack`:

```lua
vim.opt.rtp:prepend('/path/to/ferrugem')
require('ferrugem').setup({ style = 'dark' }) -- auto-switches to light when vim.o.background == 'light'
vim.cmd.colorscheme('ferrugem') -- or 'ferrugem-grass' / 'ferrugem-light'
```

Includes built-in `lualine` (`theme = "ferrugem"`), `snacks.nvim`, `blink.cmp`, `which-key`, `mini.nvim`, `telescope`, `gitsigns`, and full Treesitter + LSP semantic token highlights.

### Zed

```bash
mkdir -p ~/.config/zed/themes
cp themes/zed/themes/ferrugem.json ~/.config/zed/themes/
```

Add to `~/.config/zed/settings.json`:

```json
"theme": {
  "mode": "system",
  "light": "Ferrugem Light",
  "dark": "Ferrugem Grass"
}
```

Or install [`themes/zed`](themes/zed) via **zed: install dev extension**.

---

## Regenerating from Source

```bash
python3 scripts/build.py
```

## License

MIT — see [LICENSE](LICENSE). Color scales inspired by Oxide Computer Company's `@oxide/design-system` (MPL-2.0).
