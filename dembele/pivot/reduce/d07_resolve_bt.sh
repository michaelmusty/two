#!/bin/sh
# Resolve the library offsets of the backtraces printed by the diagnostic build (d06_patch_init.py) to source lines.
# Usage: sh d07_resolve_bt.sh LOGFILE [which]   (which = number of the backtrace, default: all)
LIB=$(ls sw/pari-dbg-inst/lib/libpari-gmp-tls.so.9* | head -1)
awk '/^BACKTRACE/{n++; print "== " $0} /libpari/{ if (match($0, /\(([A-Za-z0-9_]*)\+?(0x[0-9a-f]+)?\)\[(0x[0-9a-f]+)\]/)) { s = substr($0, RSTART+1, RLENGTH-1); sub(/\).*/, "", s); print n " " s } }' "$1" | while read a b; do
  case "$a" in "==") echo "$a $b";; *)
    sym=${b%%+*}; off=${b##*+}
    if [ -n "$sym" ] && [ "$sym" != "$b" ]; then base=$(nm "$LIB" | awk -v s="$sym" '$3 == s {print $1; exit}'); addr=$(printf '0x%x' $((0x$base + off)));
    else addr=$off; fi
    addr2line -f -i -s -e "$LIB" "$addr" | paste - - | awk '{printf "   %s (%s)", $1, $2} END {print ""}';;
  esac
done
