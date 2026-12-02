#!/usr/bin/env python3
"""Expand modules 06–11 into Student Walkthrough format."""
from _walkthrough_helpers import (
    box,
    dump_module,
    slide,
    R_NAJAFI,
    R_HW1,
    R_CONC,
    R_UML,
    R_MOHRI,
    R_MOM,
    R_MIT_GC,
    R_CHERNOFF_VID,
    R_VERSH,
    R_WAIN,
)


def expand_06():
    slides = [
        slide(
            "ask-conc",
            "What is the concentration ladder asking?",
            f"""
{box("think", "What is this asking?",
     "Given limited information about a random variable or a sum, bound the probability of large deviations. "
     "Each rung of the ladder uses more structure and buys better tails.")}
{box("intuition", "The map",
     "Markov (mean) → Chebyshev (variance) → Chernoff/Hoeffding (bounded independents + MGF) → McDiarmid (Lipschitz of independents).")}
""",
            refs=[R_CONC, R_NAJAFI],
        ),
        slide(
            "warmup-markov",
            "Warm-up — Markov on a nonnegative score",
            f"""
{box("example", "Warm-up",
     r"""Let $X\ge 0$ with $\mathbb{E}X=2$. Then $\mathbb{P}(X\ge 10)\le 2/10=0.2$.
Only the mean was used — no variance, no bounds, no independence.""")}
{box("intuition", "Why Markov is weak but legal",
     "It is the seed of everything: apply it to $(X-\\mathbb{{E}}X)^2$ to get Chebyshev, or to $e^{{sX}}$ to get Chernoff.")}
""",
            refs=[R_CONC, R_NAJAFI],
        ),
        slide(
            "markov-chebyshev",
            "Markov → Chebyshev",
            f"""
<p>Markov: $X\\ge 0\\Rightarrow\\mathbb{{P}}(X\\ge t)\\le\\mathbb{{E}}X/t$.</p>
<p>Chebyshev: $\\mathbb{{P}}(|X-\\mathbb{{E}}X|\\ge t)\\le\\mathrm{{Var}}(X)/t^2$.</p>
{box("intuition", "Why Chebyshev is Markov",
     "Set $Y=(X-\\mathbb{{E}}X)^2\\ge 0$, apply Markov at level $t^2$.")}
{box("ok", "MoM block",
     "Block mean variance $\\sigma^2/m$; at $t=2\\sigma/\\sqrt{{m}}$ get probability $\\le 1/4$.")}
""",
            refs=[R_CONC, R_NAJAFI],
        ),
        slide(
            "union-bound",
            "Union bound — the workhorse of finite classes",
            f"""
<p>$$\\mathbb{{P}}\\Big(\\bigcup_{{i=1}}^m A_i\\Big)\\le\\sum_{{i=1}}^m\\mathbb{{P}}(A_i).$$</p>
<ul>
<li>Finite $\\mathcal{{H}}$: replace $\\delta$ by $\\delta/|\\mathcal{{H}}|$ ⇒ $+\\log|\\mathcal{{H}}|$ in sample size.</li>
<li>GC grid of size $m$: factor $m$ in front of $e^{{-2n\\varepsilon^2}}$.</li>
<li>ER balanced cuts: $\\le 2^n$ events — need exponential rate with $n^2$ in the exponent.</li>
</ul>
{box("whatif", "What if the class is infinite?",
     "Plain union fails. You need structure (monotone CDF grid, VC, Rademacher…).")}
<p class="kicker">Loose but transparent. Sharper tools (chaining, VC) come in Part 2.</p>
""",
            refs=[R_NAJAFI, R_CONC, R_CHERNOFF_VID],
        ),
        slide(
            "chernoff-ladder",
            "The concentration ladder (intuition map)",
            f"""
<div class="two-col">
<div>
<ol>
<li><strong>Markov</strong> — nonnegative only, slow $1/t$</li>
<li><strong>Chebyshev</strong> — uses variance, $1/t^2$</li>
<li><strong>Chernoff / Hoeffding</strong> — exponential tails</li>
<li><strong>McDiarmid</strong> — functions of many independent bits</li>
</ol>
</div>
<div>
{box("ok", "When to use which",
     r"""<ul>
<li>Only mean known → Markov</li>
<li>Finite variance, no bounds → Chebyshev / MoM</li>
<li>Bounded independent summands → Hoeffding</li>
<li>$f$ with small sensitivity → McDiarmid</li>
</ul>""")}
</div>
</div>
""",
            refs=[R_CONC, R_NAJAFI],
        ),
        slide(
            "hoeffding-steps",
            "Chernoff method &amp; Hoeffding — steps",
            f"""
{box("think", "Orient",
     "Independent bounded $X_i\\in[a_i,b_i]$. Want a tail on $S=\\sum X_i$ around $\\mathbb{{E}}S$.")}
<ol>
<li>Center, apply Markov to $e^{{s(S-\\mathbb{{E}}S)}}$. <em>Why:</em> exponential turns products into sums under independence.</li>
<li>Bound each MGF (Hoeffding’s lemma). <em>Why:</em> bounded range ⇒ sub-Gaussian proxy.</li>
<li>Optimize $s$. <em>Why:</em> free parameter → best exponent in the family.</li>
</ol>
<p>$$\\mathbb{{P}}(|S-\\mathbb{{E}}S|\\ge t)\\le 2\\exp\\Big(-\\frac{{2t^2}}{{\\sum(b_i-a_i)^2}}\\Big).$$</p>
<figure class="viz">
<canvas class="plot" data-plot="hoeffding-vs-chebyshev" width="640" height="260"></canvas>
<figcaption>Same $\\varepsilon=0.1$: Hoeffding tails drop exponentially in $n$; Chebyshev only like $1/n$.</figcaption>
</figure>
""",
            refs=[R_CONC, R_NAJAFI, R_MOHRI],
        ),
        slide(
            "mcdiarmid",
            "McDiarmid bounded differences",
            f"""
<p>If changing coordinate $i$ of independent inputs changes $f$ by at most $c_i$, then
$$\\mathbb{{P}}(|f-\\mathbb{{E}}f|\\ge t)\\le 2\\exp\\Big(-\\frac{{2t^2}}{{\\sum c_i^2}}\\Big).$$</p>
{box("example", "Warm-up dictionary",
     r"""<ul>
<li>Empirical CDF: $c_i=1/n$</li>
<li>Chromatic number via vertex exposure: $c_i=1$</li>
<li>Peak count: $c_i=3$</li>
</ul>""")}
{box("intuition", "Origin",
     "McDiarmid extends Hoeffding from linear sums to any function with small coordinate sensitivity — "
     "the right language for $\\chi(G)$ and peak counts.")}
""",
            refs=[R_CONC, R_NAJAFI],
        ),
        slide(
            "invert",
            "Inverting a tail → sample complexity",
            f"""
{box("think", "Orient",
     "From $2e^{{-2n\\varepsilon^2}}\\le\\delta$ deduce "
     "$\\varepsilon\\ge\\sqrt{{\\log(2/\\delta)/(2n)}}$, or solve for $n$.")}
{box("example", "Warm-up algebra",
     "Take log: $\\log 2-2n\\varepsilon^2\\le\\log\\delta$. Rearrange for $n$ or $\\varepsilon$. Same pattern for majority vote: "
     "$N\\ge\\frac1{{2\\gamma^2}}\\log\\frac1\\varepsilon$.")}
{box("whatif", "What if you forget the $2$?",
     "Two-sided Hoeffding has a leading $2$; dropping it underestimates the sample size by a $\\log 2$ shift — usually minor, but write it carefully on HW.")}
""",
            refs=[R_NAJAFI],
        ),
        slide(
            "hw-sample-conc",
            "HW1 samples — Hoeffding / McDiarmid / invert",
            f"""
{box("hwq", "Samples from HW1",
     "1(e) McDiarmid/Hoeffding on $\\widehat F_n(t)$ with $c_i=1/n$.<br/>"
     "4(c) Concentrate $\\chi$ with $c_i=1$.<br/>"
     "6(b)–(c) Amplification: Hoeffding on majority, invert for $N(\\gamma,\\varepsilon)$.")}
{box("hwsol", "Pointer",
     "Full derivations in the HW1 walkthrough; this module supplies the inequality toolkit.")}
{box("practice", "Practice",
     "For i.i.d. Bernoullis in $[0,1]$, write Hoeffding for $|\\bar X-\\mathbb{{E}}\\bar X|\\ge\\varepsilon$. "
     "What is $\\sum(b_i-a_i)^2$?")}
""",
            refs=[R_HW1, R_CONC, R_NAJAFI],
        ),
        slide(
            "further-conc",
            "Further study",
            f"""
{box("result", "Further",
     "Next: risk / ERM / pointwise vs uniform (07), then GC (08) and MoM (09) which remix Chebyshev+Hoeffding. "
     "Concentration notes §3–McDiarmid · Mohri App. D · Vershynin for sharpenings.")}
""",
            refs=[R_CONC, R_MOHRI, R_VERSH],
        ),
    ]
    dump_module(mid="06-concentration", title="06 · Concentration inequalities", order=6, slides=slides)


