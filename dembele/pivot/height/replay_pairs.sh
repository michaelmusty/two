#!/bin/bash
# On Chatelet, use the exact archive checked by replay_relative.sh.
# bash replay_pairs.sh exact-inputs.tar.gz NEW_DIRECTORY
set -euo pipefail
[[ $# -eq 2 ]]
here=$(cd "$(dirname "$0")" && pwd)
gp=${GP:-gp}
expected=$(awk '$2=="exact-inputs.tar.gz" {print $1}' "$here/../results/height/relative514/backup.sha256")
[[ -n "$expected" && $(sha256sum < "$1" | cut -d' ' -f1) == "$expected" ]]
mkdir "$2"
tar -xzf "$1" -C "$2"
cd "$2"
sha256sum -c SHA256SUMS
ln -s "$here/pair_inputs.gp" .
export GPRC="$PWD/gprc" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
run_gp() {
    local name=$1 last=$2
    "$gp" -q -D parisizemax=8G -D threadsizemax=1G -D nbthreads=4 \
        "$here/$name.gp" </dev/null > "$name.log" 2>&1 ||
        { tail -15 "$name.log"; exit 1; }
    if grep -E 'at top-level:|skipping file|^FAILED:' "$name.log"; then exit 1; fi
    grep -q "^$last" "$name.log"
    grep -E '^(Centered|Verified|Controls|Coprime|All |Bits|Inverse|Certified|Trace |Divided|Proposed|Scaled|Uniform|Embedding|Lower|Two-|Least|Only|Pair |Rho|Classes|Prefix|Projected|Gram |One |Two |No absolute)' "$name.log"
}
run_gp pair_integral 'All pairs verified'
run_gp pair_action 'Certified action saved'
run_gp pair_places 'Proposed embeddings at'
run_gp pair_bounds 'Embedding enclosures verified'
run_gp pair_minimum 'Pair comparison complete'
run_gp prefix_integral 'Prefix and all additions verified'
run_gp prefix_gram 'Gram bounds saved'
run_gp prefix_minimum 'No absolute minimizer'
echo "All pair and subspace checks passed"
