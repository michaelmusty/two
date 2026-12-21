# Exploring the degree-514 polynomial

Open [ramified-at-2.html](ramified-at-2.html) in a browser. On GitHub,
choose **Download raw file** first. This single file contains the map,
the root diagrams and the searchable bibliography. Only the links to
the original papers and software need an internet connection.

Each download is a snapshot. Download it again to see later revisions.
To preview the source files in `docs/` during development, run this from
the repository root and open [the local preview](http://127.0.0.1:4173/).

```sh
python3 -m http.server 4173 --bind 127.0.0.1 --directory docs
```

**Discovery map** connects choices in the search and the proof. Solid
arrows suggest a reading order and dashed arrows recall an earlier
influence. The arrows do not encode logical dependencies. For example,
the coefficient checks can be made without identifying the curve.
Use the list or the previous and next buttons for a complete tour.

**The result** shows the roots in two blocks of 257. Switch to the
reduction at 31 to see the cycles of lengths 257, 255, 1 and 1.
**Sources** searches authors, titles, contributions and associated
steps. Try `Mascot` and choose **Show steps on map** to highlight the
parts of the search that drew on his work.

## Maintaining the map

The numbers in the reading pane refer to sections of the
[working paper](explicit-field/draft.pdf). These notes give the
underlying project records for the main choices.

| Steps | Project record |
|---|---|
| 1–3 | [Gross, Dembélé and Serre](explicit-field/opening.md) |
| 4 | [Change in verification strategy](../dembele/certificates/methodology-pivot-d158.md) |
| 5–6 | [Choice of level](../dembele/certificates/target-realization.md) and [reconstructing the curve](../dembele/certificates/curve-construction-sources-2026-09-18.md) |
| 7–8 | [Frobenius orders](../dembele/pivot/results/frobenius_order_scan.md) and [lifting](explicit-field/discovery.md#62-why-work-at-673) |
| 9–10 | [Normalized values](../dembele/certificates/weil-y-d186.md) and [genus-16 test](../dembele/certificates/normalized-weil-d186.md) |
| 11–13 | [Scalar action](../dembele/certificates/grouping-d188.md), [quadratic basis](../dembele/certificates/quadratic-d190.md) and [matrix reconstruction](../dembele/certificates/production-d191.md) |
| 14–17 | [Theorem A](explicit-field/opening.md#2-proof-of-theorem-a), [group](explicit-field/group.md) and [local calculation](explicit-field/local.md) |
| 18 | [Scope of the identification with Dembélé’s extension](explicit-field/opening.md#1-introduction) |

Edit [research.js](../docs/research.js) to change the text, sources
or arrows. Keep the step IDs stable so existing links such as
`#map/quadratic` and `#map?find=Serre` keep working. The map and the
bibliography share the same references. The [drawing code](../docs/art.js)
and [interface](../docs/app.js) run directly in the browser.

After editing `docs/`, run `node writeup/check-explorer.cjs --write-preview`
and commit `writeup/ramified-at-2.html` with the source changes.
Run `node writeup/check-explorer.cjs` to check the graph, references,
root counts and agreement between the standalone copy and the site.
No package installation is needed.

## GitHub Pages

The publishing source is the `/docs` directory of `main`. See
[GitHub’s branch publishing instructions](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).
The empty `.nojekyll` file lets Pages serve the static files as written.

The site contains the mathematical account and links to public works.
The draft PDF, coefficient files, computation logs and proof archive
are outside the site. Review the contents of `docs/` before enabling
public access. A personal repository can be private while its Pages
site is public. Private-source Pages availability depends on the
[GitHub plan](https://docs.github.com/en/pages/getting-started-with-github-pages/about-github-pages).
