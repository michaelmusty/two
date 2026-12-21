"""Diagnostic patch for a separate copy of the PARI 2.17.4 source (never the installed build): print, at debug level 3
of the domain "qflll", the working precision chosen by the floating-point Gram-Schmidt of FLATTER and, at many points
of flat() and of the LLL driver ZM_lll_norms(), the stack in use and the current size of the stack, to see which
step makes the stack grow.  Usage: python3 d03_patch_lll.py path/to/src/basemath/lll.c"""
import sys
p = sys.argv[1]
s = open(p).read()

def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (old, s.count(old))
    s = s.replace(old, new)

rep("""static long
drop(GEN R)
{""", """#define MEMPROBE(tag,dim) do { if (DEBUGLEVEL>=3 && (dim) >= 64) err_printf("MEM %s dim %ld: used %ld MB, size %ld MB\\n", tag, (long)(dim), (long)((pari_mainstack->top - avma) >> 20), (long)(pari_mainstack->rsize >> 20)); } while(0)
static long
drop(GEN R)
{""")
# precision of the dynamic Gram-Schmidt
rep("""    mbitprec = minprec + GS_extraprec(L, 1);
    if (bitprec >= mbitprec)
      return gerepilecopy(ltop, shallowtrans(L));""",
"""    mbitprec = minprec + GS_extraprec(L, 1);
    if (DEBUGLEVEL>=3 && lg(M)-1 >= 64)
      err_printf("GSdyn: dim %ld bitprec %ld needed %ld (C=%ld S=%ld)\\n", lg(M)-1, bitprec, mbitprec,
                 condition_bound(L, 1), spread(L));
    MEMPROBE("GSdyn-QR", lg(M)-1);
    if (bitprec >= mbitprec)
      return gerepilecopy(ltop, shallowtrans(L));""")
rep("""  long bitprec = lg(M)-1 + 31 + GS_extraprec(M, 0);
  return RgM_gtofp(M, nbits2prec64(bitprec));""",
"""  long bitprec = lg(M)-1 + 31 + GS_extraprec(M, 0);
  if (DEBUGLEVEL>=3 && lg(M)-1 >= 64)
    err_printf("GSupper: dim %ld bitprec %ld (C=%ld S=%ld)\\n", lg(M)-1, bitprec, condition_bound(M, 0), spread(M));
  return RgM_gtofp(M, nbits2prec64(bitprec));""")
# inside flat()
rep("""  T1 = lllfp(R1, 0.99, LLL_IM| LLL_UPPER| LLL_NOCERTIFY| (keepfirst ? LLL_KEEP_FIRST: 0));
  T3 = lllfp(R3, 0.99, LLL_IM| LLL_UPPER| LLL_NOCERTIFY);
  T2 = sizered(T1, T3, R1, R2);
""",
"""  MEMPROBE("flat:GS1", k);
  T1 = lllfp(R1, 0.99, LLL_IM| LLL_UPPER| LLL_NOCERTIFY| (keepfirst ? LLL_KEEP_FIRST: 0));
  MEMPROBE("flat:T1", k);
  T3 = lllfp(R3, 0.99, LLL_IM| LLL_UPPER| LLL_NOCERTIFY);
  MEMPROBE("flat:T3", k);
  T2 = sizered(T1, T3, R1, R2);
  MEMPROBE("flat:sizered", k);
  if (DEBUGLEVEL>=3 && k >= 64) err_printf("flat dim %ld sizes: T1 %ld T2 %ld T3 %ld bits\\n", k, ZM_max_expi(T1), ZM_max_expi(T2), ZM_max_expi(T3));
""")
rep("""  M = ZM_mul(M, T);
  R = gramschmidt_dynprec(M);
  R3 = matslice(R, m + 1, m + n2, m + 1, m + n2);
  T3 = lllfp(R3, 0.99, LLL_IM| LLL_UPPER| LLL_NOCERTIFY);
""",
"""  M = ZM_mul(M, T);
  MEMPROBE("flat:M*T", k);
  R = gramschmidt_dynprec(M);
  MEMPROBE("flat:GS2", k);
  R3 = matslice(R, m + 1, m + n2, m + 1, m + n2);
  T3 = lllfp(R3, 0.99, LLL_IM| LLL_UPPER| LLL_NOCERTIFY);
  MEMPROBE("flat:mid", k);
""")
# the driver
rep("""  rank = (flag&LLL_NOFLATTER) ? 0: ZM_rank(x);
""", """  MEMPROBE("drv:start", n);
  rank = (flag&LLL_NOFLATTER) ? 0: ZM_rank(x);
  MEMPROBE("drv:rank", n);
""")
rep("""  if(DEBUGLEVEL>=4) timer_start(&T);
  if (useflatter)
  {""", """  MEMPROBE("drv:gs", n);
  if(DEBUGLEVEL>=4) timer_start(&T);
  if (useflatter)
  {""")
