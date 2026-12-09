#!/usr/bin/env bash
# Unsigned universal2 (Apple silicon + Intel) build of PowerTokens Video Studio.
#
# Produces:
#   dist/PowerTokensVideoStudio.app
#   dist/PowerTokensVideoStudio-macOS-universal.dmg
#   dist/PowerTokensVideoStudio-macOS-universal.app.zip
#   dist/PowerTokensVideoStudio-macOS-arm64.dmg      (byte-identical copy)
#   dist/PowerTokensVideoStudio-macOS-arm64.app.zip  (byte-identical copy)
#   dist/GATEKEEPER.txt
#   dist/SHA256SUMS.txt, dist/SHA256SUMS-compat.txt
#   dist/universal2-check.txt  (lipo result for every Mach-O in the bundle)
#
# The arm64-named copies keep old download links and the in-app updater of
# 1.18-1.22 (update_check.MAC_ASSET) working. They contain the universal app.
#
# Needs a universal2 Python 3.12 (the python.org macOS installer). The
# setup-python / Homebrew Pythons are single-architecture and are refused.
# Builds on an Apple silicon Mac. pillow and imageio-ffmpeg have no universal2
# wheels, so tools/macos_universal2.py fuse-deps merges the x86_64 wheel's
# binaries into the installed arm64 ones with lipo before PyInstaller runs.
#
# There is no Apple Developer account. This script does not codesign with a
# Developer ID and does not notarize. PyInstaller may apply an ad-hoc signature
# so the kernel can execute an arm64 binary; Gatekeeper still treats a
# downloaded copy as untrusted. See dist/GATEKEEPER.txt.
#
#   PYTHON_UNIVERSAL2=/Library/Frameworks/Python.framework/Versions/3.12/bin/python3.12
#   (default) is used to create .build-venv for local builds.
#
# This script cannot produce a Mac binary on Linux or Windows. Do not invent one.
#
#   ./Build-Mac.sh                  local build (venv, tests, app, dmg, zip)
#   ./Build-Mac.sh --skip-tests     tests already ran
#   ./Build-Mac.sh --no-venv        use the current Python (CI)
set -euo pipefail

cd "$(dirname "$0")"

SKIP_TESTS=0
USE_VENV=1
for arg in "$@"; do
  case "$arg" in
    --skip-tests) SKIP_TESTS=1 ;;
    --no-venv) USE_VENV=0 ;;
    *)
      echo "Unknown argument: $arg" >&2
      exit 1
      ;;
  esac
done

if [[ "$(uname -s)" != "Darwin" ]]; then
  echo "Build-Mac.sh must run on macOS. It does not produce a Mac app on this host ($(uname -s))." >&2
  exit 1
fi
if [[ "$(uname -m)" != "arm64" ]]; then
  echo "Build the universal2 app on an Apple silicon Mac. Current architecture: $(uname -m)." >&2
  echo "Intel Macs run the same universal2 package; they do not build it." >&2
  exit 1
fi

export PYTHONUTF8=1

if [[ "$USE_VENV" -eq 1 ]]; then
  "${PYTHON_UNIVERSAL2:-/Library/Frameworks/Python.framework/Versions/3.12/bin/python3.12}" -m venv .build-venv
  # shellcheck disable=SC1091
  source .build-venv/bin/activate
  PYTHON="python"
elif command -v python >/dev/null 2>&1; then
  # CI (setup-python) exposes the interpreter as `python`.
  PYTHON="python"
else
  PYTHON="python3"
fi

"$PYTHON" tools/macos_universal2.py check-python
"$PYTHON" -m pip install "pyinstaller>=6,<7" -r requirements.txt
# Idempotent: already-fat files are left alone.
"$PYTHON" tools/macos_universal2.py fuse-deps

if [[ "$SKIP_TESTS" -eq 0 ]]; then
  VS_ANALYTICS_DISABLE=1 "$PYTHON" -m unittest discover -s tests -v
fi

