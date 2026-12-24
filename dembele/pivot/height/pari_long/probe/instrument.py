"""Instrument a private PARI 2.17.4 build for the pass-eight memory experiment."""

import hashlib
from pathlib import Path

SRC = Path("build/src/basemath")
HASHES = {
    "base1.c": "001104849b09c580d24b911f9dcf0f61de9c15bc394e047a69aae4ebcbd82062",
    "polarit2.c": "fe797d71a778939e24989d174be23e37b4fad2d0e37a24ad472c84bb96473c2a",
    "lll.c": "ba42f21e52b09873ba5bf2817edd8f0a8b69d4e0ff779419cc5390941aa7404b",
}


def replace(text, old, new):
    if text.count(old) != 1:
        raise ValueError(old)
    return text.replace(old, new)


def read(name):
    source = (SRC / name).read_bytes()
    if hashlib.sha256(source).hexdigest() != HASHES[name]:
        raise ValueError(f"Expected the unmodified file {name}")
    return source.decode()


MARK = r"""
static void
p8mark(const char *tag)
{
  err_printf("STACK %s %lu bytes\n", tag, (ulong)(pari_mainstack->top-avma));
  err_flush();
}
"""

# Use PARI's own initial scan and the same exponent for every column.
# The original public function uses mode zero.
CONVERT = r"""
  if (!probe) return grndtoi(gmul2n(x, -emin), NULL);
  err_printf("SHIFT %ld\n", -emin);
  p8mark("before-shift");
  if (probe == 1)
  {
    GEN shifted = gmul2n(x, -emin);
    p8mark("whole-matrix-shifted");
    return grndtoi(shifted, NULL);
  }
  else
  {
    GEN z = cgetg(lx,t_MAT);
    for (j=1; j<lx; ++j)
    {
      pari_sp a = avma;
      GEN shifted = gmul2n(gel(x,j), -emin);
      pari_sp b = avma;
      GEN rounded = grndtoi(shifted, NULL);
      gel(z,j) = gerepile(a, b, rounded);
    }
    return z;
  }
}
GEN
RgM_rescale_to_int(GEN x)
{
  return p8convert(x, 0);
}
"""

# Only get_red_G needs G without M. make_G can share entries with M,
# in particular the real places. Copy each such entry before removing M.
ROOTS = r"""
  if (!F->ro || gprecision(gel(F->ro,1)) < prec)
  {
    const char *restore = trunc == -2 ? getenv("PARI8_RESTORE") : NULL;
    if (restore)
    {
      GEN pack = gp_read_file(restore);
      if (typ(pack)!=t_VEC || lg(pack)!=5 || !gequal(gel(pack,1),F->T)
          || !equaliu(gel(pack,2),F->r1) || !equaliu(gel(pack,3),prec)
          || typ(gel(pack,4))!=t_VEC
          || lg(gel(pack,4))-1!=(degpol(F->T)+F->r1)/2)
        pari_err(e_MISC,"wrong roots checkpoint");
      F->ro = gel(pack,4);
      err_printf("ROOTS restored at %ld bits\n",prec);
    }
    else
    {
      F->ro = get_roots(F->T, F->r1, prec);
      if (trunc == -2 && getenv("PARI8_CHECKPOINT"))
      {
        pari_sp top = avma;
        writebin("roots.part",mkvec4(F->T,stoi(F->r1),stoi(prec),F->ro));
        set_avma(top);
        if (rename("roots.part","roots.bin")) pari_err_FILE("rename","roots.bin");
        err_printf("ROOTS saved at %ld bits\n",prec);
      }
    }
  }
"""

MAKE = r"""
  if (trunc >= 0)
  {
    make_M(F, trunc);
    make_G(F);
    return 0;
  }
  else
  {
    pari_sp a = avma, b;
    long i, j;
    p8mark("roots");
    make_M(F, 0);
    b = avma;
    p8mark("complex-M");
    make_G(F);
    p8mark("real-G");
    if (trunc == -2)
    {
      GEN G = F->G;
      if (G == F->M) pari_err(e_MISC,"expected nonreal places");
      for (j=1; j<lg(G); ++j)
        for (i=1; i<lg(gel(G,j)); ++i)
        {
          GEN z = gcoeff(G,i,j);
          if (typ(z)!=t_REAL && typ(z)!=t_INT) pari_err_TYPE("probe",z);
          if ((pari_sp)z>=b && (pari_sp)z<a) gcoeff(G,i,j) = gcopy(z);
        }
      F->G = gerepile(a, b, G);
      F->M = NULL;
      p8mark("discard-M");
    }
    return a;
  }
}"""

# Match lllfp's n>1 non-Gram branch in lll.c. No change to ZM_lll.
CALL = r"""
    if (mode)
    {
      pari_sp b = avma;
      GEN z = p8convert(G, mode);
      p8mark("integer-Z");
      if (mode == 2)
      {
        if (z == G) pari_err(e_MISC,"expected an inexact matrix");
        z = gerepile(a, b, z);
        F.G = NULL;
        p8mark("discard-G");
      }
      if (getenv("PARI8_SAVE"))
      {
        writebin("integer.bin",z);
        err_printf("SAVED BEFORE ZM_lll\n");
        err_flush();
        pari_err(e_MISC,"probe stopped after conversion");
      }
      b = avma;
      u = ZM_lll(z,0.99,LLL_KEEP_FIRST);
      u = gerepilecopy(mode == 2 ? a : b,u);
      p8mark("returned-from-LLL");
    }
    else u = lllfp(G,0.99,LLL_KEEP_FIRST);
    if (u)"""


def main():
    read("lll.c")
    p = read("polarit2.c")
    p = replace(p, "GEN\nRgM_rescale_to_int(GEN x)", MARK + "GEN\np8convert(GEN x, int probe)")
    p = replace(
        p,
        "  return grndtoi(gmul2n(x, -emin), NULL);\n}\nGEN\nRgX_rescale_to_int",
        CONVERT + "GEN\nRgX_rescale_to_int",
    )
    s = read("base1.c")
    s = replace(
        s,
        "static void\nmake_M_G(",
        MARK + "extern GEN p8convert(GEN, int);\nstatic pari_sp\nmake_M_G(",
    )
    s = replace(s, "  make_M(F, trunc);\n  make_G(F);\n}", MAKE)
    s = replace(
        s,
        "  if (!F->ro || gprecision(gel(F->ro,1)) < prec)\n    F->ro = get_roots(F->T, F->r1, prec);",
        ROOTS,
    )
    s = replace(
        s,
        "    F.prec = prec; make_M_G(&F, 0); G = F.G;",
        r"""    const char *probe = getenv("PARI8_MODE");
    int mode = !probe || u0 ? 0 : !strcmp(probe,"compact") ? 2 : 1;
    pari_sp a;
    F.prec = prec; a = make_M_G(&F, -mode); G = F.G;""",
    )
    s = replace(s, "    if ((u = lllfp(G, 0.99, LLL_KEEP_FIRST)))", CALL)
    (SRC / "base1.c").write_text(s)
    (SRC / "polarit2.c").write_text(p)


if __name__ == "__main__":
    main()
