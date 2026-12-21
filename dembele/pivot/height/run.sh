#!/bin/bash
# One directory per run. The upstream files are only ever read.
set -euo pipefail
root=$(cd "$(dirname "$0")" && pwd)
upstream=$(cd "$root/../reduce_poly" && pwd)
gp="$upstream/sw/pari-inst/bin/gp"
export GPRC="$root/gprc"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
mode=$1
case "$mode" in
  dual) basis=dual_basis.bin ;;
  primal) basis=primal.bin ;;
  example) basis="" ;;
  *) echo "Use dual, primal or example" >&2; exit 2 ;;
esac
cd "$root"
work=$(mktemp -d "$mode.XXXXXX")
cd "$work"
echo "Working in $work"
exec 8>"$root/height.lock"
call_gp() {
  "$gp" -q "$root/$1.gp" </dev/null > "$1.log" 2>&1
  grep -vF 'Warning:' "$1.log" || true
  if grep -qE 'at top-level:|skipping file|not a function in function call' "$1.log"; then
    echo "Error in $1" >&2
    exit 1
  fi
}
args=()
if [[ "$mode" == example ]]; then
  flock 8
  call_gp example
  mv primal.bin known.bin
  args=(--example)
else
  echo "Waiting for $basis in $upstream at $(date -u)"
  until [[ -s "$upstream/$basis" ]]; do
    if [[ -s "$upstream/chain.rc" ]]; then
      echo "Upstream stopped without $basis" >&2
      exit 3
    fi
    sleep 45
  done
  flock 8
  # H07 writes a second version that adds a table. Either copy works.
  stable=0
  for attempt in {1..15}; do
    before=$(stat -c '%i:%s:%y' "$upstream/$basis" || true)
    sleep 10
    if [[ -n "$before" && -s "$upstream/$basis" ]] &&
       cp --reflink=auto "$upstream/$basis" "$basis.part" &&
       [[ "$(stat -c '%i:%s:%y' "$upstream/$basis" || true)" == "$before" ]] &&
       cmp -s "$basis.part" "$upstream/$basis"; then
      mv "$basis.part" "$basis"
      stable=1
      break
    fi
  done
  [[ "$stable" == 1 ]]
  for file in geom.bin fAB.gp; do ln -s "$upstream/$file" "$file"; done
  sha256sum "$basis" geom.bin fAB.gp > inputs.sha256
  echo "Snapshot ready $(date -u)"
fi
if [[ "$mode" != primal ]]; then call_gp dual; fi
call_gp export
python3 -B -u "$root/rank.py"
call_gp recover
sage -python -B -u "$root/verify.py" fAB.gp proposal*.json --gp "$gp" "${args[@]}"
if [[ "$mode" == example ]]; then
  call_gp try_abs
  grep -q '^POLREDABS VERIFIED' try_abs.log
else
  sha256sum verified-equation.json verified-map.json ranking.json > outputs.sha256
  echo "Verified $mode at $(date -u)"
  flock -u 8
  exec 9>"$root/abs.lock"
  flock 9
  # A shorter equation remains usable if full PARI reduction is too costly.
  # Limit each follow-up to 30 minutes and a single 4 GiB PARI stack.
  set +e
  (ulimit -v 8388608; timeout -k 20s 1800s "$gp" -q "$root/try_abs.gp" </dev/null) > try_abs.log 2>&1
  echo "$?" > try_abs.rc
  set -e
  tail -n 8 try_abs.log | cut -c1-200
fi
echo "Done $mode $(date -u)"
