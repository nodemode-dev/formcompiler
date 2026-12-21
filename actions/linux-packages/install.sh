#!/usr/bin/env bash
set -euo pipefail

here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
kept="${FORMAI_APT_KEPT:-${RUNNER_TEMP:-/tmp}/formai-apt}"
update_seconds="${FORMAI_APT_UPDATE_SECONDS:-90}"
install_seconds="${FORMAI_APT_INSTALL_SECONDS:-240}"

read -r -a wanted <<< "$(printf '%s' "${PACKAGES:-}" | tr '\n' ' ')"
if [ "${#wanted[@]}" = 0 ]; then
  echo "no packages asked for: only the mirrors were set"
  exit 0
fi
for name in "${wanted[@]}"; do
  case "$name" in *[!a-z0-9.+:-]*|-*) echo "::error::packages may hold only package names, not '$name'"; exit 1 ;; esac
done
if [ "$(uname -s)" != Linux ] || ! command -v apt-get >/dev/null 2>&1; then
  echo "not an apt system: the packages are not installed here"
  exit 0
fi

as_root() { if [ "$(id -u)" = 0 ]; then "$@"; else sudo "$@"; fi; }
apt_get() {
  local seconds="$1"
  shift
  as_root env DEBIAN_FRONTEND=noninteractive timeout --kill-after=10 "$seconds" apt-get -o Dpkg::Options::=--force-unsafe-io "$@"
}
extra=(--no-install-recommends)
[ "${RECOMMENDS:-false}" != true ] || extra=(--install-recommends)

missing=()
for name in "${wanted[@]}"; do
  dpkg-query -W -f='${db:Status-Status}\n' "$name" 2>/dev/null | grep -qx installed || missing+=("$name")
done
if [ "${#missing[@]}" = 0 ]; then
  echo "already on this runner: ${wanted[*]}"
  exit 0
fi

if [ "${CACHE_HIT:-}" = true ] && [ -d "$kept/archives" ] && [ -d "$kept/lists" ]; then
  as_root cp -r "$kept/lists/." /var/lib/apt/lists/
  as_root cp "$kept"/archives/*.deb /var/cache/apt/archives/ 2>/dev/null || true
  if apt_get "$install_seconds" install -y --no-download "${extra[@]}" "${wanted[@]}"; then
    echo "installed from this repository's cache, no mirror was asked"
    exit 0
  fi
  echo "::notice::the cached packages did not fit this runner, so they are fetched"
  as_root dpkg --configure -a || true
fi

for try in 1 2 3; do
  if apt_get "$update_seconds" update && apt_get "$install_seconds" install -y "${extra[@]}" "${wanted[@]}"; then
    rm -rf "$kept"
    mkdir -p "$kept/archives" "$kept/lists"
    find /var/cache/apt/archives -maxdepth 1 -name '*.deb' -exec cp {} "$kept/archives/" \;
    find /var/lib/apt/lists -maxdepth 1 -type f ! -name lock -exec cp {} "$kept/lists/" \;
    echo "installed: ${wanted[*]}"
    exit 0
  fi
  first="$(awk 'NR == 1 { sub(/^https?:\/\//, "", $1); sub(/\/.*/, "", $1); print $1 }' /etc/apt/apt-mirrors.txt 2>/dev/null || true)"
  [ "$try" = 3 ] && break
  echo "::warning::apt did not finish in time (try $try of 3); measuring the mirrors again with ${first:-the first one} last"
  as_root dpkg --configure -a || true
  bash "$here/mirrors.sh" "$first"
done
echo "::error::apt could not install ${wanted[*]} in three tries"
exit 1
