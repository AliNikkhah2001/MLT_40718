#!/usr/bin/env python3
"""Deep-teaching rewrite: 01-calculus (research pack → DEEP_TEACHING.md)."""
from __future__ import annotations

from _walkthrough_helpers import (
    box,
    dump_module,
    slide,
    R_NAJAFI,
    R_HW1,
    R_CONC,
    R_CALC_VID,
)

R_BLM = {
    "id": "boucheron-concentration",
    "label": "Boucheron–Lugosi–Massart",
    "url": "https://stephane-v-boucheron.fr/publication/mr-3185193/",
}
R_MIT = {
    "id": "mit-18657-hub",
    "label": "MIT 18.657 OCW",
    "url": "https://ocw.mit.edu/courses/18-657-mathematics-of-machine-learning-fall-2015/",
}


def build() -> None:
    slides = []

    slides.append(
        slide(
            "ask-calc",
            "What do we need from calculus?",
            f"""
{box("think", "What is this asking?",
     '''HW1 never asks you to compute a fancy derivative for its own sake. It asks whether a series of
tail probabilities is summable, and (once) to minimize a Chernoff exponent over a scalar $s&gt;0$.
Three skills matter: remainders of nonnegative series, “exponential beats polynomial,” and one-variable minimization of $g(s)=-st+\\psi(s)$.''')}
{box("prereq", "Two-hop map",
     '''<strong>Hop 0:</strong> series tails for BC; exp vs poly; Chernoff dial $s$.<br/>
<strong>Hop 1:</strong> sequence/series convergence; exp dominates polynomials; $d/ds$ of an MGF / Chernoff exponent.<br/>
<strong>Hop 2:</strong> derivatives of $\\log$ and $\\exp$; geometric series sum; why we minimize the Chernoff upper bound.
You need hop 2 because “set the derivative to zero” is meaningless if $\\log$/$\\exp$ derivatives are foggy.''')}
{box("def", "Glossary preview",
     '''A <dfn>series</dfn> $\\sum a_n$ converges when partial sums settle.
A <dfn>Chernoff exponent</dfn> is the optimized $-st+\\log\\mathbb{{E}}e^{{sZ}}$ (or an upper bound on it).''')}
""",
            kicker="Series tails for Borel–Cantelli; one-variable calculus for Chernoff.",
            refs=[R_NAJAFI, R_CALC_VID, R_CONC],
        )
    )

    slides.append(
        slide(
            "history-calc",
            "History: Chernoff’s dial and course use",
            f"""
{box("think", "Where the calculus showed up",
     '''Chernoff (1952) applied Markov to $e^{{sX}}$ and optimized $s$ — ordinary one-variable calculus turned a free parameter into the sharpest bound in that exponential family.
Hoeffding (1963) and modern concentration books (Boucheron–Lugosi–Massart) still end proofs with “choose $s=\\ldots$” or an equivalent Legendre-transform view.''')}
{box("result", "Applications (course + outside)",
     '''Course: invert Hoeffding/McDiarmid to $n(\\varepsilon,\\delta)$; BC I on $\\sum e^{{-cn}}$. Outside: large-deviations rate functions; MIT 18.657-style homework optimizing exponents.''')}
{box("whatif", "Skipping the optimization?",
     '''Any fixed $s&gt;0$ still gives a valid Chernoff bound — just usually worse. Homework “sharp constant” answers expect the critical $s$.''')}
{box("intuition", "Why this module is short but mandatory",
     '''You are not relearning all of calculus. You are drilling the two moves Part 1 actually uses.''')}
""",
            refs=[R_BLM, R_CONC, R_MIT, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "hop2-log-exp",
            "Hop 2: derivatives of exp and log",
            f"""
{box("def", "Glossary: derivative of exp / log",
     '''$\\frac{{d}}{{dx}}e^{{x}}=e^{{x}}$. For $x&gt;0$, $\\frac{{d}}{{dx}}\\log x=1/x$ (natural log). Chain rule: $\\frac{{d}}{{ds}}e^{{sZ}}=Z e^{{sZ}}$ pathwise when $Z$ is a fixed number.''')}
{box("example", "Warm-up numbers",
     '''$\\log(e^3)=3$. Derivative of $\\log(1+s)$ at $s=0$ is $1$. Derivative of $e^{{2s}}$ at $s=0$ is $2$.''')}
{box("step", "Why this hop exists",
     '''Chernoff’s $g(s)=-st+\\psi(s)$ with $\\psi(s)=\\log\\mathbb{{E}}e^{{sZ}}$ needs $\\psi'(s)=\\mathbb{{E}}[Z e^{{sZ}}]/\\mathbb{{E}}e^{{sZ}}$ (tilted mean). Even when we only upper-bound $\\psi$, we differentiate the bound.''')}
{box("whatif", "Log base 2?",
     '''Change-of-base only rescales; ML notes almost always mean $\\ln$ inside MGFs. Using $\\log_2$ without converting breaks the $e^{{sZ}}$ Markov step.''')}
{box("intuition", "You need this because…",
     '''“Set $g'(s)=0$” is the whole Chernoff dial. Without $\\exp'/\\log'$, that sentence is a ritual.''')}
""",
            refs=[R_CALC_VID, R_CONC],
        )
    )

    slides.append(
        slide(
            "hop2-geometric",
            "Hop 2: geometric series sum",
            f"""
{box("def", "Glossary: geometric series",
     '''For $|r|&lt;1$, $\\sum_{{n=0}}^\\infty r^n=1/(1-r)$. Partial sum $\\sum_{{n=0}}^{{N-1}}r^n=(1-r^N)/(1-r)$.''')}
{box("example", "Warm-up",
     '''$r=1/2$: sum $=2$. $r=e^{{-1}}\\approx 0.367$: sum $=1/(1-e^{{-1}})\\approx 1.58$. $r=1$: formula illegal — terms do not go to 0.''')}
{box("step", "Link to tails",
     '''$\\sum_{{n\\ge 1}}e^{{-cn}}=e^{{-c}}/(1-e^{{-c}})&lt;\\infty$ for $c&gt;0$. That is exactly the BC I fuel when Hoeffding gives $e^{{-\\Theta(n)}}$ probabilities.''')}
{box("whatif", "Ratio $\\ge 1$?",
     '''Series diverges. If your “tail probability” is only $1/n$, BC I stays silent — geometric structure is doing real work.''')}
{box("practice", "Practice",
     '''Does $\\sum_n e^{{-2n(0.1)^2}}$ converge? Yes — ratio $e^{{-0.02}}&lt;1$.''')}
""",
            refs=[R_CALC_VID, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "hop1-series",
            "Hop 1: sequences, series, remainders",
            f"""
{box("think", "Orient",
     '''A series $\\sum a_n$ of nonnegative terms converges iff the remainder $R_N=\\sum_{{n\\ge N}}a_n\\to 0$. Borel–Cantelli I cares about whether $\\sum \\mathbb{{P}}(A_n)&lt;\\infty$.''')}
{box("example", "Warm-up — three series that decide HW1",
     '''<ul>
<li>$\\sum 1/n^2$ — converges (p-series, $p=2&gt;1$).</li>
<li>$\\sum 1/n$ — diverges (harmonic).</li>
<li>$\\sum e^{{-cn}}$ for fixed $c&gt;0$ — geometric with ratio $e^{{-c}}&lt;1$, converges.</li>
</ul>''')}
{box("intuition", "Why these three",
     '''BC I fires on the first and third. On the second it stays silent — that is why $1/n$ tails are not enough to promote concentration to almost-sure statements.''')}
{box("whatif", "Remainder does not go to 0?",
     '''Then infinitely many “budget” remains — you cannot conclude only finitely many events occur a.s. via BC I.''')}
{box("step", "Local reminder",
     '''Nonnegative terms ⇒ convergence is about partial sums being bounded. No alternating-series tricks needed for HW1.''')}
""",
            refs=[R_NAJAFI, R_CALC_VID],
        )
    )

    slides.append(
        slide(
            "hop1-exp-poly",
            "Hop 1: exponentials dominate polynomials",
            f"""
{box("think", "Orient",
     '''For any fixed $k$ and $c&gt;0$: $n^k e^{{-cn}}\\to 0$ and $\\sum_n n^k e^{{-cn}}&lt;\\infty$.''')}
{box("example", "Numeric feel",
     '''Compare $n=50$: $50^2=2500$, $e^{{-0.02\\cdot 50}}=e^{{-1}}\\approx 0.37$, product $\\approx 925$ for a slow rate; at $n=500$, $e^{{-10}}$ crushes $500^2$. The exponential eventually wins.''')}
{box("step", "Why this matters in GC",
     '''Hoeffding + union over a growing grid of size $m=n$ still leaves a summable series $\\sum_n n\\,e^{{-2n\\varepsilon^2}}&lt;\\infty$ for fixed $\\varepsilon&gt;0$, so Borel–Cantelli I applies in Glivenko–Cantelli arguments.''')}
{box("whatif", "What if $\\varepsilon=\\varepsilon_n\\to 0$?",
     '''If $\\varepsilon_n$ shrinks too fast (say $1/\\sqrt{{n}}$), the exponent $-2n\\varepsilon_n^2$ may stay order-1 and the series may diverge. Uniform GC needs a carefully chosen discretization rate.''')}
{box("intuition", "You need this because…",
     '''Union bounds introduce polynomial factors in $n$; exponential tails eat them.''')}
""",
            refs=[R_NAJAFI, R_CONC, R_CALC_VID],
        )
    )

    slides.append(
        slide(
            "hop1-chernoff-opt",
            "Hop 1: optimizing a Chernoff bound",
            f"""
{box("think", "Orient",
     '''In the Chernoff method you minimize $g(s)=-st+\\psi(s)$ over $s&gt;0$. That is ordinary one-variable calculus: set $g'(s)=0$ when a minimum exists.''')}
{box("def", "Glossary: why minimize?",
     '''Markov on $e^{{sZ}}$ gives $\\mathbb{{P}}(Z\\ge t)\\le e^{{-st}}\\mathbb{{E}}e^{{sZ}}=e^{{g(s)}}$. Every $s&gt;0$ is legal; the smallest upper bound in this family is $\\inf_{{s&gt;0}} e^{{g(s)}}$.''')}
{box("example", "Warm-up (Gaussian-style bound)",
     '''Suppose $\\psi(s)=s^2\\sigma^2/2$. Then $g'(s)=-t+s\\sigma^2$. Critical point $s^*=t/\\sigma^2$. Plug back: $g(s^*)=-t^2/(2\\sigma^2)$. The tail becomes $e^{{-t^2/(2\\sigma^2)}}$.''')}
{box("step", "Pattern (Hoeffding)",
     '''For Hoeffding, $\\psi(s)\\le s^2\\sum(b_i-a_i)^2/8$-style bounds produce optimal $s\\propto t$, and substituting yields a quadratic exponent $-2t^2/\\sum(b_i-a_i)^2$. You do not need multivariable calculus for HW1.''')}
{box("whatif", "No critical point in $(0,\\infty)$?",
     '''Check endpoints / domain where the MGF exists. Sometimes the best $s$ is at the boundary of the MGF’s existence interval.''')}
""",
            refs=[R_CONC, R_BLM, R_CALC_VID],
        )
    )

    slides.append(
        slide(
            "diagram-series",
            "Diagram: which series feed BC I?",
            f"""
{box("think", "Picture the decision",
     '''BC I needs $\\sum \\mathbb{{P}}(A_n)&lt;\\infty$. Concentration often supplies $\\mathbb{{P}}(A_n)\\le 2e^{{-2n\\varepsilon^2}}$ or $O(1/n^2)$. Harmonic $1/n$ is the classic trap.''')}
<svg viewBox="0 0 480 160" width="100%" height="160" role="img" aria-label="Series convergence schematic">
  <text x="10" y="20" font-size="12">schematic a_n vs n (log feel)</text>
  <path d="M40,40 C120,50 200,80 400,130" fill="none" stroke="#6b1d1d" stroke-width="2"/>
  <path d="M40,50 C100,55 160,70 400,90" fill="none" stroke="#888" stroke-width="2"/>
  <path d="M40,60 C80,90 120,130 200,145" fill="none" stroke="#1a3a5c" stroke-width="2"/>
  <text x="300" y="40" font-size="11" fill="#6b1d1d">1/n (diverges)</text>
  <text x="300" y="75" font-size="11" fill="#555">1/n² (OK)</text>
  <text x="220" y="155" font-size="11" fill="#1a3a5c">e^(-cn) (OK)</text>
</svg>
{box("example", "Numeric",
     '''Partial sums of $1/n$ up to $N=1000$ are about $\\log 1000\\approx 6.9$ (harmonic) — still growing. Partial sums of $e^{{-0.02 n}}$ settle quickly.''')}
{box("whatif", "Poly × exp",
     '''$n e^{{-cn}}$ still converges for $c&gt;0$ — the diagram’s exponential curve wins against poly growth.''')}
{box("result", "Put together",
     '''Before quoting BC I on HW1, name the series and check summability with this picture in mind.''')}
""",
            refs=[R_NAJAFI, R_CONC],
        )
    )

    slides.append(
        slide(
            "numeric-chernoff-dial",
            "Worked numeric: Chernoff dial for $\\psi(s)=s^2/2$",
            f"""
{box("think", "Orient",
     '''Take $t=2$, $\\psi(s)=s^2/2$ (as if $\\sigma=1$). We compute $g(s)=-2s+s^2/2$ at a few $s$ and at the critical point.''')}
{box("step", "Steps + why",
     '''<ol>
<li>$g'(s)=-2+s$. Critical point $s^*=2$. <em>Why:</em> set derivative to 0.</li>
<li>$g(2)=-4+2=-2$. Bound $e^{{g}}=e^{{-2}}\\approx 0.135$.</li>
<li>At $s=1$: $g(1)=-2+0.5=-1.5$, $e^{{-1.5}}\\approx 0.223$ — worse.</li>
<li>At $s=3$: $g(3)=-6+4.5=-1.5$, again worse. The critical point is best in this family.</li>
</ol>''')}
{box("example", "Compare to Chebyshev-style",
     '''If $\\mathrm{{Var}}=1$, Chebyshev at $t=2$ gives $1/4=0.25$, larger than $0.135$. Same spirit as “MGF methods beat variance-only bounds when the MGF exists.”''')}
{box("whatif", "t=0?",
     '''Trivial event; optimizing $s$ is pointless. Always keep $t&gt;0$.''')}
{box("result", "Put together",
     '''$\\boxed{{s^*=t/\\sigma^2,\\; \\mathbb{{P}}(Z\\ge t)\\le e^{{-t^2/(2\\sigma^2)}}}}$ under the quadratic $\\psi$ bound.''')}
""",
            refs=[R_CONC, R_BLM, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "playground-chernoff",
            "Playground: Chernoff dial",
            f"""
{box("think", "Turn the dial",
     '''Edit $t$ and a grid of $s$ values. Print $g(s)=-t s + s^2/2$ and highlight the best grid point versus the closed-form $s^*=t$.''')}
<pre class="playground">
import math

t = 2.0
sigma2 = 1.0
s_star = t / sigma2
g = lambda s: -t * s + (s ** 2) * sigma2 / 2
print("s*", s_star, "g*", g(s_star), "bound", math.exp(g(s_star)))
for s in [0.5, 1.0, 1.5, 2.0, 2.5, 3.0]:
    print(f"s={{s:.1f}} g={{g(s):.4f}} bound={{math.exp(g(s)):.4f}}")
</pre>
{box("intuition", "What you should see",
     '''The grid minimum sits at $s=2$ when $t=2$. Change $t$ to $3$ and watch $s^*$ move.''')}
{box("practice", "Practice",
     '''For $t=1$, confirm $s^*=1$ and bound $e^{{-1/2}}\\approx 0.606$.''')}
""",
            refs=[R_CONC, R_CALC_VID],
        )
    )

    slides.append(
        slide(
            "hw-sample-calc",
            "HW sample & practice",
            f"""
{box("hwq", "Sample from HW1 / course use",
     '''When a proof writes $\\sum_n \\mathbb{{P}}(|\\bar X_n-\\mu|\\ge\\varepsilon)\\le\\sum_n 2e^{{-2n\\varepsilon^2}}&lt;\\infty$, the hidden calculus is: geometric ratio $e^{{-2\\varepsilon^2}}&lt;1$. Name that ratio on your scrap paper.''')}
{box("practice", "Practice",
     '''Does $\\sum_n n\\,e^{{-2n\\varepsilon^2}}$ converge for fixed $\\varepsilon&gt;0$? Yes — exponential decay dominates $n$. What if $\\varepsilon_n=1/\\sqrt{{n}}$? The exponent is constant and the series diverges like $\\sum n$.''')}
{box("hwsol", "Pointer",
     '''Full BC upgrades appear in module 05; Hoeffding inversion in 06; GC grid in 08.''')}
{box("whatif", "Using ratio test wrong?",
     '''For $a_{{n+1}}/a_n\\to L$, need $L&lt;1$ for convergence. If $L=1$, ratio test is silent (harmonic case).''')}
""",
            refs=[R_HW1, R_NAJAFI, R_CONC],
        )
    )

    slides.append(
        slide(
            "quiz-further-calc",
            "Micro-quiz & further study",
            f"""
{box("result", "Takeaway",
     '''Series remainders ↔ BC I fuel; exp beats poly; Chernoff is minimize $g(s)=-st+\\psi(s)$ using $\\exp$/$\\log$ derivatives.''')}
{box("further", "Further",
     '''3Blue1Brown calculus intuition · course Part 1 · Boucheron–Lugosi–Massart Chernoff framing · MIT 18.657 hub · next: 02 linear algebra for $c_i$.''')}
""",
            refs=[R_CALC_VID, R_NAJAFI, R_CONC, R_BLM, R_MIT],
            quiz=[
                {
                    "q": "For c>0, ∑ e^{−cn} converges because it is geometric with ratio…",
                    "choices": ["e^{c}", "e^{−c} < 1", "1/c", "c"],
                    "answer": "e^{−c} < 1",
                    "why": "Each term multiplies by e^{−c}; |r|<1 ⇒ geometric converges.",
                },
                {
                    "q": "If ψ(s)=s²σ²/2, the critical s* for g(s)=−st+ψ(s) is?",
                    "choices": ["tσ²", "t/σ²", "σ²/t", "2t"],
                    "answer": "t/σ²",
                    "why": "g'(s)=−t+sσ²=0 ⇒ s*=t/σ².",
                },
                {
                    "q": "Why can ∑ n e^{−2nε²} still converge for fixed ε>0?",
                    "choices": [
                        "Because n grows faster than any exponential",
                        "Because exponential decay dominates polynomial growth",
                        "Because the terms are negative",
                        "Because BC II requires it",
                    ],
                    "answer": "Because exponential decay dominates polynomial growth",
                    "why": "n^k e^{−cn}→0 and is summable for any fixed k,c>0.",
                },
                {
                    "q": "Chernoff uses any s>0; optimizing s primarily…",
                    "choices": [
                        "Makes an invalid bound valid",
                        "Finds the tightest bound in that exponential family",
                        "Removes the need for independence",
                        "Replaces Markov’s inequality",
                    ],
                    "answer": "Finds the tightest bound in that exponential family",
                    "why": "Every s gives a valid Markov-on-exp bound; inf_s is the best among them.",
                },
            ],
        )
    )

    dump_module(
        mid="01-calculus",
        title="01 · Calculus prerequisites",
        order=1,
        slides=slides,
    )

    # Topic-specific density (never re-run the banned Slow-down padder).
    from _unique_density_failed8 import apply_module, load_expand

    apply_module("01-calculus", load_expand(), inject=True)
    print(f"wrote 01-calculus ({len(slides)} slides)")


if __name__ == "__main__":
    build()