def expand_07():
    slides = [
        slide(
            "ask-learn",
            "What are risk and ERM asking?",
            f"""
{box("think", "What is this asking?",
     "True risk is the expected loss of a hypothesis. Empirical risk is the average loss on a sample. "
     "ERM picks the sample-best $h$. The catch: $\\hat h$ is data-dependent.")}
{box("intuition", "Why the catch matters",
     "A Hoeffding bound for a <em>fixed</em> $h$ does not automatically apply to $\\hat h$ or to $\\sup_h$.")}
""",
            refs=[R_NAJAFI, R_UML],
        ),
        slide(
            "warmup-erm",
            "Warm-up — two hypotheses",
            f"""
{box("example", "Warm-up",
     r"""Suppose $\mathcal{H}=\{h_0,h_1\}$ and you have $n$ i.i.d. samples. Each fixed $h$ concentrates.
A union bound with $|\mathcal{H}|=2$ costs an extra $\log 2$ inside the $\delta$-inversion.""")}
{box("whatif", "What if you peek at the data first?",
     "Choosing which $h$ to certify after seeing the sample is exactly why you need simultaneous / uniform control.")}
""",
            refs=[R_NAJAFI, R_UML],
        ),
        slide(
            "risk-erm",
            "Risk, empirical risk, ERM",
            f"""
<p>True risk $R(h)=\\mathbb{{E}}_{{Z\\sim P}}[\\ell(Z,h)]$.
Empirical risk $\\widehat R_n(h)=\\frac1n\\sum_i\\ell(Z_i,h)$.
ERM: $\\hat h=\\arg\\min_{{h\\in\\mathcal{{H}}}}\\widehat R_n(h)$.</p>
{box("thm", "Catch",
     "$\\hat h$ depends on the sample, so you cannot plug it into a pointwise Hoeffding bound blindly.")}
""",
            refs=[R_NAJAFI, R_UML],
        ),
        slide(
            "pointwise-uniform",
            "Pointwise, simultaneous, uniform",
            f"""
<ol>
<li>Pointwise: fix $h$, then $n\\to\\infty$.</li>
<li>Simultaneous countable: still OK (countable union of null sets).</li>
<li>Uniform: $\\sup_h|\\widehat R_n-R|\\to 0$ — needs union bounds / complexity.</li>
</ol>
{box("intuition", "Why three levels",
     "Countable unions preserve null sets; uncountable $\\sup$ does not. Complexity measures buy back uniformity.")}
<p class="kicker">HW1 infinite coins: every coin converges, yet $\\sup_j$ stays large.</p>
""",
            refs=[R_NAJAFI],
        ),
        slide(
            "union-finite",
            "Finite classes &amp; the $\\log|\\mathcal{{H}}|$ price",
            f"""
{box("think", "Orient",
     "Union bound over $|\\mathcal{{H}}|$ hypotheses replaces $\\delta$ by $\\delta/|\\mathcal{{H}}|$, "
     "adding $\\log|\\mathcal{{H}}|$ inside the sample-complexity square root.")}
{box("example", "Warm-up algebra",
     "If one hypothesis needs $n\\ge\\frac1{{2\\varepsilon^2}}\\log\\frac2\\delta$, then $|\\mathcal{{H}}|$ hypotheses need "
     "$n\\ge\\frac1{{2\\varepsilon^2}}\\log\\frac{{2|\\mathcal{{H}}|}}\\delta$.")}
{box("result", "Takeaway",
     "Finite classes are the cleanest uniform-convergence story — UML starts here before VC.")}
""",
            refs=[R_NAJAFI, R_UML],
        ),
        slide(
            "infinite-coins",
            "Infinite fair coins: pointwise OK, uniform fails",
            f"""
{box("think", "What is this asking?",
     "Coins $j=1,2,\\ldots$ each with mean $1/2$. After $n$ flips of coin $j$, "
     "$\\widehat p_{{n,j}}\\to 1/2$ a.s. for every fixed $j$.")}
<p>Yet $\\sup_j |\\widehat p_{{n,j}}-1/2|$ stays order-1: among infinitely many coins,
some look extremely biased by chance.</p>
{box("thm", "Moral",
     "$$\\forall h:\\ \\widehat R_n(h)\\to R(h)\\quad\\not\\Rightarrow\\quad "
     "\\sup_h|\\widehat R_n(h)-R(h)|\\to 0.$$ "
     "You need a complexity control (finite class, GC monotone class, VC/Rademacher…).")}
""",
            kicker="The canonical warning against confusing LLN with uniform convergence.",
            refs=[R_NAJAFI, R_UML, R_HW1],
        ),
        slide(
            "hw-sample-coins",
            "HW1 sample — Problem 3 (infinite coins)",
            f"""
{box("hwq", "Sample from HW1",
     "3(a) Simultaneous LLN for every fixed coin.<br/>"
     "3(b) Show some coin is all-heads on the first $n$ tosses with positive probability (or related bias event).<br/>"
     "3(c) Conclude uniform failure vs pointwise success.")}
{box("hwsol", "Pointer",
     "Walkthrough Problem 3 — pairs with this module’s moral slide.")}
{box("practice", "Practice",
     "If $\\mathcal{{H}}$ is countable, can you still get simultaneous a.s. convergence pointwise in $h$? "
     "(Yes — countable union of null sets. Uniform $\\sup$ is the issue.)")}
""",
            refs=[R_HW1, R_NAJAFI],
        ),
        slide(
            "further-learn",
            "Further study",
            f"""
{box("result", "Further",
     "Next: Glivenko–Cantelli — a class (CDFs / thresholds) where monotonicity restores uniformity. "
     "Lesson Ch. 5 · UML Ch. 2–4.")}
""",
            refs=[R_NAJAFI, R_UML],
        ),
    ]
    dump_module(mid="07-learning", title="07 · Risk, ERM, pointwise vs uniform", order=7, slides=slides)


