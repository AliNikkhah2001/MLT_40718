#!/usr/bin/env python3
"""Expand modules 00–05 into Student Walkthrough format."""
from _walkthrough_helpers import (
    box,
    dump_module,
    slide,
    R_NAJAFI,
    R_HW1,
    R_CONC,
    R_UML,
    R_MOHRI,
    R_CALC_VID,
    R_LA_VID,
    R_BOYD,
    R_PROB_VID,
    R_LLN_VID,
)


def expand_00():
    slides = [
        slide(
            "welcome",
            "Welcome — how this deck wants to be read",
            f"""
{box("think", "What is this asking of you?",
     "Not to memorize theorem names. To rebuild each argument the way you would on scrap paper "
     "the night before HW1: orient → toy example → steps with <em>why</em> → corner cases → a tiny practice check.")}
<p>This deck teaches everything HW1 needs, starting from prerequisites.
Use the sidebar TOC, or keyboard: <span class="kbd">←</span> <span class="kbd">→</span>
<span class="kbd">Space</span> · toggle TOC <span class="kbd">T</span> · fullscreen <span class="kbd">F</span>.</p>
{box("result", "Design",
     "Content lives in <code>content/modules/*.json</code> listed by <code>content/manifest.json</code>. "
     "Serve via <code>./scripts/serve.sh</code> and open <code>/platform/</code> (course-root HTTP so the HW1 guide chip works).")}
""",
            kicker="Bottom-up path from calculus & probability to the HW1 theorems.",
            refs=[R_NAJAFI, R_UML, R_HW1],
        ),
        slide(
            "walkthrough-habit",
            "The walkthrough habit on every topic",
            f"""
<ol>
<li><strong>Ask / orient</strong> — restate the goal in your own words.</li>
<li><strong>Warm-up</strong> — plug in $n=2$, a fair coin, or $\\varepsilon=0.1$.</li>
<li><strong>Steps + why</strong> — each non-obvious line gets an italic <em>why</em>.</li>
<li><strong>Corner / what-if</strong> — break an assumption on purpose.</li>
<li><strong>Practice</strong> — one short check you can do without looking.</li>
<li><strong>HW1 sample</strong> — when the topic feeds the homework, quote a tiny piece and link the full guide.</li>
</ol>
{box("intuition", "Why this voice",
     "A Master’s student a bit behind the course thinks out loud. No “clearly,” no bare “by Theorem X” without rebuilding the needed step.")}
""",
            refs=[R_HW1],
        ),
        slide(
            "roadmap",
            "Roadmap of modules",
            f"""
{box("think", "Where are we going?",
     "Five layers: prerequisites → probability core → concentration ladder → learning-theory spine → HW1 toolkits.")}
<ol>
<li><strong>Prerequisites:</strong> calculus → linear algebra → convex basics</li>
<li><strong>Probability core:</strong> spaces, expectation, convergence, Borel–Cantelli</li>
<li><strong>Concentration ladder:</strong> Markov → Chebyshev → Chernoff → Hoeffding → McDiarmid</li>
<li><strong>Learning theory spine:</strong> risk, ERM, pointwise vs uniform, Glivenko–Cantelli</li>
<li><strong>HW1 toolkits:</strong> median of means, amplification, random-graph cuts &amp; coloring</li>
</ol>
<p class="kicker">Each slide ends with “Further reading” chips pointing into local PDFs or videos.</p>
""",
            refs=[R_NAJAFI],
        ),
        slide(
            "hw1-map",
            "HW1 question → theory map",
            f"""
{box("example", "Warm-up jump table",
     "Pick one HW1 theme. Jump to the module in the right column, work the practice slides, then open the HW1 guide chip for the full write-up.")}
<table style="width:100%;border-collapse:collapse;font-size:.92rem">
<thead><tr style="border-bottom:2px solid #222;text-align:left">
<th style="padding:.35rem">Theme</th><th style="padding:.35rem">Tools</th><th style="padding:.35rem">Deck modules</th>
</tr></thead>
<tbody>
<tr style="border-bottom:1px solid #ccc"><td style="padding:.35rem">BC I / limsup</td><td style="padding:.35rem">continuity of $\\mathbb{{P}}$</td><td style="padding:.35rem">05 · Convergence</td></tr>
<tr style="border-bottom:1px solid #ccc"><td style="padding:.35rem">Hoeffding / invert $\\delta$</td><td style="padding:.35rem">MGF, Chernoff</td><td style="padding:.35rem">06 · Concentration</td></tr>
<tr style="border-bottom:1px solid #ccc"><td style="padding:.35rem">Empirical CDF / GC</td><td style="padding:.35rem">grid + monotone + BC</td><td style="padding:.35rem">08 · Glivenko</td></tr>
<tr style="border-bottom:1px solid #ccc"><td style="padding:.35rem">Median of means</td><td style="padding:.35rem">Chebyshev + Hoeffding</td><td style="padding:.35rem">09 · MoM</td></tr>
<tr style="border-bottom:1px solid #ccc"><td style="padding:.35rem">Infinite coins</td><td style="padding:.35rem">pointwise ≠ uniform</td><td style="padding:.35rem">07 · Learning</td></tr>
<tr style="border-bottom:1px solid #ccc"><td style="padding:.35rem">Amplification</td><td style="padding:.35rem">majority + Hoeffding</td><td style="padding:.35rem">10 · HW apps</td></tr>
<tr style="border-bottom:1px solid #ccc"><td style="padding:.35rem">$\\chi(G)$ / peaks</td><td style="padding:.35rem">McDiarmid $c_i$</td><td style="padding:.35rem">06 + 10</td></tr>
<tr style="border-bottom:1px solid #ccc"><td style="padding:.35rem">ER cuts</td><td style="padding:.35rem">Hoeffding + union + BC</td><td style="padding:.35rem">10 · HW apps</td></tr>
</tbody>
</table>
""",
            kicker="Use this as a jump table; then drill the modules named in the right column.",
            refs=[R_HW1, R_NAJAFI],
        ),
        slide(
            "practice-start",
            "Practice — pick your first drill",
            f"""
{box("practice", "Practice check",
     "Without looking ahead: name one inequality that needs only a mean, one that needs a variance, "
     "and one that needs bounded independent summands. (Answers live in module 06.)")}
{box("whatif", "What if you skip warm-ups?",
     "You will recognize the theorem statement and still freeze on HW1 when the constants or the union bound show up. "
     "The warm-up is the rehearsal.")}
{box("result", "Further",
     "Next: module 01 refreshes series tails and the one-variable calculus behind Chernoff optimization. "
     "Full boxed solutions: HW1 theory guide / walkthrough HTML.")}
""",
            refs=[R_HW1, R_NAJAFI],
        ),
    ]
    dump_module(mid="00-welcome", title="00 · How to use this deck", order=0, slides=slides)


