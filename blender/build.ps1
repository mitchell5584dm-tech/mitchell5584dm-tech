<#
.SYNOPSIS  Build scenery / figures / items in Blender (headless by default).
.EXAMPLE   ./build.ps1 all -Render
.EXAMPLE   ./build.ps1 items -Gui
Outputs go to ./out (.blend, .glb, optional .png). Set $env:BLENDER to override the binary.
#>
param(
    [ValidateSet('all','scenery','figures','items')][string]$What = 'all',
    [switch]$Gui,
    [switch]$Render
)
$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot

# Locate Blender: $env:BLENDER, PATH, then default Windows install dirs.
$blender = $env:BLENDER
if (-not $blender) { $blender = (Get-Command blender -ErrorAction SilentlyContinue).Source }
if (-not $blender) {
    $blender = Get-ChildItem "$env:ProgramFiles\Blender Foundation\Blender*\blender.exe" -ErrorAction SilentlyContinue |
        Sort-Object FullName -Descending | Select-Object -First 1 -ExpandProperty FullName
}
if (-not $blender) { throw "Blender not found. Run ./install.ps1 or set `$env:BLENDER." }

$out = Join-Path $PSScriptRoot 'out'
New-Item -ItemType Directory -Force $out | Out-Null

$blendArgs = @()
if (-not $Gui) { $blendArgs += '-b' }
$blendArgs += @('--python', 'scripts/build.py', '--', '--what', $What, '--out', $out)
if ($Render) { $blendArgs += '--render' }

& $blender @blendArgs
if ($LASTEXITCODE -ne 0) { throw "Blender exited with code $LASTEXITCODE" }
Write-Host "Done -> $out"
