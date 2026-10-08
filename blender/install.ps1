# Install Blender via winget / choco / scoop (Windows), or print Linux/macOS hint.
$ErrorActionPreference = 'Stop'
if (Get-Command blender -ErrorAction SilentlyContinue) {
    Write-Host "Blender already installed: $(blender --version | Select-Object -First 1)"; exit 0
}
if     (Get-Command winget -ErrorAction SilentlyContinue) { winget install --id BlenderFoundation.Blender -e --accept-source-agreements --accept-package-agreements }
elseif (Get-Command choco  -ErrorAction SilentlyContinue) { choco install blender -y }
elseif (Get-Command scoop  -ErrorAction SilentlyContinue) { scoop bucket add extras; scoop install blender }
else { Write-Error "No package manager found. Download from https://www.blender.org/download/"; exit 1 }
Write-Host "Installed. Open a new terminal, or set `$env:BLENDER to the full path of blender.exe."