# Optional public capture key (phc_ only). Never pass a personal or admin key.
# CI bakes this before calling the script on workflow_dispatch and v* tags.
# Pull-request builds typically have no key and stay unconfigured.
if [[ -n "${VS_POSTHOG_PROJECT_KEY:-}" || -n "${VS_POSTHOG_HOST:-}" ]]; then
  if [[ "${GITHUB_REF:-}" == refs/tags/v* ]]; then
    "$PYTHON" tools/prepare_analytics_config.py
  else
    "$PYTHON" tools/prepare_analytics_config.py --allow-empty
  fi
fi
PT_ANALYTICS_FLAGS="$("$PYTHON" tools/pyinstaller_analytics_flags.py)"

bash tools/make_icns.sh
ICON="build/logo.icns"
if [[ ! -f "$ICON" ]]; then
  echo "Missing $ICON" >&2
  exit 1
fi

# --windowed (not --onefile) so the deliverable is a real .app bundle.
# The glob must stay quoted: bash would otherwise expand *.xlsx itself.
# shellcheck disable=SC2086
"$PYTHON" -m PyInstaller --noconfirm --clean --windowed \
  --name PowerTokensVideoStudio \
  --icon "$ICON" \
  --osx-bundle-identifier ai.powertokens.videostudio \
  --target-arch universal2 \
  --runtime-hook tools/pyi_rth_imageio_ffmpeg_universal.py \
  --add-data "assets:assets" \
  --add-data "*.xlsx:." \
  $PT_ANALYTICS_FLAGS \
  --collect-all imageio_ffmpeg \
  app.py

APP="dist/PowerTokensVideoStudio.app"
BIN="$APP/Contents/MacOS/PowerTokensVideoStudio"
PLIST="$APP/Contents/Info.plist"
if [[ ! -d "$APP" || ! -x "$BIN" ]]; then
  echo "PyInstaller did not produce $APP" >&2
  exit 1
fi

VERSION="$("$PYTHON" -c 'import wan_core; print(wan_core.APP_VERSION)')"
plist_set() {
  local key="$1" kind="$2" value="$3"
  if [[ "$kind" == "bool" ]]; then
    if ! /usr/libexec/PlistBuddy -c "Set :${key} ${value}" "$PLIST" 2>/dev/null; then
      /usr/libexec/PlistBuddy -c "Add :${key} bool ${value}" "$PLIST"
    fi
  else
    # Single quotes keep display names that contain spaces intact.
    if ! /usr/libexec/PlistBuddy -c "Set :${key} '${value}'" "$PLIST" 2>/dev/null; then
      /usr/libexec/PlistBuddy -c "Add :${key} ${kind} '${value}'" "$PLIST"
    fi
  fi
}
plist_set CFBundleShortVersionString string "$VERSION Beta"
plist_set CFBundleVersion string "$VERSION"
plist_set CFBundleName string "PowerTokens Video Studio"
plist_set CFBundleDisplayName string "PowerTokens Video Studio"
plist_set NSHighResolutionCapable bool true

ARCHS="$(lipo -archs "$BIN")"
echo "Architectures: $ARCHS"
for arch in arm64 x86_64; do
  if ! printf '%s\n' "$ARCHS" | grep -qw "$arch"; then
    echo "Expected a universal2 (arm64 + x86_64) executable, got: $ARCHS" >&2
    exit 1
  fi
done
# Every Mach-O file (Python, Tk, Pillow dylibs, ffmpeg) must carry both slices.
"$PYTHON" tools/macos_universal2.py check-app "$APP" --out dist/universal2-check.txt

if ! find "$APP" -name 'logo.png' | grep -q .; then
  echo "logo.png is missing from the app bundle" >&2
  exit 1
fi
if ! find "$APP/Contents/Resources" -name '*.icns' | grep -q .; then
  echo "The .icns icon is missing from the app bundle" >&2
  exit 1
fi
FOUND_XLSX="$(find "$APP" -name '*.xlsx')"
printf '%s\n' "$FOUND_XLSX"
if ! printf '%s\n' "$FOUND_XLSX" | grep -q 'short-drama-batch-template.xlsx'; then
  echo "English batch template is missing from the app bundle" >&2
  exit 1
