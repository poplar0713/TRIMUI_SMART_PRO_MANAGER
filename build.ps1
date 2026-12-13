# Build a single Windows x64 executable with both offline guides.
param([switch]$CheckNetwork)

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
# Some Python distributions load a bundled rejection list next to ssl.py
# on every SSLContext construction. PyInstaller only collects the module.
$sslData = @()
$policy = & $python -c "import ssl, pathlib; p = pathlib.Path(ssl.__file__).with_name('codex-rejected-cas.pem'); print(p if p.is_file() else '')"
if ($LASTEXITCODE -ne 0) { throw "Cannot inspect Python's SSL runtime." }
if ($policy) {
    $sslData = @("--add-data", "${policy}:.")
}
& $python -m PyInstaller --noconfirm --windowed --onefile --name "TRIMUI-Manager" `
    --icon "assets/manager.ico" `
    @sslData `
    --additional-hooks-dir "build_hooks" `
    --add-data "trimui/locales:trimui/locales" `
    --add-data "docs/licenses:licenses/third-party" `
    --add-data "${pythonLicense}:licenses/python" --copy-metadata PySide6-Essentials `
    --collect-all zeroconf --recursive-copy-metadata zeroconf `
    --copy-metadata shiboken6 --recursive-copy-metadata paramiko main.py
if ($LASTEXITCODE -ne 0) { throw "Build failed." }
$binary = Join-Path $PSScriptRoot "dist\TRIMUI-Manager.exe"
$test = Start-Process -FilePath $binary -ArgumentList "--check-bundle" -WindowStyle Hidden -Wait -PassThru
if ($test.ExitCode -eq 2) { throw "HTTPS initialization failed inside the Windows build." }
if ($test.ExitCode -ne 0) { throw "The offline bundle check failed inside the Windows build." }
if ($CheckNetwork) {
    $test = Start-Process -FilePath $binary -ArgumentList "--check-network" -WindowStyle Hidden -Wait -PassThru
    if ($test.ExitCode -ne 0) {
        throw "Network check failed ($($test.ExitCode)). Flags: 1 updates, 2 firmware, 4 catalog, 8 image, 16 DAT."
    }
    Write-Output "Verified updates, firmware, artwork catalog, image and game metadata in the Windows build."
}
Write-Output "Built dist\TRIMUI-Manager.exe"
Write-Output (Get-FileHash -LiteralPath $binary -Algorithm SHA256).Hash
