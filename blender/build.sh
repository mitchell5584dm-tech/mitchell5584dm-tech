#!/usr/bin/env bash
# Usage: ./build.sh [all|scenery|figures|items] [--gui] [--render]
#   Headless by default; outputs go to ./out (.blend, .glb, optional .png)
set -euo pipefail
cd "$(dirname "$0")"
WHAT="${1:-all}"; shift || true
GUI=0; RENDER=0
for a in "$@"; do case "$a" in --gui) GUI=1;; --render) RENDER=1;; esac; done
BLENDER="${BLENDER:-blender}"
command -v "$BLENDER" >/dev/null || { echo "Blender not found. Run ./install.sh"; exit 1; }
mkdir -p out
ARGS=(--python scripts/build.py -- --what "$WHAT" --out "$PWD/out")
[ "$RENDER" = 1 ] && ARGS+=(--render)
if [ "$GUI" = 1 ]; then "$BLENDER" "${ARGS[@]}"; else "$BLENDER" -b "${ARGS[@]}"; fi
echo "Done -> $PWD/out"
