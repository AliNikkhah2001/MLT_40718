#!/usr/bin/env python3
"""Deep-teaching rewrite: 04-probability (research pack → DEEP_TEACHING.md)."""
from __future__ import annotations

from _walkthrough_helpers import (
    box,
    dump_module,
    slide,
    R_NAJAFI,
    R_HW1,
    R_CONC,
    R_PROB_VID,
)

R_MEAN_LIN = {
    "id": "statproof-mean-lin",
    "label": "StatProofBook linearity",
    "url": "https://statproofbook.github.io/P/mean-lin.html",
}
R_VAR_ADD = {
    "id": "statproof-var-add",
    "label": "StatProofBook var additivity",
    "url": "https://statproofbook.github.io/P/var-add.html",
}
R_MARKOV = {
    "id": "statproof-markov",
    "label": "StatProofBook Markov",
    "url": "https://statproofbook.github.io/P/mark-ineq.html",
}
R_TOC = {
    "id": "statproof-toc",
    "label": "StatProofBook ToC",
    "url": "https://statproofbook.github.io/I/ToC.html",
}


def build() -> None:
    slides = []

    slides.append(
        slide(
            "ask-prob",
            "What do we need from probability?",
            f"""
{box("think", "What is this asking?",
     '''Every concentration and learning claim is a statement about random variables on a probability space.
We need a working dictionary: events, indicators, expectation, variance, independence/i.i.d., and the moment-generating function that unlocks Chernoff.''')}
{box("prereq", "Two-hop map",
     '''<strong>Hop 0:</strong> $(\\Omega,\\mathcal{{F}},\\mathbb{{P}})$, $\\mathbb{{E}}$, $\\mathrm{{Var}}$, indicators, MGF, i.i.d.<br/>
<strong>Hop 1:</strong> the triple $(\\Omega,\\mathcal{{F}},\\mathbb{{P}})$; $\\mathbb{{E}}[X]$, $\\mathrm{{Var}}(X)$, indicators; MGF.<br/>
<strong>Hop 2:</strong> linearity of expectation; independence ⇒ variance of sums; why MGF unlocks Chernoff.
You need hop 2 because Hoeffding’s product step is literally independence of MGFs, and Chebyshev needs $\\mathrm{{Var}}(\\bar X)=\\sigma^2/n$.''')}
{box("def", "Glossary preview",
     '''A <dfn>random variable</dfn> is a measurable function $X:\\Omega\\to\\mathbb{{R}}$. We define each object carefully below.''')}
""",
            refs=[R_NAJAFI, R_PROB_VID, R_TOC],
        )
    )

    slides.append(
        slide(
            "history-prob",
            "History & course applications",
            f"""
{box("think", "Arc",
     '''Expectation and variance are 18th–19th century probability. MGFs / Laplace transforms became the Chernoff method’s engine in the mid-20th century.
StatProofBook collects short proofs of linearity, variance additivity, and Markov — the same lemmas HW1 quietly uses.''')}
{box("result", "Applications",
     '''Course HW1 Problem 1(a)–(b) style warm-ups; all of modules 05–09. Outside: any statistical learning text’s probability appendix.''')}
{box("whatif", "Measure-theory rabbit hole?",
     '''Part 1 only needs discrete/continuous intuition plus indicator algebra. We will not build outer measures here.''')}
{box("intuition", "Why this module is the spine",
     '''Skip it and “apply Hoeffding” becomes cargo cult.''')}
""",
            refs=[R_TOC, R_NAJAFI, R_HW1],
        )
    )

    slides.append(
        slide(
            "hop2-linearity",
            "Hop 2: linearity of expectation",
            f"""
{box("def", "Glossary: linearity",
     '''For integrable $X,Y$ and scalars $a,b$: $\\mathbb{{E}}[aX+bY]=a\\mathbb{{E}}X+b\\mathbb{{E}}Y$. No independence required.''')}
{box("example", "Warm-up",
     '''Two indicators $\\mathbf{{1}}_A,\\mathbf{{1}}_B$: $\\mathbb{{E}}(\\mathbf{{1}}_A+\\mathbf{{1}}_B)=\\mathbb{{P}}(A)+\\mathbb{{P}}(B)$ even if $A,B$ overlap heavily.''')}
{box("step", "Local justification (discrete)",
     '''$\\mathbb{{E}}X=\\sum_\\omega X(\\omega)\\mathbb{{P}}(\\omega)$. Summing $aX+bY$ termwise pulls out $a,b$ — StatProofBook mean-lin.''')}
{box("whatif", "Confusing with variance?",
     '''Variance needs independence (or zero covariance) to add. Linearity never does. This is the most common Part-1 mix-up.''')}
{box("intuition", "You need this because…",
     '''Union bound proofs, empirical means, and risk $R(h)=\\mathbb{{E}}\\ell$ all use linearity constantly.''')}
{box("think", "Orient before I use it on HW",
     '''This hop is not a “trick” — it is the definition of expectation extended to finite combinations.
I am checking whether I may pull constants through $\\mathbb{{E}}$ and add contributions without assuming $X$ and $Y$ ignore each other.''')}
{box("example", "Warm-up with numbers",
     '''Roll one fair die: $X$ is the face, $\\mathbb{{E}}X=3.5$. Let $Y=X$ (perfectly dependent).
Still $\\mathbb{{E}}(2X+Y)=2\\mathbb{{E}}X+\\mathbb{{E}}Y=3\\times 3.5=10.5$, matching the brute-force average of $2x+x=3x$ over six outcomes.''')}
{box("step", "Continuous sketch",
     '''For a density $f_X$, $\\mathbb{{E}}[aX+bY]=\\int (ax+by)f_{{X,Y}}(x,y)\\,dx\\,dy$.
Factor $a$ and $b$ outside the integral and split the integral — the same algebra as discrete summation, only with integrals instead of sums.
<em>Why:</em> expectation is a weighted average; linear weights commute with averaging.''')}
{box("whatif", "Expectation undefined?",
     '''Linearity is stated for integrable random variables. Cauchy draws have no finite mean; I cannot invoke this identity to “cancel” diverging terms.
That limitation is why MoM (module 09) exists when the first moment itself is unstable.''')}
""",
            refs=[R_MEAN_LIN, R_TOC],
        )
    )

    slides.append(
        slide(
            "hop2-var-indep",
            "Hop 2: independence ⇒ Var of sums",
            f"""
{box("def", "Glossary: independence (r.v.s)",
     '''$X,Y$ independent if $\\mathbb{{P}}(X\\in A,Y\\in B)=\\mathbb{{P}}(X\\in A)\\mathbb{{P}}(Y\\in B)$ for measurable $A,B$ (equivalently, joint cdf factors).''')}
{box("step", "Variance additivity",
     '''If $X_1,\\dots,X_n$ independent with finite variances,
$\\mathrm{{Var}}(\\sum X_i)=\\sum\\mathrm{{Var}}(X_i)$ (StatProofBook var-add).
<em>Why:</em> cross terms $\\mathbb{{E}}[(X_i-\\mu_i)(X_j-\\mu_j)]=0$ for $i\\neq j$.''')}
{box("example", "i.i.d. mean",
     '''$\\mathrm{{Var}}(\\bar X)=\\sigma^2/n$. That single identity powers Chebyshev and MoM block variances.''')}
{box("whatif", "Dependent summands?",
     '''Cross terms may not vanish; $\\mathrm{{Var}}(\\sum X_i)$ can be much larger (or smaller). Do not write $\\sigma^2/n$ blindly.''')}
""",
            refs=[R_VAR_ADD, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "hop2-mgf-chernoff",
            "Hop 2: why MGF unlocks Chernoff",
            f"""
{box("def", "Glossary: MGF",
     '''$M_Z(s)=\\mathbb{{E}}[e^{{sZ}}]$ when finite. Log-MGF $\\psi(s)=\\log M_Z(s)$.''')}
{box("step", "Chernoff seed",
     '''For $s&gt;0$: $\\mathbb{{P}}(Z\\ge t)=\\mathbb{{P}}(e^{{sZ}}\\ge e^{{st}})\\le e^{{-st}}M_Z(s)$ by Markov on the nonnegative $e^{{sZ}}$.
Independence ⇒ $M_{{S}}(s)=\\prod M_{{X_i}}(s)$ for $S=\\sum X_i$.''')}
{box("example", "Coin sketch",
     '''Bernoulli($p$) has $M(s)=(1-p)+p e^{{s}}$. Products of these appear in coin-flip Chernoff bounds.''')}
{box("whatif", "MGF infinite?",
     '''Heavy tails (e.g. some Pareto) have no MGF in a neighborhood of 0. Fall back to Chebyshev/MoM if variance exists.''')}
{box("intuition", "Forward pointer",
     '''Module 06 optimizes $s$ and proves Hoeffding’s lemma. Here we only need the dictionary.''')}
""",
            refs=[R_MARKOV, R_CONC, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "hop1-space",
            "Hop 1: probability space $(\\Omega,\\mathcal{{F}},\\mathbb{{P}})$",
            f"""
{box("def", "Glossary: probability space",
     '''$\\Omega$ sample space; $\\mathcal{{F}}$ a $\\sigma$-algebra of events; $\\mathbb{{P}}:\\mathcal{{F}}\\to[0,1]$ a probability measure with $\\mathbb{{P}}(\\Omega)=1$ and countable additivity.''')}
{box("example", "Warm-up: coin",
     '''$\\Omega=\\{{H,T\\}}$, $\\mathbb{{P}}(H)=\\mathbb{{P}}(T)=1/2$. Event “heads” is $\\{{H\\}}$.''')}
{box("example", "Warm-up: two coins",
     '''$\\Omega=\\{{HH,HT,TH,TT\\}}$ with equal mass $1/4$ if fair independent coins.''')}
{box("whatif", "Hand-waving $\\Omega$?",
     '''For HW1 it is fine to think “random samples” without naming $\\Omega$, but indicators and almost-sure statements secretly live on one.''')}
{box("intuition", "Keep it light",
     '''We need the triple as vocabulary for “a.s.” and events $A_n$ in module 05.''')}
""",
            refs=[R_PROB_VID, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "hop1-expect-var",
            "Hop 1: expectation, variance, indicators",
            f"""
{box("def", "Glossary: expectation / variance / indicator",
     '''$\\mathbb{{E}}X$ is the mean (integral/sum of $X$ d$\\mathbb{{P}}$).
$\\mathrm{{Var}}(X)=\\mathbb{{E}}(X-\\mathbb{{E}}X)^2$.
$\\mathbf{{1}}_A(\\omega)=1$ if $\\omega\\in A$, else $0$, and $\\mathbb{{E}}\\mathbf{{1}}_A=\\mathbb{{P}}(A)$.''')}
{box("example", "Warm-up coin",
     '''Fair bit $X\\in\\{{0,1\\}}$: $\\mathbb{{E}}X=1/2$, $\\mathrm{{Var}}(X)=1/4$.''')}
{box("step", "Markov hook",
     '''For $X\\ge 0$, $\\mathbb{{P}}(X\\ge a)\\le\\mathbb{{E}}X/a$ (StatProofBook) — first concentration rung.''')}
{box("whatif", "Infinite expectation?",
     '''Cauchy has no mean; statements about $\\mathbb{{E}}X$ are meaningless. MoM hypotheses fail.''')}
{box("practice", "Practice",
     '''Write $\\mathbb{{P}}(X\\ge 3)$ as $\\mathbb{{E}}\\mathbf{{1}}_{{\\{{X\\ge 3\\}}}}$ for a score in $\\{{0,1,2,3,4\\}}$.''')}
""",
            refs=[R_MARKOV, R_MEAN_LIN, R_PROB_VID],
        )
    )

    slides.append(
        slide(
            "hop1-iid",
            "Hop 1: i.i.d. samples",
            f"""
{box("def", "Glossary: i.i.d.",
     '''Random variables are <strong>i.i.d.</strong> if they are independent and identically distributed (same law).''')}
{box("example", "Warm-up",
     '''$n$ fair coin flips: i.i.d. Bernoulli($1/2$). Empirical mean $\\bar X$ has mean $1/2$ and variance $1/(4n)$.''')}
{box("step", "Why learning assumes i.i.d.",
     '''Risk $\\mathbb{{E}}\\ell(h(X),Y)$ is defined under a data-generating distribution; the sample is modeled as i.i.d. draws from it. Dependence needs other tools.''')}
{box("whatif", "Identical but dependent?",
     '''Means can still behave, but variance formulas and Hoeffding’s product step fail. Time series / Markov data need mixing assumptions.''')}
""",
            refs=[R_NAJAFI, R_HW1, R_VAR_ADD],
        )
    )

    slides.append(
        slide(
            "diagram-indicator",
            "Diagram: indicator ↔ probability",
            f"""
{box("think", "Picture the dictionary",
     '''Events ↔ 0/1 random variables ↔ expectations as probabilities.''')}
<svg viewBox="0 0 440 130" width="100%" height="130" role="img" aria-label="Indicator diagram">
  <ellipse cx="90" cy="65" rx="60" ry="40" fill="#e8eef5" stroke="#1a3a5c"/>
  <text x="70" y="70" font-size="12">event A</text>
  <text x="170" y="70" font-size="14">→</text>
  <rect x="200" y="40" width="90" height="50" fill="#f5e8e8" stroke="#6b1d1d"/>
  <text x="210" y="70" font-size="12">1_A ∈ {{0,1}}</text>
  <text x="300" y="70" font-size="14">→</text>
  <text x="330" y="70" font-size="12">E[1_A]=P(A)</text>
</svg>
{box("example", "Numeric",
     '''If $\\mathbb{{P}}(A)=0.2$, then $\\mathbb{{E}}\\mathbf{{1}}_A=0.2$ and $\\mathrm{{Var}}(\\mathbf{{1}}_A)=0.2\\cdot 0.8=0.16$.''')}
{box("whatif", "Non-indicator nonnegative X?",
     '''Markov still applies, but $\\mathbb{{E}}X$ is no longer a probability.''')}
""",
            refs=[R_MARKOV, R_PROB_VID],
        )
    )

    slides.append(
        slide(
            "numeric-coin-mgf",
            "Worked numeric: coin MGF",
            f"""
{box("think", "Orient",
     '''Fair coin $X\\in\\{{0,1\\}}$, $p=1/2$. Compute $M(s)$ and a Chernoff-style upper bound seed for $S_n=\\sum_{{i=1}}^n X_i$.''')}
{box("step", "Steps",
     '''<ol>
<li>$M_X(s)=\\frac{{1}}{{2}}+\\frac{{1}}{{2}}e^{{s}}=\\frac{{1+e^{{s}}}}{{2}}$.</li>
<li>At $s=0$, $M=1$. At $s=\\log 2$, $M=(1+2)/2=1.5$.</li>
<li>For i.i.d. sum, $M_{{S_n}}(s)=[M_X(s)]^n$.</li>
<li>Chernoff: $\\mathbb{{P}}(S_n\\ge t)\\le e^{{-st}}[M_X(s)]^n$; optimize $s$ later in module 06.</li>
</ol>''')}
{box("example", "n=10, t=8, s=1",
     '''Bound $e^{{-8}}[(1+e)/2]^{{10}}$. $(1+e)/2\\approx 1.859$, $1.859^{{10}}\\approx 474$, $e^{{-8}}\\approx 0.000335$, product $\\approx 0.16$ (loose but legal).''')}
{box("whatif", "Centered variables?",
     '''Hoeffding often centers first; the MGF idea is identical.''')}
""",
            refs=[R_CONC, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "playground-mgf",
            "Playground: coin MGF numeric",
            f"""
{box("think", "Edit p and s",
     '''Print Bernoulli MGF and a crude Chernoff bound for the sum exceeding $t$.''')}
<pre class="playground">
import math

p = 0.5
s = 1.0
n = 10
t = 8.0
M = (1 - p) + p * math.exp(s)
bound = math.exp(-s * t) * (M ** n)
print(f"M(s)={{M:.6f}}")
print(f"Chernoff seed bound P(S>=t) <= {{bound:.6f}}")
print("try other s; smaller bound is better in this family")
</pre>
{box("practice", "Practice",
     '''Sweep $s\\in\\{{0.5,1,1.5,2\\}}$ and see which gives the smallest bound for $(n,t)=(10,8)$.''')}
""",
            refs=[R_CONC, R_PROB_VID],
        )
    )

    slides.append(
        slide(
            "hw-sample-prob",
            "HW sample & practice",
            f"""
{box("hwq", "Sample from HW1 Problem 1(a)–(b) spirit",
     '''Identify means/variances of empirical averages and rewrite events with indicators before applying Markov/Chebyshev.''')}
{box("practice", "Practice",
     '''$X_i$ i.i.d. with mean $\\mu$ variance $\\sigma^2$. What is $\\mathbb{{E}}\\bar X$ and $\\mathrm{{Var}}(\\bar X)$? Answers: $\\mu$ and $\\sigma^2/n$.''')}
{box("hwsol", "Pointer",
     '''Full tail arguments: module 06. Modes of convergence: 05. Risk as expectation of loss: 07.''')}
{box("whatif", "Using independence for linearity?",
     '''Unnecessary — linearity never needed it. Save independence for variance and MGFs.''')}
""",
            refs=[R_HW1, R_NAJAFI, R_MEAN_LIN],
        )
    )

    slides.append(
        slide(
            "quiz-further-prob",
            "Micro-quiz & further study",
            f"""
{box("result", "Takeaway",
     '''Spaces → indicators ↔ probabilities → linearity always / variance under independence → MGF product unlocks Chernoff.''')}
{box("further", "Further",
     '''StatProofBook ToC (mean-lin, var-add, Markov) · MIT 6.041-style intros · course Part 1 · module 05 next.''')}
""",
            refs=[R_TOC, R_MEAN_LIN, R_VAR_ADD, R_MARKOV, R_NAJAFI],
            quiz=[
                {
                    "q": "Linearity of expectation requires independence?",
                    "choices": ["Yes always", "No", "Only for indicators", "Only for Gaussians"],
                    "answer": "No",
                    "why": "E[aX+bY]=aEX+bEY with no independence hypothesis.",
                },
                {
                    "q": "For i.i.d. variance σ², Var(X̄) equals?",
                    "choices": ["σ²", "σ²/n", "nσ²", "σ/n"],
                    "answer": "σ²/n",
                    "why": "Independence ⇒ variances add; scale by 1/n².",
                },
                {
                    "q": "E[1_A] equals?",
                    "choices": ["0", "1", "P(A)", "Var(A)"],
                    "answer": "P(A)",
                    "why": "Indicator expectation is probability.",
                },
                {
                    "q": "Chernoff applies Markov to which nonnegative r.v. (s>0)?",
                    "choices": ["X−μ", "e^{sZ}", "(X−μ)²", "1/X"],
                    "answer": "e^{sZ}",
                    "why": "Exponential transform unlocks the MGF bound.",
                },
            ],
        )
    )

    dump_module(
        mid="04-probability",
        title="04 · Probability spaces & expectation",
        order=4,
        slides=slides,
    )

    # Topic-specific density (never re-run the banned Slow-down padder).
    from _unique_density_failed8 import apply_module, load_expand

    apply_module("04-probability", load_expand(), inject=True)
    print(f"wrote 04-probability ({len(slides)} slides)")


if __name__ == "__main__":
    build()
