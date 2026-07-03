#!/usr/bin/env bash
# Downloads all models listed in models-manifest.json into a target ComfyUI install.
#
# Usage:
#   ./setup.sh /path/to/ComfyUI
#
set -euo pipefail

COMFYUI_DIR="${1:-}"
MANIFEST="$(dirname "$0")/models-manifest.json"

if [ -z "$COMFYUI_DIR" ]; then
  echo "Usage: $0 /path/to/ComfyUI"
  exit 1
fi

if ! command -v jq &> /dev/null; then
  echo "jq is required. Install with: sudo apt install jq"
  exit 1
fi

download_group() {
  local group="$1"
  local count
  count=$(jq ".$group | length" "$MANIFEST")
  for i in $(seq 0 $((count - 1))); do
    local name url target_dir dest
    name=$(jq -r ".$group[$i].name" "$MANIFEST")
    url=$(jq -r ".$group[$i].url" "$MANIFEST")
    target_dir=$(jq -r ".$group[$i].target_dir" "$MANIFEST")
    dest="$COMFYUI_DIR/$target_dir"

    if [[ "$url" == REPLACE_WITH* ]]; then
      echo "SKIP: $name — manifest URL not filled in yet"
      continue
    fi

    mkdir -p "$dest"
    if [ -f "$dest/$name" ]; then
      echo "SKIP: $name already exists"
      continue
    fi

    echo "Downloading: $name -> $dest/"
    curl -L -o "$dest/$name" "$url"
  done
}

download_group "checkpoints"
download_group "controlnet"
download_group "ipadapter"

echo "Done. Fill in any REPLACE_WITH_* URLs in models-manifest.json and re-run for skipped items."
