#!/bin/bash
# Run in a fresh private workspace. Copy a configured, compiled 2.17.4 tree.
set -euo pipefail
umask 077
source_tree=$(realpath "$1")
[[ -f "$source_tree/Olinux-x86_64/gp-dyn" && ! -e build ]]
cp -a "$source_tree" build
d="$PWD/build/Olinux-x86_64"
[[ ! -L build && ! -L $d && ! -L build/src && ! -L build/src/basemath ]]
python3 -B src/instrument.py
extra=()
if [[ ${2:-} == --profile ]]; then
    python3 -B src/profile.py
    extra=(src/profile.py src/qr.inc build/src/basemath/bibli1.c)
elif [[ $# != 1 ]]; then
    exit 2
fi
nice -n 15 make -j2 -C "$d" TOPDIR="$PWD/build" TOPLDDYN="$d" lib-dyn >build.log 2>&1
LD_LIBRARY_PATH="$d" ldd "$d/gp-dyn" | grep -F "=> $d/libpari"
nm -D "$d/libpari.so" | grep -w p8convert
sha256sum src/instrument.py "${extra[@]}" build/src/basemath/{base1,polarit2,lll}.c \
    build/Olinux-x86_64/{gp-dyn,libpari.so} >build.sha256
