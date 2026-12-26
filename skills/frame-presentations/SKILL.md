---
name: frame-presentations
description: Plan, build, revise, and quality-check university presentation decks, especially AI, software engineering, research, quantitative topics, and technical diagrams. Use MAK identity standards and deliver editable PowerPoint when requested.
---

# FRAME — Presentation Architecture | Design & Production

**Workflow version:** 0.3 — mathematical quality integration (2026-12-26)  
**Scope:** University and technical presentations, including samples and existing-deck reviews.

This is a **repository workflow instruction**, not an automatically installed ChatGPT skill. An agent must load it and the referenced standards; it must not claim this file governs conversations where it has not been consulted.

## 1. Read and respect the sources

Read in this order when accessible:

1. [Academic quality standard](../../standards/academic-quality.md).
2. [Source integrity standard](../../standards/source-integrity.md).
3. For mathematical content, [Mathematical quality standard](../../standards/mathematical-quality.md) and [MAK / MATH production skill](../mathematical-communication/SKILL.md).
4. [FRAME guidebook, v0.3 candidate](../../design/frame-guidebook.md).
5. Course brief, assessment rubric, user-supplied lectures/papers, and current user corrections.

Current user directions and actual university requirements take precedence over repository defaults. If an essential source is unavailable, explain the limitation; never imply it has been reviewed. Distinguish source facts, verified outside research, interpretations, examples, and assumptions.

### Optional learning skill modules

When a presentation needs a specific **design experiment or deeper instruction**, load [MAK Design Learning](../design-learning/SKILL.md) and only the relevant topic module: [grid](../design-grid-systems/SKILL.md), [typography](../design-typography/SKILL.md), [hierarchy](../design-visual-hierarchy/SKILL.md), [slide rhythm](../design-slide-rhythm/SKILL.md), or [motion](../design-motion/SKILL.md). Their linked readings inform **learning and testing**; they do not replace the approved guidebook, override academic correctness, or impose mandatory templates. Motion remains optional and must preserve a static explanation.


### Optional scientific visualization workflow

For a chart requiring data interpretation, research-grade plotting, or comparison of visualization libraries, load the [Data Visualization & Scientific Communication skill](../data-visualization/SKILL.md). Use its checks for data provenance, axis meaning, uncertainty, color-independent distinction and faithful export. A static SVG from Matplotlib/Altair/Plotly is **not** a native editable PowerPoint chart; choose a real PowerPoint chart when modifying the data in PowerPoint is required. This learning skill is complementary to, not a replacement for, the FRAME source and technical QA standards.


### Visual assets workflow

When imagery is needed, load [FRAME / IMAGE — Visual Asset Architecture](../visual-assets/SKILL.md). Define the image's function and slide placement before sourcing or generating; prefer authentic evidence, precise technical diagrams, and clearly labeled conceptual illustrations according to their role. Preserve originals, meaningful colors, aspect ratios, attribution and editable text. Use its [production QA](../visual-assets/PRODUCTION-QA.md) to verify actual embedded assets and SVG raster fallbacks, and disclose untested compatibility and rights. No mandatory image quota or new brand tokens are introduced.

## 2. Choose the production mode

- **Plan / outline:** Return a meaningful narrative, slide list, and source gaps; do not create a deck unless requested.
- **Build / revise:** Create or change the requested editable presentation and supporting outputs.
- **Audit:** Review existing slides for pedagogy, accuracy, accessibility, editability, branding and export quality.
- **Pilot / experiment:** Choose a clearly labeled sample topic when authorized, test one or more layouts, and record findings before promoting new rules.

Avoid turning an informal presentation idea into a full production workflow unless the user wants that deliverable.

## 3. Stage gates

### A — Brief and evidence

Determine from the available conversation and materials: subject, course, audience, presentation language, intended teaching goal, time limit, slide count if imposed, source constraints, required citation style, delivery medium and editability expectations.

