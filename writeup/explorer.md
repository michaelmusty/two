# Exploring the degree-514 polynomial

[Open the interactive map on GitHub Pages](https://michaelmusty.github.io/two/).
You can share the address of a particular step, such as
[the choice of a genus-64 curve](https://michaelmusty.github.io/two/#map/curve).

**Discovery map** connects choices in the search and the proof. Solid
arrows suggest a reading order and dashed arrows recall an earlier
influence. The arrows do not encode logical dependencies. For example,
the coefficient checks can be made without identifying the curve.
Use the list or the previous and next buttons for a complete tour.

**The result** shows the roots in two blocks of 257. Switch to the
reduction at 31 to see the cycles of lengths 257, 255, 1 and 1.
**Sources** searches authors, titles, contributions and associated
steps. Try `Mascot` and press **Enter** to highlight the
parts of the search that drew on his work.

For offline use, open [ramified-at-2.html](ramified-at-2.html) on GitHub,
choose **Download raw file** and open the downloaded file in a browser.
It contains the map, both root diagrams and the searchable bibliography.
Download it again to see later revisions.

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

The [timing record](timings.md) covers steps 8–13. For
[the choice of function](https://michaelmusty.github.io/two/#map/weil),
the November ratios still failed after 1,318 CPU-hours of point
calculations at 852 digits. For the
[quadratic basis](https://michaelmusty.github.io/two/#map/quadratic),
the 512-digit run took about 103 hours with up to 16 workers.
The 30-minute reconstruction at
[step 13](https://michaelmusty.github.io/two/#map/polynomial)
ends with the degree-257 polynomial and its checks.

For work after step 13, see [the search for a shorter equation](reduction.md).
It pairs the existing step IDs with the corresponding manuscript
sections, sources, checks and unresolved questions. A future branch
about changing generators can start at `#map/polynomial` while
steps 14–17 continue to explain the proof for D193.

Edit [research.js](../docs/research.js) to change the text, sources
or arrows. Keep the step IDs stable so existing links such as
`#map/quadratic` and `#map?find=Serre` keep working. The map and the
bibliography share the same references. The [drawing code](../docs/art.js)
and [interface](../docs/app.js) run directly in the browser.

To preview the source files, run this command from the repository
root and open [the local preview](http://127.0.0.1:4173/).

```sh
python3 -m http.server 4173 --bind 127.0.0.1 --directory docs
```

After editing `docs/`, run `node writeup/check-explorer.cjs --write-preview`
and commit `writeup/ramified-at-2.html` with the source changes.
Run `node writeup/check-explorer.cjs` to check the graph, references,
root counts and agreement between the standalone copy and the site.
The same check verifies that each link in the table of
[revision notes](reduction.md) points to an existing map step and
the manuscript section cited by that step.
No package installation is needed.

## GitHub Pages

GitHub Pages publishes [the live map](https://michaelmusty.github.io/two/)
from [`docs/`](../docs/) on `main`. The empty `.nojekyll` file lets Pages
serve the static files as written. After pushing changes, check the
[deployment status](https://github.com/michaelmusty/two/actions) and
open the live map. The working paper, polynomial and project notes
are linked from the public repository.
