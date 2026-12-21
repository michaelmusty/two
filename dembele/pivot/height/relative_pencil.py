"""Check the integer bounds and the trace identity for the D196 matrices."""
from math import prod
from pathlib import Path
from tempfile import TemporaryDirectory, TemporaryFile
import os
import struct
import subprocess
import sys

if not __debug__:
    raise SystemExit("Enable assertions")
if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

n = 257
tri = n*(n+1)//2


def read_pairs(filename, names):
    lines = Path(filename).read_text().splitlines()
    assert len(lines) == len(names)
    arrays = []
    for name, line in zip(names, lines):
        label, values = line.split("=")
        assert label == name and values.startswith("[") and values.endswith("];")
        arrays.append(list(map(int, values[1:-2].split(","))))
    return [list(zip(x, y, strict=True)) for x, y in zip(arrays[::2], arrays[1::2])]


def weight(pair):
    return abs(pair[0])+2*abs(pair[1])


def put(stream, value):
    length = (value.bit_length()+7)//8
    stream.write(struct.pack("<i", -length if value < 0 else length))
    stream.write(abs(value).to_bytes(length, "little"))


f, = read_pairs("fAB.gp", ["A", "B"])
B, C = read_pairs("BC.gp", ["Bx", "By", "Cx", "Cy"])
assert len(f) == n+1 and f[-1] == (1, 0) and len(B) == len(C) == tri
assert B[0] == (n, 0)
assert C[:n] == [B[1]]+B[n:2*n-1]
with open("knap1.gp") as source:
    line = source.readline().strip()
    assert line.startswith("KN=") and line.endswith(";")
    expected = int(line[3:-1])**2 << 9312

# Bound det(B), det(XB-4C), and the latter matrix bordered by B e_1.
b = [weight(x) for x in B[:n]]
rows = [0]*n
rows_B = [0]*n
k = 0
for i in range(n):
    for j in range(i, n):
        w = weight(B[k])
        for h in {i, j}:
            rows_B[h] += w
            rows[h] += w+4*weight(C[k])
        k += 1
D = prod(rows_B)
U = prod(rows)
V = sum(b)*prod(a+c for a, c in zip(rows, b))
bounds = [U+D*max(map(weight, f)), V+n*U, D**2+expected]
count = (max(bounds).bit_length()+59)//60
assert 1 << (60*count) > max(bounds)
print("Bounds in bits for characteristic, trace and norm tests",
      [x.bit_length() for x in bounds], flush=True)
print("Required primes above 2^60", count, flush=True)

with TemporaryDirectory(dir=".") as tmp, TemporaryFile(dir=".") as data:
    exe = Path(tmp).resolve()/"check"
    src = Path(__file__).resolve().with_suffix(".c")
    subprocess.run(["cc", "-O3", "-std=c11", "-fopenmp", "-Wall", "-Wextra",
                    "-I/usr/local/include", "-L/usr/local/lib", "-Wl,-rpath,/usr/local/lib",
                    str(src), "-lflint", "-lgmp", "-o", str(exe)], check=True)
    for values in [f, B, C]:
        for x, y in values:
            put(data, x)
            put(data, y)
    put(data, expected)
    data.seek(0)
    env = dict(os.environ, OMP_NUM_THREADS=os.environ.get("TRACE_THREADS", "4"))
    subprocess.run([str(exe), str(count)], stdin=data, env=env, check=True)
print("Verified characteristic polynomial, trace pairing and norm of det(B)")
