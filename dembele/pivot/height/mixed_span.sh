#!/bin/bash
# Arguments are the embedding replay, the coordinate output and a fresh directory.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
places=$(cd "$1" && pwd)
testdir=$(cd "$2" && pwd)
gp=${GP:-gp}
export GPRC="$here/gprc" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
grep -Fxq 'Errors below 2^-100 in every coordinate of every embedding' "$places/verify.log"
grep -Fxq 'Completed coordinate tests' "$testdir/result.log"
cmp "$places/portable.bin" "$testdir/portable.bin"
mkdir "$3"
cd "$3"
ln -s "$places"/{portable.bin,places.bin} "$testdir/columns.gp" .
"$gp" -q -s 256M -D recover=0 -D nbthreads=1 "$here/mixed_span.gp" </dev/null > span.log 2>&1
cat span.log
grep -Fxq 'Verified saturated minima' span.log
