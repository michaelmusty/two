"""Two alternate bases on C. Use Python to build, Sage Python to check."""
from hashlib import sha256
from pathlib import Path
import sys

PIVOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PIVOT / "theta"))
from build import build, replace_once

# The arithmetic input on Châtelet. Only the D186 header comment is updated.
SOURCE_SHA = {"B": "b643ccf000678ae80578c410949b7651450479ba1d2d7504cf1750827aa6c263",
              "C": "d42fbb5d47d9cb7b60f9dc67d41fea2ab223fec23037d31a3fd6badbd2a4fe5c"}


def source(name):
    src = build()
    section = """b3 := [&+[(ZN!r[i])*xpol[i] : i in [1..16]] : r in B3_linear_rows];
print "b3", #b3;
dq := [Trunc(v*w) : v,w in b3];
print "products", Rank(Red(Jets(dq,0,PT)));
cubs := [];
for z in xpol do
    cubs cat:= [Trunc(q*z) : q in dq];
    if Rank(Red(Jets(cubs,0,PT))) eq 57 then break; end if;
end for;
print "cubics", Rank(Red(Jets(cubs,0,PT)));
Vs := SectionBasis(cubs,57,40,84);
"""
    start, divisor = "mon := [Trunc(xpol", "K + 3P - 2B3"
    if name == "C":
        start, divisor = "// Build 58", "2K - D17 - 3B3 - P"
        section = """load "probe_model/cubicsB.m";
f3 := [&+[(ZN!r[i])*mon[i] : i in [1..136]] : r in threeB];
assert Rank(Red(Jets(f3,0,PT))) eq 18;
cubs := [];
for z in f3 do
    cubs cat:= [Trunc(q*z) : q in dq];
    if Rank(Red(Jets(cubs,0,PT))) eq 61 then break; end if;
end for;
print "quartics", Rank(Red(Jets(cubs,0,PT)));
Vs := SectionBasis(cubs,61,44,84);
"""
    src = src[:src.index(start)] + section + src[src.index("assert #Vs"):] + "\n"
    assert sha256(src.encode()).hexdigest() == SOURCE_SHA[name]
    return replace_once(src, "D = K + 2P - D17", "D = " + divisor)


def records(path, n):
    from recognize import load
    text = path.read_text()
    ranks = "quartics 61\n" if path.name.startswith("c") else "b3 7\nproducts 27\ncubics 57\n"
    assert text.count(ranks) == 10
    assert text.count(f"S50|N={n} untwisted dimensions 2,17,34,51; U_0=1") == 10
    assert text.count("pencil check " + ("true" if n == 1 else "false")) == 30
    assert text.count("DONE|50_C_WEIL") == 10
    precision, vs = load([path])
    assert precision == n
    return precision, vs


def compare(where, output):
    import json
    from sage.all import (ComplexIntervalField, NumberField, PolynomialRing, QQ,
                          Zmod, factor, lcm, vector)
    from recognize import check_overlap, load, test
    from roots17 import (H, P, RESULTS, Unramified, coordinates, measure, packed,
                         packets, root_unit, roots)

    entries = {"A": load(sorted(RESULTS.glob("weil_256_*.txt")))}
    for name, prefix, n in [("B", "m", 128), ("C", "c", 112)]:
        low = records(where / f"{prefix}1.txt", 1)
        entries[name] = records(where / f"{prefix}{n}.txt", n)
        check_overlap(low, entries[name])

    K = NumberField(PolynomialRing(QQ, "x")(H), "t")
    nf = K.pari_nf()
    assert list(nf.nfalgtobasis(K(1))) == [1]+[0]*16
    I = int(lcm([K(x).denominator() for x in nf.nf_get_zk()]))
    embeddings = K.defining_polynomial().roots(ComplexIntervalField(512), multiplicities=False)
    assert len(embeddings) == 17
    # Odd parts suggested by the three jet determinants, excluding 3.
    jets = {"A": 7*701*1783867, "B": 42649*171805409, "C": 7*29*3023*3821}
    out = {}
    for n in [128, 112]:
        R, residue = Unramified(n), Unramified(1)
        F, inv = coordinates(R, roots(R, n)[0])
        rs = {}
        for name, (prec, data) in entries.items():
            if prec < n:
                continue
            v = {key: [c % R.m for c in row] for key, row in data.items()}
            rs[name] = {k: root_unit(z, R, residue, n) for k, z in v.items()}
        for key in (["B", "BB", "AB"] if n == 128 else ["C", "CC", "AC", "BC"]):
            u = rs[key[0]]
            if len(key) == 2:
                u = {k: R.mul(x, rs[key[1]][k]) for k, x in u.items()}
            rows = [z for row in packets(R, u) for z in row]
            y = [sum(col) % R.m for col in zip(*rows)]

            # The trace can cancel denominator primes, e.g. 29 for BC.
            trace = test(R.trace(y), n, 24)
            assert trace is not None, key
            expected = 1
            for name in key:
                expected *= jets[name]**2
            scale = I*lcm(trace.denominator, expected)*2**20*3**8
            m = P**(n-24)
            target = vector(Zmod(R.m), [scale*x for x in y])
            row = [(int(t)+m//2) % m-m//2 for t in target*inv]
            assert vector(Zmod(R.m), row)*F == target, key
            z = K(row)/scale
            assert z.trace() == QQ(trace)
            info = measure(z, nf, embeddings)
            assert info["denominator"] == expected * 2**{"B": 14, "BB": 27,
                                                          "AB": 12, "BC": 12}.get(key, 0)
            info.update(sum=packed(z), first_trace=str(trace), precision=n)
            out[key] = info
            print(key, "denominator", info["denominator"], "coefficient bits",
                  info["coefficient_bits"], "T2 about", "%.9g" % info["T2"][0])
            print("factors", factor(info["denominator"]))
    if output:
        with open(output, "x") as stream:
            json.dump(out, stream, indent=2)
            stream.write("\n")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    if len(sys.argv) == 2 and sys.argv[1] in ("B", "C"):
        print(source(sys.argv[1]), end="")
    elif len(sys.argv) <= 2:
        compare(PIVOT / "results/height/functions17", sys.argv[1] if len(sys.argv) > 1 else None)
    else:
        raise SystemExit("expected B, C, an output path or no argument")