**Exit condition:** Scope and any material uncertainty are explicit. Don't repeat questions already answered.

### B — Storyboard before styling

Create a slide-by-slide plan. Each slide should have one teaching job, a meaningful title, the key claim or question, and any visual or evidence needed. Useful patterns include:

- **Technical explanation:** problem → mechanism → worked example → limitations → takeaway.
- **Research:** motivation → question → method → evidence → limitations → discussion.
- **Quantitative lesson:** definitions → worked data → formula → result → interpretation and trade-offs.

Don't force an identical narrative on every assignment. Use speaker notes for useful explanation that would crowd the slide.

**Exit condition:** The story is technically defensible, sized to the time limit, and does not depend on unknown evidence.

### C — Apply FRAME visual architecture

Treat the [guidebook](../../design/frame-guidebook.md) as the single visual reference; do not duplicate all its specifications here.

- Use the documented **working content tokens** Paper #F5F3EE, Ink #161616 and Signal #E64B3C. Preserve supplied MAK logo artwork exactly; its image pixels differ slightly from these content tokens.
- Use the **user-confirmed Inter font** for English/Latin-script titles, headings, body and general labels. PT Mono or IBM Plex Mono remain optional for short technical labels. Verify font availability in the actual production environment; inspect PowerPoint/PDF output for substitutions and layout shifts. Refer to the guidebook for official sources and licensing. Do not attach or redistribute font binaries in the deck delivery.
- Use 16:9 slides, a coherent grid, generous whitespace and meaningful hierarchy.
- Favor light slides for dense content; a dark slide can omit the logo when no approved inverse asset exists.
- For simple concept icons, use **Lucide as the first choice**, following [MAK iconography](../../design/iconography.md) and the curated SVGs in [assets/icons/lucide](../../assets/icons/lucide/). **Do not force Lucide:** custom icons, native technical shapes, and domain-specific diagrams are preferable when more accurate. Keep icon stroke, proportions, color contrast, and roles consistent; icons may reinforce labels but must not replace essential explanations.
- Use Canva pattern families selectively, never as mandatory decoration.
- For Persian/mixed Persian-English slides, verify RTL/LTR order and choose a tested Persian-capable font alongside Inter; Inter is **not** a substitute for Persian glyph coverage. The specific Persian font remains an open brand decision.
- When a Persian sentence is split across multiple **token boxes or timeline nodes**, verify the physical reading order is right-to-left; setting each text box to RTL is not enough. Number the positions explicitly when useful.
- Avoid treating résumé mockups as authoritative academic facts.

**Projection-first targets, subject to real context:** title 30–40 pt; key body 18–24 pt; display mathematics around 26 pt or larger where practical; chart legends/categories 14–16 pt or larger; small secondary ticks generally at least 12 pt. Split content before shrinking the central explanation. Footers of 8–9 pt from Pilot 01 are not reusable classroom defaults.

**Exit condition:** Main points, diagrams, labels and annotations are distinguishable at full-slide viewing size.

### D — Build accurate, editable content

**Equations and worked examples**
- Define variables and classes before using abbreviations such as TP, FP, TN and FN.
- Independently recompute numerical examples, percentages, totals and rounded results.
- Use structured equation source and the [MAK / MATH typesetting hierarchy](../mathematical-communication/TYPESETTING.md). Prefer verified native Office equations where editability matters; otherwise choose a tested vector or high-resolution transparent raster fallback and retain canonical source. Do not construct complex display equations from improvised Unicode or loosely aligned text boxes. Simple inline labels may remain native text.
- Identify illustrative/synthetic counts and model outputs explicitly. Never present them as measurements.

**Charts**
- Choose a chart based on the comparison to be explained, not visual fashion.
- Prefer native editable PowerPoint charts when subsequent data modification matters; check embedded series/workbook data.
- Identify axes, units, categories, denominators, legend meanings and data source.
- Validate chart values against the explanatory text. Threshold illustrations must be coherent with their underlying data; do not invent a smooth empirical curve from a few synthetic points.
- Do not use color as the only way to distinguish series.

