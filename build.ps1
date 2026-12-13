# Build an offline Windows application with the guide and the PDFium library.
$ErrorActionPreference = "Stop"
Set-Location -LiteralPath $PSScriptRoot
$python = Join-Path $PSScriptRoot ".venv\Scripts\python.exe"
if (-not (Test-Path -LiteralPath $python)) {
    throw "Create the .venv with Python 3.12 first. See README.md."
}
& $python -m pip install --disable-pip-version-check -r requirements.txt pyinstaller==6.22.3
if ($LASTEXITCODE -ne 0) { throw "Dependency installation failed." }
& $python -m PyInstaller --noconfirm --windowed --onedir --name "TRIMUI Manager" `
    --add-data "assets/guide-ko.pdf:assets" --icon "assets/manager.ico" `
    --collect-binaries pypdfium2_raw main.py
if ($LASTEXITCODE -ne 0) { throw "Build failed." }
$binary = Join-Path $PSScriptRoot "dist\TRIMUI Manager\TRIMUI Manager.exe"
$test = Start-Process -FilePath $binary -ArgumentList "--check-bundle" -WindowStyle Hidden -Wait -PassThru
if ($test.ExitCode -ne 0) { throw "The PDF reader check failed inside the Windows build." }
Write-Output "Built dist\TRIMUI Manager\TRIMUI Manager.exe"
