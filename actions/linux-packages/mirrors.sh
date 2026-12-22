#!/usr/bin/env bash
set -euo pipefail

root="${FORMAI_APT_ROOT:-}"
etc="$root/etc/apt"
sample="${FORMAI_APT_SAMPLE_BYTES:-3000000}"
limit="${FORMAI_APT_PROBE_SECONDS:-6}"
last="${1:-}"

if [ "$(uname -s)" != Linux ] || ! command -v apt-get >/dev/null 2>&1; then
  echo "not an apt system: nothing to set"
  exit 0
fi

as_root() { if [ "$(id -u)" = 0 ] || [ -n "$root" ]; then "$@"; else sudo "$@"; fi; }

arch="$(dpkg --print-architecture)"
codename="$(. /etc/os-release && printf '%s' "${VERSION_CODENAME:-}")"
sources=()
for file in "$etc/sources.list" "$etc"/sources.list.d/*.list "$etc"/sources.list.d/*.sources; do
  [ -f "$file" ] && sources+=("$file")
done
[ "${#sources[@]}" -gt 0 ] || { echo "apt has no source files: nothing to set"; exit 0; }

main="$etc/apt-mirrors.txt"
ports="$etc/apt-mirrors-ports.txt"

rank() {
  local list="$1" kind="$2" url work n=0 speed place=1
  shift 2
  work="$(mktemp -d)"
  { grep -oE '^https?://[^[:space:]]+' "$list" 2>/dev/null || true; printf '%s\n' "$@"; } \
    | sed -E 's#/*$#/#' | awk '{ key = $0; sub(/^https?:\/\//, "", key) } !seen[key]++' > "$work/urls"
  while IFS= read -r url; do
    n=$((n + 1))
    (
      out="$(curl -4 -fsSL --connect-timeout 3 --max-time "$limit" -r "0-$((sample - 1))" -o /dev/null \
        -w '%{http_code} %{size_download} %{time_total}' "${url}dists/$codename/main/binary-$arch/Packages.gz" 2>/dev/null || true)"
      awk -v url="$url" -v last="$last" -v n="$n" '{
        speed = ($1 ~ /^20/ && $3 > 0) ? $2 / $3 / 1048576 : 0
        if (last != "" && index(url, last)) speed = 0
        printf "%.3f\t%d\t%s\n", speed, n, url
      }' <<< "${out:-000 0 0}" > "$work/$n.probe"
    ) &
  done < "$work/urls"
  wait
  sort -t "$(printf '\t')" -k1,1nr -k2,2n "$work"/*.probe > "$work/ranked"
  : > "$work/list"
  while IFS="$(printf '\t')" read -r speed _ url; do
    printf '%s\tpriority:%d\n' "$url" "$place" >> "$work/list"
    if [ "$speed" = 0.000 ]; then echo "  $place. $url  no answer in time, kept as a last resort"; else echo "  $place. $url  $speed MB/s"; fi
    place=$((place + 1))
  done < "$work/ranked"
  as_root cp "$work/list" "$list"
  as_root chmod 644 "$list"
  rm -rf "$work"
  echo "apt asks the $kind mirrors in that order"
}

changed=0
if grep -qsE '(mirror\+file:/etc/apt/apt-mirrors\.txt|https?://([a-z0-9.-]+\.)?(archive|security)\.ubuntu\.com/ubuntu)' "${sources[@]}"; then
  echo "Ubuntu mirrors for $codename $arch, measured from this runner:"
  rank "$main" "Ubuntu" http://azure.archive.ubuntu.com/ubuntu/ http://archive.ubuntu.com/ubuntu/ http://mirrors.edge.kernel.org/ubuntu/
  as_root sed -i -E 's#https?://([a-z0-9-]+\.)*(archive|security)\.ubuntu\.com/ubuntu/?([[:space:]]|$)#mirror+file:/etc/apt/apt-mirrors.txt\3#' "${sources[@]}"
  changed=1
fi
if grep -qsE '(mirror\+file:/etc/apt/apt-mirrors-ports\.txt|https?://([a-z0-9.-]+\.)?ports\.ubuntu\.com/ubuntu-ports)' "${sources[@]}"; then
  echo "Ubuntu ports mirrors for $codename $arch, measured from this runner:"
  rank "$ports" "Ubuntu ports" http://azure.ports.ubuntu.com/ubuntu-ports/ http://ports.ubuntu.com/ubuntu-ports/
  as_root sed -i -E 's#https?://([a-z0-9-]+\.)*ports\.ubuntu\.com/ubuntu-ports/?([[:space:]]|$)#mirror+file:/etc/apt/apt-mirrors-ports.txt\2#' "${sources[@]}"
  changed=1
fi
[ "$changed" = 1 ] || echo "apt does not use an Ubuntu archive here: its sources stay as they are"

settings="$(mktemp)"
cat > "$settings" <<'EOF'
Acquire::Retries "1";
Acquire::http::Timeout "12";
Acquire::https::Timeout "12";
Acquire::ForceIPv4 "true";
Acquire::Languages "none";
APT::Keep-Downloaded-Packages "true";
DPkg::Lock::Timeout "60";
EOF
as_root mkdir -p "$etc/apt.conf.d"
as_root cp "$settings" "$etc/apt.conf.d/zzz-formai-ci"
as_root chmod 644 "$etc/apt.conf.d/zzz-formai-ci"
rm -f "$settings"
as_root rm -f "$root/var/lib/man-db/auto-update"
