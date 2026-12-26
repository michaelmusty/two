#!/bin/bash
# On Chatelet, use the "eight" directory of compare_bases.sh, default replay.
set -euo pipefail
umask 077
ulimit -v 10485760
ulimit -c 0
export MALLOC_ARENA_MAX=2
src=$(cd "$(dirname "$0")" && pwd)
gp=$(realpath "$(command -v "${GP:-gp}")")
inc=$(dirname "$gp")/../include
input=$(realpath "$1")
mkdir "$2"
cd "$2"
ln -s "$input"/{field-input.bin,field-change.gp} .
cc -O2 -Wall -fPIC -shared -I"$inc" -I"$inc/pari" -o enum514.so "$src/enum514.c"
opts=(-fq -s 512M -D parisizemax=7G -D recover=0 -D nbthreads=1)
date -u '+%FT%TZ'
rc=0
timeout -k 10 180 nice -n 18 "$gp" "${opts[@]}" "$src/enum514.gp" </dev/null >run.log 2>&1 || rc=$?
echo "Enumeration exit $rc at $(date -u +%FT%TZ)"
[[ $rc == 124 || $rc == 0 ]] || { tail -10 run.log; exit 1; }
grep -q '^smallvectors looking for norm' run.log
if [[ -e candidate.bin || -e returned.bin ]]; then
    echo "Review returned data in the run directory"
    exit 2
fi
"$gp" "${opts[@]}" <<'GP'
T=read("order.bin");
write("order.gp",T);
quit
GP
gzip -nc -9 order.gp >order.gp.gz
sha256sum order.gp
timeout -k 5 180 nice -n 18 "$gp" "${opts[@]}" "$src/suffix514.gp" </dev/null >suffix.log 2>&1
grep -qx 'Verified the pass-eight search-order bound' suffix.log
cat suffix.log
