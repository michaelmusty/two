#!/bin/bash
# Run from the disposable build directory with GP set to the unmodified binary.
set -euo pipefail
umask 077
ulimit -c 0
ulimit -v 4194304
root=$PWD
d=$root/build/Olinux-x86_64
input=$(realpath "$1")
work=$(mktemp -d storage.XXXXXX)
echo "$work"
cd "$work"
for arg in reference:1536 compact:1536 reference:480 compact:480; do
    mode=${arg%:*}
    size=${arg#*:}
    dir="$mode-$size"
    mkdir "$dir"
    (
        cd "$dir"
        ln -s "$input" input.gp
        echo "$dir"
        code=0
        LD_LIBRARY_PATH="$d" PARI8_MODE="$mode" PARI8_SAVE=1 \
            timeout -k 10 600 nice -n 15 "$d/gp-dyn" -fq -s 32M -D recover=0 \
            -D nbthreads=1 -D parisizemax=$((size * 1024 * 1024)) \
            "$root/src/storage.gp" </dev/null >run.log 2>&1 || code=$?
        grep -E '^(PARI|STACK|SHIFT|get_red_G|SAVED|STORAGE|failure)' run.log
        if [[ $dir == reference-480 ]]; then
            [[ $code == 2 ]]
            grep -qx 'failure e_STACK' run.log
            grep -q '^STACK before-shift ' run.log
            ! grep -q '^STACK whole-matrix-shifted ' run.log || exit 1
        else
            [[ $code == 0 && -s integer.bin ]]
            grep -qx 'SAVED BEFORE ZM_lll' run.log
            grep -qx 'STORAGE ONLY' run.log
        fi
    )
done
"$GP" -fq -s 32M -D recover=0 -D parisizemax=2000000000 -D nbthreads=1 <<'GP'
z=read("reference-1536/integer.bin");
if(matsize(z)!=[514,514] || !vecmin([type(v)=="t_INT" | v<-concat(Vec(z))]),error("expected integer matrix"));
check(n)=if(read(n)===z,print("EQUAL ",n),error("unequal matrices"));
check("compact-1536/integer.bin");
check("compact-480/integer.bin");
quit
GP
