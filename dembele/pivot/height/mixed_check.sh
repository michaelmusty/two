#!/bin/bash
# Check the AA control, optionally with both new columns from a completed run.
set -euo pipefail
[[ $# -eq 2 || $# -eq 3 ]]
here=$(cd "$(dirname "$0")" && pwd)
prep=$(cd "$1" && pwd)
gp=${GP:-gp}
export GPRC="$here/gprc" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
cmd=(--control)
if [[ $# -eq 3 ]]; then
    cmd=(--archive "$(realpath "$3")")
fi
mkdir "$2"
cd "$2"
ln -s "$here/mixed_free.gp" .
ln -s "$prep"/{portable.bin,tests.bin,prime.gp} .
python3 -B "$here/mixed_coordinates.py" "${cmd[@]}"
"$gp" -q -s 512M -D recover=0 -D nbthreads=1 "$here/mixed_recover.gp" </dev/null > result.log 2>&1
cat result.log
grep -qx 'Completed coordinate tests' result.log
if [[ -d "$prep/embeddings" ]]; then
    bash "$here/mixed_span.sh" "$prep/embeddings" "$PWD" span
fi
