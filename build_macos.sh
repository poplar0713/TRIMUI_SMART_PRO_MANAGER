#!/bin/bash
# Build an Apple Silicon app and disk image with both offline guides.
# Usage: ./build_macos.sh [--check-network]
set -euo pipefail
cd "$(dirname "$0")"

check_network=0
for arg in "$@"; do
    case "$arg" in
        --check-network) check_network=1 ;;
        *) echo "Unknown option: $arg" >&2; exit 1 ;;
    esac
done

fail() { echo "$*" >&2; exit 1; }

python="${PYTHON:-.venv/bin/python}"
[[ -x "$python" ]] || fail "Create the .venv with Python 3.12 from python.org first. See trimui/README.md."
[[ "$(uname -m)" == "arm64" ]] || fail "Build on an Apple Silicon Mac."
"$python" -c "import platform, sys; sys.exit(not (sys.platform == 'darwin' and platform.machine() == 'arm64' and sys.version_info >= (3, 12)))" \
    || fail "Use Python 3.12 or later running natively on Apple Silicon."

"$python" -m pip install --disable-pip-version-check -r requirements.txt pyinstaller==6.22.3 \
    || fail "Dependency installation failed."

version="$("$python" -c "from trimui import __version__; print(__version__)")"
python_license="$("$python" -c "import os, sys, sysconfig
paths = (os.path.join(sys.base_prefix, 'LICENSE.txt'), os.path.join(sysconfig.get_path('stdlib'), 'LICENSE.txt'))
print(next((p for p in paths if os.path.isfile(p)), ''))")"
[[ -n "$python_license" ]] || fail "Cannot find Python's LICENSE.txt."
# Some Python distributions load a bundled rejection list next to ssl.py
# on every SSLContext construction. PyInstaller only collects the module.
ssl_data=()
policy="$("$python" -c "import ssl, pathlib; p = pathlib.Path(ssl.__file__).with_name('codex-rejected-cas.pem'); print(p if p.is_file() else '')")"
if [[ -n "$policy" ]]; then
    ssl_data=(--add-data "$policy:.")
fi

root="$PWD"
"$python" -m PyInstaller --noconfirm --windowed --onedir --name "TRIMUI Manager" \
    --target-architecture arm64 \
    --osx-bundle-identifier "io.github.poplar0713.trimui-manager" \
    --icon "$root/assets/manager.icns" \
    --specpath "$root/build" --workpath "$root/build" --distpath "$root/dist" \
    ${ssl_data[@]+"${ssl_data[@]}"} \
    --additional-hooks-dir "$root/build_hooks" \
    --add-data "$root/trimui/locales:trimui/locales" \
    --add-data "$root/docs/licenses:licenses/third-party" \
    --add-data "$python_license:licenses/python" --copy-metadata PySide6-Essentials \
    --collect-all zeroconf --recursive-copy-metadata zeroconf \
    --copy-metadata shiboken6 --recursive-copy-metadata paramiko main.py \
    || fail "Build failed."

app="$root/dist/TRIMUI Manager.app"
binary="$app/Contents/MacOS/TRIMUI Manager"

# The app runs only where every bundled library runs. The PySide6 6.12
# binding modules require macOS 26, which every Apple Silicon Mac can install.
# A newer requirement means a runtime was built for this Mac only.
supported_macos="26.0"
minimum() {
    otool -l "$1" 2>/dev/null | awk '/LC_BUILD_VERSION/ {found = 1} found && $1 == "minos" {print $2; exit}'
}
floor="$supported_macos"
newest=""
while IFS= read -r -d '' file; do
    if file -b "$file" | grep -q "Mach-O"; then
        required="$(minimum "$file")"
        if [[ -n "$required" ]] && [[ "$(printf '%s\n%s\n' "$floor" "$required" | sort -V | tail -n 1)" != "$floor" ]]; then
            floor="$required"
            newest="$file"
        fi
    fi
done < <(find "$app/Contents" -type f -print0)
if [[ "$floor" != "$supported_macos" && "${ALLOW_NEWER_MACOS:-0}" != "1" ]]; then
    fail "${newest#"$app/"} needs macOS $floor, newer than the supported macOS $supported_macos. Use Python 3.12 from python.org."
fi

plist="$app/Contents/Info.plist"
set_plist() {
    /usr/libexec/PlistBuddy -c "Delete :$1" "$plist" >/dev/null 2>&1 || true
    /usr/libexec/PlistBuddy -c "Add :$1 $2 $3" "$plist"
}
set_plist CFBundleDisplayName string "TRIMUI Manager"
set_plist CFBundleShortVersionString string "$version"
set_plist CFBundleVersion string "$version"
set_plist LSMinimumSystemVersion string "$floor"
set_plist LSApplicationCategoryType string "public.app-category.utilities"
set_plist NSRemovableVolumesUsageDescription string \
    "TRIMUI Manager reads and updates games and saves on the TRIMUI Smart Pro SD card."
set_plist NSDocumentsFolderUsageDescription string \
    "TRIMUI Manager uses the game files and backup folders you choose."
set_plist NSDownloadsFolderUsageDescription string \
    "TRIMUI Manager uses the game files and backup folders you choose."
set_plist NSDesktopFolderUsageDescription string \
    "TRIMUI Manager uses the game files and backup folders you choose."
set_plist NSNetworkVolumesUsageDescription string \
    "TRIMUI Manager uses the game files and backup folders you choose on network drives."
set_plist NSLocalNetworkUsageDescription string \
    "TRIMUI Manager finds your TRIMUI Smart Pro on the same Wi-Fi and connects to it over SFTP."
set_plist NSBonjourServices array ""
for service in _trimui._tcp _sftp-ssh._tcp _ssh._tcp; do
    /usr/libexec/PlistBuddy -c "Add :NSBonjourServices: string $service" "$plist"
done

# Without a Developer ID, sign ad hoc so Apple Silicon accepts every binary
# after the Info.plist change. Gatekeeper still asks the user to allow it once.
codesign --force --deep --sign - "$app" || fail "Ad hoc signing failed."
codesign --verify --deep --strict "$app" || fail "The app signature is invalid."

set +e
"$binary" --check-bundle
code=$?
set -e
[[ $code -ne 2 ]] || fail "HTTPS initialization failed inside the macOS build."
[[ $code -eq 0 ]] || fail "The offline bundle check failed inside the macOS build."
if [[ $check_network -eq 1 ]]; then
    set +e
    "$binary" --check-network
    code=$?
    set -e
    [[ $code -eq 0 ]] || fail "Network check failed ($code). Flags: 1 updates, 2 firmware, 4 catalog, 8 image, 16 DAT."
    echo "Verified updates, firmware, artwork catalog, image and game metadata in the macOS build."
fi

dmg="$root/dist/TRIMUI-Manager-macOS-arm64.dmg"
stage="$root/build/dmg"
rm -rf "$stage"
mkdir -p "$stage"
ditto "$app" "$stage/TRIMUI Manager.app"
ln -s /Applications "$stage/Applications"
hdiutil create -quiet -volname "TRIMUI Manager" -srcfolder "$stage" -fs HFS+ -format UDZO -ov "$dmg" \
    || fail "Disk image creation failed."
rm -rf "$stage"

echo "Built dist/TRIMUI Manager.app (macOS $floor or later, Apple Silicon)"
echo "Built dist/TRIMUI-Manager-macOS-arm64.dmg"
shasum -a 256 "$dmg" | cut -d " " -f 1
