#!/bin/bash
# Use a fresh work directory with the output of replay_portable.sh order.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
order=$(cd "$1" && pwd)
gp=${GP:-gp}
export GPRC="$here/gprc" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
(cd "$order" && sha256sum -c verified.sha256)
if [[ $# -eq 3 ]]; then
    embeddings=$(cd "$3" && pwd)
fi
mkdir "$2"
cd "$2"
ln -s "$order/portable.bin" .
if [[ -n "${embeddings:-}" ]]; then
    ln -s "$embeddings" embeddings
fi
sed -n '/^proposal(p)/,/^print("Verified multiplication by theta")/p' "$here/torsion_forms.gp" > theta_action.gp
python3 -B "$here/mixed_coordinates.py" --prime
"$gp" -q -s 512M -D recover=0 -D nbthreads=1 "$here/mixed_prepare.gp" </dev/null > prepare.log 2>&1
grep -q '^Verified 257 independent' prepare.log || { tail -12 prepare.log; exit 1; }
grep '^Verified' prepare.log
