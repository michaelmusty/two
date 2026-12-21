"""Diagnostic patch (separate source copy only): print a C backtrace whenever the PARI stack grows to 256 MB or more,
to find the code that needs the memory.  Usage: python3 d06_patch_init.py path/to/src/language/init.c"""
import sys
p = sys.argv[1]
s = open(p).read()
old = """    if (DEBUGMEM)
      pari_warn(warner, "increasing stack size to %lu", pari_mainstack->size);
  }
  else
  {
    pari_mainstack_setsize(pari_mainstack, size);
    pari_err(e_STACK);"""
new = """    if (DEBUGMEM)
      pari_warn(warner, "increasing stack size to %lu", pari_mainstack->size);
    if (pari_mainstack->size >= (1UL << 28))
    {
      void *bt[40]; int nb = backtrace(bt, 40);
      err_printf("BACKTRACE (stack now %lu MB, in use before growth about %lu MB)\\n", pari_mainstack->size >> 20, (ulong)size >> 20);
      err_flush(); backtrace_symbols_fd(bt, nb, 2);
      err_printf("END BACKTRACE\\n");
    }
  }
  else
  {
    pari_mainstack_setsize(pari_mainstack, size);
    pari_err(e_STACK);"""
assert s.count(old) == 1
s = s.replace(old, new)
s = s.replace('#include "pari.h"', '#include <execinfo.h>\n#include "pari.h"', 1)
assert '#include <execinfo.h>' in s
open(p, 'w').write(s)
print("patched", p)
