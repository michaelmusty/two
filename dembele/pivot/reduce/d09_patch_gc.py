"""Patch for a separate PARI 2.17.4 build ("pari-gc"): garbage collection policy.

Stock 2.17.4 (src/headers/paristio.h) defines
    gc_needed(av,n) = avma < stack_lim(av,n)  &&  av > (bot + top)/2 ,
so a routine whose reference point av lies in the lower half of the current stack never collects garbage:
it allocates until the stack overflows and PARI doubles the stack.  In the recursive lattice reduction
(qflll, FLATTER) the callers lazily keep up to half of the stack in use, so the inner routines are in that
situation again and again and the stack doubles without bound (8, 16, 32, 64 GB observed here) although the
live data is a few hundred MB.  This patch restores the plain test  avma < stack_lim(av,n).  It changes when
garbage is collected and nothing else: results are bit-for-bit the same.  Use it with a fixed stack
(parisize = parisizemax) large enough for the live data.

Usage: python3 d09_patch_gc.py path/to/src/headers/paristio.h"""
import sys
p = sys.argv[1]
s = open(p).read()
old = "#  define gc_needed(av,n) (avma < (pari_sp)stack_lim(av,n) && (av) > ((pari_mainstack->bot >> 1) + (pari_mainstack->top >> 1)))"
new = "#  define gc_needed(av,n) (avma < (pari_sp)stack_lim(av,n)) /* patched: see d09_patch_gc.py */"
assert s.count(old) == 1
open(p, 'w').write(s.replace(old, new))
print("patched", p)
