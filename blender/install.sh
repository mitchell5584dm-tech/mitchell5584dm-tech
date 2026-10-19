#!/usr/bin/env bash
# Install Blender on Linux (snap / flatpak / apt, first one available).
set -euo pipefail
if command -v blender >/dev/null; then echo "Blender already installed: $(blender --version | head -1)"; exit 0; fi
if command -v snap >/dev/null;    then sudo snap install blender --classic
elif command -v flatpak >/dev/null; then flatpak install -y flathub org.blender.Blender
elif command -v apt-get >/dev/null; then sudo apt-get update && sudo apt-get install -y blender python3-numpy  # numpy needed for glTF export
elif command -v dnf >/dev/null;     then sudo dnf install -y blender
elif command -v pacman >/dev/null;  then sudo pacman -S --noconfirm blender
else echo "No known package manager; download from https://www.blender.org/download/" >&2; exit 1; fi
