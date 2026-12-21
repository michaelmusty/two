"""Write a one-orbit mixed evaluation on Y using the D186 archived input."""
from hashlib import sha256
from pathlib import Path
import sys
from textwrap import indent

PIVOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PIVOT / "theta"))
from build import replace_once

# For C use L0 = 2K + 21P - Z - 2B3 on the base curve.
ALTERNATE = """L23 := Check(Matrix(Basis(Nullspace(ColumnSubmatrix(jets,1,21))))*L,8,"23P");
L67 := SpanProducts(L,L23,52,"67P");
QB := SpanProducts(KB,KB,27,"2K-2B3");
Qc := Check(Matrix(Basis(RowSpace(QB) meet RowSpace(QZ))),10,"2K-Z-2B3");
q := Full(Qc);
U := QuotSpace(L67,Qc,Scale(L67,q),27,"88P-L0");
UK := SpanProducts(U,X,57,"88P-L0+K");
bb0 := Full(KB);
Up0 := QuotSpace(UK,KB,Scale(UK,bb0),36,"88P-L0+B3");
Up := Scale(Up0,Vector(k,[v^-1 : v in Eltseq(bb0)]));
"""

MIXED = r"""
function Mixed(G,H,J)
    x,s := Parts(G,H,J,DA);
    y,t := Parts(G,H,J,DC);
    assert s eq t;
    uv := [x^2*s,y^2*t,x*y*s];
    assert uv[3]^2 eq uv[1]*uv[2];
    return uv;
end function;
assert Mixed(aa,ab,bb) eq [1,1,1];
print "MIXED|zero passed";
"""

TEST = r"""
function Fr(v) return Vector(K,[Frobenius(c) : c in Eltseq(v)]); end function;
w := Mixed(G,H,J);
assert &and[u ne 0 and Frobenius(u) ne u : u in w];
assert w[1] eq K![297,614,219,248,130,170,536,386,649,302,98,434,644,303,635,196,617];
assert w[2] eq K![78,135,503,77,157,160,28,474,312,164,225,355,192,662,557,667,185];
for j in [1..3] do
    printf "MIXED|%o|%o\n",["AA","CC","AC"][j],[Integers()!c : c in Eltseq(w[j])];
end for;
assert Mixed(3*(G+2*H+J),3*(G+3*H+2*J),3*(G+4*H+4*J)) eq w;
assert Mixed(Fr(G),Fr(H),Fr(J)) eq [Frobenius(u) : u in w];
print "MIXED|changed pencil, scaling, Frobenius passed";
print "DONE|MIXED_Y";
quit;
"""


def build():
    src = (PIVOT / "theta/51_Y_weil.m").read_text()
    assert sha256(src.encode()).hexdigest() == "f531f99fbf98d2e392027a49d68adf534c77bb0ffcc27424394b3ec9c7175239"

    def part(start, end):
        return src[src.index(start):src.index(end)]

    common = src[:src.index("E := SpanProducts(L64")]
    first = part("E := SpanProducts(L64", "u := Full(U);")
    section = part("u := Full(U);", "a := Pull(Full(L22))")
    pencil = part("a := Pull(Full(L22))", "W2 := VerticalJoin")
    matrices = part("W2 := VerticalJoin", "function Weil(G,H,J)")
    body = part("    F := BaseRing(G)", "    return w;")
    body = replace_once(body, "    w := (e/d)^2*Determinant(Q)/c;", """    h := Determinant(ColumnSubmatrix(U,1,66));
    assert h ne 0;
    x := e*h/d;
    s := Determinant(Q)/(c*h^2);""")
    return (common + "function Sections(U,Up)\n" + indent(section, "    ")
            + "    return S;\nend function;\n" + first + "SA := Sections(U,Up);\n"
            + ALTERNATE + "SC := Sections(U,Up);\n" + pencil
            + "function Data(S)\n" + indent(matrices, "    ")
            + "    return <S,W2,W3,right>;\nend function;\n"
            + "DA := Data(SA); DC := Data(SC);\n"
            + "function Parts(G,H,J,D)\n    S,W2,W3,right := Explode(D);\n" + body
            + "    return x,s;\nend function;\n" + MIXED
            + part("body := Read(", "w := Weil(G,H,J);") + TEST)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    print(build(), end="")
