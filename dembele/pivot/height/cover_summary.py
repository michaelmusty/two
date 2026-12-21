"""Check the predicted factors and scale comparison from the small transcripts."""
import json
from math import isqrt, prod
from pathlib import Path
import re

HEIGHT = Path(__file__).resolve().parents[1]/"results/height"
OUT = HEIGHT/"cover"


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))


def away(n):
    assert n > 0
    for p in [2, 3]:
        while n % p == 0:
            n //= p
    return n


def check():
    indices = json.loads((OUT/"indices.json").read_text())
    common, a, c = [int(indices[k], 16) for k in ["common", "A", "C"]]
    assert common.bit_length() == 24716
    assert a % common == c % common == 0
    extra_a, extra_c = away(a//common), away(c//common)
    assert a == common*2**38*3**18*extra_a
    assert c == common*2**62*3**16*extra_c
    assert extra_a == 2459*14423*5620469 and extra_c % 7 == 0
    p = extra_c//7
    assert prime(p) and p == 415368206653591
    print("Cover factors above 3 for A and C", extra_a, extra_c)
    print("Additional prime for C", p)

    ranks = {}
    for filename in ["ranks.txt", "large.txt"]:
        rows = (OUT/filename).read_text().splitlines()
        assert rows[0] == "p A A+K C C+K"
        for row in rows[1:]:
            q, x, xt, y, yt = map(int, row.split())
            assert q not in ranks
            ranks[q] = (x, xt, y, yt)
    assert len(ranks) == 12 and ranks.pop(29) == (87, 117, 87, 117)
    assert all(xt == yt == 119 for _, xt, _, yt in ranks.values())
    assert extra_a == prod(q**(89-x) for q, (x, _, _, _) in ranks.items())
    assert extra_c == prod(q**(89-y) for q, (_, _, y, _) in ranks.items())

    jets = (HEIGHT/"functions17/jets.log").read_text()
    base_a = away(int(re.search(r"k=2 normalized determinant (\d+)/32768", jets)[1]))
    base_c = away(int(re.search(r"2K-Z-3B at P gives (\d+)", jets)[1]))
    assert base_a == 7*701*1783867 and base_c == 7*29*3023*3821
    qa, qc = base_a*extra_a, base_c*extra_c
    print("Working products for A and C", qa, qc)
    print("Predicted AC to AA scale ratio above 3", (qc/qa)**2)
    result = json.loads((HEIGHT/"mixed673/lines.json").read_text())
    assert result["columns"] == ["AA", "CC", "AC"] and result["prime"] == 673
    aa, _, ac = result["fixed_difference"]
    scales = [x % 673 for x in [qa**4, (qa*qc)**2, qc**4]]
    assert scales == [546, 483, 39]
    assert (aa*scales[0] - ac*scales[1]) % 673 == 580
    print("AA, AC and CC scales modulo 673", *scales)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    check()
