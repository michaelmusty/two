#!/bin/sh
# Separate build of PARI/GP 2.17.4 with the garbage-collection patch d09_patch_gc.py.
# Installs into sw/pari-gc-inst; the stock install sw/pari-inst is not touched.
set -e
cd sw
rm -rf gc pari-gc-inst
mkdir gc
tar xzf pari-2.17.4.tar.gz -C gc
python3 ../d09_patch_gc.py gc/pari-2.17.4/src/headers/paristio.h
cd gc/pari-2.17.4
./Configure --prefix="$PWD/../../pari-gc-inst" --mt=pthread > ../configure.log 2>&1
nice make -j8 gp > ../make.log 2>&1
make install > ../install.log 2>&1
cd ../..
ls -la pari-gc-inst/bin/gp
echo 'print(version())' | pari-gc-inst/bin/gp -q
grep -n 'define gc_needed' pari-gc-inst/include/pari/paristio.h
