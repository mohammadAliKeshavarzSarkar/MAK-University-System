# Mathematical release gate

Use this checklist for artifacts containing mathematics. For a deck, apply it per math-bearing slide and inspect the final assembled deck. Do not mark checks complete without evidence.

| Check | Evidence |
| --- | --- |
| Source and scope | Relevant source inspected; adaptations, assumptions and supplementary examples identified |
| Semantics | Signs, operators, domains, units, dimensions, indices and mathematical relationships checked |
| Consistency | Same meaning and notation across equations, labels, charts, derivations and speaker notes |
| Numerical verification | Independent recalculation of examples, rounded values, totals and ratios; synthetic vs empirical distinguished |
| Typesetting | Canonical structured expressions preserved; fractions, radicals, indices, limits and delimiters unambiguous |
| Asset integrity | Chosen font/glyphs supported, no unintended opaque background, artwork padded, aspect ratio preserved |
| Final render | Every expression visually compared against source; no clipping, collisions, substitutions or unreadable math |
| Editability / compatibility | Native equation status and actual target application tested when promised; artwork and untested environments disclosed |
| Release | Final files open, unresolved checks explicitly recorded, no known material mathematical defect labeled complete |

Record the artifact/version, slide/page or equation IDs, source, renderer/environment, checks performed, corrections and unresolved limits. For a small task, a short QA note suffices; do not create paperwork merely for its own sake.

## Automated checks: scope and limitations

Use deterministic numerical regressions, renderer parse failures, glyph/bounds checks, and shape checks where useful. A parser can accept a false equation; a numerical example is not a proof; bounds tests do not establish classroom readability. Automated checks supplement, rather than replace, source verification and visual inspection.

The [specimen](examples/README.md) checks one synthetic Online Softmax example and produces four typeset assets. It is not an installed CI gate. Before promoting a new native Office or export path, test it with representative expressions in the actual target and retain the evidence.