def expand_01():
    slides = [
        slide(
            "ask-calc",
            "What do we need from calculus?",
            f"""
{box("think", "What is this asking?",
     "HW1 never asks you to compute a fancy derivative for its own sake. It asks whether a series of tail "
     "probabilities is summable, and (once) to minimize a Chernoff exponent over a scalar $s&gt;0$.")}
<p>Three skills matter: (1) remainders of nonnegative series, (2) “exponential beats polynomial,”
(3) one-variable minimization of $g(s)=-st+\\psi(s)$.</p>
{box("intuition", "Why start here",
     "Borel–Cantelli I is literally “summable probabilities ⇒ almost surely finitely many hits.” "
     "If you cannot see why $\\sum e^{{-cn}}&lt;\\infty$, the a.s. upgrade feels like magic.")}
""",
            kicker="You need tails of series for Borel–Cantelli, and limits for continuity of probability.",
            refs=[R_CALC_VID, R_NAJAFI],
        ),
        slide(
            "warmup-series",
            "Warm-up — three series that decide HW1",
            f"""
{box("example", "Warm-up",
     r"""Try these by hand before any theorem name:
<ul>
<li>$\sum 1/n^2$ — converges (p-series, $p=2&gt;1$).</li>
<li>$\sum 1/n$ — diverges (harmonic).</li>
<li>$\sum e^{-cn}$ for fixed $c&gt;0$ — geometric with ratio $e^{-c}&lt;1$, converges.</li>
</ul>""")}
{box("intuition", "Why these three",
     "BC I fires on the first and third. On the second it stays silent — that is why $1/n$ tails "
     "are not enough to promote concentration to almost-sure statements.")}
""",
            refs=[R_CALC_VID, R_NAJAFI],
        ),
        slide(
            "limits-series",
            "Limits, sequences, and series tails",
            f"""
{box("def", "What to remember",
     "A series $\\sum a_n$ of nonnegative terms converges iff the remainder "
     "$R_N=\\sum_{{n\\ge N}}a_n\\to 0$. Exponential tails always win against polynomials.")}
<div class="two-col">
<div>
<h3>Examples that matter here</h3>
<ul>
<li>$\\sum 1/n^2&lt;\\infty$ ⇒ BC I applies</li>
<li>$\\sum 1/n=\\infty$ ⇒ BC I silent</li>
<li>$\\sum e^{{-cn}}&lt;\\infty$ for any $c&gt;0$</li>
</ul>
</div>
<div>
{box("practice", "Check",
     "Does $\\sum_n n\\,e^{{-2n\\varepsilon^2}}$ converge for fixed $\\varepsilon&gt;0$? "
     "Yes — exponential decay dominates $n$.")}
</div>
</div>
""",
            refs=[R_CALC_VID, R_NAJAFI],
        ),
        slide(
            "exponentials",
            "Exponentials dominate polynomials",
            f"""
<p>For any $k$ and $c&gt;0$: $n^k e^{{-cn}}\\to 0$ and $\\sum_n n^k e^{{-cn}}&lt;\\infty$.</p>
{box("intuition", "Why this matters",
     "Hoeffding + union over a growing grid of size $m=n$ still leaves a summable series "
     "$\\sum_n n\\,e^{{-2n\\varepsilon^2}}&lt;\\infty$, so Borel–Cantelli I applies in Glivenko–Cantelli.")}
{box("whatif", "What if $\\varepsilon=\\varepsilon_n\\to 0$?",
     "If $\\varepsilon_n$ shrinks too fast (say $1/\\sqrt{{n}}$), the exponent $-2n\\varepsilon_n^2$ may stay order-1 "
     "and the series may diverge. Uniform GC needs a carefully chosen discretization rate.")}
""",
            refs=[R_NAJAFI, R_CALC_VID],
        ),
        slide(
            "derivatives",
            "Derivatives &amp; optimizing a Chernoff bound",
            f"""
{box("think", "Orient",
     "In the Chernoff method you minimize $g(s)=-st+\\psi(s)$ over $s&gt;0$. "
     "That is ordinary one-variable calculus: set $g'(s)=0$.")}
{box("example", "Warm-up",
     "Suppose $\\psi(s)=s^2\\sigma^2/2$. Then $g'(s)=-t+s\\sigma^2$. Critical point $s^*=t/\\sigma^2$. "
     "Plug back: $g(s^*)=-t^2/(2\\sigma^2)$. The tail becomes $e^{{-t^2/(2\\sigma^2)}}$.")}
{box("result", "Pattern (Hoeffding)",
     "For Hoeffding, $\\psi(s)\\le s^2\\sigma^2/2$-style bounds produce the optimal "
     "$s\\propto t$, and substituting yields a quadratic exponent $-2t^2/\\sum(b_i-a_i)^2$. "
     "You do not need multivariable calculus for HW1.")}
""",
            refs=[R_CALC_VID, R_CONC],
        ),
        slide(
            "origin-calc",
            "How this calculus showed up in the course",
            f"""
{box("intuition", "Origin of the idea",
     "Chernoff (1952) turned Markov’s inequality into a family of bounds by applying it to $e^{{sX}}$. "
     "Optimizing $s$ is the calculus step that turns a free parameter into the sharpest bound in that family.")}
<p>In MLT Part 1 the same move appears every time a Hoeffding or McDiarmid exponent is “inverted”
to solve for $n(\\varepsilon,\\delta)$ or $N(\\gamma,\\varepsilon)$.</p>
{box("result", "Takeaway",
     "Calculus here is not a side quest — it is the dial that turns an exponential inequality into a sample-complexity formula.")}
""",
            refs=[R_CONC, R_NAJAFI],
        ),
        slide(
            "practice-calc",
            "Practice — series &amp; Chernoff dial",
            f"""
{box("practice", "Practice",
     r"""(1) Show $\sum_n e^{-n/2}&lt;\infty$ by recognizing a geometric series.<br/>
(2) If $g(s)=-st+s^2/8$, find $s^*$ and $g(s^*)$.<br/>
<em>Sketch:</em> $g'(s)=-t+s/4=0\Rightarrow s^*=4t$, $g^*=-2t^2$.""")}
{box("hwq", "Sample from HW1",
     "Problem 1(e)–(h) needs $\\sum_n e^{{-2n\\varepsilon^2}}&lt;\\infty$ so BC I upgrades fixed-$t$ concentration "
     "to almost-sure CDF convergence. Same series idea resurfaces in GC with an $n$ factor from the union bound.")}
{box("hwsol", "Pointer",
     "Full write-up: HW1 theory walkthrough · Problem 1(e)–(h). Also module 05 (BC I) and 08 (GC).")}
""",
            refs=[R_HW1, R_NAJAFI],
        ),
        slide(
            "further-calc",
            "Further study",
            f"""
{box("result", "Further",
     "<ul>"
     "<li>Next module: linear algebra light — norms and the McDiarmid dictionary.</li>"
     "<li>Video: 3Blue1Brown essence of calculus for derivative intuition.</li>"
     "<li>When you hit Chernoff proofs, keep a one-page note of “optimize $s$, substitute.”</li>"
     "</ul>")}
""",
            refs=[R_CALC_VID, R_CONC],
        ),
    ]
    dump_module(mid="01-calculus", title="01 · Calculus prerequisites", order=1, slides=slides)


def expand_02():
    slides = [
        slide(
            "ask-linalg",
            "What do we need from linear algebra?",
            f"""
{box("think", "What is this asking?",
     "Part 1 of MLT is mostly scalar concentration. Linear algebra shows up as a <em>dictionary</em>: "
     "Lipschitz / coordinate sensitivity ↔ McDiarmid’s $c_i$, and graphs as adjacency / cut sums.")}
{box("intuition", "Why not skip it",
     "HW1 coloring, peaks, and cuts are all “change one coordinate, see how much $f$ moves.” "
     "That is the discrete cousin of a Lipschitz constant.")}
""",
            kicker="Part 1 is mostly scalar concentration; norms appear more in Part 2 / Rademacher.",
            refs=[R_LA_VID, R_UML],
        ),
        slide(
            "warmup-coords",
            "Warm-up — changing one coordinate",
            f"""
{box("example", "Warm-up",
     r"""Let $f(x_1,x_2,x_3)=(x_1+x_2+x_3)/3$ with each $x_i\in\{0,1\}$.
If you flip $x_2$, $f$ moves by at most $1/3$. That number is the McDiarmid constant $c_2$.""")}
{box("intuition", "Why this toy",
     "Empirical CDF, majority votes, and many HW1 statistics are averages — so $c_i$ is usually $O(1/n)$.")}
""",
            refs=[R_LA_VID, R_CONC],
        ),
        slide(
            "vectors-norms",
            "Vectors, inner products, norms",
            f"""
<ul>
<li>Vector $x\\in\\mathbb{{R}}^d$, inner product $\\langle x,y\\rangle=\\sum_i x_i y_i$</li>
<li>Euclidean norm $\\|x\\|_2=\\sqrt{{\\langle x,x\\rangle}}$</li>
<li>Lipschitz: $|f(x)-f(y)|\\le L\\|x-y\\|$ — the continuous analogue of bounded differences</li>
</ul>
{box("result", "For HW1",
     "You mainly need: summing coordinates, independence across coordinates, and "
     "“changing one coordinate moves $f$ by at most $c_i$” (McDiarmid).")}
""",
            refs=[R_LA_VID, R_UML],
        ),
        slide(
            "lipschitz-mcdiarmid",
            "Lipschitz ↔ bounded differences",
            f"""
<p>Continuous world: $|f(x)-f(y)|\\le L\\|x-y\\|$.</p>
<p>Discrete sample world (McDiarmid): change one coordinate $x_i$ by any amount in its range,
and $f$ moves by at most $c_i$. Then
$$\\mathbb{{P}}(|f-\\mathbb{{E}}f|\\ge t)\\le 2\\exp\\Big(-\\frac{{2t^2}}{{\\sum_i c_i^2}}\\Big).$$</p>
{box("def", "Dictionary",
     r"""<ul>
<li>$\widehat F_n$: one sample flip changes the average by $1/n$ ⇒ $c_i=1/n$</li>
<li>Chromatic number under vertex exposure: $c_i\le 1$</li>
<li>Peak indicators: one $X_i$ touches three triples ⇒ $c_i=3$</li>
</ul>""")}
""",
            refs=[R_CONC, R_LA_VID],
        ),
        slide(
            "adjacency-cuts",
            "Adjacency / cut view of graphs",
            f"""
{box("think", "Orient",
     "An undirected graph on $n$ vertices can be stored as a symmetric $0/1$ adjacency matrix $A$. "
     "A cut $(S,S^c)$ looks at the sum of possible cross-edges $\\sum_{{i\\in S,\\,j\\notin S}} A_{{ij}}$.")}
{box("example", "Warm-up",
     "In $G(n,p)$ those $A_{{ij}}$ are i.i.d. Bernoullis — so cut densities are empirical means, "
     "and Hoeffding applies with $m=|S|(n-|S|)$ trials.")}
{box("whatif", "What if $S$ is tiny?",
     "Then $m$ is small, tails are weak, and a union over all balanced cuts needs the $\\Theta(n^2)$ edge count "
     "so the exponent beats $n\\log 2$.")}
""",
            refs=[R_NAJAFI, R_HW1],
        ),
        slide(
            "origin-linalg",
            "How the bounded-differences idea showed up",
            f"""
{box("intuition", "Origin",
     "McDiarmid’s inequality (1989) extends Hoeffding from sums to Lipschitz functions of independent inputs. "
     "The course uses it as a “sensitivity certificate”: if each coordinate has small $c_i$, concentration follows.")}
{box("result", "Bridge",
     "Later (Part 2) Lipschitz / covering numbers reappear in Rademacher arguments. Same spirit, richer geometry.")}
""",
            refs=[R_CONC, R_NAJAFI],
        ),
        slide(
            "practice-linalg",
            "Practice — find the $c_i$",
            f"""
{box("practice", "Practice",
     r"""Let $f(X_1,\dots,X_n)=\max_i X_i$ with $X_i\in[0,1]$. What is a valid $c_i$?
<em>Sketch:</em> changing one coordinate can change the max by at most $1$, so $c_i\le 1$ works (often loose).""")}
{box("hwq", "Sample from HW1",
     "Problem 4 (coloring): argue $\\chi(G)-\\chi(G-v)\\in\\{{0,1\\}}$ so vertex exposure has $c_i\\le 1$. "
     "Problem 5 (peaks): one $X_i$ affects at most three peak indicators ⇒ $c_i=3$.")}
{box("hwsol", "Pointer",
     "Walkthrough Problems 4–5 · modules 06 (McDiarmid) and 10 (HW apps).")}
""",
            refs=[R_HW1, R_CONC],
        ),
        slide(
            "further-linalg",
            "Further study",
            f"""
{box("result", "Further",
     "Next: convex preview (when ERM is computable). Then probability spaces. "
     "Optional video: 3Blue1Brown essence of linear algebra for norms intuition.")}
""",
            refs=[R_LA_VID, R_UML],
        ),
    ]
    dump_module(mid="02-linalg", title="02 · Linear algebra prerequisites", order=2, slides=slides)


def expand_03():
    slides = [
        slide(
            "ask-convex",
            "Why a convexity preview here?",
            f"""
{box("think", "What is this asking?",
     "HW1 is almost entirely statistical (concentration / a.s. statements). Convexity explains when "
     "ERM is a <em>tractable optimization</em> problem — the algorithmic twin of generalization.")}
{box("intuition", "Course split",
     "Statistics asks “is the ERM close to the best $h$?” Optimization asks “can we compute an ERM?” "
     "Both matter; this deck’s core is the first.")}
""",
            kicker="Not required to finish HW1 proofs, but central to the course’s algorithmic side.",
            refs=[R_BOYD, R_UML],
        ),
        slide(
            "warmup-convex",
            "Warm-up — chords and epigraphs",
            f"""
{box("example", "Warm-up",
     r"""$f(x)=x^2$ on $\mathbb{R}$: the chord between $-1$ and $1$ sits above the curve — convex.
$f(x)=\log x$ on $(0,\infty)$: chords sit below the curve — concave (Jensen flips).""")}
{box("intuition", "Why chords",
     "The inequality $f(tx+(1-t)y)\\le t f(x)+(1-t)f(y)$ is exactly “graph below chords.”")}
""",
            refs=[R_BOYD, R_UML],
        ),
        slide(
            "convex-sets-fns",
            "Convex sets and convex functions",
            f"""
{box("def", "Definitions",
     "A set $C$ is convex if $x,y\\in C\\Rightarrow tx+(1-t)y\\in C$ for $t\\in[0,1]$. "
     "A function $f$ is convex if its epigraph is convex, equivalently "
     "$f(tx+(1-t)y)\\le t f(x)+(1-t)f(y)$.")}
<ul>
<li>Local minima of convex $f$ are global.</li>
<li>ERM with convex losses over convex hypothesis sets is a convex program.</li>
<li>Gradient / projected gradient methods apply under mild smoothness.</li>
</ul>
""",
            refs=[R_BOYD, R_UML],
        ),
        slide(
            "gradients",
            "Gradients, subgradients, first-order methods",
            f"""
<ul>
<li>Differentiable convex $f$: $f(y)\\ge f(x)+\\langle\\nabla f(x), y-x\\rangle$.</li>
<li>Nondifferentiable: use a <em>subgradient</em> $g$ with the same inequality.</li>
<li>Projected gradient: $x\\leftarrow\\Pi_C(x-\\eta\\nabla f(x))$ keeps iterates in a convex set $C$.</li>
</ul>
{box("whatif", "What if the loss is nonconvex?",
     "Local minima need not be global; ERM may be NP-hard. Statistical guarantees can still exist, "
     "but “compute $\\hat h$” becomes a different course.")}
""",
            refs=[R_BOYD, R_UML],
        ),
        slide(
            "convex-vs-concentration",
            "Where convexity meets concentration",
            f"""
<p>Theory often splits:</p>
<ol>
<li><strong>Statistics / generalization:</strong> concentration &amp; uniform convergence (this deck’s core).</li>
<li><strong>Optimization:</strong> computing an ERM or regularized ERM efficiently (convexity helps).</li>
</ol>
{box("result", "HW1 lives in (1)",
     "Keep (2) as the bridge to later lectures and UML Ch. 12–14.")}
""",
            refs=[R_MOHRI, R_UML],
        ),
        slide(
            "regularized-erm",
            "Regularized ERM (preview)",
            f"""
{box("think", "Orient",
     "Often one solves $\\min_h \\widehat R_n(h)+\\lambda\\Omega(h)$ with convex $\\Omega$ (e.g. $\\|w\\|_2^2$).")}
{box("intuition", "Why regularize",
     "Makes the optimum unique / stabler and can improve generalization; analysis later uses "
     "Rademacher / stability arguments.")}
{box("practice", "Practice",
     "Name one convex loss and one nonconvex loss used in ML. "
     "(e.g. squared / logistic vs 0–1 loss.)")}
""",
            refs=[R_UML, R_MOHRI],
        ),
        slide(
            "further-convex",
            "Further study",
            f"""
{box("result", "Further",
     "Next module: probability spaces — the stage for every HW1 lemma. "
     "Videos: Boyd EE364a. Books: UML convex chapters; Mohri FML for learning+optimization links.")}
{box("hwq", "HW1 note",
     "No HW1 part is a convex-optimization proof. If a question mentions ERM, the issue is almost always "
     "pointwise vs uniform concentration (module 07), not projected gradient.")}
""",
            refs=[R_BOYD, R_UML, R_HW1],
        ),
    ]
    dump_module(mid="03-convex", title="03 · Convex optimization (preview)", order=3, slides=slides)


def expand_04():
    slides = [
        slide(
            "ask-prob",
            "What is a probability space asking for?",
            f"""
{box("think", "What is this asking?",
     "Spell out the three objects that make “probability” a mathematical thing: outcomes, legal events, "
     "and a countably additive measure. HW1 Problem 1(a) is exactly this.")}
{box("intuition", "Why countable additivity",
     "Almost-sure statements and limsup events are countable constructions. Finite additivity is not enough.")}
""",
            refs=[R_NAJAFI, R_PROB_VID, R_HW1],
        ),
        slide(
            "warmup-coin",
            "Warm-up — one fair coin",
            f"""
{box("example", "Warm-up",
     r"""Coin toss: $\Omega=\{H,T\}$, $\mathcal{F}=\{\emptyset,\{H\},\{T\},\Omega\}$,
$\mathbb{P}(\{H\})=\mathbb{P}(\{T\})=1/2$. Every subset is an event because $\Omega$ is finite.""")}
{box("whatif", "What if $\\Omega=[0,1]$?",
     "You cannot take “all subsets” with length — some sets are non-measurable. "
     "That is why $\\mathcal{{F}}$ is a $\\sigma$-algebra, not $2^\\Omega$ by default.")}
""",
            refs=[R_NAJAFI, R_PROB_VID],
        ),
        slide(
            "prob-space",
            "Probability space $(\\Omega,\\mathcal{{F}},\\mathbb{{P}})$",
            f"""
<p>$\\Omega$ = outcomes · $\\mathcal{{F}}$ = allowed events · $\\mathbb{{P}}$ = scores in $[0,1]$.</p>
{box("thm", "Axioms",
     r"""$\mathbb{P}(\Omega)=1$, and for pairwise disjoint $A_n$,
$$\mathbb{P}\Big(\bigcup_n A_n\Big)=\sum_n\mathbb{P}(A_n).$$
Countable additivity is essential for continuity of $\mathbb{P}$ and Borel–Cantelli.""")}
{box("intuition", "Why each axiom",
     r"""<em>Why $\sigma$-algebra:</em> closed under complement and countable union so “infinitely often” is an event.<br/>
<em>Why countable additivity:</em> turns nested limits into series tails.""")}
""",
            refs=[R_NAJAFI, R_PROB_VID],
        ),
        slide(
            "expectation-variance",
            "Expectation, variance, indicators",
            f"""
<ul>
<li>Linearity always: $\\mathbb{{E}}[aX+bY]=a\\mathbb{{E}}X+b\\mathbb{{E}}Y$ (no independence needed).</li>
<li>$\\mathrm{{Var}}(X)=\\mathbb{{E}}(X-\\mathbb{{E}}X)^2$.</li>
<li>Indicators: $\\mathbb{{E}}1_A=\\mathbb{{P}}(A)$; empirical averages are indicator averages.</li>
</ul>
{box("example", "Warm-up for empirical CDF",
     "At fixed $t$, $\\xi_i=1_{{X_i\\le t}}$ is Bern$(F(t))$, and $\\widehat F_n(t)=\\frac1n\\sum\\xi_i$.")}
{box("result", "HW1 use",
     "Problem 1(d): $\\mathbb{{E}}\\widehat F_n(t)=F(t)$, $\\mathrm{{Var}}=F(t)(1-F(t))/n\\le 1/(4n)$.")}
""",
            refs=[R_NAJAFI, R_HW1],
        ),
        slide(
            "mgf-intuition",
            "Moment generating functions (why Chernoff works)",
            f"""
{box("def", "Definition",
     "$M_X(s)=\\mathbb{{E}}[e^{{sX}}]$ for $s$ in a neighborhood of $0$.")}
<ol>
<li>Markov on $e^{{sX}}$: $\\mathbb{{P}}(X\\ge t)=\\mathbb{{P}}(e^{{sX}}\\ge e^{{st}})\\le e^{{-st}}M_X(s)$.</li>
<li>Optimize over $s&gt;0$ (Chernoff method).</li>
<li>Independence: $M_{{X+Y}}(s)=M_X(s)M_Y(s)$ — products become sums in the exponent.</li>
</ol>
{box("intuition", "Why MGF",
     "The MGF turns a hard tail into a calculus problem. Hoeffding’s lemma bounds $M_X(s)$ for bounded centered $X$ "
     "by a Gaussian-like $e^{{s^2\\sigma^2/2}}$.")}
""",
            kicker="The MGF turns a hard tail into a calculus problem.",
            refs=[R_CONC, R_NAJAFI],
        ),
        slide(
            "independence-iid",
            "Independence and i.i.d. samples",
            f"""
<p>Independence lets MGFs multiply — the algebraic heart of Hoeffding.
i.i.d. = independent and identically distributed; write $S\\sim P^n$ for a sample.</p>
{box("whatif", "What if independence fails?",
     "Majority amplification and McDiarmid both need an independence structure. "
     "Dependent coordinates need other tools (martingales, mixing, …).")}
{box("practice", "Practice",
     "True or false: linearity of expectation needs independence. "
     "<em>False</em> — variance of a sum does need uncorrelated/independent terms for the nice formula.")}
""",
            refs=[R_NAJAFI, R_CONC],
        ),
        slide(
            "hw-sample-prob",
            "HW1 sample — Problem 1(a)–(b)",
            f"""
{box("hwq", "Sample from HW1",
     r"""<strong>1(a)</strong> Define $(\Omega,\mathcal{F},\mathbb{P})$ and the axioms.<br/>
<strong>1(b)</strong> If $B_1\supseteq B_2\supseteq\cdots$, prove
$\mathbb{P}(\bigcap_k B_k)=\lim_k\mathbb{P}(B_k)$.""")}
{box("hwsol", "Sketch (not the full write-up)",
     "Peel shells $D_k=B_k\\setminus B_{{k+1}}$; countable additivity makes the leftover mass a convergent series tail → $0$. "
     "Full steps with <em>why</em>: HW1 walkthrough Problem 1(a)–(b).")}
{box("practice", "Practice",
     "On $[0,1]$, take $B_k=(0,1/k]$. What is $\\bigcap B_k$ and $\\lim\\mathbb{{P}}(B_k)$?")}
""",
            refs=[R_HW1, R_NAJAFI],
        ),
        slide(
            "further-prob",
            "Further study",
            f"""
{box("result", "Further",
     "Next: modes of convergence and Borel–Cantelli I (module 05) — the upgrade from “in probability” to “almost sure.” "
     "Lesson Ch. 2 · Mohri App. C · MIT 6.041 for basics.")}
""",
            refs=[R_NAJAFI, R_MOHRI, R_PROB_VID],
        ),
    ]
    dump_module(mid="04-probability", title="04 · Probability spaces & expectation", order=4, slides=slides)


def expand_05():
    slides = [
        slide(
            "ask-conv",
            "What are modes of convergence asking?",
            f"""
{box("think", "What is this asking?",
     "Two different strengths of “$Y_n$ approaches $Y$”: in probability (tails → 0 for each fixed $\\varepsilon$) "
     "versus almost sure (the whole sequence converges on a probability-1 set).")}
{box("intuition", "Why HW1 cares",
     "Chebyshev gives in-probability. Exponential tails + BC I give almost sure — the language of Glivenko–Cantelli.")}
""",
            refs=[R_NAJAFI, R_LLN_VID],
        ),
        slide(
            "warmup-modes",
            "Warm-up — which is stronger?",
            f"""
{box("example", "Warm-up",
     r"""If $Y_n(\omega)\to Y(\omega)$ for every $\omega$ outside a null set, then for each $\varepsilon&gt;0$
the probability of a large deviation must go to $0$. So a.s. ⇒ in probability.""")}
{box("whatif", "What if only in probability?",
     "There are classic examples (moving bumps) that converge in probability but not almost surely. "
     "You need summable tails to upgrade.")}
""",
            refs=[R_NAJAFI, R_LLN_VID],
        ),
        slide(
            "modes",
            "In probability vs almost sure",
            f"""
<ul>
<li><em>In probability:</em> $\\mathbb{{P}}(|Y_n-Y|\\ge\\varepsilon)\\to 0$ for every $\\varepsilon&gt;0$.</li>
<li><em>Almost sure:</em> $\\mathbb{{P}}(Y_n\\to Y)=1$.</li>
</ul>
{box("result", "Upgrade tool",
     "If $\\sum_n\\mathbb{{P}}(|Y_n-Y|\\ge\\varepsilon)&lt;\\infty$, Borel–Cantelli I gives a.s. convergence "
     "(apply for every $\\varepsilon=1/m$).")}
""",
            refs=[R_NAJAFI, R_LLN_VID],
        ),
        slide(
            "limsup",
            "$\\limsup$ of events = infinitely often",
            f"""
{box("think", "Orient",
     "$$\\limsup_n A_n=\\bigcap_k\\bigcup_{{n\\ge k}}A_n.$$ "
     "Membership means: no matter how large $k$ is, some later $A_n$ still occurs.")}
{box("example", "Warm-up",
     "Independent fair coins, $A_n=$ “$n$-th toss heads.” Infinitely many heads is exactly $\\limsup A_n$.")}
{box("intuition", "Why rewrite “i.o.” this way",
     "It turns a vague English phrase into a nested intersection that continuity of $\\mathbb{{P}}$ can handle.")}
""",
            refs=[R_NAJAFI],
        ),
        slide(
            "bci-steps",
            "Borel–Cantelli I — steps with why",
            f"""
{box("thm", "Theorem",
     "$$\\sum_n\\mathbb{{P}}(A_n)&lt;\\infty \\implies \\mathbb{{P}}(\\limsup_n A_n)=0.$$ No independence required.")}
<ol>
<li>$B_k=\\bigcup_{{n\\ge k}}A_n\\downarrow\\limsup A_n$. <em>Why:</em> nested unions of the tail.</li>
<li>$\\mathbb{{P}}(B_k)\\le\\sum_{{n\\ge k}}\\mathbb{{P}}(A_n)\\to 0$. <em>Why:</em> union bound + convergent series remainder.</li>
<li>Continuity from above ⇒ $\\mathbb{{P}}(\\bigcap B_k)=0$. <em>Why:</em> module 04 / HW1 1(b).</li>
</ol>
""",
            refs=[R_NAJAFI, R_MOHRI],
        ),
        slide(
            "bci-corners",
            "Corners — BC I vs BC II",
            f"""
{box("whatif", "What if $\\sum\\mathbb{{P}}(A_n)=\\infty$?",
     "BC I is silent. With independence, BC II can force $\\mathbb{{P}}(\\limsup)=1$. "
     "Without independence, divergence need not force infinitely many hits "
     "(take $A_n\\equiv A$ with $\\mathbb{{P}}(A)=1/2$).")}
{box("corner", "Corner",
     "Independence is <em>not</em> used in BC I — that is why it applies to dependent bad events from McDiarmid on overlapping structures, as long as the probabilities sum.")}
""",
            refs=[R_NAJAFI, R_HW1],
        ),
        slide(
            "hw-sample-bc",
            "HW1 sample — Problem 1(c),(e)",
            f"""
{box("hwq", "Sample from HW1",
     "1(c) Define $\\limsup$ and prove BC I using continuity from above.<br/>"
     "1(e) With $\\mathbb{{P}}(A_n^{{(\\varepsilon)}})\\le 2e^{{-2n\\varepsilon^2}}$, conclude $\\mathbb{{P}}(\\limsup A_n^{{(\\varepsilon)}})=0$.")}
{box("hwsol", "Sketch",
     "Exponential series is geometric in $e^{{-2\\varepsilon^2}}$ ⇒ summable ⇒ BC I. "
     "Full walkthrough: Problem 1(c),(e).")}
{box("practice", "Practice",
     "Does $\\sum_n 1/n^2$ trigger BC I? Does $\\sum_n 1/n$?")}
""",
            refs=[R_HW1, R_NAJAFI],
        ),
        slide(
            "further-conv",
            "Further study",
            f"""
{box("result", "Further",
     "Next: the concentration ladder (module 06) — where the summable exponential tails come from. "
     "Lesson pp. 18–20 · Mohri App. C.")}
""",
            refs=[R_NAJAFI, R_MOHRI],
        ),
    ]
    dump_module(mid="05-convergence", title="05 · Modes of convergence & Borel–Cantelli", order=5, slides=slides)


if __name__ == "__main__":
    expand_00()
    expand_01()
    expand_02()
    expand_03()
    expand_04()
    expand_05()
    print("Expanded 00–05")