rep("""    zeros = fplll_fast(&B, &U, DELTA, ETA, keepfirst);
""", """    MEMPROBE(useflatter? "drv:flatter-done": "drv:no-flatter", n);
    zeros = fplll_fast(&B, &U, DELTA, ETA, keepfirst);
    MEMPROBE(zeros < 0? "drv:L2double(failed)": "drv:L2double(ok)", n);
""")
rep("""      zeros = fplll_heuristic(&B, &U, DELTA, ETA, keepfirst, p, p);
      gc_lll(av, 2, &B, &U);
""", """      zeros = fplll_heuristic(&B, &U, DELTA, ETA, keepfirst, p, p);
      MEMPROBE(zeros < 0? "drv:L2heur(failed)": "drv:L2heur(ok)", n);
      gc_lll(av, 2, &B, &U);
""")
rep("""    zeros = fplll_dpe(&G, &B, &U, pN, DELTA, ETA, keepfirst);
""", """    zeros = fplll_dpe(&G, &B, &U, pN, DELTA, ETA, keepfirst);
    MEMPROBE(zeros < 0? "drv:L2dpe(failed)": "drv:L2dpe(ok)", n);
""")
rep("""        zeros = fplll(&G, &B, &U, pN, DELTA, ETA, keepfirst, p);
""", """        zeros = fplll(&G, &B, &U, pN, DELTA, ETA, keepfirst, p);
        MEMPROBE(zeros < 0? "drv:L2mp(failed)": "drv:L2mp(ok)", n);
""")
# sizes handed to the L^2 routines, free space at their start, and the forced doubling in gc_lll
rep("""  h = ZM_lll(RgM_rescale_to_int(x), D, flag);
  return gerepilecopy(av, h);""",
"""  x = RgM_rescale_to_int(x);
  if (DEBUGLEVEL>=3 && n >= 16)
    err_printf("lllfp dim %ld: integer entries up to %ld bits; free %ld MB of %ld MB\\n", n, ZM_max_expi(x),
               (long)((avma - pari_mainstack->bot) >> 20), (long)(pari_mainstack->size >> 20));
  h = ZM_lll(x, D, flag);
  return gerepilecopy(av, h);""")
rep("""  if (av - avma > (s >> 2))
  {
    size_t t = avma - pari_mainstack->bot;""",
"""  if (av - avma > (s >> 2))
  {
    size_t t = avma - pari_mainstack->bot;
    if (DEBUGLEVEL>=3) err_printf("gc_lll: saved objects %ld MB > stack/4 (stack %ld MB): doubling\\n", (long)((av - avma) >> 20), (long)(s >> 20));""")
rep("""  Gtmp = cget_dblvec(d+1);
  alpha = cgetg(d+1, t_VECSMALL);
  av = avma;
""",
"""  Gtmp = cget_dblvec(d+1);
  alpha = cgetg(d+1, t_VECSMALL);
  av = avma;
  if (DEBUGLEVEL>=3 && d >= 16)
    err_printf("fplll_fast dim %ld: entries up to %ld bits; free %ld MB of %ld MB\\n", d, ZM_max_expi(B),
               (long)((avma - pari_mainstack->bot) >> 20), (long)(pari_mainstack->size >> 20));
""")
open(p, 'w').write(s)
print("patched", p)
