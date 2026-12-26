# Mathematical quality standard — MAK / MATH

**Status:** Required baseline for mathematical content in MAK academic workflows, subject to explicit assignment and user requirements.  
**Scope:** Presentations, reports, PDFs, notebooks, learning notes, diagrams, scientific charts and web-based teaching material.

This standard separates mathematical meaning, mathematical typography and actual delivered rendering. A correct-looking expression is not evidence that the mathematics is correct.

## 1. Semantic integrity

- Reopen the authoritative source when a task is source-bound. Record page/section and distinguish original notation, intentional adaptations and supplementary derivations.
- Define variables, domains, units, assumptions, dimensions and index ranges where needed. Keep symbols consistent across equations, diagrams, charts and notes; explicitly explain any change of convention.
- Check operations, signs, parentheses, transpose/inverse, powers, roots, fractions, sums, products, limits, derivative notation and equality versus approximation. Verify matrix/vector shapes and broadcasting; do not silently repair a source discrepancy.
- Independently recompute displayed examples, totals, percentages, rounding and benchmark-derived ratios. Mark illustrative data as illustrative. State complexity regimes and fixed dimensions.
- A symbolic or numerical test supports only the conditions it actually checks; it is not a general proof.

## 2. Typesetting integrity

- Keep structured mathematical source (normally LaTeX) for complex displayed expressions. Use a mathematical rendering engine; do not substitute improvised Unicode superscripts, text-box fractions, slash chains or ambiguous grouping when a proper displayed equation is needed.
- Use properly positioned indices, superscripts, radicals, fraction bars, limits and scalable delimiters. Use upright named functions and differential notation where appropriate, and consistent variable typography. Preserve meaning, not merely appearance.
- Simple unambiguous inline labels such as a single variable, a short dimension or a unit may remain native text; verify their glyphs and placement.
- Inter remains the MAK text typeface; a dedicated math face is appropriate for expressions. Do not change brand tokens or redistribute font files.
- Choose an editable native equation when required and verified; otherwise use a tested vector graphic, or a padded transparent high-resolution raster graphic. Keep source separately and disclose non-editability. Never promise untested native compatibility.

## 3. Delivery gate

- Follow [MAK / MATH production workflow](../skills/mathematical-communication/SKILL.md), [typesetting guidance](../skills/mathematical-communication/TYPESETTING.md) and [validation checklist](../skills/mathematical-communication/VALIDATION.md).
- Inspect every mathematical expression in the actual final render, not only its source or editor preview. Check for missing glyphs, substitutions, clipping, collisions, illegible scaling, incorrect directionality and mismatches with the canonical expression.
- For projected slides use the existing FRAME projection targets (key display math around 26 pt or larger when practical). Split dense material before shrinking essential equations. Nominal source size does not establish placed size.
- Do not deliver known material mathematical errors as finished work. Correct and re-render; if a check cannot be done, disclose it and identify the remaining verification. A draft can be supplied with explicit unresolved status.

No rule or renderer guarantees mathematical correctness. These controls are required when the repository guidance is actually loaded. Do not claim universal enforcement by an external assistant or environment.
