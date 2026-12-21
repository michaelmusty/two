#!/bin/sh
# Diagnostic build of PARI/GP 2.17.4 with the prints of d03_patch_lll.py, in its own directories
# (sw/dbg, prefix sw/pari-dbg-inst); the build used for the computations (sw/pari-inst) is not touched.
set -e
cd sw
rm -rf dbg pari-dbg-inst
mkdir dbg
tar xzf pari-2.17.4.tar.gz -C dbg
python3 ../d03_patch_lll.py dbg/pari-2.17.4/src/basemath/lll.c
python3 ../d06_patch_init.py dbg/pari-2.17.4/src/language/init.c
cd dbg/pari-2.17.4
CFLAGS="-g" ./Configure --prefix="$PWD/../../pari-dbg-inst" --mt=pthread > ../configure.log 2>&1   # -g: line numbers for addr2line
nice make -j8 gp > ../make.log 2>&1
make install > ../install.log 2>&1
cd ../..
ls -la pari-dbg-inst/bin/gp
echo 'print(version()); quit' | pari-dbg-inst/bin/gp -q