def expand_08():
    slides = [
        slide(
            "ask-gc",
            "What is Glivenko–Cantelli asking?",
            f"""
{box("think", "What is this asking?",
     "Not just $\\widehat F_n(t)\\to F(t)$ at one $t$, but $\\sup_t|\\widehat F_n(t)-F(t)|\\to 0$ almost surely — "
     "uniform convergence of the empirical CDF.")}
{box("intuition", "Why it is the model story",
     "CDFs are monotone. That structure lets a finite grid control the whole continuum — a prototype for “complexity.”")}
""",
            refs=[R_NAJAFI, R_MIT_GC],
        ),
        slide(
            "warmup-ecdf",
            "Warm-up — Bernoulli at one height",
            f"""
{box("example", "Warm-up",
     r"""Fix $t$. Then $\xi_i=1_{X_i\le t}$ are i.i.d. Bern$(F(t))$, and
$\widehat F_n(t)=\frac1n\sum\xi_i$ is an ordinary sample mean.""")}
{box("result", "Moments",
     "$\\mathbb{{E}}=F(t)$, $\\mathrm{{Var}}=F(1-F)/n\\le 1/(4n)$. Chebyshev ⇒ convergence in probability at fixed $t$.")}
""",
            refs=[R_NAJAFI, R_HW1],
        ),
        slide(
            "ecdf",
            "Empirical distribution function",
            f"""
<p>$$\\widehat F_n(t)=\\frac1n\\sum_i 1_{{X_i\\le t}},\\quad \\mathbb{{E}}=F(t),\\ \\mathrm{{Var}}=F(1-F)/n.$$</p>
<figure class="viz">
<canvas class="plot" data-plot="ecdf" width="640" height="260"></canvas>
<figcaption>True $F$ (gray) vs staircase $\\widehat F_n$ (blue).</figcaption>
</figure>
{box("intuition", "Why staircase",
     "Each new sample adds a jump of size $1/n$ at its location — changing one $X_i$ moves $\\widehat F_n$ by at most $1/n$.")}
""",
            refs=[R_NAJAFI, R_MIT_GC],
        ),
        slide(
            "pointwise-as",
            "Pointwise a.s. via McDiarmid + BC",
            f"""
{box("think", "Orient",
     "At fixed $t$, $c_i=1/n$ ⇒ $\\mathbb{{P}}(|\\widehat F_n(t)-F(t)|\\ge\\varepsilon)\\le 2e^{{-2n\\varepsilon^2}}$. "
     "Sum over $n$ converges ⇒ BC I ⇒ only finitely many $\\varepsilon$-failures a.s.")}
{box("example", "Warm-up for failure events",
     r"Let $A_n^{(\varepsilon)}=\{|\widehat F_n(t)-F(t)|\ge\varepsilon\}$. Then "
     r"$\{\widehat F_n(t)\not\to F(t)\}=\bigcup_m\limsup_n A_n^{(1/m)}$.")}
{box("whatif", "What if you only had Chebyshev?",
     "$\\sum 1/n$ diverges — BC I does not fire. Exponential tails are load-bearing for a.s.")}
""",
            refs=[R_NAJAFI, R_HW1, R_CONC],
        ),
        slide(
            "why-monotone",
            "Why monotonicity saves you",
            f"""
<p>An arbitrary function class can be huge; CDFs are <em>monotone</em>.
Control a finite increasing grid $t_1&lt;\\cdots&lt;t_m$ of quantiles, then interpolate:</p>
$$|\\widehat F(t)-F(t)|\\le \\max_j|\\widehat F(t_j)-F(t_j)| + \\tfrac1m.$$
<p>Choose $m$ large enough that the additive $1/m$ is &lt; $\\varepsilon/2$, then bound the grid with Hoeffding + union.</p>
{box("ok", "Transferable idea",
     "Whenever a class has a monotone / Lipschitz structure, discretize, bound finitely many points, lift.")}
""",
            refs=[R_NAJAFI, R_MIT_GC],
        ),
        slide(
            "gc-proof",
            "Glivenko–Cantelli proof architecture",
            f"""
<ol>
<li>Pointwise a.s. at each $t$ (Hoeffding + BC)</li>
<li>Quantile grid of size $m$</li>
<li>Monotonicity: $\\sup$ error $\\le 1/m+$ grid errors</li>
<li>Union bound → $4(m-1)e^{{-2n\\varepsilon^2}}$ style</li>
<li>$m=n$ + BC I ⇒ uniform a.s. convergence</li>
</ol>
{box("thm", "Theorem",
     "$\\sup_t|\\widehat F_n(t)-F(t)|\\xrightarrow{{a.s.}}0$.")}
{box("intuition", "Origin",
     "Glivenko (1933) / Cantelli (1933): the first uniform LLN. Still the cleanest story before VC theory.")}
""",
            refs=[R_NAJAFI, R_MIT_GC, R_MOHRI],
        ),
        slide(
            "hw-sample-gc",
            "HW1 sample — Problem 1(d)–(h)",
            f"""
{box("hwq", "Sample from HW1",
     "1(d) moments + in-probability at fixed $t$.<br/>"
     "1(e)–(f) McDiarmid + BC → pointwise a.s.<br/>"
     "1(g) monotone discretization inequality.<br/>"
     "1(h) assemble Glivenko–Cantelli.")}
{box("hwsol", "Pointer",
     "This is the spine of HW1 Problem 1 — use the detailed walkthrough for every <em>why</em>.")}
{box("practice", "Practice",
     "Why does choosing grid size $m=n$ still leave a summable series after the union bound?")}
""",
            refs=[R_HW1, R_NAJAFI],
        ),
        slide(
            "further-gc",
            "Further study",
            f"""
{box("result", "Further",
     "Next: median of means (09) — heavy tails with only finite variance. "
     "MIT 18.657 PS1 · Lesson Ch. 6 · Mohri threshold-class discussion.")}
""",
            refs=[R_MIT_GC, R_NAJAFI, R_MOHRI],
        ),
    ]
    dump_module(mid="08-glivenko", title="08 · Empirical CDF & Glivenko–Cantelli", order=8, slides=slides)