fi
XLSX_COUNT="$(printf '%s\n' "$FOUND_XLSX" | grep -c '\.xlsx$' || true)"
if [[ "${XLSX_COUNT:-0}" -lt 2 ]]; then
  echo "Expected at least two .xlsx templates in the app bundle" >&2
  exit 1
fi
if ! find "$APP" -iname '*ffmpeg*' | grep -q .; then
  echo "Bundled ffmpeg (imageio-ffmpeg) is missing from the app bundle" >&2
  exit 1
fi
"$PYTHON" tools/check_analytics_bundle.py "$BIN"

# Ad-hoc signing (Signature=adhoc, no Authority=) is PyInstaller's arm64
# requirement (the Intel slice runs without it). A Developer ID or Apple Development identity must not appear.
SIGN_INFO="$(codesign -dv --verbose=4 "$APP" 2>&1 || true)"
printf '%s\n' "$SIGN_INFO"
if printf '%s\n' "$SIGN_INFO" | grep -E 'Authority=|Developer ID Application|Apple Development:' >/dev/null; then
  echo "This build must stay unsigned. Refusing a Developer ID or Apple Development signature." >&2
  exit 1
fi

cat > dist/GATEKEEPER.txt << 'EOF'
PowerTokens Video Studio for macOS (Apple silicon and Intel) is an unsigned Beta.
There is no Apple Developer ID signature and the app is not notarized.
PyInstaller may attach an ad-hoc signature so Apple silicon can launch the
binary. That is not a distribution signature. Gatekeeper still blocks a
downloaded copy until you allow it.

Do one of the following the first time you open the app:
1. In Finder, right-click (or Control-click) PowerTokensVideoStudio.app and
   choose Open, then Open again.
2. Try to open the app once, then go to
   System Settings → Privacy & Security and click Open Anyway.

The packaged app does not need Python. Windows users should keep using
PowerTokensVideoStudio.exe.

本 macOS 版本（Apple 芯片和 Intel 芯片通用）是未签名的 Beta，没有 Apple 开发者证书，也未经过公证。
首次打开时，请在 Finder 中右键该 App 并选择「打开」，
或到「系统设置 → 隐私与安全性」点击「仍要打开」。
EOF

DMG_ROOT="dist/dmg-root"
rm -rf "$DMG_ROOT"
mkdir -p "$DMG_ROOT"
cp -R "$APP" "$DMG_ROOT/"
ln -s /Applications "$DMG_ROOT/Applications"
cp dist/GATEKEEPER.txt "$DMG_ROOT/README.txt"

DMG="dist/PowerTokensVideoStudio-macOS-universal.dmg"
rm -f "$DMG"
hdiutil create -volname "PowerTokens Video Studio" -srcfolder "$DMG_ROOT" -ov -format UDZO "$DMG"

ZIP_ROOT="dist/zip-root"
rm -rf "$ZIP_ROOT"
mkdir -p "$ZIP_ROOT"
cp -R "$APP" "$ZIP_ROOT/"
cp dist/GATEKEEPER.txt "$ZIP_ROOT/README.txt"
ZIP="dist/PowerTokensVideoStudio-macOS-universal.app.zip"
rm -f "$ZIP"
ditto -c -k "$ZIP_ROOT" "$ZIP"

shasum -a 256 "$DMG" "$ZIP" | tee dist/SHA256SUMS.txt

# Old names for existing links and the 1.18-1.22 in-app updater.
COMPAT_DMG="dist/PowerTokensVideoStudio-macOS-arm64.dmg"
COMPAT_ZIP="dist/PowerTokensVideoStudio-macOS-arm64.app.zip"
cp -f "$DMG" "$COMPAT_DMG"
cp -f "$ZIP" "$COMPAT_ZIP"
shasum -a 256 "$COMPAT_DMG" "$COMPAT_ZIP" | tee dist/SHA256SUMS-compat.txt

echo
echo "Done (unsigned universal2 build: Apple silicon + Intel):"
echo "  $APP"
echo "  $DMG"
echo "  $ZIP"
echo "First launch: right-click Open, or System Settings → Privacy & Security → Open Anyway."
echo "See dist/GATEKEEPER.txt."
