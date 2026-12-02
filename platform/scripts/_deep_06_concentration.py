#!/usr/bin/env python3
"""Deep-teaching rewrite: 06-concentration (research pack → DEEP_TEACHING.md)."""
from __future__ import annotations

from _walkthrough_helpers import (
    box,
    dump_module,
    slide,
    R_NAJAFI,
    R_HW1,
    R_CONC,
    R_MIT_GC,
    R_CHERNOFF_VID,
    R_MOHRI,
    R_VERSH,
)

R_MARKOV = {
    "id": "statproof-markov",
    "label": "StatProofBook Markov",
    "url": "https://statproofbook.github.io/P/mark-ineq.html",
}
R_CHEB = {
    "id": "statproof-chebyshev",
    "label": "StatProofBook Chebyshev",
    "url": "https://statproofbook.github.io/P/cheb-ineq.html",
}
R_BOOLE = {
    "id": "statproof-boole",
    "label": "StatProofBook Boole/union",
    "url": "https://statproofbook.github.io/P/bool-ineq.html",
}
R_BLM = {
    "id": "boucheron-concentration",
    "label": "Boucheron–Lugosi–Massart",
    "url": "https://stephane-v-boucheron.fr/publication/mr-3185193/",
}


def build() -> None:
    slides = []

    slides.append(
        slide(
            "ask-conc",
            "What is the concentration ladder asking?",
            f"""
{box("think", "What is this asking?",
     '''I keep seeing statements like “with probability at least $1-\\delta$, the average is within $\\varepsilon$ of its mean.”
That is not magic — it is a <strong>tail bound</strong>: an upper bound on
$\\mathbb{{P}}(|Z-\\mathbb{{E}}Z|\\ge\\varepsilon)$. The course calls the toolkit the
<strong>concentration ladder</strong>: each rung uses more structure about $Z$
(nonnegativity → variance → bounded independents → Lipschitz functions) and buys
sharper rates.''')}
{box("prereq", "Two-hop map (why these first)",
     '''<strong>Hop 0:</strong> Markov → Chebyshev → union bound → Chernoff/Hoeffding → McDiarmid, then invert to sample size $n(\\varepsilon,\\delta)$.<br/>
<strong>Hop 1:</strong> nonnegative random variables and indicators; variance; independence products for MGFs; bounded differences.<br/>
<strong>Hop 2:</strong> expectation of indicators = probability; the square $(X-\\mu)^2$; the moment-generating function / log-Laplace transform; algebra that turns $2e^{{-2n\\varepsilon^2}}\\le\\delta$ into $n$.
You need hop 1–2 because every “by Hoeffding” line on HW1 is really “Markov on $e^{{sS}}$ after bounding each factor.”''')}
{box("def", "Glossary preview",
     '''A <dfn>tail bound</dfn> controls how often a random quantity is far from its typical value.
A <dfn>sample-complexity</dfn> formula solves a tail bound for the number of samples $n$ needed so that a deviation event has probability $\\le\\delta$.
We define every term again on first use below.''')}
""",
            refs=[R_CONC, R_NAJAFI, R_BLM],
        )
    )

    slides.append(
        slide(
            "history-apps",
            "History & where concentration shows up",
            f"""
{box("think", "Where did these inequalities come from?",
     '''Markov’s inequality is classical (late 19th / early 20th c. probability). Chebyshev’s inequality (Pafnuty Chebyshev) applies Markov to a squared deviation — the first “use more moments” upgrade.
The modern ML ladder — Chernoff method, Hoeffding (1963), Azuma–Hoeffding, McDiarmid’s bounded-differences inequality — is the nonasymptotic language of
<em>Concentration Inequalities</em> (Boucheron, Lugosi, Massart): control finite-$n$ deviations without waiting for CLT asymptotics.''')}
{box("intuition", "Why the course cares",
     '''Empirical risk, empirical CDFs, MoM block means, majority vote amplifiers — all need
“$|\\widehat{{R}}-R|$ is small with high probability.” Part 1 of MLT is literally
“turn i.i.d. samples + a concentration tool into a learning guarantee.”''')}
{box("result", "Applications (course + outside)",
     '''HW1: Hoeffding on $\\widehat{{F}}_n(t)$, McDiarmid on chromatic number / peaks, amplification.
Outside: bandits (confidence bounds), randomized algorithms (Chernoff on coin flips), robust statistics (MoM uses Chebyshev on blocks).''')}
{box("whatif", "What if you only know a CLT?",
     '''Central-limit “$\\approx$ Gaussian” tells asymptotic shape but does not by itself give a finite-$n$ high-probability $\\varepsilon$ that is legal on a problem set. Concentration inequalities are the homework-safe substitute.''')}
""",
            refs=[R_BLM, R_CONC, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "hop2-nonneg-indicator",
            "Hop 2: nonnegative RVs & indicators",
            f"""
{box("def", "Glossary: nonnegative random variable",
     '''$X$ is <strong>nonnegative</strong> if $\\mathbb{{P}}(X\\ge 0)=1$. Markov’s inequality only claims something for such $X$ (or after you manufacture a nonnegative transform).''')}
{box("def", "Glossary: indicator",
     '''The <strong>indicator</strong> $\\mathbf{{1}}_{{A}}$ is the random variable that equals $1$ on the event $A$ and $0$ otherwise. Then $\\mathbb{{E}}[\\mathbf{{1}}_{{A}}]=\\mathbb{{P}}(A)$ — probability <em>is</em> an expectation.''')}
{box("example", "Warm-up (toy)",
     '''Let $X$ be a score in $\\{{0,1,2,3,4\\}}$ with mean $\\mathbb{{E}}X=2$. Event $A=\\{{X\\ge 3\\}}$. Then $\\mathbf{{1}}_{{A}}\\le X/3$ pathwise when $X\\ge 0$ (check: if $X=4$, both sides $1$ vs $4/3$; if $X=1$, left $0$, right $1/3$). Taking expectations yields Markov’s seed.''')}
{box("intuition", "Why this hop exists",
     '''You need this because the entire ladder is “build a nonnegative $Y$, apply $\\mathbb{{P}}(Y\\ge t)\\le\\mathbb{{E}}Y/t$.” Chebyshev uses $Y=(X-\\mu)^2$; Chernoff uses $Y=e^{{s(X-\\mu)}}$.''')}
{box("whatif", "Corner",
     '''What if $X$ can be negative? Raw Markov on $X$ is illegal. Either shift/clip, or pass to $|X|$, $X^2$, or $e^{{sX}}$.''')}
""",
            refs=[R_MARKOV, R_CONC],
        )
    )

    slides.append(
        slide(
            "hop1-markov-proof",
            "Hop 1: Markov — full local proof",
            f"""
{box("think", "Orient",
     '''Claim (StatProofBook / classical): if $X\\ge 0$ a.s. and $a>0$, then $\\mathbb{{P}}(X\\ge a)\\le \\mathbb{{E}}[X]/a$.''')}
{box("example", "Warm-up numbers",
     '''$\\mathbb{{E}}X=2$, $a=10$ ⇒ $\\mathbb{{P}}(X\\ge 10)\\le 0.2$. Only the mean entered — no variance, no bounds, no independence. Weak, but always legal for nonnegative $X$.''')}
{box("step", "Steps + why",
     '''<ol>
<li>On $\\{{X\\ge a\\}}$ we have $X\\ge a\\cdot\\mathbf{{1}}_{{\\{{X\\ge a\\}}}}$. <em>Why:</em> when the indicator is 1, $X\\ge a$; when it is 0, right side is 0 and $X\\ge 0$.</li>
<li>Take $\\mathbb{{E}}$: $\\mathbb{{E}}X\\ge a\\,\\mathbb{{P}}(X\\ge a)$. <em>Why:</em> expectation preserves inequalities for integrable r.v.s.</li>
<li>Divide by $a>0$.</li>
</ol>''')}
{box("whatif", "What if $a\\le 0$?",
     '''The statement is vacuous or silly: $\\mathbb{{P}}(X\\ge a)=1$ for $a\\le 0$ when $X\\ge 0$, while $\\mathbb{{E}}X/a$ is nonpositive — so we always take $a>0$.''')}
{box("result", "Put together",
     '''$\\boxed{{\\mathbb{{P}}(X\\ge a)\\le\\mathbb{{E}}X/a}}$ for $X\\ge 0$, $a>0$. Source walkthrough: StatProofBook Markov.''')}
""",
            refs=[R_MARKOV, R_CONC, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "hop1-chebyshev-proof",
            "Hop 1: Chebyshev from Markov",
            f"""
{box("think", "Orient",
     '''We want a two-sided deviation bound using variance. Trick: feed Markov a nonnegative transform of $X$.''')}
{box("def", "Glossary: variance",
     '''$\\mathrm{{Var}}(X)=\\mathbb{{E}}[(X-\\mathbb{{E}}X)^2]$. It is the expected squared distance from the mean.''')}
{box("step", "Derivation (*why* on each line)",
     '''Let $\\mu=\\mathbb{{E}}X$ and $t>0$. Set $Y=(X-\\mu)^2\\ge 0$. Then
$\\mathbb{{P}}(|X-\\mu|\\ge t)=\\mathbb{{P}}(Y\\ge t^2)\\le \\mathbb{{E}}Y/t^2=\\mathrm{{Var}}(X)/t^2$.
<em>Why the first equality:</em> squaring is monotone on $[0,\\infty)$, so $|X-\\mu|\\ge t$ iff $(X-\\mu)^2\\ge t^2$.
<em>Why the inequality:</em> Markov on $Y$ at level $t^2$.''')}
{box("example", "Numeric",
     '''If $\\mathrm{{Var}}(X)=1$ and $t=2$, Chebyshev says $\\mathbb{{P}}(|X-\\mu|\\ge 2)\\le 1/4$. For a standard normal the true tail is $\\approx 0.045$, so Chebyshev is correct but loose — typical.''')}
{box("ok", "MoM block hook",
     '''Block mean of $m$ i.i.d. variance-$\\sigma^2$ samples has variance $\\sigma^2/m$. At $t=2\\sigma/\\sqrt{{m}}$ Chebyshev gives failure probability $\\le 1/4$ — the “one-quarter bad block” threshold used in median-of-means.''')}
{box("whatif", "Infinite variance?",
     '''Chebyshev needs finite second moment. Heavy tails with infinite variance need truncated estimators or MoM-style devices that restore finite block variance.''')}
""",
            refs=[R_CHEB, R_MARKOV, R_CONC],
        )
    )

    slides.append(
        slide(
            "hop1-union",
            "Hop 1: Union bound (Boole)",
            f"""
{box("think", "Orient",
     '''Finite hypothesis classes, finite grids on $\\mathbb{{R}}$, and “any of $M$ bad events” proofs all need one inequality: the probability of a union is at most the sum of probabilities.''')}
{box("step", "Local derivation",
     '''$\\mathbf{{1}}_{{\\cup_i A_i}}\\le \\sum_i \\mathbf{{1}}_{{A_i}}$ pathwise (if any indicator on the right is 1, the left is 1; if several fire, the right overcounts). Take $\\mathbb{{E}}$:
$\\mathbb{{P}}(\\cup_i A_i)\\le \\sum_i \\mathbb{{P}}(A_i)$. StatProofBook calls this Boole’s inequality.''')}
{box("example", "Warm-up",
     '''Three coins, each $\\mathbb{{P}}(\\text{{heads}})\\le 0.01$. Probability that <em>at least one</em> is heads $\\le 0.03$. Independence not used — union bound never needs it.''')}
{box("intuition", "Finite-class price",
     '''If each of $|\\mathcal{{H}}|$ hypotheses fails with probability $\\le\\delta/|\\mathcal{{H}}|$, the union fails with probability $\\le\\delta$. Inverting Hoeffding then adds a $\\log|\\mathcal{{H}}|$ term to sample size.''')}
{box("whatif", "Infinite class?",
     '''Plain union over uncountably many $t\\in\\mathbb{{R}}$ or infinite $\\mathcal{{H}}$ blows up. Glivenko–Cantelli uses monotonicity / a finite $\\varepsilon$-net; VC theory uses combinatorial structure. Do not blindly write “union over all $h$.”''')}
""",
            refs=[R_BOOLE, R_NAJAFI, R_CONC],
        )
    )

    slides.append(
        slide(
            "hop2-mgf",
            "Hop 2: MGF / log-Laplace & Chernoff method",
            f"""
{box("def", "Glossary: moment-generating function (MGF)",
     '''For a real random variable $Z$, the <strong>MGF</strong> is $M_Z(s)=\\mathbb{{E}}[e^{{sZ}}]$ when the expectation exists for $s$ in a neighborhood of 0. The <strong>log-Laplace</strong> transform is $\\psi(s)=\\log M_Z(s)$.''')}
{box("think", "Why introduce $e^{{sZ}}$?",
     '''Markov on the nonnegative $e^{{sZ}}$ (for $s>0$) gives
$\\mathbb{{P}}(Z\\ge t)=\\mathbb{{P}}(e^{{sZ}}\\ge e^{{st}})\\le e^{{-st}}\\mathbb{{E}}[e^{{sZ}}]$.
Optimize over $s>0$ to get the best bound in this family — that optimization is the <strong>Chernoff method</strong>.''')}
{box("step", "Independence product (*why*)",
     '''If $Z=\\sum_{{i=1}}^n (X_i-\\mathbb{{E}}X_i)$ with independent $X_i$, then
$\\mathbb{{E}}[e^{{sZ}}]=\\prod_i \\mathbb{{E}}[e^{{s(X_i-\\mathbb{{E}}X_i)}}]$.
<em>Why:</em> expectation of a product of independent factors factors. Each small MGF is then bounded (Hoeffding’s lemma for bounded variables).''')}
{box("example", "Tiny numeric sketch",
     '''One fair coin $X\\in\\{{0,1\\}}$, centered. The Chernoff bound already beats Markov for moderate $t$; with $n$ coins the product yields an $e^{{-\\Theta(n t^2)}}$ rate.''')}
{box("whatif", "MGF infinite?",
     '''Some heavy-tailed laws have no MGF in any neighborhood of 0. Then Chernoff/Hoeffding-style exponential bounds fail; Chebyshev/MoM (finite variance only) remain available.''')}
""",
            refs=[R_CONC, R_BLM, R_CHERNOFF_VID],
        )
    )

    slides.append(
        slide(
            "hoeffding-proof",
            "Hoeffding: steps, lemma sketch, bound",
            f"""
{box("think", "Orient",
     '''Independent $X_i\\in[a_i,b_i]$. Want a sub-Gaussian tail on $S=\\sum X_i$ around $\\mathbb{{E}}S$.''')}
{box("step", "Ladder steps",
     '''<ol>
<li>Center: work with $S-\\mathbb{{E}}S$.</li>
<li>Chernoff: Markov on $e^{{s(S-\\mathbb{{E}}S)}}$ for $s>0$ (upper) and $s<0$ (lower), or do both sides.</li>
<li><strong>Hoeffding’s lemma</strong> (standard form): a r.v. in $[a,b]$ with mean 0 has $\\mathbb{{E}}e^{{sX}}\\le \\exp(s^2(b-a)^2/8)$. <em>Why plausible:</em> the worst-case MGF among bounded mean-zero laws is like a two-point distribution on the endpoints; convexity of $e^{{sx}}$ pins the bound.</li>
<li>Product the MGFs, optimize $s$, get
$\\mathbb{{P}}(|S-\\mathbb{{E}}S|\\ge t)\\le 2\\exp\\big(-2t^2/\\sum_i (b_i-a_i)^2\\big)$.</li>
</ol>''')}
{box("example", "i.i.d. $[0,1]$ averages",
     '''For $\\bar X=n^{{-1}}\\sum X_i$ with $X_i\\in[0,1]$, $\\sum(b_i-a_i)^2=n$, so
$\\mathbb{{P}}(|\\bar X-\\mathbb{{E}}\\bar X|\\ge\\varepsilon)\\le 2e^{{-2n\\varepsilon^2}}$.''')}
<figure class="viz">
<canvas class="plot" data-plot="hoeffding-vs-chebyshev" width="640" height="260"></canvas>
<figcaption>Same $\\varepsilon=0.1$: Hoeffding tails drop exponentially in $n$; Chebyshev only like $1/n$ (variance proxy).</figcaption>
</figure>
{box("whatif", "Forget the leading 2?",
     '''Two-sided Hoeffding carries a $2$. Dropping it underestimates $n$ by a $\\log 2$ shift — usually small, but write it carefully on exams.''')}
""",
            refs=[R_CONC, R_BLM, R_MOHRI, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "mcdiarmid",
            "McDiarmid bounded differences",
            f"""
{box("def", "Glossary: bounded differences",
     '''A function $f(x_1,\\dots,x_n)$ has <strong>bounded differences</strong> with constants $c_i$ if changing only coordinate $i$ changes $f$ by at most $c_i$, for every configuration of the other coordinates.''')}
{box("think", "Orient",
     '''Hoeffding is about sums. McDiarmid upgrades to any $f$ of independent inputs with small sensitivity — empirical processes, graph parameters, order statistics functionals.''')}
{box("step", "Statement + proof architecture",
     '''If $X_1,\\dots,X_n$ independent and $f$ has differences $c_i$, then
$\\mathbb{{P}}(|f(X)-\\mathbb{{E}}f|\\ge t)\\le 2\\exp\\big(-2t^2/\\sum c_i^2\\big)$.
<em>Why it resembles Hoeffding:</em> a martingale / Azuma argument exposes one coordinate at a time; each step’s increment is bounded by $c_i$, yielding the same quadratic exponent. Full writeups: Boucheron–Lugosi–Massart; MIT 18.657 L3.''')}
{box("example", "Dictionary",
     '''Empirical CDF at fixed $t$: $c_i=1/n$. Bin packing number $B_n$ (MIT PS1): changing one package size changes the minimal bin count by at most 1, so $c_i=1$ and $\\sum c_i^2=n$.''')}
{box("whatif", "Large $c_i$?",
     '''If one coordinate can swing $f$ by $\\Theta(n)$, the exponent dies. Bounded differences is only useful when each $c_i$ is small.''')}
""",
            refs=[R_CONC, R_BLM, R_MIT_GC, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "invert-sample",
            "Hop 2: invert a tail → $n(\\varepsilon,\\delta)$",
            f"""
{box("think", "Orient",
     '''Concentration gives $\\mathbb{{P}}(\\mathrm{{bad}})\\le 2e^{{-2n\\varepsilon^2}}$. Learning / estimation asks the converse: how large must $n$ be so this is $\\le\\delta$?''')}
{box("step", "Algebra (*why*)",
     '''Want $2e^{{-2n\\varepsilon^2}}\\le\\delta$. Take $\\log$: $\\log 2 - 2n\\varepsilon^2 \\le \\log\\delta$, so
$2n\\varepsilon^2 \\ge \\log(2/\\delta)$, hence $n\\ge \\frac{{\\log(2/\\delta)}}{{2\\varepsilon^2}}$.
<em>Why $\\log(2/\\delta)$:</em> $\\log 2 - \\log\\delta = \\log(2/\\delta)$.''')}
{box("example", "Numbers",
     '''$\\varepsilon=0.1$, $\\delta=0.05$: $\\log(2/0.05)=\\log 40\\approx 3.69$, so $n\\ge 3.69/(2\\cdot 0.01)=184.5$ → $n\\ge 185$.''')}
{box("practice", "Practice",
     '''For majority-vote amplification with gap $\\gamma$, Hoeffding gives something like $2e^{{-2N\\gamma^2}}\\le\\varepsilon$. Solve for $N(\\gamma,\\varepsilon)$. (HW1 style.)''')}
{box("whatif", "Union-bound $\\delta/M$",
     '''Replace $\\delta$ by $\\delta/M$: $n\\ge \\frac{{\\log(2M/\\delta)}}{{2\\varepsilon^2}}$. The $\\log M$ is the finite-class price.''')}
""",
            refs=[R_NAJAFI, R_HW1, R_CONC],
        )
    )

    slides.append(
        slide(
            "playground-ladder",
            "Playground: compare ladder rates",
            f"""
{box("think", "Verify the arithmetic yourself",
     '''The platform loads a Pyodide playground (CoursePlayground). Edit $\\varepsilon$, $n$, and a variance proxy; compare Markov-style $1/(n)$ proxies, Chebyshev, and Hoeffding.''')}
<pre class="playground">
import math

eps = 0.1
n = 200
# Bernoulli(1/2): variance 1/4, so Var(mean)=1/(4n)
var_mean = 1.0 / (4 * n)

# Chebyshev: P(|mean-mu|>=eps) <= var / eps^2
cheb = min(1.0, var_mean / (eps ** 2))

# Hoeffding for [0,1] variables: 2 exp(-2 n eps^2)
hoeff = min(1.0, 2 * math.exp(-2 * n * eps ** 2))

# Crude Markov on |dev| needs E|dev| — use sqrt(var) as a loose stand-in for scale
markov_proxy = min(1.0, math.sqrt(var_mean) / eps)

print(f"n={{n}}, eps={{eps}}")
print(f"Chebyshev bound <= {{cheb:.6f}}")
print(f"Hoeffding bound <= {{hoeff:.6f}}")
print(f"scale/eps proxy (not a theorem) {{markov_proxy:.6f}}")
print("Invert Hoeffding for delta=0.05:", math.ceil(math.log(2 / 0.05) / (2 * eps ** 2)))
</pre>
{box("intuition", "What you should see",
     '''At moderate $n$, Hoeffding is tiny while Chebyshev is still $O(1/n)$. That gap is why bounded variables buy exponential tails.''')}
""",
            refs=[R_CONC, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "numeric-worked",
            "Worked numerical: Hoeffding vs Chebyshev",
            f"""
{box("example", "End-to-end numbers",
     '''Take $n=100$ i.i.d. bits in $[0,1]$, $\\varepsilon=0.1$.<br/>
Hoeffding: $2e^{{-2\\cdot 100\\cdot 0.01}}=2e^{{-2}}\\approx 2\\cdot 0.1353=0.2707$.<br/>
Chebyshev with $\\mathrm{{Var}}(X_i)\\le 1/4$: $\\mathrm{{Var}}(\\bar X)\\le 1/(400)$, bound $\\le (1/400)/0.01=0.25$.<br/>
Here Chebyshev looks slightly tighter numerically at this crude variance proxy — but raise $n$ to $400$: Hoeffding $2e^{{-8}}\\approx 0.00067$, Chebyshev $\\le 0.0625$. Exponential wins for large $n$.''')}
<svg viewBox="0 0 420 160" width="100%" height="160" role="img" aria-label="Schematic tail decay">
  <text x="10" y="20" font-size="12">schematic P(dev≥ε) vs n</text>
  <path d="M40,120 C80,110 120,90 200,50 C260,25 320,15 380,10" fill="none" stroke="#1a3a5c" stroke-width="2"/>
  <path d="M40,120 C100,100 180,80 380,55" fill="none" stroke="#6b1d1d" stroke-width="2"/>
  <text x="300" y="30" font-size="11" fill="#1a3a5c">Hoeffding</text>
  <text x="300" y="70" font-size="11" fill="#6b1d1d">Chebyshev</text>
</svg>
{box("whatif", "Wrong range $[a,b]$?",
     '''If variables are in $[0,10]$ not $[0,1]$, $(b-a)^2=100$ and the exponent becomes $2t^2/(100 n)$ for the mean — tails worsen by that factor. Always track the range.''')}
""",
            refs=[R_CONC, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "mit-hard-ps1-4",
            "Hard practice: MIT 18.657 PS1 Problem 4",
            f"""
{box("hwq", "Real OCW problem (Rigollet, Fall 2015)",
     '''<strong>Problem 4 — Concentration</strong> (local mirror + OCW PDF in refs).<br/>
(1) Packages $X_i\\in[0,1]$, $B_n=$ minimal number of unit bins. Show
$\\mathbb{{P}}(|B_n-\\mathbb{{E}}B_n|\\ge t)\\le 2e^{{-2t^2/n}}$.<br/>
(2) Vector means with $\\|X_i\\|\\le 1$, mean 0: sub-Gaussian tails / $O(1/\\sqrt{{n}})$ expectation bounds.<br/>
(3) Rademacher / self-normalized flavor with $V=n^{{-1}}\\sum X_i^2$.''')}
{box("hwsol", "Walkthrough sketch for (1)",
     '''$B_n=f(X_1,\\dots,X_n)$. Changing one package’s size can change the optimal packing by at most one bin (you can always open/close at most one extra bin for that item). So McDiarmid constants $c_i=1$, $\\sum c_i^2=n$, and the stated bound is exactly McDiarmid.
<em>Why not Hoeffding on a sum?</em> $B_n$ is not a sum of the $X_i$ — it is a nonlinear combinatorial functional; bounded differences is the right language.''')}
{box("intuition", "Vector part intuition",
     '''For (2), reduce norms carefully (often via a net or directly on $\\langle \\bar X, u\\rangle$ and union/integrate). The course takeaway: bounded vectors still concentrate; constants change with dimension/technique.''')}
{box("further", "Do not invent extras",
     '''Only this MIT PS1 Problem 4 is listed as a hard problem in the research pack for this module. Full statement: OCW / <code>sources/open/mit-18657-ps1.pdf</code>.''')}
""",
            refs=[R_MIT_GC, R_CONC, R_BLM],
        )
    )

    slides.append(
        slide(
            "hw-bridge-further",
            "HW1 bridge, quiz, further study",
            f"""
{box("hwq", "Samples from course HW1",
     '''1(e) McDiarmid/Hoeffding on $\\widehat{{F}}_n(t)$ with $c_i=1/n$.
4(c) Concentrate chromatic number with $c_i=1$.
6(b)–(c) Amplification: Hoeffding on majority, invert for $N(\\gamma,\\varepsilon)$.''')}
{box("result", "Ladder takeaway",
     '''Markov (mean) → Chebyshev (variance) → Chernoff/Hoeffding (MGF + bounds) → McDiarmid (Lipschitz of independents) → invert to $n(\\varepsilon,\\delta)$. Union bound adds $\\log M$ for finite classes.''')}
{box("further", "Further study",
     '''StatProofBook Markov/Chebyshev/Boole · Boucheron–Lugosi–Massart · concentration notes (local) · Mohri App. D · MIT 18.657 L3 (Azuma/Bernstein) · next modules: risk/ERM (07), GC (08), MoM (09).''')}
""",
            refs=[R_HW1, R_CONC, R_NAJAFI, R_MOHRI, R_VERSH, R_BLM],
            quiz=[
                {
                    "q": "Chebyshev’s inequality is obtained by applying Markov to which nonnegative random variable?",
                    "choices": [
                        "e^{sX}",
                        "(X−μ)²",
                        "|X−μ|",
                        "1_{X≥t}",
                    ],
                    "answer": "(X−μ)²",
                    "why": "P(|X−μ|≥t)=P((X−μ)²≥t²)≤E[(X−μ)²]/t².",
                },
                {
                    "q": "For i.i.d. X_i in [0,1], Hoeffding gives P(|X̄−EX̄|≥ε) ≤ ?",
                    "choices": [
                        "2e^{−2nε²}",
                        "e^{−nε}/ε",
                        "Var(X̄)/ε",
                        "2e^{−nε}",
                    ],
                    "answer": "2e^{−2nε²}",
                    "why": "∑(b_i−a_i)²=n for the sum, and the mean scales to 2exp(−2nε²).",
                },
                {
                    "q": "In MIT PS1 bin packing, why does McDiarmid apply with c_i=1?",
                    "choices": [
                        "B_n is a sum of X_i",
                        "Changing one package changes B_n by at most 1",
                        "Packages are Gaussian",
                        "Union bound over bins",
                    ],
                    "answer": "Changing one package changes B_n by at most 1",
                    "why": "Bounded differences need a Lipschitz-in-each-coordinate property, not linearity.",
                },
                {
                    "q": "Inverting 2e^{−2nε²}≤δ for n yields which leading term?",
                    "choices": [
                        "n ≥ log(2/δ)/(2ε²)",
                        "n ≥ δ/(2ε²)",
                        "n ≥ 2ε²/log(1/δ)",
                        "n ≥ ε² log(2/δ)",
                    ],
                    "answer": "n ≥ log(2/δ)/(2ε²)",
                    "why": "Take log: log 2 − 2nε² ≤ log δ ⇒ n ≥ log(2/δ)/(2ε²).",
                },
            ],
        )
    )

    dump_module(
        mid="06-concentration",
        title="06 · Concentration inequalities",
        order=6,
        slides=slides,
    )
    print(f"wrote 06-concentration ({len(slides)} slides)")


if __name__ == "__main__":
    build()