def expand_09():
    slides = [
        slide(
            "ask-mom",
            "Why median of means?",
            f"""
{box("think", "What is this asking?",
     "Estimate a mean when you only assume finite variance — not boundedness / sub-Gaussian tails. "
     "The plain mean + Chebyshev pays $1/\\sqrt{{\\delta}}$; MoM aims for $\\sqrt{{\\log(1/\\delta)}}$.")}
{box("intuition", "The idea in one sentence",
     "Split into blocks, average inside (variance shrinks), take median across blocks (majority of blocks must be bad to fool you).")}
""",
            refs=[R_MOM, R_NAJAFI, R_HW1],
        ),
        slide(
            "warmup-mom",
            "Warm-up — one block and the $1/4$ threshold",
            f"""
{box("example", "Warm-up",
     r"""One block of $m$ samples: $Y=(X_1+\cdots+X_m)/m$, $\mathrm{Var}(Y)=\sigma^2/m$.
Chebyshev at $t=2\sigma/\sqrt{m}$ gives $\mathbb{P}(|Y-\mu|\ge t)\le 1/4$.""")}
{box("intuition", "Why the constant $2$",
     "Two block-standard-deviations force the tidy bad-probability $1/4$, which leaves a mean-gap for Hoeffding on bad-bits.")}
""",
            refs=[R_MOM, R_HW1],
        ),
        slide(
            "mom-idea",
            "Picture — outliers vs median",
            f"""
<p>Heavy tails break sub-Gaussian concentration for the plain mean.
Split into $k$ blocks, average inside, take median across blocks.</p>
<figure class="viz">
<canvas class="plot" data-plot="mom-blocks" width="640" height="220"></canvas>
<figcaption>Red blocks are outliers; the median still sits among the blue majority.</figcaption>
</figure>
{box("whatif", "What if $k$ is even?",
     "Median definitions get messy (average of two central values). HW1 forces odd $k$.")}
""",
            refs=[R_MOM, R_NAJAFI],
        ),
        slide(
            "mom-proof",
            "Proof sketch used in HW1",
            f"""
<ol>
<li>Chebyshev on blocks ⇒ $\\mathbb{{P}}(\\mathrm{{bad}})\\le 1/4$. <em>Why:</em> only variance used.</li>
<li>Median bad ⇒ majority of blocks bad. <em>Why:</em> median geometry on the line.</li>
<li>Hoeffding on Bernoulli bad-bits ⇒ $e^{{-k/8}}$. <em>Why:</em> independent blocks, mean gap $\\ge k/4$.</li>
<li>Choose $k\\asymp\\log(1/\\delta)$, spend rest on block size $m$.</li>
</ol>
{box("result", "Rate",
     "$O\\big(\\sigma\\sqrt{{\\log(1/\\delta)/N}}\\big)$ with only finite variance.")}
""",
            refs=[R_MOM, R_CONC, R_HW1],
        ),
        slide(
            "mom-parameters",
            "Choosing $k$ and $m$",
            f"""
<p>Budget $N=km$ samples. Want median failure $\\le\\delta$.</p>
<ol>
<li>From Hoeffding on bad-bits: need $k\\gtrsim 8\\log(1/\\delta)$.</li>
<li>Spend remaining $m=N/k$ to drive Chebyshev width $\\sigma/\\sqrt{{m}}$ down.</li>
<li>Final deviation: $O\\big(\\sigma\\sqrt{{\\log(1/\\delta)/N}}\\big)$.</li>
</ol>
<figure class="viz">
<canvas class="plot" data-plot="mom-blocks" width="640" height="200"></canvas>
<figcaption>Keep $k$ just large enough for $\\delta$; give the rest to $m$.</figcaption>
</figure>
""",
            refs=[R_MOM, R_HW1],
        ),
        slide(
            "origin-mom",
            "How MoM showed up",
            f"""
{box("intuition", "Origin",
     "Median-of-means estimators appear throughout robust statistics: beat heavy tails without assuming bounded variables. "
     "Lerasle’s notes are a clean modern exposition used in this course.")}
{box("corner", "Corner",
     "If bad probability were $1/2$ instead of $1/4$, the Hoeffding mean-gap would vanish — the threshold $2\\sigma/\\sqrt{{m}}$ is load-bearing.")}
""",
            refs=[R_MOM, R_NAJAFI],
        ),
        slide(
            "hw-sample-mom",
            "HW1 sample — Problem 2",
            f"""
{box("hwq", "Sample from HW1",
     "2(a) Block mean/variance + Chebyshev $1/4$.<br/>"
     "2(b)–(c) Bad indicators independent; median ⇒ majority bad.<br/>"
     "2(d) Tail $e^{{-k/8}}$.<br/>"
     "2(e) Finite-sample rate $O(\\sigma\\sqrt{{\\log(1/\\delta)/N}})$.")}
{box("hwsol", "Pointer",
     "Walkthrough Problem 2 has the full odd-$k$ majority geometry and the constant $10$ bookkeeping.")}
{box("practice", "Practice",
     "If each block is bad with prob $\\le 1/4$, why is deviation $t=k/4$ legal in Hoeffding for the sum of bad-bits?")}
""",
            refs=[R_HW1, R_MOM],
        ),
        slide(
            "further-mom",
            "Further study",
            f"""
{box("result", "Further",
     "Next: HW1 applications module (amplification, coloring, cuts, peaks) — McDiarmid and union bounds in the wild. "
     "Lerasle MoM notes · concentration notes for Hoeffding.")}
""",
            refs=[R_MOM, R_CONC, R_HW1],
        ),
    ]
    dump_module(mid="09-mom", title="09 · Median of means", order=9, slides=slides)


