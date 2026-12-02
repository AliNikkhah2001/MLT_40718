#!/usr/bin/env python3
"""Deep-teaching rewrite: 07-learning (research pack → DEEP_TEACHING.md)."""
from __future__ import annotations

from _walkthrough_helpers import (
    box,
    dump_module,
    slide,
    R_NAJAFI,
    R_HW1,
    R_UML,
    R_CONC,
    R_MOHRI,
)

R_BARTLETT = {
    "id": "bartlett-gc-notes",
    "label": "Bartlett Stat210b L9",
    "url": "https://www.stat.berkeley.edu/~bartlett/courses/2013spring-stat210b/notes/9notes.pdf",
}
R_MIT_L3 = {
    "id": "mit-18657-l3",
    "label": "MIT 18.657 L3",
    "url": "https://ocw.mit.edu/courses/18-657-mathematics-of-machine-learning-fall-2015/e1c43cdb5ad222e94adbdf639b12b395_MIT18_657F15_L3.pdf",
}


def build() -> None:
    slides = []

    slides.append(
        slide(
            "ask-learning",
            "What are risk, ERM, and uniform convergence asking?",
            f"""
{box("think", "What is this asking?",
     '''Supervised learning: pick a predictor $h$ from a class $\\mathcal{{H}}$ so that future loss is small.
The invisible target is the <strong>true risk</strong> $R(h)=\\mathbb{{E}}[\\ell(h(X),Y)]$.
We only see a sample, so we minimize the <strong>empirical risk</strong> $R_n(h)$ — that recipe is
<strong>ERM</strong>. The theoretical question is: when is $R(\\hat h)$ close to $\\inf_{{h\\in\\mathcal{{H}}}} R(h)$?''')}
{box("prereq", "Two-hop map",
     '''<strong>Hop 0:</strong> risk, empirical risk, ERM; pointwise vs simultaneous vs uniform deviation; finite $|\\mathcal{{H}}|$ bound with $\\log|\\mathcal{{H}}|$.<br/>
<strong>Hop 1:</strong> $R(h)=\\mathbb{{E}}\\ell$; $R_n$; $\\hat h\\in\\arg\\min R_n$; $\\sup_h |R-R_n|$.<br/>
<strong>Hop 2:</strong> i.i.d. samples; Hoeffding + union bound; the infinite fair-coin class where pointwise OK but uniform fails.
You need hop 2 because “ERM works” is not automatic — it needs a uniform deviation control.''')}
{box("def", "Glossary preview",
     '''<dfn>Loss</dfn> $\\ell$ scores a prediction against a label.
<dfn>Hypothesis class</dfn> $\\mathcal{{H}}$ is the set of allowed predictors.
We define each term carefully on the next slides.''')}
""",
            refs=[R_UML, R_NAJAFI, R_MIT_L3],
        )
    )

    slides.append(
        slide(
            "history-apps",
            "History & applications of ERM / PAC",
            f"""
{box("think", "Where the idea showed up",
     '''Empirical risk minimization is the mathematical name for “fit the training loss.”
The PAC (Probably Approximately Correct) framework of Valiant, and the modern textbook treatment in
Shalev-Shwartz & Ben-David <cite>Understanding Machine Learning</cite>, make precise what “works with high probability for large $n$” means.
MIT 18.657 L3 phrases the finite-dictionary theorem as
$R(\\hat h)\\le R(\\bar h)+\\sqrt{{2\\log(2M/\\delta)/n}}$ style bounds.''')}
{box("result", "Applications",
     '''Course: HW1 infinite-coins failure mode; finite $\\mathcal{{H}}$ sample complexity.
Outside: any training loop that minimizes average batch loss is ERM (or a stochastic cousin); generalization theory asks when that implies small true risk.''')}
{box("intuition", "Why not stop at LLN?",
     '''LLN says for each fixed $h$, $R_n(h)\\to R(h)$. ERM picks a data-dependent $\\hat h$.
You must control <em>all</em> $h$ (or a rich enough net) simultaneously — otherwise the minimizer can chase noise.''')}
""",
            refs=[R_UML, R_MIT_L3, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "hop2-iid",
            "Hop 2: i.i.d. samples",
            f"""
{box("def", "Glossary: i.i.d.",
     '''Random variables $Z_1,\\dots,Z_n$ are <strong>i.i.d.</strong> if they are independent and identically distributed — same law, no dependence between draws.''')}
{box("example", "Warm-up",
     '''Flip one coin $n$ times: outcomes are i.i.d. Bernoulli($p$). Average frequency $\\hat p$ concentrates around $p$ (module 06).
If instead the coin’s bias drifts over time, identical distribution fails and vanilla ERM analysis needs a rewrite.''')}
{box("intuition", "Why ERM proofs lean on i.i.d.",
     '''Empirical risk is an average of i.i.d. loss values $\\ell(h(X_i),Y_i)$ for fixed $h$. Independence → Hoeffding/Chernoff products; identical distribution → each term has mean $R(h)$.''')}
{box("whatif", "Dependent data?",
     '''Time series / Markov dependence break the product MGF step. There are extensions, but the basic finite-class proof in this module assumes i.i.d.''')}
""",
            refs=[R_NAJAFI, R_CONC],
        )
    )

    slides.append(
        slide(
            "hop1-true-risk",
            "Hop 1: true risk $R(h)$",
            f"""
{box("def", "Glossary: true risk",
     '''Fix a hypothesis $h$ and a loss $\\ell$. The <strong>true risk</strong> (population risk) is
$R(h)=\\mathbb{{E}}_{{(X,Y)\\sim \\mathcal{{D}}}}[\\ell(h(X),Y)]$ — the expected loss on a fresh draw from the data-generating distribution $\\mathcal{{D}}$.''')}
{box("example", "0–1 loss toy",
     '''Binary classification, $\\ell(\\hat y,y)=\\mathbf{{1}}_{{\\hat y\\ne y}}$. Then $R(h)=\\mathbb{{P}}(h(X)\\ne Y)$ — misclassification probability.
If $h$ is wrong 30% of the time on the population, $R(h)=0.3$ even if today’s training set looked perfect.''')}
{box("intuition", "Why we cannot compute $R$",
     '''$\\mathcal{{D}}$ is unknown. $R(h)$ is an expectation over a world we do not have in closed form — hence the need for $R_n$.''')}
{box("whatif", "Wrong loss?",
     '''If you train with squared loss but evaluate with 0–1, the ERM for squares need not be optimal for 0–1. Risk is always tied to a chosen $\\ell$.''')}
""",
            refs=[R_UML, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "hop1-empirical-erm",
            "Hop 1: empirical risk & ERM",
            f"""
{box("def", "Glossary: empirical risk",
     '''Given i.i.d. sample $S=((X_i,Y_i))_{{i=1}}^n$, the <strong>empirical risk</strong> of $h$ is
$R_n(h)=\\frac{{1}}{{n}}\\sum_{{i=1}}^n \\ell(h(X_i),Y_i)$.''')}
{box("def", "Glossary: ERM",
     '''An <strong>empirical risk minimizer</strong> is any $\\hat h\\in\\arg\\min_{{h\\in\\mathcal{{H}}}} R_n(h)$ (assume a minimizer exists for this module).''')}
{box("example", "Two classifiers",
     '''$\\mathcal{{H}}=\\{{h_0,h_1\\}}$, losses on 4 points: $R_n(h_0)=0.25$, $R_n(h_1)=0.5$. ERM returns $h_0$.
Whether $R(h_0)$ is actually smaller than $R(h_1)$ depends on generalization — next slides.''')}
{box("step", "Excess risk decomposition (MIT L3 style)",
     '''Write $R(\\hat h)-R(h^\\star)=
[R(\\hat h)-R_n(\\hat h)]+[R_n(\\hat h)-R_n(h^\\star)]+[R_n(h^\\star)-R(h^\\star)]$
with $h^\\star\\in\\arg\\min_{{\\mathcal{{H}}}} R$. The middle bracket is $\\le 0$ by ERM.
The outer brackets are controlled by $\\sup_h |R-R_n|$. <em>Why:</em> $|R(\\hat h)-R_n(\\hat h)|\\le\\sup|R-R_n|$, same for $h^\\star$.''')}
{box("whatif", "Multiple minimizers?",
     '''Any ERM works for the same uniform-deviation argument; you may still prefer tie-breaks for computation.''')}
""",
            refs=[R_MIT_L3, R_UML, R_BARTLETT],
        )
    )

    slides.append(
        slide(
            "hop1-uniform",
            "Hop 1: uniform deviation $\\sup_h |R-R_n|$",
            f"""
{box("def", "Glossary: uniform deviation",
     '''The random variable $\\Delta_n=\\sup_{{h\\in\\mathcal{{H}}}} |R(h)-R_n(h)|$ is the <strong>uniform deviation</strong> (or uniform error) of empirical risks.''')}
{box("think", "Pointwise vs simultaneous vs uniform",
     '''<strong>Pointwise:</strong> for one fixed $h$, $R_n(h)\\to R(h)$ (LLN).<br/>
<strong>Simultaneous (finite):</strong> for all $h$ in a finite list, max deviation small (union bound).<br/>
<strong>Uniform (possibly infinite):</strong> $\\Delta_n\\to 0$ in probability / a.s. — needs structure (GC, VC, Rademacher).''')}
{box("intuition", "Bartlett one-liner",
     '''Excess risk of ERM is at most $2\\Delta_n$ (up to the decomposition above). Controlling $\\Delta_n$ is the learning-theory job.''')}
<svg viewBox="0 0 440 150" width="100%" height="150" role="img" aria-label="Risk vs empirical risk cartoon">
  <text x="20" y="24" font-size="12">cartoon: R(h) curve vs R_n(h) wiggles</text>
  <path d="M30,110 Q120,40 220,70 T410,50" fill="none" stroke="#888" stroke-width="2"/>
  <path d="M30,100 Q110,55 200,90 T410,40" fill="none" stroke="#1a3a5c" stroke-width="2"/>
  <text x="320" y="30" font-size="11" fill="#888">R</text>
  <text x="320" y="100" font-size="11" fill="#1a3a5c">R_n</text>
</svg>
{box("whatif", "Only pointwise?",
     '''Pointwise convergence for each $h$ does <em>not</em> imply $\\Delta_n\\to 0$. HW1 infinite fair coins is the counterexample.''')}
""",
            refs=[R_BARTLETT, R_UML, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "hop2-hoeffding-union",
            "Hop 2: Hoeffding + union → finite $|\\mathcal{{H}}|$",
            f"""
{box("think", "Orient",
     '''Assume losses in $[0,1]$ and $\\mathcal{{H}}=\\{{h_1,\\dots,h_M\\}}$ finite. Derive a high-probability uniform bound.''')}
{box("step", "Derivation",
     '''<ol>
<li>Fix $h_j$. Hoeffding: $\\mathbb{{P}}(|R(h_j)-R_n(h_j)|\\ge\\varepsilon)\\le 2e^{{-2n\\varepsilon^2}}$.</li>
<li>Union bound over $j=1..M$: $\\mathbb{{P}}(\\exists j:\\,|R-R_n|\\ge\\varepsilon)\\le 2M e^{{-2n\\varepsilon^2}}$.</li>
<li>Set $2M e^{{-2n\\varepsilon^2}}\\le\\delta$ ⇒ $\\varepsilon\\ge\\sqrt{{\\frac{{\\log(2M/\\delta)}}{{2n}}}}$. <em>Why log:</em> invert as in module 06 with $\\delta\\leftarrow\\delta$ and leading $2M$.</li>
</ol>''')}
{box("result", "Finite-class guarantee (MIT L3 flavor)",
     '''With probability $\\ge 1-\\delta$, for every $h\\in\\mathcal{{H}}$, $|R(h)-R_n(h)|\\le\\sqrt{{\\log(2M/\\delta)/(2n)}}$,
hence $R(\\hat h)\\le R(h^\\star)+2\\sqrt{{\\log(2M/\\delta)/(2n)}}$.''')}
{box("example", "Numbers",
     '''$M=1000$, $\\delta=0.01$, $n=5000$: $\\log(2\\cdot 1000/0.01)=\\log(2\\cdot 10^5)\\approx 12.2$,
$\\varepsilon\\approx\\sqrt{{12.2/(10000)}}\\approx 0.035$.''')}
{box("whatif", "$M=2^n$?",
     '''$\\log M = n\\log 2$ forces $\\varepsilon$ not to vanish unless you change the method — too many hypotheses for this crude union.''')}
{box("intuition", "Why union is the tax, not the hard part",
     '''Hoeffding for one fixed hypothesis is already in module 06. The learning twist is only that ERM looks at all M of them before choosing.
Union bound is crude — it pretends the bad events could all happen at once — but for a finite dictionary it is honest and gives the familiar square-root log-M rate.
When I rewrite the invert step on scratch paper I always circle the 2M first, then dig out the log; skipping that is how the constants get mangled on homework.''')}
{box("corner", "What if losses are correlated across h?",
     '''They usually are: two similar classifiers have similar losses on the same sample. Union bound ignores that dependence and still upper-bounds the probability.
Sharper tools (chaining, Rademacher) recover dependence structure later; for Part 1 the point is that finiteness alone already closes the ERM argument.''')}
""",
            refs=[R_MIT_L3, R_CONC, R_UML],
        )
    )

    slides.append(
        slide(
            "infinite-coins",
            "Corner: infinite fair coins (pointwise OK, uniform fails)",
            f"""
{box("hwq", "Course / HW1-style failure mode",
     '''Imagine hypotheses indexed by $t\\in[0,1]$ that “look for” a rare pattern, or the classic countable class of “threshold after seeing a particular infinite sequence of fair bits.”
The research/course point: you can have $R_n(h)\\to R(h)$ for each fixed $h$, yet $\\sup_h |R_n-R|$ stays order 1 because the supremum can always pick a hypothesis that overfits the sample.''')}
{box("example", "Finite warm-up that already smells like trouble",
     '''Let $\\mathcal{{H}}_m$ have $m$ hypotheses, each a distinct “memorizer” of one of $m$ patterns with true risk $1/2$ (fair noise).
Empirical risk of the lucky pattern that matched the sample can be near 0 while true risk stays $1/2$. As $m\\to\\infty$ with $n$ fixed, uniform deviation refuses to shrink.''')}
{box("intuition", "Why finite $|\\mathcal{{H}}|$ saved us",
     '''Union bound needed a finite $M$. Without finiteness or other capacity control (VC dimension, Rademacher complexity — Part 2), ERM can chase ghosts.''')}
{box("whatif", "Does GC contradict this?",
     '''Glivenko–Cantelli classes are special infinite classes where uniform convergence <em>does</em> hold. Threshold classifiers on $\\mathbb{{R}}$ with 0–1 loss relate to GC for indicators — structure matters.''')}
""",
            refs=[R_HW1, R_UML, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "numeric-finite-class",
            "Worked numerical: finite-class sample size",
            f"""
{box("example", "End-to-end design question",
     '''Want $\\varepsilon=0.05$, $\\delta=0.01$, $M=|\\mathcal{{H}}|=50$, losses in $[0,1]$.
From $2M e^{{-2n\\varepsilon^2}}\\le\\delta$:
$n\\ge \\frac{{\\log(2M/\\delta)}}{{2\\varepsilon^2}}=\\frac{{\\log(2\\cdot 50/0.01)}}{{2\\cdot 0.0025}}=\\frac{{\\log(10000)}}{{0.005}}$.
$\\log(10000)\\approx 9.21$ (natural log), so $n\\ge 1842$.''')}
{box("step", "Check",
     '''Plug back: $2\\cdot 50\\cdot e^{{-2\\cdot 1842\\cdot 0.0025}}=100\\cdot e^{{-9.21}}\\approx 100\\cdot 0.0001=0.01=\\delta$. ✓''')}
{box("practice", "Practice",
     '''Repeat for $M=1$ (single hypothesis). You should recover the plain Hoeffding invert $n\\ge\\log(2/\\delta)/(2\\varepsilon^2)$ — the $\\log M$ term vanishes into $\\log 2$.''')}
{box("intuition", "Why I bother plugging numbers",
     '''Symbolic big-O hides whether n is hundreds or tens of thousands. After I solve for n I force myself to plug back into the exponential and check that the union bound actually hits delta.
That habit catches ln-vs-log10 mistakes and missing factors of two. On design questions the grader cares that you inverted the same inequality you would use for analysis, only solving for n instead of epsilon.''')}
{box("whatif", "What if delta is tiny?",
     '''Pushing delta from 0.01 down to 1e-6 only multiplies the log term; n grows slowly. That is the good news of exponential tails.
Pushing epsilon from 0.05 to 0.01 multiplies n by about 25 — quadratic pain. Capacity M sits in the log, so dictionary size is rarely the dominant cost compared with wanting a tight epsilon.''')}
""",
            refs=[R_UML, R_MIT_L3, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "playground-sample-complexity",
            "Playground: finite-|H| sample complexity",
            f"""
{box("think", "Orient the calculator like a design problem",
     '''This cell inverts the same Hoeffding–union inequality we derived for finite dictionaries: given a target uniform accuracy epsilon, a confidence delta, and a dictionary size M, it returns the smallest n that makes the union bound at most delta.
I treat it as a design desk, not a black box — change one knob at a time. First bump M by ten and watch n barely move (log capacity). Then halve epsilon and watch n roughly quadruple (quadratic accuracy). Finally shrink delta by a factor of e and check that n only picks up about 1/(2 epsilon squared) extra samples.
The printed “achieved union bound” line is the honesty check: after ceiling n you should land at or under the requested delta. If you ever see the bound overshoot, you probably used log10 or forgot the leading 2M inside the log.''')}
<pre class="playground">
import math

M = 50
eps = 0.05
delta = 0.01

n = math.ceil(math.log(2 * M / delta) / (2 * eps ** 2))
# verify
bound = 2 * M * math.exp(-2 * n * eps ** 2)
print(f"M={{M}}, eps={{eps}}, delta={{delta}}")
print(f"required n >= {{n}}")
print(f"achieved union bound ≈ {{bound:.6f}} (target delta={{delta}})")
print(f"log|H| price: log(M)={{math.log(M):.3f}} nats")
</pre>
{box("intuition", "Read the output",
     '''Increasing $M$ by a factor $e$ adds about $1/(2\\varepsilon^2)$ samples — logarithmic in capacity, quadratic in $1/\\varepsilon$.''')}
""",
            refs=[R_UML, R_CONC],
        )
    )

    slides.append(
        slide(
            "diagram-decomp",
            "Diagram: excess-risk decomposition",
            f"""
{box("think", "Picture the three terms",
     '''ERM analysis is bookkeeping: generalization gap at $\\hat h$, optimism of ERM on the sample, generalization gap at $h^\\star$.''')}
<svg viewBox="0 0 480 180" width="100%" height="180" role="img" aria-label="Excess risk bars">
  <rect x="40" y="40" width="120" height="40" fill="#e8eef4" stroke="#1a3a5c"/>
  <text x="50" y="65" font-size="11">R(ĥ)−R_n(ĥ)</text>
  <rect x="160" y="40" width="140" height="40" fill="#f6ebe7" stroke="#6b1d1d"/>
  <text x="170" y="65" font-size="11">R_n(ĥ)−R_n(h*)</text>
  <rect x="300" y="40" width="140" height="40" fill="#e8eef4" stroke="#1a3a5c"/>
  <text x="310" y="65" font-size="11">R_n(h*)−R(h*)</text>
  <text x="40" y="120" font-size="12">middle ≤ 0 by ERM; sides ≤ Δ_n each ⇒ excess ≤ 2Δ_n</text>
  <text x="40" y="150" font-size="12">Δ_n = sup_h |R(h)−R_n(h)|</text>
</svg>
{box("intuition", "Why 2Δ_n",
     '''Each side term $\\le\\Delta_n$ in absolute value; middle nonpositive. So $R(\\hat h)-R(h^\\star)\\le 2\\Delta_n$.''')}
{box("whatif", "Approximate ERM?",
     '''If you only $\\eta$-minimize empirical risk, add $\\eta$ to the middle term — optimization error appears explicitly.''')}
""",
            refs=[R_BARTLETT, R_MIT_L3],
        )
    )

    slides.append(
        slide(
            "proof-sourced",
            "Proof pointer: finite dictionary (sourced)",
            f"""
{box("step", "Local writeup aligned with MIT L3 / UML",
     '''Assume $\\ell\\in[0,1]$, $|\\mathcal{{H}}|=M$. For each $h$, losses $\\ell(h(X_i),Y_i)$ are i.i.d. in $[0,1]$ with mean $R(h)$.
Hoeffding ⇒ two-sided exponential tail. Union bound ⇒ factor $M$. Invert ⇒
$\\mathbb{{P}}\\big(\\Delta_n &gt; \\sqrt{{\\log(2M/\\delta)/(2n)}}\\big)\\le\\delta$.
Combine with excess-risk decomposition.''')}
{box("further", "Where to read more",
     '''UML finite hypothesis classes / PAC chapters · MIT 18.657 L3 · Bartlett notes on why GC matters for ERM · course Part 1 lesson.''')}
{box("practice", "Textbook-style practice",
     '''(UML-style) Prove that if $\\Delta_n\\le\\varepsilon$ then $R(\\hat h)\\le \\inf_{{\\mathcal{{H}}}} R + 2\\varepsilon$. Write the three-line decomposition without quoting a theorem name as a black box.''')}
""",
            refs=[R_UML, R_MIT_L3, R_BARTLETT, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "quiz-further-learning",
            "Micro-quiz & further study",
            f"""
{box("result", "Takeaway",
     '''ERM succeeds when empirical risks track true risks <em>uniformly</em> over $\\mathcal{{H}}$.
Finite classes: Hoeffding + union → $\\varepsilon\\asymp\\sqrt{{\\log(M/\\delta)/n}}$.
Infinite classes need more structure; pointwise LLN alone is not enough.''')}
{box("further", "Next",
     '''Module 08: Glivenko–Cantelli — a canonical infinite class (CDFs) where uniform convergence holds.
Module 09: median of means — robust mean estimation when tails are heavy.''')}
{box("practice", "Self-drill before flipping answers",
     '''Without looking: write the three-term excess-risk identity, mark which term is nonpositive by ERM, and state the finite-class epsilon in terms of M, n, and delta.
Then name one infinite class where uniform convergence still holds (hint: next module) and one cartoon where pointwise LLN holds but the supremum does not.
If either story feels fuzzy, revisit the uniform-deviation slide before moving on.''')}
{box("intuition", "What I want burned into memory",
     '''Training loss is R_n; the thing we actually care about is R. ERM couples them only through a uniform gap.
Finite hypothesis classes pay a logarithmic capacity price; infinite classes without structure can refuse to pay any finite price. That single contrast is the whole Part 1 learning punchline.''')}
""",
            refs=[R_UML, R_NAJAFI, R_HW1, R_MOHRI],
            quiz=[
                {
                    "q": "In the excess-risk decomposition, why is R_n(ĥ)−R_n(h*) ≤ 0?",
                    "choices": [
                        "By Hoeffding",
                        "Because ĥ minimizes empirical risk",
                        "By Markov",
                        "Because losses are bounded",
                    ],
                    "answer": "Because ĥ minimizes empirical risk",
                    "why": "ERM means R_n(ĥ) ≤ R_n(h) for every h, including h*.",
                },
                {
                    "q": "Finite |H|=M, losses in [0,1]. Uniform ε with prob ≥1−δ scales as?",
                    "choices": [
                        "√(log(M/δ)/n)",
                        "M/n",
                        "1/log n",
                        "δ/M",
                    ],
                    "answer": "√(log(M/δ)/n)",
                    "why": "Hoeffding + union invert to ε ≥ √(log(2M/δ)/(2n)).",
                },
                {
                    "q": "What fails in the infinite fair-coins / overfit-capable class story?",
                    "choices": [
                        "Pointwise LLN for each fixed h",
                        "Uniform convergence of R_n to R",
                        "i.i.d. sampling",
                        "Existence of R(h)",
                    ],
                    "answer": "Uniform convergence of R_n to R",
                    "why": "Each fixed h concentrates, but the supremum over a too-rich class need not.",
                },
                {
                    "q": "True risk R(h) is best described as:",
                    "choices": [
                        "Average loss on the training set",
                        "Expected loss on a fresh draw from D",
                        "VC dimension of H",
                        "The ERM output",
                    ],
                    "answer": "Expected loss on a fresh draw from D",
                    "why": "R(h)=E[ℓ(h(X),Y)] under the data-generating distribution.",
                },
            ],
        )
    )

    dump_module(
        mid="07-learning",
        title="07 · Risk, ERM, pointwise vs uniform",
        order=7,
        slides=slides,
    )
    print(f"wrote 07-learning ({len(slides)} slides)")


if __name__ == "__main__":
    build()
