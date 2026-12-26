#!/bin/sh
# launchtest: builds this repo's image next to two common alternatives and
# prints REAL measured numbers (size, user, shipped tooling, known CVEs).
# Runs on a GitHub runner. Nothing to install on your machine.
# Fails if an image does not build, if this repo's image does not work, or if a CVE scan fails.
set -u
cd "$(dirname "$0")/.."

GRYPE="anchore/grype:v0.124.0@sha256:4a04a5aa499cf7b31034a7a64adc098d642ab35b76535db878503dfacf8e9a77"
tmp=$(mktemp -d)
trap 'docker rm -f lt-run >/dev/null 2>&1; rm -rf "$tmp"' EXIT

fail() { echo "launchtest failed: $1"; exit 1; }
build() { docker build -q -f "$2" -t "lt-$1" . >/dev/null 2>"$tmp/$1.log" || { cat "$tmp/$1.log"; fail "build of $1"; }; }
mb() { awk '{s += $1} END {printf "%.0f", s / 1000000}'; }
# What you download: the compressed image.
pull_mb() { docker save "lt-$1" | gzip -1 | wc -c | mb; }
# What it takes once unpacked: the sum of all layers.
disk_mb() { docker history -H=false --format '{{.Size}}' "lt-$1" | mb; }
uid() { docker run --rm --entrypoint id "lt-$1" -u 2>/dev/null || echo "?"; }
has() { docker run --rm --entrypoint sh "lt-$1" -c "command -v $2 >/dev/null && echo yes || echo no" 2>/dev/null || echo "?"; }
grype() { docker run --rm --user "$(id -u):$(id -g)" -v "$tmp:/scan" -e HOME=/scan -e TMPDIR=/scan -e GRYPE_DB_CACHE_DIR=/scan/db "$GRYPE" "$@"; }
# Prints "critical / high", or "n/a" if the scan did not work. Never a fake 0.
cves() {
  docker save "lt-$1" -o "$tmp/$1.tar" &&
    grype "docker-archive:/scan/$1.tar" -q -o json >"$tmp/$1.json" 2>"$tmp/$1.scan.log" &&
    jq -er '[.matches[].vulnerability | {id, severity}] | unique
      | "\(map(select(.severity == "Critical")) | length) / \(map(select(.severity == "High")) | length)"' "$tmp/$1.json" 2>/dev/null ||
    echo "n/a"
}

build naive examples/single-stage-node/Dockerfile & naive=$!
build alpine examples/single-stage-alpine/Dockerfile & alpine=$!
build secure Dockerfile & secure=$!
grype db update -q >"$tmp/db.log" 2>&1 & db=$!
for pid in $naive $alpine $secure; do wait "$pid" || exit 1; done

# The image must start and answer with a read-only disk and no privileges.
docker run -d --name lt-run --read-only --cap-drop ALL --security-opt no-new-privileges lt-secure >/dev/null || fail "container start"
health=no
for _ in 1 2 3 4 5 6 7 8 9 10; do
  if docker exec lt-run node -e "fetch('http://127.0.0.1:3000/health').then(r=>process.exit(r.ok?0:1),()=>process.exit(1))" 2>/dev/null; then
    health=yes
    break
  fi
  sleep 1
done
[ "$health" = yes ] || { docker logs lt-run; fail "/health did not answer"; }
if docker exec lt-run sh -c '[ -w /app/dist/server.js ] || [ -w /app/node_modules ]'; then fail "the app can rewrite its own code"; fi
[ "$(uid secure)" = 1001 ] || fail "the image does not run as UID 1001"
[ "$(has secure npm)" = no ] || fail "npm is still in the image"

wait "$db" || { echo "CVE database could not be downloaded:"; cat "$tmp/db.log"; }

row() { echo "| $1 | $(pull_mb "$2") | $(disk_mb "$2") | $(uid "$2") | $(has "$2" npm) | $(has "$2" apk) | $(cves "$2") |"; }
row "Single stage, node:26" naive >"$tmp/1.row" &
row "Single stage, node:26-alpine" alpine >"$tmp/2.row" &
row "**This repo (multi-stage)**" secure >"$tmp/3.row" &
wait

echo "## launchtest results"
echo
echo "Measured on $(date -u '+%Y-%m-%d %H:%M UTC')."
echo
echo "| Image | Download (MB) | Unpacked (MB) | Runs as UID | npm shipped | apk shipped | CVEs (critical / high) |"
echo "|---|---:|---:|---:|:---:|:---:|:---:|"
cat "$tmp/1.row" "$tmp/2.row" "$tmp/3.row"
echo
echo "- Download is the compressed size. Unpacked is the sum of the image layers. Recent Docker versions show the total of both in \`docker images\`."
echo "- UID 0 means root. Anything else is an unprivileged user."
echo "- CVEs are known vulnerabilities found by Grype today. 0 does not mean the image is safe."
echo "- This repo's image also started with a read-only disk and no capabilities, and answered on /health."
echo
echo "Numbers come from this run, not from the README."

if grep -q "n/a" "$tmp"/*.row; then echo; cat "$tmp"/*.scan.log; fail "CVE scan"; fi
