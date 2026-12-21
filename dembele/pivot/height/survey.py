"""Screen degree-15 base points on the curve and its cubic cover. See survey.md."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess

from cover_index import RING, primes
from cover_screen import HERE, PIVOT

OUT = PIVOT / "results/height/survey"
POINTS = {"A": (1, 1, 0, -2), "C": (2, 1, 3, 1),
          "D": (2, 2, 1, 2), "F": (4, 4, 4, 1), "G": (2, 0, 5, 0),
          "H": (4, 3, 6, 0), "B": (1, 0, 2, -3)}
NAMES = [p+s for p in POINTS for s in ("", "s")]


def source():
    # Reuse the parameter and Newton expansion from script 41 on the good model.
    s = (PIVOT / "41_sqrt_discriminant.m").read_text()
    c = (HERE / "cover_screen.m").read_text()
    return ('''SetQuitOnError(true); SetColumns(0);
p := StringToInteger(GetEnv("P")); assert IsPrime(p);
SetSeed(StringToInteger(GetEnv("SEED")));
TT := StringToInteger(GetEnv("T")); assert TT gt 390;
load "exact_lists.m";
load "ring4.m";
QQ := Rationals(); ZZ := Integers(); k := GF(p); m := 1;
Zq := k; PZ<t> := PolynomialRing(k);
''' + s[s.index("ToQ :="):s.index("Ik := ideal")]
            + s[s.index("// ---- series of the coordinates"):s.index("// ---- monomials on the series")]
            + c[c.index("function Jets"):c.index("K := [u]")]
            + (HERE/"survey_project.m").read_text())


def run(work, src, done, **kw):
    proc = subprocess.run(["magma", "-b"], input=src, text=True,
                          cwd=work, capture_output=True, timeout=1800,
                          env=dict(os.environ, **{k: str(v) for k, v in kw.items()}))
    if proc.returncode or proc.stderr or not proc.stdout or done not in proc.stdout.splitlines()[-1]:
        raise RuntimeError(kw, proc.stdout[-800:], proc.stderr[-300:])
    return proc.stdout.splitlines()


def setup(work, ring, lifts):
    assert sha256(ring.read_bytes()).hexdigest() == RING
    work.mkdir(exist_ok=True, parents=True)
    links = {"raw.m": PIVOT/"exact_lists.m", "ring4.m": ring,
             "exact_lists.m": PIVOT/"results/C_model_good_at_odd_primes.m"}
    for part in [1, 2, 3]:
        for j in [0, 1, 2]:
            name = f"lift-{part}-{j}.txt"
            links[name] = lifts/name
    for name, path in links.items():
        if not (work/name).exists():
            (work/name).symlink_to(path.resolve(strict=True))
        assert (work/name).read_bytes() == path.read_bytes(), name
    ps = primes()
    path = work/"primes.txt"
    if not path.exists():
        path.write_text("\n".join(map(str, ps))+"\n")
    assert list(map(int, path.read_text().split())) == ps
    return ps


def write(path, text):
    if path.exists():
        assert path.read_text() == text, path
    else:
        tmp = path.with_suffix(".tmp")
        tmp.write_text(text)
        tmp.replace(path)


def screen(work):
    lines = run(work, (HERE/"survey_base.m").read_text(), "DONE|BASE")
    text = "".join(row+"\n" for row in lines if row.startswith("BASE|"))
    write(work/"base.txt", text)
    assert text == (OUT/"base.txt").read_text()
    print("Base scan matches.", flush=True)


def samples(work, ps, jobs, length, seed):
    prog = source()
    (work/"rows").mkdir(exist_ok=True)

    def one(p):
        path = work/f"rows/{p}.txt"
        if not path.exists():
            text = ""
            for row in run(work, prog, "DONE|SURVEY", P=p, SEED=seed, T=length):
                if row.startswith("SAMPLE|"):
                    _, name, q, v = row.split("|")
                    assert q == str(p)
                    text += name+" "+" ".join(map(str, json.loads(v)))+"\n"
            write(path, text)
        raw = path.read_bytes()
        rows = [s.split() for s in raw.decode().splitlines()]
        assert [r[0] for r in rows] == NAMES
        assert all(len(r) == 1+89*16 and all(0 <= int(t) < p for t in r[1:]) for r in rows)
        return sha256(raw).hexdigest()

    hashes = []
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        for i, digest in enumerate(pool.map(one, ps), 1):
            hashes.append(digest)
            if i % 40 == 0 or i == len(ps):
                print("Samples", i, "/", len(ps), flush=True)
    return sha256("".join(hashes).encode()).hexdigest()


def recover(work, jobs):
    src = (HERE/"survey_index.m").read_text()

    def one(name):
        log = run(work, src, "DONE|"+name+" ", WHICH=name, COUNT=304)
        assert {s.split(" ")[0] for s in log if s.startswith("MATCH|")} == {
            f"MATCH|{name}|{r}|324" for r in [20, 29, 40]}
        line, = (s for s in log if s.startswith("INDEX|"+name+"|"))
        print("Reconstructed", name, flush=True)
        return hex(int(line.split("|")[2], 16))

    with ThreadPoolExecutor(max_workers=jobs) as pool:
        return dict(zip(NAMES, pool.map(one, NAMES)))


def spot(work, ps):
    prog = source()
    for i in [0, 303, 304, 323]:
        p = ps[i]
        rows = run(work, prog, "DONE|SURVEY", P=p, SEED=216, T=741)
        text = ""
        for line in rows:
            if line.startswith("SAMPLE|"):
                _, name, q, v = line.split("|")
                assert q == str(p)
                text += name+" "+" ".join(map(str, json.loads(v)))+"\n"
        assert text == (work/f"rows/{p}.txt").read_text()
        print("Longer check passed at", p, flush=True)


def base_scores(transcript):
    # Require the entire box of tested divisors, including the C control.
    scores = {}
    for line in transcript.splitlines():
        label, *values = line.split("|")
        assert label == "BASE"
        d, a, b, e, j, v = map(int, values)
        assert 30*d-17*a-9*b-18*e-j == 15
        assert v > 0 and v % 2 and v % 3 and (d, a, b, e, j) not in scores
        scores[d, a, b, e, j] = v
    assert set(scores) == {(d, a, b, e, 30*d-15-17*a-9*b-18*e)
                           for d in (2, 3, 4) for a in range(5) for b in range(9)
                           for e in range(2) if 0 <= 30*d-15-17*a-9*b-18*e <= 24}
    assert len(scores) == 57
    out = {"A": 7*701*1783867, "B": 42649*171805409}
    out.update({k: scores[d, a, b, 0, j] for k, (d, a, b, j) in POINTS.items() if d > 1})
    assert out["C"] == 7*29*3023*3821
    assert {k for k, v in scores.items() if v.bit_length() <= 80} == {
        (d, a, b, 0, j) for d, a, b, j in POINTS.values() if d > 1}
    return out


def summary(result):
    old = json.loads((PIVOT/"results/height/cover/indices.json").read_text())
    common = int(old["common"], 16)
    base = base_scores((OUT/"base.txt").read_text())
    assert set(result["indices"]) == set(NAMES)
    out = {}
    for name in NAMES:
        z = result["indices"][name]
        if name in ["A", "C"]:
            assert z == old[name]
        q, rem = divmod(int(z, 16), common)
        assert q and not rem
        factors = []
        for p in (2, 3):
            e = 0
            while q % p == 0:
                q //= p
                e += 1
            factors.append(e)
        v = base[name[0]]
        out[name] = (v*q, v, q, *factors)
    print("point base cover product bits v2 v3")
    for k in sorted(out, key=out.get):
        x, v, q, a, b = out[k]
        print(k, v, q, x, x.bit_length(), a, b)
    return out


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", type=Path, help="dedicated restart directory")
    ap.add_argument("--ring", type=Path, help="degree-four integral ring of script 37")
    ap.add_argument("--lifts", type=Path, help="completed cover_index.py directory")
    ap.add_argument("--jobs", type=int, default=8, choices=range(1, 17))
    args = ap.parse_args()
    saved = json.loads((OUT/"indices.json").read_text())
    if args.work:
        if not args.ring or not args.lifts:
            ap.error("a replay requires --ring and --lifts")
        work = args.work.resolve()
        ps = setup(work, args.ring, args.lifts)
        screen(work)
        digest = samples(work, ps, args.jobs, 405, 74)
        assert digest == saved["samples_sha256"]
        spot(work, ps)
        result = dict(samples_sha256=digest, indices=recover(work, args.jobs))
        write(work/"indices.json", json.dumps(result, indent=2)+"\n")
        assert result == saved
    summary(saved)
