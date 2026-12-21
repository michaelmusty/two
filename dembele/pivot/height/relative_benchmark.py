"""Check recover.gp on z^257 = 1+sqrt(2), theta = s*z, including its inverse map."""
import json
from pathlib import Path

if not __debug__:
    raise SystemExit("Enable assertions")

n = 257
s = 2**31 * 3**24 * (7*701*2459*14423*1783867*5620469)**4
# The translate of X^257-(1+sqrt(2)) by 1+sqrt(2) is Eisenstein
# at both primes above 257. Check its constant term in Z[sqrt(2)].
p, q = 1, 0
for _ in range(n):
    p, q = p+2*q, p+q
p, q = p-1, q-1
assert p % n == q % n == 0
assert (p*p-2*q*q) // n**2 % n == 234
print("Eisenstein constant divided by 257, norm modulo 257: 234")
d = json.loads(Path("proposal1.json").read_bytes())
u, v, c, h = ([int(x) for x in d[k]] for k in ("u", "v", "psi_u", "psi_v"))
assert len(u) == len(v) == n+1 and len(c) == len(h) == n
assert u[1:] == [0]*(n-1)+[1] and v[1:] == [0]*n
# beta^n = sign*(1+sqrt(2)) or sign*(-1+sqrt(2)).
a, b = -u[0], -v[0]
assert abs(a) == abs(b) == 1
sign = b
if a == b:
    assert c == h == [s*n]+[0]*(n-1)
    print("Map verified for beta = sign*z, sign", sign)
else:
    assert c == [0]*(n-2)+[s*n*sign, 0] and h == [0]*n
    print("Map verified for beta = sign/z, sign", sign)
print("Absolute polynomial X^514 %+d*X^257 -1" % (-2*a))
print("Preferred sign gives X^514 - 2*X^257 - 1")
Path("candidate.gp").write_text("".join(
    k+"=["+",".join(map(str, arr))+"];\n" for k, arr in zip("UVCD",(u,v,c,h))))
