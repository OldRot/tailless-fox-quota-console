$ErrorActionPreference = "Stop"
$Proj = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $Proj
$Py = Join-Path $Proj ".venv\Scripts\python.exe"
New-Item -ItemType Directory -Force -Path (Join-Path $Proj "assets") | Out-Null
Write-Host "[1/3] Generating Fox application icon..."
& $Py -c "from core.tray import save_app_ico; save_app_ico('assets/fox.ico')"
Write-Host "[2/3] Building standalone Windows executable with Nuitka..."
& $Py -m nuitka --standalone --onefile --mingw64 --assume-yes-for-downloads --jobs=2 --windows-console-mode=disable --include-data-dir=ui=ui --windows-icon-from-ico=assets\fox.ico --output-dir=dist-nuitka --product-name=Fox --product-version=1.0.0.0 --file-version=1.0.0.0 app.py
if ($LASTEXITCODE -ne 0) { throw "Nuitka derlemesi basarisiz" }
Copy-Item -LiteralPath ".\dist-nuitka\app.exe" -Destination ".\dist-nuitka\Fox.exe" -Force
Write-Host "[3/3] Signing Fox.exe..."
$cert = Get-ChildItem Cert:\CurrentUser\My | Where-Object { $_.Subject -eq "CN=Rot" -and $_.HasPrivateKey } | Select-Object -First 1
if ($cert) { Set-AuthenticodeSignature -FilePath ".\dist-nuitka\Fox.exe" -Certificate $cert | Out-Null; Write-Host "Imzalandi: $($cert.Thumbprint)" }
Write-Host "Build complete -> $Proj\dist-nuitka\Fox.exe"
