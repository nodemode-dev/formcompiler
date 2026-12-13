#!/usr/bin/env bash
set -euo pipefail
version=2.12.5
sum=10a048e235ba252eb31ca5030dbf560409ea73cacb3267a00e3983205e9b0e36
[ "$(uname -m)" = x86_64 ] || { echo "macports_intel.sh is for Intel Macs; use Homebrew on Apple silicon" >&2; exit 1; }
[ $# -ge 1 ] || { echo "usage: macports_intel.sh PORT..." >&2; exit 1; }
major=$(sw_vers -productVersion | cut -d. -f1)
[ "$major" = 15 ] || { echo "macports_intel.sh pins the macOS 15 installer, and this runner has macOS $major" >&2; exit 1; }
if [ ! -x /opt/local/bin/port ]; then
  pkg="${RUNNER_TEMP:-/tmp}/MacPorts-$version-15-Sequoia.pkg"
  curl --proto '=https' -fsSL --retry 5 --retry-all-errors --retry-delay 2 -o "$pkg" \
    "https://github.com/macports/macports-base/releases/download/v$version/MacPorts-$version-15-Sequoia.pkg"
  echo "$sum  $pkg" | shasum -a 256 -c -
  sudo installer -pkg "$pkg" -target /
fi
sudo /opt/local/bin/port -N selfupdate
if ! sudo /opt/local/bin/port -N install "$@"; then
  for log in /opt/local/var/macports/logs/*/*/main.log; do
    [ -f "$log" ] && { echo "--- $log"; tail -n 40 "$log"; }
  done
  echo "::error::MacPorts could not install one of: $*." >&2
  exit 1
fi
[ -n "${GITHUB_PATH:-}" ] && echo /opt/local/bin >> "$GITHUB_PATH"
/opt/local/bin/port -q installed "$@"
