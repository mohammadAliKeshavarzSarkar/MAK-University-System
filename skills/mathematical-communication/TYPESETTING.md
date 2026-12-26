# Typesetting and target-format selection

## Preferred rendering hierarchy

| Medium | Preferred route | Fallback / verification |
| --- | --- | --- |
| PowerPoint / Word | Native Office Math when supported and verified in the target application | Tested SVG/vector equation, or transparent PNG at sufficient placed resolution; disclose that an image is not an editable equation |
| PDF / typeset report | LaTeX or another structured math engine | Tested math assets with source and accessible description where applicable |
| Notebook | LaTeX math in Markdown / supported math renderer | Test exported HTML/PDF if part of delivery |
| Web | KaTeX or MathJax as supported by the actual runtime | Verify delimiters, escaping, glyphs and accessibility |
| Scientific plot | MathText or a verified LaTeX backend | Check labels and units at final figure size |

This is a method-selection policy, not a claim that every tool or Office version has been tested. Where native editability is an explicit requirement, do not silently substitute artwork.

## Notation examples

Use canonical structured source, not a plain-text imitation for complex display math.

- Score: `S_{ij}=\frac{Q_iK_j^{\mathsf{T}}}{\sqrt{d_k}}`
- Stable Softmax: `p_i=\frac{e^{x_i-m}}{\ell}`, with `m=\max_j x_j` and `\ell=\sum_{j=1}^{N}e^{x_j-m}`.
- Dimensions: `Q_i\in\mathbb{R}^{B_r\times d_k}`, `K_j\in\mathbb{R}^{B_c\times d_k}`, `S_{ij}\in\mathbb{R}^{B_r\times B_c}`.
- Use `\approx` for rounded results and `=` for exact mathematical identities. Do not hide finite-precision caveats in empirical comparisons.

Avoid indiscriminate Unicode replacement: a compact symbol can be valid in a native inline label. The test is semantic clarity, glyph support and readable placement.

## Asset production

- Choose a dedicated math font compatible with the renderer; STIX is the example's working fontset. Inter remains the text standard. Check actual availability and rendering.
- Keep source expressions, renderer/version, font choice and export settings in a small source file or manifest. Include source with editable project materials when appropriate.
- Preserve aspect ratio. Use Ink as the default foreground, transparent padding around artwork, and verify visible bounds. Do not cover Paper with accidental opaque white rectangles.
- Prefer tested vector artwork for scalable graphics. Raster fallback: target at least 300 effective pixels/inch at the placed size when practical; increase resolution if scaled up. Padding and nominal export DPI are not guarantees of legibility.
- Check mathematical notation, size, alignment, contrast, clipping and reading order in the actual final target. For RTL prose, isolate math as LTR where needed and inspect the rendered order.
- Never pass off generated images or screenshots as reliable mathematical source.
