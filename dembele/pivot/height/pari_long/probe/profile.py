"""Add opt-in progress and a bounded QR path to the compact pass-eight build."""

import hashlib
from pathlib import Path

from instrument import SRC, read, replace


def qr():
    file = SRC / "bibli1.c"
    if hashlib.sha256(file.read_bytes()).hexdigest() != (
        "914743be5fba46d4fc60fae24feb441d5ee30cb6ebf2c3cc6097004cbe66615d"
    ):
        raise ValueError("Expected the PARI 2.17.4 QR source")
    s = file.read_text()
    # Leave the stock routine intact for comparisons. In the streaming
    # version the norm loop needs only the current scalar sum. The vector
    # entries point into r, which was allocated before this loop.
    start = s.index("static int\nFindApplyQ(")
    end = s.index("/* apply Householder transformation Q", start)
    f = replace(s[start:end], "FindApplyQ(", "p8FindApplyQ(")
    f = replace(f, "    for (i=2; i<lv; i++) {", "    pari_sp sq = avma;\n    for (i=2; i<lv; i++) {")
    f = replace(
        f,
        "x2 = mpadd(x2, mpsqr(gel(xd,i)));",
        "x2 = gerepileuptoleaf(sq, mpadd(x2, mpsqr(gel(xd,i))));",
    )
    file.write_text(s + "\n" + f + Path(__file__).with_name("qr.inc").read_text())


def phases():
    s = read("lll.c")
    head = r"""
extern int p8qr(GEN, GEN*, GEN*, GEN*, long);
extern void p8event(const char*, long, long, long);
#define P8(name,n,a,b) do { if ((n)>=128) p8event((name),(n),(a),(b)); } while (0)
"""
    s = replace(s, "#define DEBUGLEVEL DEBUGLEVEL_qflll", "#define DEBUGLEVEL DEBUGLEVEL_qflll\n" + head)
    # Only substitute the two integer-basis QR call sites.
    call = "QR_init(RgM_gtofp(M, prec), &B, &Q, &L, prec)"
    if s.count(call) != 2:
        raise ValueError("Unexpected QR calls")
    s = s.replace(call, "p8qr(M, &B, &Q, &L, prec)")
    rank = "  rank = (flag&LLL_NOFLATTER) ? 0: ZM_rank(x);"
    s = replace(s, rank, '  P8("rank-start",n,flag,0);\n' + rank + '\n  P8("rank-end",n,rank,0);')
    s = replace(
        s,
        "    GEN R = B ? (is_upper ? B",
        '    pari_sp before_qr = avma;\n    P8("initial-qr",n,rank,is_upper);\n    GEN R = B ? (is_upper ? B',
    )
    s = replace(
        s,
        "      useflatter = sz >= thr;",
        '      useflatter = sz >= thr;\n      P8("spread",n,sz,thr);',
    )
    s = replace(
        s,
        "  } else useflatter = 0;",
        """    /* The decision is the only surviving result of the initial QR. */
    if (getenv("PARI8_QR")) set_avma(before_qr);
  } else useflatter = 0;
  P8("flatter-selected",n,useflatter,rank);""",
    )
    s = replace(
        s,
        "    if (!p8qr(M, &B, &Q, &L, prec)",
        '    P8("dynamic-qr",lg(M)-1,bitprec,prec2nbits(prec));\n    if (!p8qr(M, &B, &Q, &L, prec)',
    )
    s = replace(
        s,
        "    mbitprec = minprec + GS_extraprec(L, 1);",
        """    mbitprec = minprec + GS_extraprec(L, 1);
    P8("precision",lg(M)-1,bitprec,mbitprec);
    /* Avoid a heap copy of the whole triangular result. */
    if (bitprec >= mbitprec && getenv("PARI8_QR") && lg(M)>128)
    {
      GEN transpose = shallowtrans(L);
      pari_sp b = avma;
      GEN out = gcopy(transpose);
      return gerepile(ltop,b,out);
    }""",
    )
    for before, name in [
        ("  T1 = lllfp(R1,", "left"),
        ("  T3 = lllfp(R3, 0.99, LLL_IM| LLL_UPPER| LLL_NOCERTIFY);\n  T2", "right"),
        ("  T2 = sizered(", "size"),
        ("  M = ZM_mul(M, T);\n  R = gramschmidt_dynprec", "multiply"),
        ("  T3 = lllfp(R3, 0.99, LLL_IM| LLL_UPPER| LLL_NOCERTIFY);\n  S", "middle"),
        ("  M = ZM_mul(M, S);\n  if (!inplace) *pt_T", "combine"),
    ]:
        s = replace(s, before, f'  P8("flat-{name}",k,n,n2);\n' + before)
    s = replace(
        s,
        "    GEN U, M2 = flat(M, flag, &U, &t, &pot2);",
        """    GEN U, M2;
    P8("flat-start",n,i,s);
    M2 = flat(M, flag, &U, &t, &pot2);
    P8("flat-done",n,i,t);""",
    )
    for name, func, prec in [
        ("fast", "fplll_fast", "0"),
        ("heuristic", "fplll_heuristic", "p"),
        ("dpe", "fplll_dpe", "0"),
        ("proved", "fplll", "p"),
    ]:
        line = next(x for x in s.splitlines() if f"zeros = {func}(" in x)
        pad = line[: len(line) - len(line.lstrip())]
        s = replace(
            s, line,
            f'{pad}P8("{name}-start",n,{prec},0);\n{line}\n{pad}P8("{name}-end",n,{prec},zeros);',
        )
    step = "    if (kappa > kappamax)\n    {"
    if s.count(step) != 4:
        raise ValueError("Unexpected reduction loops")
    s = s.replace(
        step,
        step + '\n      if (kappa==2 || !(kappa%8) || kappa==d) P8("column",d,kappa,zeros);',
    )
    (SRC / "lll.c").write_text(s)


def embeddings():
    p = SRC / "base1.c"
    s = p.read_text()
    s = replace(s, "static void\nmake_M(nffp_t *F, int trunc)",
                "extern void p8event(const char*, long, long, long);\nstatic void\nmake_M(nffp_t *F, int trunc)")
    line = "    for (j=2; j<n; j++) gcoeff(M,i,j) = RgX_cxeval(gel(bas,j), r, ri);"
    s = replace(s, line, line + '\n    if (i==1 || !(i%8) || i==l-1) p8event("embedding",n-1,i,l-1);')
    p.write_text(s)


if __name__ == "__main__":
    qr()
    phases()
    embeddings()
