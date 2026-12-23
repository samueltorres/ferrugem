#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

usage() {
  cat <<'EOF'
Usage: ./themes/herdr/install.sh [variant]

Variants:
  ferrugem              Ferrugem (Dark) [default]
  ferrugem-grass        Ferrugem Grass
  ferrugem-rusty        Ferrugem Rusty
  ferrugem-light        Ferrugem Light
  ferrugem-auto         Auto-switch: Ferrugem (Dark) / Ferrugem Light
  ferrugem-grass-auto   Auto-switch: Ferrugem Grass / Ferrugem Light
  ferrugem-rusty-auto   Auto-switch: Ferrugem Rusty / Ferrugem Light

Environment:
  HERDR_CONFIG_PATH     Override target config path (default: ~/.config/herdr/config.toml)
EOF
}

if [[ "${1:-}" == "-h" || "${1:-}" == "--help" ]]; then
  usage
  exit 0
fi

VARIANT="${1:-ferrugem}"
THEME_FILE="$SCRIPT_DIR/${VARIANT}.toml"

if [[ ! -f "$THEME_FILE" ]]; then
  echo "Error: unknown variant '$VARIANT' (expected file: $THEME_FILE)" >&2
  echo "" >&2
  usage >&2
  exit 1
fi

CONFIG_PATH="${HERDR_CONFIG_PATH:-${XDG_CONFIG_HOME:-$HOME/.config}/herdr/config.toml}"
mkdir -p "$(dirname "$CONFIG_PATH")"

if [[ -f "$CONFIG_PATH" ]]; then
  BACKUP_PATH="${CONFIG_PATH}.bak.$(date +%Y%m%d%H%M%S)"
  cp "$CONFIG_PATH" "$BACKUP_PATH"
  echo "Backed up existing config to $BACKUP_PATH"

  python3 - "$CONFIG_PATH" "$THEME_FILE" <<'PY'
import re
import sys
from pathlib import Path

config_path = Path(sys.argv[1])
theme_path = Path(sys.argv[2])

existing_lines = config_path.read_text(encoding="utf-8").splitlines()
theme_text = theme_path.read_text(encoding="utf-8").strip()

section_re = re.compile(r"^\s*\[([^\]]+)\]\s*(?:#.*)?$")
kept: list[str] = []
in_theme_section = False

for line in existing_lines:
    m = section_re.match(line)
    if m:
        sec = m.group(1).strip()
        if sec == "theme" or sec.startswith("theme."):
            in_theme_section = True
            continue
        in_theme_section = False
    if not in_theme_section:
        kept.append(line)

# Trim trailing blank lines before appending the new theme block
while kept and kept[-1].strip() == "":
    kept.pop()

if kept:
    merged = "\n".join(kept) + "\n\n" + theme_text + "\n"
else:
    merged = theme_text + "\n"

config_path.write_text(merged, encoding="utf-8")
PY
else
  cp "$THEME_FILE" "$CONFIG_PATH"
fi

echo "Installed '$VARIANT' theme into $CONFIG_PATH"

if command -v herdr >/dev/null 2>&1; then
  if HERDR_CONFIG_PATH="$CONFIG_PATH" herdr config check; then
    if herdr server reload-config >/dev/null 2>&1; then
      echo "Reloaded running Herdr server."
    else
      echo "Done! Start Herdr or reload config (prefix+Shift+R) to see the theme."
    fi
  else
    echo "Warning: 'herdr config check' reported issues with $CONFIG_PATH" >&2
    exit 1
  fi
fi
