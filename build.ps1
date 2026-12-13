# Build a single Windows x64 executable with both offline guides.
$ErrorActionPreference = "Stop"
Set-Location -LiteralPath $PSScriptRoot
$python = Join-Path $PSScriptRoot ".venv\Scripts\python.exe"
if (-not (Test-Path -LiteralPath $python)) {
    throw "Create the .venv with Python 3.12 first. See trimui/README.md."
}
& $python -c "import sys, sysconfig; sys.exit(sysconfig.get_platform() != 'win-amd64')"
if ($LASTEXITCODE -ne 0) { throw "Use Windows x64 Python for the Windows x64 release." }
& $python -m pip install --disable-pip-version-check -r requirements.txt pyinstaller==6.22.3
if ($LASTEXITCODE -ne 0) { throw "Dependency installation failed." }
$pythonLicense = & $python -c "import os, sys; print(os.path.join(sys.base_prefix, 'LICENSE.txt'))"
& $python -m PyInstaller --noconfirm --windowed --onefile --name "TRIMUI-Manager" `
    --icon "assets/manager.ico" `
    --add-data "trimui/locales:trimui/locales" `
    --add-data "docs/licenses:licenses/third-party" `
    --add-data "${pythonLicense}:licenses/python" --copy-metadata PySide6-Essentials `
    --copy-metadata shiboken6 --recursive-copy-metadata paramiko main.py
if ($LASTEXITCODE -ne 0) { throw "Build failed." }
$binary = Join-Path $PSScriptRoot "dist\TRIMUI-Manager.exe"
$test = Start-Process -FilePath $binary -ArgumentList "--check-bundle" -WindowStyle Hidden -Wait -PassThru
if ($test.ExitCode -ne 0) { throw "The offline guide check failed inside the Windows build." }
Write-Output "Built dist\TRIMUI-Manager.exe"
Write-Output (Get-FileHash -LiteralPath $binary -Algorithm SHA256).Hash
