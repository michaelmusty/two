"""Build a single Magma input using the unchanged D174 Newton lift.

Run from dembele/pivot with its exact_lists.m, padic_lib.m and results/
present. Example: python3 theta/build.py > /tmp/weil.m
PREC=8 FIRST=1 LAST=30 VERIFY=1 magma -b /tmp/weil.m
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def replace_once(src, old, new):
    if src.count(old) != 1:
        raise ValueError(f"Unexpected script 25 interface at {old!r}")
    return src.replace(old, new)


def build():
    src = (ROOT / "25_C_lift_points_padic.m").read_text()
    src = src[src.index("SetQuitOnError"):src.index("PrintFile(OUT,")]
    src = replace_once(src, 'PT := 155;', 'PT := 172;')
    src = replace_once(src, 'load "cm_frame_curve_candidate.m";\nload "cm_frame_marks.m";',
                       'load "exact_lists.m";')
    src = replace_once(src, 'c16_in := Read(GetEnv("IN"));',
                       'c16_in := Read("results/c16_N1.m");')
    src = replace_once(src, '+ 1, NEQ) : i in [1..3]', '+ 1, 84) : i in [1..3]')
    src = replace_once(src, 'function LiftRecord(rec)', 'function LiftRecord(rec, Ltop)')
    src = replace_once(src, 'L := Level(N); x :=', 'L := Ltop; x :=')
    src = replace_once(src, 'return co, okp, steps, Cputime(t0), tl;',
                       'assert okp; gg,hh,jj := Series(x,L); return gg,hh,jj,Cputime(t0);')
    return src + (ROOT / "theta" / "50_C_weil.m").read_text()


def build_y(batch, pairing=False, lift=None):
    if lift:
        src = (ROOT / "17_lift_points_padic.m").read_text()
        src = src[:src.index("    // the third section:")]
        src = replace_once(src, "assert ly_N eq N;", "assert ly_N ge N;")
        src += "    return g,gp,h;\nend function;\n"
        return (src + (ROOT / "theta/54_Y_lift.m").read_text()).encode()
    source = (ROOT / "theta/51_Y_weil.m").read_bytes()
    if pairing:
        source = source[:source.index(b'function Weil(')]
        source += (ROOT / "theta/53_Y_pairing.m").read_bytes()
    elif batch:
        source = source[:source.index(b'body := Read(')]
        source += (ROOT / "theta/52_Y_orbits.m").read_bytes()
    return source


if __name__ == "__main__":
    print(build())
