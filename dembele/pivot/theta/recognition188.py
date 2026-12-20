"""D188 exploratory weighted search and Sage cross-check of the integer test."""
from math import isqrt
import json

from recognition187 import N, P, rational, roots, scaled, save_once
from verify188 import TRAINS, SOURCE, OUT
from worker187 import MOD


def main():
    data = json.loads((SOURCE/"moments.json").read_text())
    trials = json.loads((SOURCE/"first_trace.json").read_text())["trials"]
    d, = {t["match"]["denominator"] for t in trials if t["match"]}
    x, = [x for x in roots(2,N) if x%P==283]
    s1,s2,s3 = data["point_sums"]
    report = {"sha256":data["sha256"],"root":x%P,"training":list(TRAINS)}
    def weighted(v):
        hits = [rational(v,2,x,P,N,n,d**2)[0] for n in TRAINS]
        assert hits.count(hits[0])==len(hits)
        return hits[0]

    def fixed(v,den):
        hits = [scaled(v,2,x,P,N,n,den) for n in TRAINS]
        assert hits.count(hits[0])==len(hits)
        return hits[0]

    # Infer the scale on S2 before consulting any line sum.
    second = weighted(s2)
    D = isqrt(second["denominator"])
    assert D**2==second["denominator"] and second==fixed(s2,D**2)
    report.update(D=D,S1=fixed(s1,d),S2=second)
    print("Point-derived D/d",D//d,flush=True)
    lines = []
    for u,v,z,_ in data["lines"]:
        hit = weighted(z)
        assert hit==fixed(z,D**2)
        if hit:
            lines.append(dict(slopes=[u,v],match=hit))
    report["line_squares"] = lines
    print("Line-square matches",[r["slopes"] for r in lines],flush=True)
    # This is just nearest plane at a prescribed scale. A miss for cubics
    # has no exclusion meaning at 213 digits.
    report["point_cube"] = fixed(s3,D**3)
    report["line_cubes"] = [dict(slopes=[u,v],match=hit)
                            for u,v,_,z in data["lines"] if (hit:=fixed(z,D**3))]
    print("Cubic matches (point, lines)",bool(report["point_cube"]),len(report["line_cubes"]))
    OUT.mkdir(exist_ok=True)
    save_once(OUT/"lattice.json",report)
    if (OUT/"recognition.json").exists():
        ref = json.loads((OUT/"recognition.json").read_text())
        assert all(ref[k]==report[k] for k in ("sha256","root","training","S1","S2","D","line_squares"))
        raw = json.loads((OUT/"offsets.json").read_text())["values"]
        for mult in (2,4,16,1):
            for r in ref["multiplier_"+str(mult)]:
                v = sum(raw[j] for j in r["offsets"])%MOD
                assert fixed(v,D**2)==r["match"]
        order = json.loads((OUT/"order17.json").read_text())
        check = [dict(slopes=[u,v],match=hit) for u,v,z in order["lines"]
                 if (hit:=fixed(z,D**2))]
        assert check==ref["order17"]
        print("Sage agrees with the bounded reconstruction.")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    main()