def expand_10():
    slides = [
        slide(
            "ask-apps",
            "What is the HW1 attack checklist asking?",
            f"""
{box("think", "What is this asking?",
     "Before writing symbols: name the random object, pick the inequality, get constants, decide whether a union bound "
     "or BC upgrade is needed.")}
{box("thm", "Common pitfall",
     "Applying a pointwise bound to a data-dependent $\\hat h$ (or to $\\sup_h$) without a union / complexity step.")}
""",
            refs=[R_HW1, R_NAJAFI],
        ),
        slide(
            "hw1-checklist",
            "HW1 attack checklist",
            f"""
<ol>
<li><strong>Name the object</strong> — sum? function of independents? median of blocks?</li>
<li><strong>Pick the inequality</strong> — Chebyshev / Hoeffding / McDiarmid.</li>
<li><strong>Get constants</strong> — ranges $(b_i-a_i)$ or differences $c_i$.</li>
<li><strong>Union bound?</strong> — finite grid / finite class / $2^n$ cuts.</li>
<li><strong>Asymptotics?</strong> — invert for $n(\\varepsilon,\\delta)$ or feed BC I for a.s.</li>
</ol>
{box("practice", "Practice",
     "For each of Problems 4–7, say which checklist line is the bottleneck.")}
""",
            refs=[R_HW1, R_NAJAFI],
        ),
        slide(
            "amplification",
            "Amplifying a weak random algorithm",
            f"""
{box("think", "Orient",
     "Success probability $\\ge 1/2+\\gamma$. Repeat $N$ odd times, take majority. "
     "Hoeffding ⇒ error $\\le e^{{-2N\\gamma^2}}$; invert to pick $N$.")}
{box("example", "Warm-up",
     "If $\\gamma=0.1$ and you want error $\\le 0.01$, need $e^{{-2N(0.01)}}\\le 0.01$ i.e. roughly $N\\ge 50\\log 100$.")}
{box("whatif", "What if repeats are dependent?",
     "Hoeffding on the majority bits needs independent runs — HW1 asks this explicitly.")}
""",
            refs=[R_NAJAFI, R_CONC, R_HW1],
        ),
        slide(
            "hw-sample-amp",
            "HW1 sample — Problem 6 (amplification)",
            f"""
{box("hwq", "Sample from HW1",
     "6(a) Relate majority error to a sum $S_N$.<br/>"
     "6(b) Hoeffding tail.<br/>"
     "6(c) Invert for sample complexity.<br/>"
     "6(d) Why independence?")}
{box("hwsol", "Pointer",
     "Walkthrough Problem 6 · reuse module 06 invert slide.")}
""",
            refs=[R_HW1, R_CONC],
        ),
        slide(
            "coloring",
            "Chromatic number concentration",
            f"""
{box("example", "Warm-up Lipschitz",
     "$\\chi(G-v)\\le\\chi(G)\\le\\chi(G-v)+1$ ⇒ vertex exposure has $c_i\\le 1$.")}
<p>McDiarmid ⇒
$\\mathbb{{P}}(|\\chi-\\mathbb{{E}}\\chi|\\ge t)\\le 2e^{{-2t^2/n}}$.</p>
{box("intuition", "Why vertex exposure",
     "Reveal vertices one by one; each reveal changes the chromatic number by at most 1 — a martingale with bounded differences.")}
""",
            refs=[R_NAJAFI, R_HW1],
        ),
        slide(
            "peaks",
            "Peaks in a random sequence",
            f"""
{box("think", "Orient",
     "$\\mathbb{{P}}(\\mathrm{{peak}})=1/3$ by symmetry of $3!$ orders. "
     "Changing one $X_i$ affects at most 3 peak bits ⇒ McDiarmid with $\\sum c_i^2=9n$.")}
{box("result", "a.s. upgrade",
     "BC upgrades concentration to $P_n/n\\to 1/3$ a.s.")}
{box("hwq", "HW1 Problem 5",
     "Expectation → local Lipschitz → concentration → a.s. LLN. Same checklist as coloring, different $c_i$.")}
""",
            refs=[R_CONC, R_HW1],
        ),
        slide(
            "cuts",
            "Balanced cut densities look alike",
            f"""
{box("example", "One cut",
     "Hoeffding with $m=|S|(n-|S|)$ edges for a single balanced cut.")}
{box("think", "All balanced cuts",
     "Union bound $\\le 2^n$; need $m=\\Theta(n^2)$ so the exponent beats $n\\log 2$. "
     "Then BC along nested graphs ⇒ a.s. uniform convergence.")}
{box("whatif", "What if you only union-bound without rate?",
     "A $2^n$ factor destroys polynomial tails; you need the quadratic number of edges in the Hoeffding exponent.")}
""",
            refs=[R_NAJAFI, R_HW1],
        ),
        slide(
            "hw-sample-cuts-color",
            "HW1 samples — Problems 4 &amp; 7",
            f"""
{box("hwq", "Samples",
     "Problem 4: $\\chi$ Lipschitz in a vertex → concentration.<br/>"
     "Problem 7: one-cut concentration → uniform over balanced cuts → high-probability rate → a.s. along nested graphs.")}
{box("hwsol", "Pointer",
     "Walkthrough Problems 4 and 7 · McDiarmid + union + BC remix.")}
{box("practice", "Practice",
     "For peaks, why $c_i=3$ rather than $c_i=1$? Draw indices $i-1,i,i+1$.")}
""",
            refs=[R_HW1, R_NAJAFI],
        ),
        slide(
            "further-apps",
            "Further study",
            f"""
{box("result", "Further",
     "Next: bridge to Part 2 (Rademacher). Re-skim the HW1 map in module 00. "
     "Open the collapsible theory guide for boxed finals after you attempt each part.")}
""",
            refs=[R_HW1, R_NAJAFI],
        ),
    ]
    dump_module(mid="10-hw-apps", title="10 · HW1 applications", order=10, slides=slides)


