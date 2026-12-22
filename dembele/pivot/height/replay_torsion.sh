#!/bin/bash
# Build the trace forms from exact field elements and bound their denominators.
# Run "bash replay_portable.sh order NEW" first. See torsion.md.
set -euo pipefail
[[ $# -eq 2 ]]
here=$(cd "$(dirname "$0")" && pwd)
data="$here/../results"
order=$(cd "$1" && pwd)
gp=${GP:-gp}
export GPRC="$here/gprc" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
(cd "$order"; sha256sum -c verified.sha256)
mkdir "$2"
cd "$2"
ln -s "$order"/{portable.bin,polynomials.gp} .
ln -s "$here/torsion_columns.gp" .
gzip -dc "$data/height/torsion/quadratic.gp.gz" > quadratic.gp
run_gp() {
    local name=$1 last=$2 src=${3:-$here/torsion_$1.gp}
    "$gp" -q -D recover=0 -D parisizemax=10G -D nbthreads=3 -D threadsizemax=1G \
        "$src" </dev/null > "$name.log" 2>&1 ||
        { tail -15 "$name.log"; return 1; }
    if grep -E 'at top-level:|skipping file|^FAILED' "$name.log"; then return 1; fi
    grep -q "^$last" "$name.log" || { tail -15 "$name.log"; return 1; }
    grep -E '^[A-Z]' "$name.log" | grep -v 'Warning:'
}

# The rank and size calculations are independent of the pencil reconstruction.
check_sizes() {
    run_gp local 'Dyadic index exponent'
    # As in the portable replay, use x and separate eigenvalues by scaling.
    cat > prepare.gp <<'END'
default(recover,0);
[A,B,J,H,E,F,th]=read("portable.bin");
G=H^(-1);
if(G*H!=matid(514),quit(1));
writebin("action.bin",[A,H,G,0,E,0]);
writebin("coordinates.gp",[matid(514),0,0,F]);
print("Prepared order");
quit
END
    run_gp prepare 'Prepared order' prepare.gp
    printf 'read("polynomials.gp");A=xU;B=xV;\n' > fAB.gp
    sed '/^s=2\^31/cs=1;' "$here/pair_places.gp" > propose.gp
    sed -e '/^s=2\^31/cs=1; M=M<<16; D=D<<16;' \
        -e '/^errcol=/,$d' "$here/pair_bounds.gp" > verify.gp
    cat >> verify.gp <<'END'
check(out==320 && rowerr<2^-100,"embedding precision");
print("Errors below 2^-100 in every coordinate of every embedding");
quit
END
    run_gp propose 'Proposed embeddings at 320' propose.gp
    run_gp verify 'Errors below' verify.gp
    run_gp bounds 'Certified coordinate inequality'
}
check_sizes > sizes.log &
worker=$!
trap 'wait "$worker" || true' EXIT
run_gp forms 'Exported both relative trace forms'
digest=$(python3 -B -c 'import json,sys;print(json.load(open(sys.argv[1]))["crt"]["matrix_sha256"])' \
    "$data/theta_d191/polynomial257.json")
printf '%s  pencil.txt\n' "$digest" | sha256sum -c -
wait "$worker" || { tail -15 sizes.log; exit 1; }
trap - EXIT
cat sizes.log
run_gp index 'Index is exactly'
echo "Quadratic basis verified"
