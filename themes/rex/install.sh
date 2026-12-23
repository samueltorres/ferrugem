#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

if ! command -v rex >/dev/null 2>&1; then
  echo "Error: 'rex' CLI not found in PATH." >&2
  echo "You can still import any file in $SCRIPT_DIR manually via:" >&2
  echo "  Rex > Settings > Themes > Import Theme" >&2
  exit 1
fi

CLIENT="${REX_CLIENT:-}"
CLIENT_ARGS=()
if [[ -n "$CLIENT" ]]; then
  CLIENT_ARGS=(-C "$CLIENT")
fi

for variant in ferrugem ferrugem-grass ferrugem-rusty ferrugem-light; do
  theme_path="$SCRIPT_DIR/$variant"
  echo "Importing $variant into Rex..."
  rex "${CLIENT_ARGS[@]}" do client.theme.import "path=$theme_path"
done

echo "Done! Select Ferrugem in Rex > Settings > Themes."
