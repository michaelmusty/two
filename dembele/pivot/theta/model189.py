"""Check entrywise reduction of the D187 and D189 input models on Chatelet."""
from hashlib import sha256
from itertools import zip_longest
import json
from pathlib import Path
import re


def compare(lo,hi):
    mod = 673**213
    fields = {}
    field = None
    for j,(line,upper) in enumerate(zip_longest(lo,hi),1):
        assert line is not None and upper is not None,j
        if line.startswith("ly_"):
            # The digits in the name ly_G44 are not a matrix entry.
            name,line = line.split(":=",1)
            other,upper = upper.split(":=",1)
            assert name==other,j
            field = name.strip()
            assert field not in fields
            fields[field] = 0
        assert field is not None
        # Compare the syntax too, so changing a row boundary cannot go unnoticed.
        assert re.sub(rb"[0-9]+",b"0",line.encode())==re.sub(rb"[0-9]+",b"0",upper.encode()),j
        left = re.findall(r"[0-9]+",line)
        right = re.findall(r"[0-9]+",upper)
        assert len(left)==len(right),j
        if field=="ly_N":
            assert left==["213"] and right==["852"]
        elif field in ("ly_G44","ly_Lfib","ly_Laur"):
            assert all(int(a)==int(b)%mod for a,b in zip(left,right)),(field,j)
        else:
            assert left==right,(field,j)
        fields[field] += len(left)
    assert set(fields)==set("ly_p ly_N ly_good ly_fibs ly_G44 ly_Lfib ly_Laur ly_LaurHdr".split())
    return fields


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    files = [Path(f"../prec_{n}/ly_in.m") for n in (213,852)]
    digests = []
    for path in files:
        with path.open("rb") as f:
            digests.append(sha256(f.read()).hexdigest())
    with files[0].open() as lo,files[1].open() as hi:
        counts = compare(lo,hi)
    print(json.dumps(dict(sha256=digests,counts=counts)))
