"""Synthetic regression specimen for MAK / MATH; not a general math verifier."""
import argparse
import json
import math
from pathlib import Path

EQUATIONS = {
    "score": r"S_{ij}=\frac{Q_i K_j^{\mathsf{T}}}{\sqrt{d_k}}",
    "softmax": r"p_i=\frac{e^{x_i-m}}{\ell}",
    "normalizer": r"\ell=e^{m_1-m}\ell_1+e^{m_2-m}\ell_2",
    "sum": r"\sum_{i=1}^{N}p_i=1",
}


def verify_example():
    blocks = [[1.0, 2.0], [3.0, 4.0]]
    maxima = [max(b) for b in blocks]
    local_sums = [sum(math.exp(x - m) for x in b) for b, m in zip(blocks, maxima)]
    m = max(maxima)
    ell = sum(math.exp(mi - m) * li for mi, li in zip(maxima, local_sums))
    xs = [x for block in blocks for x in block]
    dense = [math.exp(x - m) for x in xs]
    p = [math.exp(x - m) / ell for x in xs]
    if not (math.isclose(ell, sum(dense), rel_tol=1e-12) and
            math.isclose(sum(p), 1.0, abs_tol=1e-12) and
            all(math.isclose(a, b / sum(dense), rel_tol=1e-12) for a, b in zip(p, dense))):
        raise ValueError("Online Softmax regression failed")
    return {"scores": xs, "m": m, "ell": ell, "probabilities": p}


def render(out):
    import matplotlib
    matplotlib.use("Agg")
    from matplotlib import rc_context
    from matplotlib.figure import Figure
    out.mkdir(parents=True, exist_ok=True)
    with rc_context({"mathtext.fontset": "stix", "svg.fonttype": "path", "savefig.transparent": True}):
        for name, expr in EQUATIONS.items():
            fig = Figure(figsize=(1, 1))
            fig.text(0.5, 0.5, "$" + expr + "$", fontsize=28, color="#161616",
                     ha="center", va="center")
            for ext in ("svg", "png"):
                fig.savefig(out / f"{name}.{ext}", dpi=300, transparent=True,
                            bbox_inches="tight", pad_inches=0.08)
    (out / "manifest.json").write_text(json.dumps({
        "equations": EQUATIONS, "illustrative_example": verify_example(),
        "matplotlib_version": matplotlib.__version__, "nominal_font_pt": 28,
        "png_dpi": 300, "math_fontset": "stix",
    }, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--render", type=Path, help="Optional output directory; requires Matplotlib")
    args = parser.parse_args()
    print(json.dumps(verify_example(), indent=2))
    if args.render is not None:
        render(args.render)