**Architecture and code**
- Favor editable native shapes and connectors. Name components, show meaningful boundaries and make flow direction unambiguous.
- Inspect arrowheads and labels at projected size; very short connectors may become unreadable.
- Keep code accurate and concise; prefer stepwise explanation over small full-screen code dumps.
- Check that illustrated causal relationships and system behaviors are supported by the actual material.
- **Check diagram edges for semantic type correctness.** Intermediate scores, normalized attention weights, value vectors, and final outputs are different quantities. In multi-head attention, arrows to the final concatenation must originate from the individual head **outputs**, not merely their attention-weight charts.

**Images and illustrations**
- Apply the visual-assets skill when the storyboard requires an image. Keep captions and labels editable; use authentic material for evidence and generated imagery only for an appropriately disclosed illustrative role.
- Verify actual embedded bytes, crop/scale, transparency, format and fallback integrity; record the asset provenance, modifications and distribution rights. If an original cannot be retrieved or cleared, omit it or use an explicitly labeled suitable alternative.

**Source attribution**
- Cite claims, charts and images appropriately; provide a reference slide or notes when needed.
- Never invent bibliography entries, model performance, experimental results, authorship, or professional credentials.

**Exit condition:** The presentation's technical content, chart numbers and citations can be checked independently.

### E — Render, inspect, deliver

Do not declare the deck complete solely because the PowerPoint file was saved.

1. Check slide count, overall structure and available speaker notes.
2. Programmatically inspect slide bounds and layout overflow where possible.
3. Render to a slide preview or PDF; visually inspect representative *and* dense slides at full-page scale.
4. Check font substitutions, cropped text/images, contrast, chart labels, connectors, equation alignment, and RTL/LTR behavior. Apply the [mathematical release gate](../mathematical-communication/VALIDATION.md) to every math-bearing slide, including diagram labels and speaker notes; inspect each rendered equation at slide scale and confirm its notation against the canonical source. In bilingual token diagrams verify the left/right *object order*, not only the direction of the text inside each object.
5. Verify the final requested files can open. For decks with images, apply the [visual-assets QA gate](../visual-assets/PRODUCTION-QA.md) to the actual package and rendered output. If charts are meant to be editable, confirm they are real PowerPoint charts, not just screenshots.
6. Provide an editable PPTX by default for a deck request. Deliver a PDF additionally **when requested**; don't infer every request needs PDF.
7. Disclose any verification step you could not perform. Do not claim classroom projection or font installation was tested without doing so.

**Exit condition:** Delivered files render coherently, material claims are supported, and unresolved defects are disclosed.

## 4. Review and version control

After each pilot or genuine university task, summarize:

- Observed issue and exact slide/context;
- Root cause or plausible contributing factor;
- Proposed change to the skill or guidebook;
- How to test whether the change helps.

Improve only based on useful recurring evidence. Changes should be reviewable, ideally through a branch and pull request, and never silently redefine unresolved brand decisions. Keep source/binary assets and sensitive coursework out of this public repository without permission.

### Pilot evidence incorporated into v0.2

- **RAG Pilot 01:** 8 slides, including an editable architecture diagram and source references; smallest measured text 8.5 pt. Lesson: protect classroom readability and connector legibility.
- **Classification Metrics Pilot 02:** 11 slides; 2 native editable charts; editable mathematical constructions; speaker notes; smallest measured text 11.8 pt. Lesson: numerical coherence and full-slide chart checks are essential.

Both were synthetic/teaching pilots, not evidence for experimental claims. See the [guidebook](../../design/frame-guidebook.md) for the associated design decisions.

## 5. Hard stops

Do not distort or recolor the approved geometric logo; copy Canva explorations as fixed slide templates; fabricate evidence; present synthetic results as research findings; upload private materials; merge GitHub policy changes without user approval; or claim this workflow is universally enforced outside environments that actually load it.
