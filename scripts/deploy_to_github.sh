#!/usr/bin/env bash
set -euo pipefail

REPO="Ashwath-Raj/Ashwath-Raj"
BRANCH="main"
PACKAGE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

command -v git >/dev/null 2>&1 || { echo "git is required" >&2; exit 1; }
command -v python3 >/dev/null 2>&1 || { echo "python3 is required" >&2; exit 1; }

cd "$PACKAGE_DIR"
# Remove the old single-config file when this ZIP is overlaid onto a v3 folder.
rm -f "$PACKAGE_DIR/cool-readme.yml"
python3 scripts/check_readme.py

if command -v gh >/dev/null 2>&1; then
  gh auth status >/dev/null 2>&1 || {
    echo "GitHub CLI is installed but not authenticated. Run: gh auth login -h github.com -p https -w" >&2
    exit 1
  }
  gh auth setup-git
else
  echo "GitHub CLI not found. Ensure Git HTTPS credentials are configured before pushing."
fi

TMP_DIR="$(mktemp -d)"
cleanup() { rm -rf "$TMP_DIR"; }
trap cleanup EXIT
TARGET="$TMP_DIR/profile-repo"

echo "Cloning https://github.com/${REPO}.git (${BRANCH})..."
git clone --branch "$BRANCH" --single-branch "https://github.com/${REPO}.git" "$TARGET"

mkdir -p "$TARGET/.github/workflows" "$TARGET/docs" "$TARGET/scripts" "$TARGET/profile"
cp README.md "$TARGET/README.md"
cp cool-readme-green.yml "$TARGET/cool-readme-green.yml"
cp cool-readme-classic.yml "$TARGET/cool-readme-classic.yml"
cp .github/workflows/profile-telemetry.yml "$TARGET/.github/workflows/profile-telemetry.yml"
cp PROFILE_SETUP.md "$TARGET/PROFILE_SETUP.md"
cp docs/PROFILE_README_NOTES.md "$TARGET/docs/PROFILE_README_NOTES.md"
cp docs/SOURCE_AUDIT.md "$TARGET/docs/SOURCE_AUDIT.md"
cp scripts/check_readme.py "$TARGET/scripts/check_readme.py"
cp scripts/deploy_to_github.sh "$TARGET/scripts/deploy_to_github.sh"
cp profile/README-preview.html "$TARGET/profile/README-preview.html"
rm -f "$TARGET/cool-readme.yml"

cd "$TARGET"
python3 scripts/check_readme.py
git add README.md cool-readme-green.yml cool-readme-classic.yml PROFILE_SETUP.md .github/workflows/profile-telemetry.yml docs scripts profile
# Remove the previous single-config file from the index if it existed.
git rm --cached --ignore-unmatch cool-readme.yml >/dev/null 2>&1 || true

if git diff --cached --quiet; then
  echo "No changes to push; the repository already matches this package."
  exit 0
fi

git config user.name "Ashwath Raj"
git config user.email "ashwathraj2007@gmail.com"
git commit -m "feat: compact profile README with dual-style telemetry"
git push origin "HEAD:${BRANCH}"
echo
echo "Pushed successfully: https://github.com/${REPO}/commit/$(git rev-parse HEAD)"
