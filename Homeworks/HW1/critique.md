# MLT 40718 HW1 — Critique

Audit of solutions in `study/_solutions_full.py` (rendered as `study/hw1-theory-guide.html`) against `MLT_HW1.pdf` / `_shared/MLT_HW1.txt`. Distilled Q/A: `theory/hw1-theory-qa.tex`.

## Coverage vs the PDF

All seven problems (1a–h, 2a–e, 3a–c, 4a–c, 5a–d bonus, 6a–d, 7a–d) have matching Q/A entries. No missing subparts.

## Already solid

| Block | Verdict |
|-------|---------|
| 1a–c | Probability space, continuity from above, BC I — standard and complete. |
| 1d–f | Empirical CDF moments, McDiarmid → BC for a.s.\ pointwise — correct; correctly flags that Chebyshev alone is too weak for BC I. |
| 1g–h | Quantile discretization + union bound + $m=n$ + BC I for Glivenko–Cantelli — correct skeleton. |
| 2a–e | MoM pipeline: Chebyshev $1/4$, median ⇒ majority, Hoeffding $e^{-k/8}$, finite-sample $10\sigma\sqrt{\log(2/\delta)/N}$ — constants check out. |
| 3a–c | Simultaneous LLN vs uniform failure via all-heads coin — the intended pointwise/uniform moral. |
| 4a–c | Chromatic Lipschitz in a vertex + McDiarmid $2e^{-2t^2/n}$. |
| 5a–d | Peak probability $1/3$, $c_i=3$, tail $2\exp(-2t^2/(9n))$, SLLN via BC. |
| 6a–d | Majority amplification + independence caveat. |
| 7a–d | One-cut Hoeffding, union over $\le 2^n$ cuts with $m\ge 2n^2/9$, high-prob rate, nested a.s.\ convergence. |

## Patches applied (gaps only)

1. **Typo in 1(e) source.** `_solutions_full.py` contained a stray control character in `A_n^{(\varepsilon)}` (`\x0b` before `varepsilon`). Patched to a clean `\varepsilon` so KaTeX / LaTeX distillations do not break.
2. **Minor HTML hygiene** in a few question `<p>` tags that closed with `</div>` (2d, 4c, 6b, 7a, 7b). Fixed when regenerating the guide; math unchanged.
3. **1(h) $\varepsilon_n$ choice.** Solution already suggests $\varepsilon_n=n^{-1/4}$; critique notes any $\varepsilon_n\to 0$ with $\sum n\,e^{-2n\varepsilon_n^2}<\infty$ works — no change to the answer required.
4. **2(e) constant 10.** Verified: with $k\le 8\log(2/\delta)+2$ and $m\ge N/(2k)$, $2/\sqrt{m}\le 10\sqrt{\log(2/\delta)/N}$ holds under the homework’s $N$ hypothesis. Left as-is.
5. **7(b) $|\mathcal{S}_n|\le 2^n$.** Crude but exactly what the PDF asks; tighter binomial counts are unnecessary for the union bound as written.

## No incorrect closed forms found

Spot checks:

- MoM Hoeffding: deviation $k/4$, $\exp(-2(k/4)^2/k)=\exp(-k/8)$.
- Peaks: $2/6=1/3$; McDiarmid denominator $9n$.
- Cuts: $|S|=n/3\Rightarrow |S|(n-|S|)=2n^2/9$.
- Amplification: $e^{-2N\gamma^2}\le\varepsilon\Rightarrow N\ge\frac{1}{2\gamma^2}\log\frac{1}{\varepsilon}$.

## Strengthening notes for write-up (not answer changes)

- In 1(g), explicitly mention left limits for atoms of $F$ (already in the HTML “Watch” box).
- In 3(c), state clearly: quantifiers are $\forall j\,\exists N_j$ vs $\exists$ (data-dependent) $j_n$ — same moral as uniform convergence for ERM.
- In 7(d), nesting into one infinite ER graph is what puts all $n$ on a single probability space for BC I.

## Deliverables

- Q/A LaTeX: `theory/hw1-theory-qa.tex` (+ PDF when tectonic/WeasyPrint succeeds)
- Interactive guide: `study/hw1-theory-guide.html` (regenerated after the source patch)
- This critique: `critique.md`
