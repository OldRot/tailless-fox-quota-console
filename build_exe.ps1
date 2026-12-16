$ErrorActionPreference = "Stop"
$Proj = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $Proj

$Py = Join-Path $Proj ".venv\Scripts\python.exe"
New-Item -ItemType Directory -Force -Path (Join-Path $Proj "assets") | Out-Null

Write-Host "[1/3] Generating Fox application icon..."
& $Py -c "from core.tray import save_app_ico; save_app_ico('assets/fox.ico')"

Write-Host "[2/3] Building standalone Windows executable..."
& $Py -m PyInstaller `
  --noconfirm `
  --clean `
  --windowed `
  --onefile `
  --name "Fox" `
  --icon "assets/fox.ico" `
  --add-data "ui;ui" `
  --collect-all "webview" `
  --collect-all "pythonnet" `
  --collect-all "clr_loader" `
  --hidden-import "pystray._win32" `
  --hidden-import "bottle" `
  --hidden-import "proxy_tools" `
  --hidden-import "lxml._elementpath" `
  --exclude-module "numpy" `
  --exclude-module "scipy" `
  --exclude-module "matplotlib" `
  --exclude-module "tkinter" `
  --exclude-module "PyQt5" `
  --exclude-module "PyQt6" `
  --exclude-module "PySide6" `
  --exclude-module "tornado" `
  --exclude-module "cryptography" `
  app.py

Write-Host "[3/3] Build complete -> $Proj\dist\Fox.exe"
