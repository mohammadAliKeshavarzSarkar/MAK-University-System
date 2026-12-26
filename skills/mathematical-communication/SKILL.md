---
name: mathematical-communication
description: Verify, typeset, render and audit mathematical notation, derivations, equations, matrix diagrams and numerical examples across MAK academic deliverables.
---

# MAK / MATH — Mathematical Communication & Production

**Version:** 0.1 — required quality workflow; rendering methods are validated only in their documented environments.

Read [academic quality](../../standards/academic-quality.md), [source integrity](../../standards/source-integrity.md) and [mathematical quality](../../standards/mathematical-quality.md). For production, also use [TYPESETTING.md](TYPESETTING.md) and [VALIDATION.md](VALIDATION.md).

## Workflow

1. **Define:** Identify scope, source, audience, required medium, editability and notation conventions. Open source material when needed.
2. **Verify:** Check formulas, domains, matrix dimensions, indices, units and assumptions; recompute illustrative or empirical derived quantities independently.
3. **Typeset:** Author a canonical expression in structured mathematical source. Use consistent identifiers across diagrams, charts, prose and notes.
4. **Integrate:** Choose native equations, tested vector artwork or padded high-resolution raster according to the actual medium. Preserve source, avoid decorative frames, and make the result readable at the intended scale.
5. **Render:** Export the actual deliverable. For a PPTX, check the placed equation in a rendered slide, not just its standalone asset.
6. **Inspect:** Compare each rendered expression with canonical source, check math semantics and layout separately, and test editability if promised.
7. **Release:** Record passed, failed, untested and not-applicable checks. Correct material failures and rerender before release; disclose blockers.

For a simple explanatory chat answer, apply the semantic and typesetting checks without generating unnecessary files. For an academic artifact, retain reproducible equation sources with the project when practical; do not publish private materials.

## Reusable specimen

[Example 01](examples/README.md) provides a small optional Python/Matplotlib renderer and independent numerical regression check. It demonstrates fractions, indexed expressions, radicals and summations, with a transparent SVG/PNG fallback and source manifest. It is not a general LaTeX renderer or proof engine, and it does not install software or enforce external assistants' behavior.

## Regression and improvements

When an actual deliverable reveals a recurring notation or rendering defect, record its class, correction and test in a reviewable change. Keep tooling lightweight. Expand automated tests only against demonstrated failures; always retain semantic and final-render review.
