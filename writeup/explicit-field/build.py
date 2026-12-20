# /// script
# requires-python = ">=3.10"
# dependencies = ["pypandoc-binary==1.17", "typst==0.15.2"]
# ///
"""Render the working paper with uv run --script writeup/explicit-field/build.py."""
from pathlib import Path
import re

import pypandoc
import typst


HERE = Path(__file__).resolve().parent
PARTS = ("opening", "group", "local", "discovery", "verification")
STYLE = r"""
#set document(title: "@TITLE@", date: datetime(year: 2026, month: 12, day: 20))
#let ink = rgb("#1a242b")
#let accent = rgb("#164e60")
#let quiet = rgb("#475f69")
#set text(font: "Libertinus Serif", size: 11.5pt, lang: "en", fill: ink)
#set page(paper: "us-letter",
  margin: (x: 78pt, top: 69pt, bottom: 66pt),
  header: context if counter(page).get().first() > 1 [
    #text(size: 9pt, fill: quiet)[#smallcaps[The degree-514 polynomial] #h(1fr) Ramification at 2]
    #v(-4pt)
    #line(length: 100%, stroke: 0.45pt + rgb("#b5c5c9"))
  ],
  footer: context [
    #text(size: 9pt, fill: quiet)[Working draft · 20 December 2026 #h(1fr) #counter(page).display("1 / 1", both: true)]
  ])
#set par(justify: true, leading: 0.64em, spacing: 1em)
#show link: set text(fill: accent)
#show raw: set text(size: 9.7pt)
#show raw.where(block: true): block.with(fill: rgb("#eff4f5"), inset: 8pt, width: 100%)
#show heading.where(level: 2): set text(size: 15pt, fill: accent)
#show heading.where(level: 3): set text(size: 12pt, fill: ink)
#show heading: set block(above: 1.35em, below: 0.65em)
#show math.equation.where(block: true): set block(above: 0.94em, below: 0.94em)
#set table(stroke: (x: none, y: 0.38pt + rgb("#b5c5c9")),
  fill: (_, row) => if row == 0 { rgb("#ecf3f4") },
  inset: (x: 7pt, y: 4pt))
#show table: set text(size: 10pt)
#show table: set par(justify: false)
#show figure: set block(above: 0.85em, below: 0.85em)
#align(center)[
  #set text(size: 19pt, weight: "bold", fill: accent)
  @BREAK@
]
#v(4pt)
#block(inset: (x: 16pt), above: 7pt, below: 10pt)[
  #set text(size: 11pt)
  *Abstract.* @ABSTRACT@
]
"""


def typeset():
    md = "\n\n".join((HERE / (stem + ".md")).read_text().strip() for stem in PARTS)
    title, md = md.split("\n", 1)
    title = title.removeprefix("# ")
    # Only web references have destinations in a standalone PDF.
    md = re.sub(r"\[([^\]\n]+)\]\((?!https?://)[^()\s]+\.([a-z0-9]+)(?:#[^\s)]*)?\)",
                r"\1", md)
    md = re.sub(r"\\mathbf ([FQPZ])(?![A-Za-z])", r"\\mathbb{\1}", md)
    # Pandoc omits LaTeX equation tags in the Typst writer.
    md = re.sub(r"\\tag\{(\d+)\}", r"\\qquad\\text{(\1)}", md)
    md = md.replace("## Abstract\n", "")
    doc = pypandoc.convert_text(md, to="typst", format="markdown+tex_math_dollars+pipe_tables-smart",
                                extra_args=["--wrap=none"])
    doc = doc.replace(" sect ", " ∩ ").replace("times.circle", "⊗")
    # Keep the row labels of the ramification table on one line.
    doc = re.sub(r"columns: \((?:[\d.]+%,?\s*)+\),",
                 lambda m: "columns: " + str(m[0].count("%")) + ",", doc)
    doc = doc.replace("table.hline(),", "")
    if '#link(".' in doc or any(f'"({j})"' not in doc for j in [1, 2]):
        raise ValueError("Check relative links or equation tags after conversion.")
    abstract, body = doc.split("\n\n", 1)
    # Allow readers to print the replay guide as a single sheet.
    body = body.replace("== 7. Data and verification",
                        "#pagebreak(weak: true)\n#set text(size: 10.7pt)\n"
                        "#set par(leading: 0.58em, spacing: 0.78em)\n"
                        "== 7. Data and verification")
    title_lines = title.replace(" splitting field", " \\\n splitting field")
    return (STYLE.replace("@TITLE@", title).replace("@BREAK@", title_lines)
            .replace("@ABSTRACT@", abstract) + body)


if __name__ == "__main__":
    try:
        pdf, warnings = typst.compile_with_warnings(typeset().encode(), root=str(HERE))
    except typst.TypstError as err:
        raise SystemExit(err.diagnostic) from err
    for warning in warnings:
        print(warning.diagnostic)
    output = HERE / "draft.pdf"
    output.write_bytes(pdf)
    print(output, len(pdf), "bytes")
