#!/usr/bin/env python3
"""Deep-teaching rewrite: 08-glivenko (research pack → DEEP_TEACHING.md)."""
from __future__ import annotations

from _walkthrough_helpers import (
    box,
    dump_module,
    slide,
    R_NAJAFI,
    R_HW1,
    R_MIT_GC,
    R_CONC,
)

R_SHAIKH = {
    "id": "shaikh-gc",
    "label": "Shaikh GC notes",
    "url": "http://home.uchicago.edu/~amshaikh/webfiles/glivenko-cantelli.pdf",
}
R_BARTLETT = {
    "id": "bartlett-gc-notes",
    "label": "Bartlett Stat210b L9",
    "url": "https://www.stat.berkeley.edu/~bartlett/courses/2013spring-stat210b/notes/9notes.pdf",
}
R_BLM = {
    "id": "boucheron-concentration",
    "label": "Boucheron–Lugosi–Massart",
    "url": "https://academic.oup.com/book/26549/chapter/195079051",
}


def build() -> None:
    slides = []

    slides.append(
        slide(
            "ask-gc",
            "What is Glivenko–Cantelli asking?",
            f"""
{box("think", "What is this asking?",
     '''The empirical distribution puts mass $1/n$ at each sample point.
Its CDF $\\widehat{{F}}_n$ is a random step function. Pointwise, at one fixed $t$, the LLN says $\\widehat{{F}}_n(t)\\to F(t)$.
<strong>Glivenko–Cantelli (GC)</strong> upgrades this to <em>uniform</em> convergence:
$\\sup_{{t\\in\\mathbb{{R}}}} |\\widehat{{F}}_n(t)-F(t)|\\to 0$ almost surely.''')}
{box("prereq", "Two-hop map",
     '''<strong>Hop 0:</strong> empirical CDF; GC uniform a.s. convergence; bracketing / monotone-grid proof architecture.<br/>
<strong>Hop 1:</strong> $F_n(t)=n^{{-1}}\\sum \\mathbf{{1}}_{{\\{{X_i\\le t\\}}}}$; pointwise SLLN / McDiarmid+BC; $\\sup_t |F_n-F|\\to 0$ a.s.<br/>
<strong>Hop 2:</strong> indicators &amp; Bernoulli variance; monotonicity of CDFs; finite $\\varepsilon$-net / bracketing of $\\mathbb{{R}}$.
You need monotonicity because a plain union over all $t\\in\\mathbb{{R}}$ is illegal — the grid approximates the sup.''')}
{box("def", "Glossary preview",
     '''A <dfn>CDF</dfn> $F(t)=\\mathbb{{P}}(X\\le t)$ is nondecreasing and right-continuous (cadlag).
The <dfn>empirical CDF</dfn> replaces $\\mathbb{{P}}$ by the empirical measure.''')}
{box("example", "Warm-up picture",
     '''With $n=20$ uniforms on $[0,1]$, the step function $\\widehat{{F}}_n$ jumps by $0.05$ at each new point. At $t=0.5$ the fraction below $t$ bounces around $0.5$ sample to sample — pointwise noise is visible long before the uniform sup error settles.''')}
""",
            refs=[R_SHAIKH, R_NAJAFI, R_MIT_GC],
        )
    )

    slides.append(
        slide(
            "history-apps-gc",
            "History & applications",
            f"""
{box("think", "Who popularized this?",
     '''Glivenko (1933) and Cantelli (1933) proved uniform convergence of the empirical CDF — a foundational theorem of empirical process theory.
Modern treatments (Shaikh notes; Bartlett Stat210b; Boucheron–Lugosi–Massart on expected suprema) emphasize concentration + approximation (bracketing / symmetrization).''')}
{box("result", "Why MLT cares",
     '''GC is the prototype “infinite class where uniform convergence still holds.”
Threshold classifiers and 1-D distribution estimation lean on it. HW1 Problem 1(d)–(h) walks the course path; MIT 18.657 PS1 Problem 3 is the OCW hard practice.''')}
{box("intuition", "Link to module 07",
     '''ERM needs $\\sup_h |R-R_n|\\to 0$. For $h_t(x)=\\mathbf{{1}}_{{x\\le t}}$, risks relate to CDF values — GC is uniform convergence for that ordered class.''')}
{box("whatif", "Why not stop at one quantile?",
     '''Risk plots often highlight one threshold, but KS tests and sup-norm certificates need the whole curve. GC is the theorem that buys trust in the entire empirical CDF object, not a single binomial count.''')}
""",
            refs=[R_SHAIKH, R_BARTLETT, R_BLM, R_HW1],
        )
    )

    slides.append(
        slide(
            "hop2-indicators",
            "Hop 2: indicators & Bernoulli variance",
            f"""
{box("def", "Glossary: Bernoulli / indicator mean-variance",
     '''For $I=\\mathbf{{1}}_{{\\{{X\\le t\\}}}}$, we have $\\mathbb{{E}}I=F(t)$ and $\\mathrm{{Var}}(I)=F(t)(1-F(t))\\le 1/4$.''')}
{box("example", "Warm-up",
     '''If $F(t)=0.3$, then $I$ is Bernoulli(0.3): mean 0.3, variance $0.3\\cdot 0.7=0.21$.
The empirical CDF at that $t$ is the average of $n$ i.i.d. copies — variance $0.21/n$.''')}
{box("intuition", "Why this hop",
     '''Pointwise concentration of $\\widehat{{F}}_n(t)$ is just Hoeffding/Chebyshev on bounded i.i.d. averages. The hard part is the <em>sup over $t$</em>.''')}
{box("whatif", "$F(t)\\in\\{{0,1\\}}$?",
     '''Variance vanishes at the extremes — concentration is even easier there; the interesting region is mid-quantiles.''')}
{box("intuition", "Why variance maxes at one quarter",
     '''The quadratic F(1-F) on the unit interval peaks at F equals one half. That is why textbooks casually say “variance at most one quarter” when they feed Hoeffding or Chebyshev without tracking the unknown F(t).
For empirical CDF work I keep both pictures: Chebyshev cares about that peak variance, while Hoeffding only needs the [0,1] bound and never mentions F at all. Either way, mid-quantiles are where the noise is largest; the far tails of F are almost deterministic indicators.''')}
{box("example", "Two thresholds side by side",
     '''Pick t with F(t)=0.1 and t' with F(t')=0.5, same n. The Bernoulli at t' has variance 0.25 versus 0.09 at t, so the empirical CDF wiggles more in the middle of the distribution.
Uniform statements must cover the worst t, which is why constants often look like they came from the F=1/2 case even if your favorite threshold sits in a tail.''')}
""",
            refs=[R_CONC, R_MIT_GC],
        )
    )

    slides.append(
        slide(
            "hop2-mono-bracket",
            "Hop 2: monotonicity & bracketing / ε-net",
            f"""
{box("def", "Glossary: bracketing",
     '''A <strong>bracket</strong> for a function class is a pair of functions $\\ell \\le u$ such that every class member sits between them; the bracket size is a norm of $u-\\ell$.
For CDFs on $\\mathbb{{R}}$, monotonicity lets a finite grid of $t$-values control the supremum.''')}
{box("think", "Architecture",
     '''Pick a fine grid $t_1&lt;\\dots&lt;t_m$ so that $F$ (and $\\widehat{{F}}_n$) cannot oscillate much between grid points because both are nondecreasing.
Control deviations on the finite grid by union bound + Hoeffding; transfer to all $t$ by sandwiching.''')}
{box("example", "Tiny picture",
     '''If $F$ increases by at most $\\varepsilon$ between consecutive grid points, and the grid deviations are $\\le\\varepsilon$, the uniform error is $O(\\varepsilon)$.
Choosing $m\\asymp 1/\\varepsilon$ (or $m\\asymp n$ in some writeups) is the bookkeeping MIT PS1 asks you to manage.''')}
<svg viewBox="0 0 420 160" width="100%" height="160" role="img" aria-label="Bracketing grid on CDF">
  <path d="M40,130 L100,100 L180,70 L260,45 L360,30" fill="none" stroke="#888" stroke-width="2"/>
  <line x1="100" y1="20" x2="100" y2="140" stroke="#1a3a5c" stroke-dasharray="4"/>
  <line x1="180" y1="20" x2="180" y2="140" stroke="#1a3a5c" stroke-dasharray="4"/>
  <line x1="260" y1="20" x2="260" y2="140" stroke="#1a3a5c" stroke-dasharray="4"/>
  <text x="90" y="155" font-size="11">t1</text>
  <text x="170" y="155" font-size="11">t2</text>
  <text x="250" y="155" font-size="11">t3</text>
  <text x="300" y="60" font-size="11" fill="#888">F</text>
</svg>
{box("whatif", "No monotonicity?",
     '''Arbitrary function classes need covering numbers / chaining (BLM Ch. on expected suprema). GC for CDFs is the friendly special case.''')}
""",
            refs=[R_SHAIKH, R_BLM, R_MIT_GC],
        )
    )

    slides.append(
        slide(
            "hop1-ecdf-def",
            "Hop 1: empirical CDF definition",
            f"""
{box("def", "Glossary: empirical CDF",
     '''$\\widehat{{F}}_n(t)=\\frac{{1}}{{n}}\\sum_{{i=1}}^n \\mathbf{{1}}_{{\\{{X_i\\le t\\}}}}$.
It is a right-continuous step function with jumps of size $1/n$ at the sample points (ties share mass).''')}
{box("example", "n=5 samples",
     '''Data $0.1,0.4,0.4,0.7,0.9$. Then $\\widehat{{F}}_n(0.4)=3/5$ (three points $\\le 0.4$), $\\widehat{{F}}_n(0.39)=1/5$, $\\widehat{{F}}_n(1)=1$.''')}
<figure class="viz">
<canvas class="plot" data-plot="ecdf" width="640" height="260"></canvas>
<figcaption>True CDF (smooth-ish) vs empirical step function $\\widehat{{F}}_n$.</figcaption>
</figure>
{box("intuition", "Mean and variance (MIT 3.1)",
     '''$\\mathbb{{E}}\\widehat{{F}}_n(t)=F(t)$, $\\mathrm{{Var}}(\\widehat{{F}}_n(t))=F(t)(1-F(t))/n$. Unbiased for each $t$.''')}
{box("think", "Orient: what $\\widehat{{F}}_n$ is counting",
     '''Fix a threshold $t$ and ask how many of my $n$ i.i.d. draws fell at or below it. The empirical CDF is that fraction, written as an average of indicators.
Glivenko–Cantelli later asks whether one curve can track $F$ uniformly in $t$; this slide is only the honest pointwise definition.''')}
{box("step", "Why $\\mathbf{{1}}_{{\\{{X_i\\le t\\}}}}$?",
     '''At each fixed $t$, each term is Bernoulli with mean $F(t)$. Linearity of expectation (module 04) gives unbiasedness immediately.
The jump size $1/n$ is not a modeling choice — it is the only way $n$ equal weights on the sample sum to one.''')}
{box("example", "Uniform(0,1) at $t=0.5$",
     '''If $F(0.5)=0.5$ and $n=100$, then $\\mathbb{{E}}\\widehat{{F}}_n(0.5)=0.5$ and $\\mathrm{{Var}}(\\widehat{{F}}_n(0.5))=1/(4n)=0.0025$.
Roughly speaking the empirical fraction at the median is about $\\pm 0.05$ wide on the probability scale, not magically exact.''')}
{box("whatif", "Many ties exactly at $t$?",
     '''Ties only merge jumps on the step function; they do not break unbiasedness. Each sample still contributes $0$ or $1$ to the indicator at that $t$.
The plot canvas lets me see jumps pile up; the algebra at a fixed $t$ still sees i.i.d. Bernoullis.''')}
{box("corner", "Only one $t$ vs the whole real line",
     '''Pointwise control at one threshold is the SLLN story on the next hop. Demanding accuracy for every $t$ at once is what forces grid plus monotonicity bookkeeping toward GC.''')}
""",
            refs=[R_MIT_GC, R_NAJAFI, R_SHAIKH],
        )
    )

    slides.append(
        slide(
            "hop1-pointwise",
            "Hop 1: pointwise convergence (SLLN / BC)",
            f"""
{box("think", "Orient",
     '''Fix $t$. Then $\\widehat{{F}}_n(t)$ is an average of i.i.d. bounded r.v.s → SLLN ⇒ $\\widehat{{F}}_n(t)\\to F(t)$ a.s.
MIT PS1 asks you to conclude a.s. convergence via Borel–Cantelli from summable tails.''')}
{box("step", "BC route sketch",
     '''Hoeffding: $\\mathbb{{P}}(|\\widehat{{F}}_n(t)-F(t)|\\ge\\varepsilon)\\le 2e^{{-2n\\varepsilon^2}}$.
Sum over $n$: $\\sum_n e^{{-2n\\varepsilon^2}}&lt;\\infty$. Borel–Cantelli ⇒ only finitely many deviations a.s., hence convergence.
<em>Why BC applies:</em> even without independence of the events across $n$, the first BC lemma only needs summability for “finitely often a.s.”''')}
{box("whatif", "Uncountably many $t$?",
     '''You cannot apply BC simultaneously for every real $t$ without a countable dense set + monotonicity transfer — that is the jump from pointwise to GC.''')}
{box("example", "Numeric tail check",
     '''At $\\varepsilon=0.05$ and $t=0.3$, Hoeffding gives $\\mathbb{{P}}(|\\widehat{{F}}_n(t)-0.3|\\ge 0.05)\\le 2e^{{-2n(0.05)^2}}$.
Summing from $n=1$ yields a convergent series, so BC I promises only finitely many violations at that fixed threshold — exactly the input the grid upgrade wants.''')}
{box("corner", "WLLN without BC?",
     '''Convergence in probability at one $t$ is weaker and easier. Turning pointwise a.s. into uniform a.s. is where monotonicity and countable grids earn their keep on the next hops.''')}
""",
            refs=[R_MIT_GC, R_SHAIKH, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "hop0-gc-statement",
            "Hop 0: Glivenko–Cantelli theorem",
            f"""
{box("result", "Statement",
     '''If $X_1,X_2,\\dots$ are i.i.d. with CDF $F$, then
$\\sup_{{t\\in\\mathbb{{R}}}} |\\widehat{{F}}_n(t)-F(t)| \\xrightarrow[{{n\\to\\infty}}]{{\\mathrm{{a.s.}}}} 0$.''')}
{box("step", "Proof architecture (Shaikh / classical)",
     '''<ol>
<li>Reduce to a countable grid (e.g. continuity points / rationals) using monotonicity.</li>
<li>Pointwise a.s. convergence on the grid.</li>
<li>Control oscillation between grid points uniformly in $n$ large, again by monotonicity of both $F$ and $\\widehat{{F}}_n$.</li>
</ol>
Alternative modern path (Bartlett): concentration of the empirical process + symmetrization + finite restrictions / Rademacher averages.''')}
{box("intuition", "Why a.s. matters",
     '''“In probability” uniform convergence is weaker; GC’s classical statement is the almost-sure uniform law — strong enough for pathwise statistical procedures.''')}
{box("example", "Read the sup as a game",
     '''Pick the worst $t$ after seeing the sample — the adversary searches along the real line. GC says that worst gap still vanishes as $n$ grows, which is stronger than fixing $t$ before drawing data.''')}
{box("whatif", "Discontinuous $F$?",
     '''Jumps only create more grid points that matter; monotonicity still sandwiches values between neighbors. Continuity is convenience, not the logical engine of the classical proof.''')}
""",
            refs=[R_SHAIKH, R_BARTLETT, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "high-prob-rate",
            "High-probability uniform rate",
            f"""
{box("think", "Finite-$n$ quantitative GC",
     '''MIT PS1 Problem 3.2: show for $n\\ge 2$,
$\\sup_t |\\widehat{{F}}_n(t)-F(t)| \\le C\\sqrt{{\\log(n/\\delta)/n}}$ with probability $\\ge 1-\\delta$.''')}
{box("step", "How the $\\log n$ appears",
     '''Take a grid of size $m\\asymp n$ (or $1/\\varepsilon$). Union bound contributes $\\log m \\asymp \\log n$.
Hoeffding on each grid point contributes $e^{{-2n\\varepsilon^2}}$. Choose $\\varepsilon\\asymp\\sqrt{{\\log(n/\\delta)/n}}$ so the union is $\\le\\delta$.
Monotone bracketing upgrades grid → supremum with a constant factor $C$.''')}
{box("example", "Numbers",
     '''$n=1000$, $\\delta=0.01$: $\\sqrt{{\\log(1000/0.01)/1000}}=\\sqrt{{\\log(10^5)/1000}}\\approx\\sqrt{{11.5/1000}}\\approx 0.107$ times $C$.''')}
{box("whatif", "Donsker sharpening?",
     '''The classical Kolmogorov–Smirnov limiting distribution gives $\\sqrt{{n}}\\sup|\\widehat{{F}}_n-F|$ tight; the MIT bound is a convenient finite-sample inequality, not the sharpest constant.''')}
{box("think", "Orient the finite-$n$ goal",
     '''I am not hunting the sharp constant $C$ yet — I am seeing why a union over many $t$ injects $\\log n$ into the radius and why monotonicity converts a grid bound into a uniform one without re-proving Hoeffding at every real threshold.''')}
{box("corner", "Grid too coarse?",
     '''If mesh width exceeds $\\varepsilon$, monotone bracketing can overestimate the sup. That is why PS1 bookkeeping insists on coupling grid spacing with the target uniform accuracy, not treating the grid as an afterthought.''')}
""",
            refs=[R_MIT_GC, R_CONC, R_SHAIKH],
        )
    )

    slides.append(
        slide(
            "mcdiarmid-ecdf",
            "McDiarmid view: $c_i=1/n$",
            f"""
{box("think", "Sensitivity of the Kolmogorov statistic",
     '''Let $f(x_1,\\dots,x_n)=\\sup_t |\\widehat{{F}}_n(t)-F(t)|$ (or the empirical process at fixed $t$).
Changing one $x_i$ changes $\\widehat{{F}}_n$ by at most $1/n$ uniformly in $t$. So McDiarmid constants $c_i=1/n$.''')}
{box("step", "Consequence",
     '''$\\mathbb{{P}}(|f-\\mathbb{{E}}f|\\ge t)\\le 2\\exp(-2n t^2)$ because $\\sum c_i^2=n\\cdot (1/n)^2=1/n$.
This concentrates $f$ about its mean; bounding $\\mathbb{{E}}f$ still needs chaining/bracketing (or the grid argument).''')}
{box("intuition", "HW1 bridge",
     '''Course HW1 uses McDiarmid/Hoeffding on $\\widehat{{F}}_n(t)$ with $c_i=1/n$ — same sensitivity.''')}
{box("intuition", "Why sensitivity is exactly one over n",
     '''The empirical measure gives each sample mass 1/n. Flip one point and every indicator 1{{X_i ≤ t}} can change for a whole ray of t, but the average can move by at most that single mass.
So both the pointwise CDF estimator and the Kolmogorov statistic (the supremum over t) are 1/n-Lipschitz in each coordinate. McDiarmid then hands you a sub-Gaussian tail around the mean of that statistic — concentration for free from bounded differences.
What McDiarmid does not hand you is a small mean: E[sup |Fhat-F|] still needs the grid or chaining argument. Students sometimes stop after writing c_i=1/n and think GC is done; that only controls deviations about the mean.''')}
{box("whatif", "Replace two samples at once?",
     '''Bounded-differences still works with a larger Lipschitz constant, but the cleanest statement is one coordinate at a time. If you bootstrap or leave-one-out, the same 1/n scale explains why removing a point barely moves the whole empirical CDF curve.''')}
""",
            refs=[R_CONC, R_HW1, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "playground-ecdf",
            "Playground: simulate empirical CDF error",
            f"""
{box("think", "Orient: watch the Kolmogorov statistic",
     '''The snippet draws n Uniform(0,1) points, builds the empirical CDF, and walks a fine grid to approximate the supremum distance to the true F(t)=t.
That supremum is exactly the Kolmogorov–Smirnov / GC error we bound in the notes. Re-run with n=50, 200, 800 and compare the printed error to the scale sqrt(log n / n) — not because the constant is sharp here, but because you should see the same 1/sqrt(n) decay with a slow log.
If the grid is coarser than the jumps of Fhat you can under-estimate the true continuous supremum; that is why the code uses 500 bins. Try changing the seed or adding a non-uniform law later: GC still applies, but you must plug in the right F when scoring the error.''')}
<pre class="playground">
import random, math

random.seed(0)
n = 200
xs = [random.random() for _ in range(n)]
xs.sort()
# F(t)=t on [0,1]; evaluate sup on a fine grid
grid = [i / 500 for i in range(501)]
sup_err = 0.0
j = 0
for t in grid:
    while j < n and xs[j] <= t:
        j += 1
    fhat = j / n
    sup_err = max(sup_err, abs(fhat - t))
rate = math.sqrt(math.log(n) / n)
print(f"n={{n}}")
print(f"sup approx error ≈ {{sup_err:.4f}}")
print(f"√(log n / n) ≈ {{rate:.4f}} (scale only)")
</pre>
{box("intuition", "What to notice",
     '''Error shrinks like a $\\sqrt{{\\log n / n}}$ scale, not like a fixed constant — GC quantitative content.''')}
""",
            refs=[R_MIT_GC, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "mit-hard-ps1-3",
            "Hard practice: MIT 18.657 PS1 Problem 3",
            f"""
{box("hwq", "Real OCW problem (Rigollet)",
     '''<strong>Problem 3 — Glivenko–Cantelli</strong><br/>
1. Compute mean and variance of $\\widehat{{F}}_n(t)$; conclude $\\widehat{{F}}_n(t)\\to F(t)$ a.s. (hint: Borel–Cantelli).<br/>
2. Show for $n\\ge 2$ that $\\sup_t |\\widehat{{F}}_n-F|\\le C\\sqrt{{\\log(n/\\delta)/n}}$ w.p. $\\ge 1-\\delta$.''')}
{box("hwsol", "Walkthrough sketch",
     '''(1) Mean $F(t)$, variance $F(1-F)/n$. Hoeffding/Chebyshev + $\\sum_n e^{{-cn}}&lt;\\infty$ + BC ⇒ a.s. pointwise convergence.<br/>
(2) Build a grid of spacing $\\approx\\varepsilon$; union-bound Hoeffding; use monotonicity to lift grid control to the supremum; choose $\\varepsilon$ to match the displayed rate. Full PDF: OCW / local <code>mit-18657-ps1.pdf</code>.''')}
{box("further", "Only listed hard problem",
     '''Research pack lists this MIT PS1 Problem 3 for GC — do not invent olympiad fillers.''')}
{box("step", "How I grade my own PS1 draft",
     '''Part (1) must show unbiasedness, variance, a summable tail, and name BC before claiming a.s. convergence at $t$.
Part (2) must exhibit the grid size, the union bound, and the monotonicity sandwich that lifts a finite net to $\\sup_t$. Missing any one of those steps is an incomplete GC answer in this course.''')}
{box("practice", "Self-check before submit",
     '''Swap $\\delta=0.05$ and $n=500$ into the displayed rate and sanity-check that the bound is $<1$. If the inequality direction flips, I probably union-bound in the wrong direction or forgot the factor of two inside Hoeffding.''')}
""",
            refs=[R_MIT_GC, R_SHAIKH, R_CONC],
        )
    )

    slides.append(
        slide(
            "numeric-worked-gc",
            "Worked numerical: mean, var, grid",
            f"""
{box("example", "End-to-end at one $t$",
     '''$F(t)=0.4$, $n=100$. Mean of $\\widehat{{F}}_n(t)$ is $0.4$. Variance $0.4\\cdot 0.6/100=0.0024$, sd $0.049$.
Hoeffding: $\\mathbb{{P}}(|\\widehat{{F}}_n-0.4|\\ge 0.1)\\le 2e^{{-2\\cdot 100\\cdot 0.01}}=2e^{{-2}}\\approx 0.27$.''')}
{box("example", "Grid bookkeeping toy",
     '''Want uniform $\\varepsilon=0.1$. Take $m=20$ grid points. Union bound multiplies by 20: need $2\\cdot 20\\cdot e^{{-2n(0.05)^2}}$ small if bracketing splits the budget 50–50 — the MIT writeup asks for a clean $C$ absorbing these factors.''')}
{box("practice", "Practice",
     '''Verify $\\mathrm{{Var}}(\\mathbf{{1}}_{{X\\le t}})=F(t)(1-F(t))$ from $\\mathbb{{E}}I^2=\\mathbb{{E}}I$ for indicators.''')}
{box("intuition", "Reading the loose 0.27",
     '''At n=100 and epsilon=0.1, Hoeffding’s 2e^{{-2}}≈0.27 is a reminder that “exponential” is not automatically tiny. You need either larger n, a milder epsilon, or a sharper tool before a single-t statement looks useful for practice.
Once you multiply by a grid size m, the union bound gets worse before bracketing constants get absorbed into C. That is why the MIT high-probability GC rate carries a log n: you paid for many grid points up front.''')}
{box("corner", "What if I only care about one quantile?",
     '''Then you do not need GC at all — fix that t and use ordinary Hoeffding or a binomial interval. GC is the price of wanting every t simultaneously, which is what KS tests and threshold-class ERM actually demand.
I keep that contrast taped next to the numeric example so I do not over-apply uniform machinery to a one-point question.''')}
""",
            refs=[R_MIT_GC, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "quiz-further-gc",
            "Micro-quiz & further study",
            f"""
{box("result", "Takeaway",
     '''Empirical CDFs converge uniformly a.s. (GC). Proofs combine pointwise concentration with monotonicity/bracketing so a finite net controls the continuum.
Rates $\\sqrt{{\\log(n/\\delta)/n}}$ are the finite-sample companion.''')}
{box("further", "Further",
     '''Shaikh notes · Bartlett L9 · BLM empirical-process chapters · HW1 GC parts · next: MoM (09) for heavy-tailed means.''')}
{box("practice", "Drill the architecture, not the name",
     '''Cover the takeaway and sketch from memory: (1) pointwise mean and variance of the empirical CDF, (2) why a countable grid plus monotonicity upgrades pointwise a.s. convergence to a uniform statement, (3) where log n enters the finite-sample inequality, (4) why McDiarmid’s c_i equals 1/n for the Kolmogorov statistic.
If you catch yourself writing “by Glivenko–Cantelli” without a grid or monotone sandwich on the page, that answer is incomplete for this course.''')}
{box("intuition", "What I carry into MoM next",
     '''GC taught me that infinite classes can still concentrate uniformly when they have order structure. Median of means (next) leaves function classes and returns to scalar means under weak moments — different failure mode, same theme: vanilla averages need help when assumptions thin out.
Together with the finite-dictionary ERM theorem, that is the Part 1 trilogy of “when does empirical tracking become trustworthy?”''')}
{box("example", "Tiny numeric recall",
     '''For F(t)=1/2 and n=100, Var(Fhat)=1/(4n)=0.0025. A crude Chebyshev at epsilon=0.1 gives at most 0.25 — same ballpark as the Hoeffding number we computed on the worked slide. Exponential tails pull ahead only once n epsilon squared gets large; do not expect miracles at n=100.''')}
""",
            refs=[R_SHAIKH, R_BARTLETT, R_BLM, R_HW1, R_NAJAFI],
            quiz=[
                {
                    "q": "E[F̂_n(t)] equals?",
                    "choices": ["0", "F(t)", "1/n", "Var(F̂_n(t))"],
                    "answer": "F(t)",
                    "why": "Average of i.i.d. indicators with success probability F(t).",
                },
                {
                    "q": "Why does a finite t-grid suffice for uniform CDF control?",
                    "choices": [
                        "CDFs are Gaussian",
                        "Monotonicity / bracketing sandwiches values between grid points",
                        "Union bound works for uncountable sets directly",
                        "Variance is zero",
                    ],
                    "answer": "Monotonicity / bracketing sandwiches values between grid points",
                    "why": "Nondecreasing paths cannot spike between nearby t without paying on the grid.",
                },
                {
                    "q": "McDiarmid constant for changing one sample in F̂_n is?",
                    "choices": ["1", "1/√n", "1/n", "n"],
                    "answer": "1/n",
                    "why": "One point carries mass 1/n in the empirical measure.",
                },
                {
                    "q": "MIT PS1 GC high-prob bound scales like?",
                    "choices": [
                        "√(log(n/δ)/n)",
                        "1/n²",
                        "log n only",
                        "e^{−n}",
                    ],
                    "answer": "√(log(n/δ)/n)",
                    "why": "Grid union introduces log n; Hoeffding invert gives 1/√n.",
                },
            ],
        )
    )

    dump_module(
        mid="08-glivenko",
        title="08 · Empirical CDF & Glivenko–Cantelli",
        order=8,
        slides=slides,
    )
    print(f"wrote 08-glivenko ({len(slides)} slides)")


if __name__ == "__main__":
    build()
