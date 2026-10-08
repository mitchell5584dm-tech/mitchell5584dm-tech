# Blender build scripts (Linux)

```bash
./install.sh                 # install Blender (snap/flatpak/apt/dnf/pacman)
./build.sh all --render      # scenery + figures + items -> out/all.blend, .glb, .png
./build.sh items --gui       # open Blender GUI with just the items
```
**Windows / PowerShell** (also works with `pwsh` on Linux):
```powershell
./install.ps1
./build.ps1 all -Render     # or: items -Gui
```

Edit `scripts/{scenery,figures,items}.py` — each has small functions
(`tree`, `house`, `humanoid`, `sword`, `chest`, …) plus a `build()` that places them.
Set `BLENDER=/path/to/blender` to use a specific binary. Targets Blender 3.6+/4.x.
