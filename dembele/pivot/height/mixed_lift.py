"""Assemble the AC lift from the D187 and D190 sources."""

import sys
from pathlib import Path
from textwrap import indent

PIVOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PIVOT / "theta"))
from build import replace_once
from build_batch import build_batch

# Same subspaces as mixed_y.py. QuotP(A,B,V,d) tests v*A in B for v in V.
ALTERNATE = """L23 := KerN(ColumnSubmatrix(LaurN,1,21))*LfibN;
assert Nrows(L23) eq 8;
L67 := ProductP(LfibN,L23,52);
QB := ProductP(KB,KB,27);
Qc := ColumnSubmatrix(KerN(VerticalJoin(QZ,-QB)),1,Nrows(QZ))*QZ;
assert Nrows(Qc) eq 10 and Rank(Red(Qc)) eq 10;
q := Full(Qc);
Ux := QuotP(Qc,ScaleP(L67,q),L67,27);
UK := ProductP(Ux,XC,57);
bb0 := Full(KB);
Up0 := QuotP(KB,ScaleP(UK,bb0),UK,36);
Uxplus := ScaleP(Up0,Vector(ZN,[v^-1 : v in Eltseq(bb0)]));
"""


def sources():
    s = build_batch()
    update, step = (PIVOT / "theta/56_Y_precision.m").read_text().split("// INSERT_CORRECTIONS\n")
    lib = (PIVOT / "padic_lib.m").read_text()
    lib = lib[: lib.index("function InvN(A)")] + update + lib[lib.index("// Left kernel") :]
    points = (PIVOT / "padic_points.m").read_text()
    s = replace_once(s, 'load "padic_points.m";', points)
    assert s.count('load "padic_lib.m";') == 2
    s = s.replace('load "padic_lib.m";', lib)
    s = (
        s[: s.index("    for it in [1..(N div M0) + 3] do")]
        + step
        + s[s.index("    assert WIsZero(XRes(x, DN));") :]
    )
    setup = s[: s.index("E := ProductP(L64")]
    a = s[s.index("E := ProductP(L64") : s.index("u := Full(Ux);")]
    rest = s[s.index("u := Full(Ux);") :]
    return setup, a, rest


def single():
    setup, _, rest = sources()
    return setup + ALTERNATE + rest


def ratio():
    setup, a, rest = sources()
    section = rest[: rest.index("a := Pull(Full(L22))")]
    det = rest[rest.index("function ToQ(") : rest.index("function Eval(")]
    return (
        setup
        + "function Sections(Ux,Uxplus)\n"
        + indent(section, "    ")
        + "    return S;\nend function;\n"
        + a
        + "SA := Sections(Ux,Uxplus);\n"
        + ALTERNATE
        + "SC := Sections(Ux,Uxplus);\n"
        + det
        + (PIVOT / "height/mixed_ratio.m").read_text()
    )


if __name__ == "__main__":
    print({"single": single, "ratio": ratio}[sys.argv[1]](), end="")