def expand_11():
    slides = [
        slide(
            "ask-bridge",
            "What is Part 2 asking that Part 1 does not?",
            f"""
{box("think", "What is this asking?",
     "Finite classes and monotone CDF classes are only the beginning. "
     "Part 2 measures the effective size of rich infinite classes (Rademacher / VC) for uniform deviation bounds.")}
{box("ok", "You are ready when",
     "You can prove Hoeffding/McDiarmid, run a union bound, apply BC I, and explain pointwise vs uniform.")}
""",
            refs=[R_NAJAFI, R_MOHRI, R_WAIN],
        ),
        slide(
            "warmup-bridge",
            "Warm-up — where finite-class arguments break",
            f"""
{box("example", "Warm-up",
     "Linear classifiers in $\\mathbb{{R}}^d$ form an infinite $\\mathcal{{H}}$. A naive union bound over “all” hyperplanes is meaningless. "
     "You need a complexity measure that still yields a $\\sqrt{{\\log(\\cdot)/n}}$-style rate.")}
{box("intuition", "Rademacher in one line",
     "Average how well the class can correlate with random $\\pm 1$ noise — that capacity controls uniform deviations.")}
""",
            refs=[R_NAJAFI, R_MOHRI],
        ),
        slide(
            "rademacher",
            "Why Rademacher complexity is next",
            f"""
<p>Rademacher complexity measures the effective size of infinite classes and yields uniform deviation bounds.</p>
{box("result", "Bridge statement",
     "Part 1 tools (concentration + union + structure) remain; Part 2 upgrades “structure” from monotone grids to complexity measures.")}
{box("whatif", "What if you skip Part 1 fluency?",
     "Rademacher proofs still lean on symmetrization and concentration — the ladder in module 06 stays underneath.")}
""",
            refs=[R_NAJAFI, R_MOHRI, R_WAIN],
        ),
        slide(
            "checklist",
            "Self-check before HW1",
            f"""
<ul class="checklist">
<li>State probability axioms &amp; continuity of $\\mathbb{{P}}$</li>
<li>Prove Borel–Cantelli I</li>
<li>Derive Chebyshev and state Hoeffding</li>
<li>Explain McDiarmid constants for $\\widehat F_n$, $\\chi$, peaks</li>
<li>Sketch Glivenko–Cantelli discretization</li>
<li>Prove MoM $e^{{-k/8}}$ tail</li>
<li>Explain infinite-coins non-uniformity</li>
</ul>
{box("practice", "Practice",
     "Pick two checklist items you are weakest on and re-work the matching module’s practice slide before opening solutions.")}
""",
            refs=[R_NAJAFI, R_UML, R_CONC, R_HW1],
        ),
        slide(
            "hw-final-pointer",
            "HW1 final pointer",
            f"""
{box("hwq", "Where to drill",
     "Problems 1–2 are the theorem engine; 3 is the conceptual warning; 4–7 are McDiarmid/union applications.")}
{box("hwsol", "Deliverables",
     "Detailed walkthrough HTML + PDF · collapsible HW1 theory guide · this interactive deck.")}
{box("result", "Habit",
     "Attempt with warm-up + steps + corner before expanding the solution details.")}
""",
            refs=[R_HW1, R_NAJAFI],
        ),
        slide(
            "further-books",
            "Library &amp; open references",
            f"""
<ul>
<li><strong>Local PDFs:</strong> Najafi Part 1, Shalev–Shwartz UML, concentration notes, Lerasle MoM, MIT 18.657 PS1.</li>
<li><strong>Library / purchase:</strong> Mohri FML, Wainwright HDS.</li>
<li><strong>Open book site:</strong> Vershynin High-Dimensional Probability (concentration sharpenings).</li>
<li><strong>HW practice:</strong> companion HTML theory guide with collapsible solutions.</li>
</ul>
{box("result", "Further",
     "Student walkthrough standard: <code>courses/_shared/student-walkthrough/README.md</code> · course <code>AGENTS.md</code>.")}
""",
            refs=[R_VERSH, R_HW1, R_MOHRI, R_WAIN],
        ),
    ]
    dump_module(mid="11-bridge", title="11 · Bridge to Part 2", order=11, slides=slides)


if __name__ == "__main__":
    expand_06()
    expand_07()
    expand_08()
    expand_09()
    expand_10()
    expand_11()
    print("Expanded 06–11")
