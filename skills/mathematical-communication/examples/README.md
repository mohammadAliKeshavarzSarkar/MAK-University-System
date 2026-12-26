# Example 01 — Mathematical rendering and numeric regression

This small synthetic specimen addresses common failures in academic slides: improvised fractions, misplaced indices, missing summation limits and inconsistent numerical examples. It contains no private lecture content or measured GPU performance.

Run from this directory:

    python equation_demo.py

Only the Python standard library is required for the numerical check. It compares blockwise stable Softmax with direct stable normalization for scores [1, 2, 3, 4]. Expected global maximum 4, exponential sum approximately 1.5530017928 and probabilities approximately [0.03205860, 0.08714432, 0.23688282, 0.64391426].

For optional rendering, install Matplotlib in an appropriate environment, then run:

    python equation_demo.py --render ./output

The script creates four SVG/PNG equation pairs and a manifest containing canonical source, numerical results, renderer version and nominal export settings. SVG text is converted to paths for portability; neither artwork format is a native editable Office equation. No generated assets or fonts are committed.

**Local specimen evidence (2026-12-26):** the numerical comparison passed at 1e-12 tolerance. All four PNGs rendered with transparent, padded bounds and were visually inspected against a Paper background; SVG exports were generated. No native Office equation or target PowerPoint compatibility test is claimed for this specimen. Re-run checks on the actual placed slide. MathText supports a subset of LaTeX; choose another engine for unsupported expressions. This is a reproducible example, not a general-purpose theorem checker or automatically enforced CI workflow.
