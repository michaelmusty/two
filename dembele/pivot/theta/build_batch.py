"""Assemble D187 using the same script 17 and 54 code as the control."""
from build import ROOT, build_y, replace_once


def build_batch():
    src = build_y(False, lift=213).decode()
    batch = (ROOT / "theta/55_Y_batch.m").read_text()
    head = src[:src.index("function Coordinates(")]
    wq = src[src.index("function ToQ("):src.index("function DetQ(")]
    evaluate = src[src.index("function Eval("):src.index("body := Read(VB);")]
    batch = replace_once(batch, "// INSERT_WQ", wq)
    return head + replace_once(batch, "// INSERT_EVAL", evaluate)


if __name__ == "__main__":
    print(build_batch(),end="")
