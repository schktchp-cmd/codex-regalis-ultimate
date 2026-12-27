#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
SOURCE="$ROOT/plugin-src"
OUTPUT="${1:-$ROOT/Codex-Regalis-Cursor.zip}"

command -v zip >/dev/null 2>&1 || { echo "zip est requis pour construire le plugin." >&2; exit 1; }
[[ -f "$SOURCE/__init__.py" && -f "$SOURCE/plugin-import-name-codex_regalis_cursor.txt" ]] || {
  echo "Sources du plugin incomplètes." >&2
  exit 1
}
[[ -s "$SOURCE/assets/book-cursor.png" && -s "$SOURCE/assets/arrow-cursor.png" ]] || {
  echo "Images des curseurs manquantes." >&2
  exit 1
}

OUTPUT_DIR="$(dirname -- "$OUTPUT")"
mkdir -p "$OUTPUT_DIR"
OUTPUT="$(cd "$OUTPUT_DIR" && pwd)/$(basename -- "$OUTPUT")"
rm -f "$OUTPUT"
(
  cd "$SOURCE"
  zip -qr "$OUTPUT" .
)
echo "Plugin Calibre créé : $OUTPUT"
