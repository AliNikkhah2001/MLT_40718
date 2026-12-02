#!/usr/bin/env python3
"""Deep-teaching rewrite: 05-convergence (research pack → DEEP_TEACHING.md)."""
from __future__ import annotations

from _walkthrough_helpers import (
    box,
    dump_module,
    slide,
    R_NAJAFI,
    R_HW1,
    R_CONC,
    R_LLN_VID,
)

R_WLLN = {
    "id": "statproof-wlln",
    "label": "StatProofBook WLLN",
    "url": "https://statproofbook.github.io/P/mean-wlln.html",
}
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


def build() -> None:
    slides = []

    slides.append(
        slide(
            "ask-conv",
            "What are modes of convergence asking?",
            f"""
{box("think", "What is this asking?",
     '''“$X_n\\to X$” is ambiguous until you specify the mode. Learning theory uses convergence in probability for finite-$n$ high-probability statements and almost-sure convergence for pathwise guarantees (Glivenko–Cantelli a.s. versions use Borel–Cantelli).''')}
{box("prereq", "Two-hop map",
     '''<strong>Hop 0:</strong> in-probability vs a.s.; limsup / i.o.; Borel–Cantelli I.<br/>
<strong>Hop 1:</strong> convergence in probability; almost sure convergence; BC lemma I.<br/>
<strong>Hop 2:</strong> events and indicators; summable probabilities; BC I vs BC II independence need.
You need hop 2 because BC I is “sum $\\mathbb{{P}}(A_n)&lt;\\infty$ ⇒ only finitely many $A_n$ a.s.” — an indicator/series fact.''')}
{box("def", "Glossary preview",
     '''<dfn>i.o.</dfn> means “infinitely often.” <dfn>Limsup</dfn> events capture that. We unpack below.''')}
""",
            refs=[R_NAJAFI, R_WLLN, R_HW1],
        )
    )

    slides.append(
        slide(
            "history-conv",
            "History & where modes show up",
            f"""
{box("think", "Arc",
     '''Borel–Cantelli lemmas are classical measure-theoretic probability. The WLLN (in probability) vs SLLN (a.s.) distinction is the prototype.
Shaikh / Bartlett GC notes use BC to upgrade countable grids of pointwise a.s. convergences to uniform statements — exactly the Part-1 Glivenko path.''')}
{box("result", "Applications",
     '''HW1 Problem 1(c),(e) spirit; module 08 GC; any “eventually forever” claim after exponential tails.''')}
{box("whatif", "Only quoting WLLN?",
     '''WLLN does not give a.s. convergence by itself. Need stronger moments / BC / SLLN arguments.''')}
{box("intuition", "Course emphasis",
     '''Part 1 wants you fluent in “in probability” from Chebyshev and “a.s. finitely many” from BC I.''')}
""",
            refs=[R_WLLN, R_SHAIKH, R_BARTLETT, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "hop2-events-ind",
            "Hop 2: events and indicators again",
            f"""
{box("def", "Glossary: event sequence",
     '''A sequence of events $(A_n)$ on $(\\Omega,\\mathcal{{F}},\\mathbb{{P}})$. The indicator $\\mathbf{{1}}_{{A_n}}$ marks whether $A_n$ occurred on a given outcome.''')}
{box("example", "Warm-up",
     '''$A_n=\\{{|\\bar X_n-\\mu|\\ge\\varepsilon\\}}$. Then $\\sum\\mathbb{{P}}(A_n)&lt;\\infty$ is a numeric series about these deviation events.''')}
{box("step", "Why revisit indicators",
     '''$\\omega$ belongs to infinitely many $A_n$ iff $\\sum_n \\mathbf{{1}}_{{A_n}}(\\omega)=\\infty$. BC I controls that sum.''')}
{box("whatif", "Forgetting the sample point?",
     '''“$A_n$ happens i.o.” is a property of $\\omega\\in\\Omega$, not a single probability number — until you take $\\mathbb{{P}}$ of the limsup.''')}
""",
            refs=[R_NAJAFI, R_CONC],
        )
    )

    slides.append(
        slide(
            "hop2-summable",
            "Hop 2: summable probabilities",
            f"""
{box("think", "Orient",
     '''“Summable” means $\\sum_n p_n&lt;\\infty$ for $p_n=\\mathbb{{P}}(A_n)\\ge 0$. Module 01’s geometric series is the workhorse: $p_n\\le 2e^{{-cn}}$ is summable.''')}
{box("example", "Numeric",
     '''$p_n=1/n^2$: sum $=\\pi^2/6&lt;\\infty$. $p_n=1/n$: harmonic diverges. $p_n=e^{{-n}}$: geometric converges.''')}
{box("step", "Link",
     '''BC I: summability ⇒ $\\mathbb{{P}}(A_n\\text{{ i.o.}})=0$. Divergence alone does <em>not</em> imply the opposite without independence (that is BC II territory).''')}
{box("whatif", "Union bound confusion?",
     '''$\\mathbb{{P}}(\\cup_{{n\\ge N}} A_n)\\le\\sum_{{n\\ge N}}\\mathbb{{P}}(A_n)=R_N$. If $R_N\\to 0$, the probability of “some future $A_n$” → 0 — the BC I engine.''')}
""",
            refs=[R_NAJAFI, R_CONC],
        )
    )

    slides.append(
        slide(
            "hop2-bc1-vs-bc2",
            "Hop 2: BC I vs BC II",
            f"""
{box("def", "Glossary: Borel–Cantelli I",
     '''If $\\sum\\mathbb{{P}}(A_n)&lt;\\infty$, then $\\mathbb{{P}}(A_n\\text{{ i.o.}})=0$. No independence needed.''')}
{box("def", "Glossary: Borel–Cantelli II (contrast)",
     '''If the $A_n$ are independent and $\\sum\\mathbb{{P}}(A_n)=\\infty$, then $\\mathbb{{P}}(A_n\\text{{ i.o.}})=1$. Independence is essential for this direction.''')}
{box("example", "Warm-up contrast",
     '''Dependent events can have divergent $\\sum\\mathbb{{P}}(A_n)$ yet occur only finitely often (or never after a point). Do not cite BC II without independence.''')}
{box("whatif", "HW1 only needs which?",
     '''Almost always BC I: concentration gives summable tails, conclude only finitely many bad events a.s.''')}
{box("intuition", "You need this because…",
     '''Misquoting BC II is a classic exam foot-gun.''')}
""",
            refs=[R_SHAIKH, R_BARTLETT, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "hop1-in-prob",
            "Hop 1: convergence in probability",
            f"""
{box("def", "Glossary: in probability",
     '''$X_n\\to X$ in probability if for every $\\varepsilon&gt;0$, $\\mathbb{{P}}(|X_n-X|\\ge\\varepsilon)\\to 0$ as $n\\to\\infty$.''')}
{box("example", "WLLN via Chebyshev",
     '''i.i.d. mean $\\mu$, variance $\\sigma^2$: $\\mathbb{{P}}(|\\bar X_n-\\mu|\\ge\\varepsilon)\\le\\sigma^2/(n\\varepsilon^2)\\to 0$ (StatProofBook WLLN path).''')}
{box("step", "Finite-$n$ cousin",
     '''High-probability bounds fix $n$ and control $\\mathbb{{P}}(|X_n-X|\\ge\\varepsilon)\\le\\delta$. Convergence in probability is the $n\\to\\infty$ shadow of that.''')}
{box("whatif", "Does in-probability imply a.s.?",
     '''No. There are textbook counterexamples. Extra structure (summable probabilities / subsequence arguments) upgrades modes.''')}
""",
            refs=[R_WLLN, R_LLN_VID, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "hop1-as",
            "Hop 1: almost-sure convergence",
            f"""
{box("def", "Glossary: almost sure",
     '''$X_n\\to X$ almost surely if $\\mathbb{{P}}(\\{{ \\omega: X_n(\\omega)\\to X(\\omega)\\}})=1$.''')}
{box("example", "Picture",
     '''Except on a null set of pathological sequences, the random sequence settles at $X(\\omega)$. Stronger than “the chance of being $\\varepsilon$-wrong goes to 0.”''')}
{box("step", "Implication",
     '''A.s. convergence ⇒ convergence in probability. Converse false in general.''')}
{box("whatif", "Null set depends on $\\varepsilon$?",
     '''For a.s. you need one null set that works for the whole sequence convergence (all $\\varepsilon=1/k$). Countable unions of null sets stay null — used in GC proofs.''')}
""",
            refs=[R_SHAIKH, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "hop1-bci",
            "Hop 1: Borel–Cantelli I — local argument",
            f"""
{box("think", "Orient",
     '''Claim: $\\sum\\mathbb{{P}}(A_n)&lt;\\infty$ ⇒ $\\mathbb{{P}}(\\limsup A_n)=0$, i.e. only finitely many $A_n$ occur a.s.''')}
{box("step", "Steps + why",
     '''<ol>
<li>Let $B_N=\\cup_{{n\\ge N}} A_n$. Then $\\limsup A_n=\\cap_N B_N$.</li>
<li>$\\mathbb{{P}}(B_N)\\le\\sum_{{n\\ge N}}\\mathbb{{P}}(A_n)\\to 0$ because the series’ remainder → 0. <em>Why:</em> union bound + summability.</li>
<li>Continuity of probability / monotone limits: $\\mathbb{{P}}(\\cap B_N)=\\lim\\mathbb{{P}}(B_N)=0$.</li>
</ol>''')}
{box("example", "Warm-up",
     '''If $\\mathbb{{P}}(A_n)\\le 2e^{{-2n\\varepsilon^2}}$, the sum converges, so eventually forever $|\\bar X_n-\\mu|&lt;\\varepsilon$ holds a.s. along those events.''')}
{box("whatif", "Remainder not → 0?",
     '''BC I silent. Harmonic tails are the cautionary tale.''')}
""",
            refs=[R_NAJAFI, R_CONC, R_SHAIKH],
        )
    )

    slides.append(
        slide(
            "diagram-io",
            "Diagram: infinitely often vs eventually forever",
            f"""
{box("think", "Picture limsup",
     '''On the outcome axis, mark hits of $A_n$. i.o. means infinitely many hits; BC I says that pattern has probability 0 when probabilities sum.''')}
<svg viewBox="0 0 480 150" width="100%" height="150" role="img" aria-label="i.o. events schematic">
  <text x="10" y="20" font-size="12">n →</text>
  <circle cx="40" cy="60" r="6" fill="#6b1d1d"/>
  <circle cx="80" cy="60" r="6" fill="#ccc"/>
  <circle cx="120" cy="60" r="6" fill="#6b1d1d"/>
  <circle cx="160" cy="60" r="6" fill="#6b1d1d"/>
  <circle cx="200" cy="60" r="6" fill="#ccc"/>
  <circle cx="240" cy="60" r="6" fill="#6b1d1d"/>
  <circle cx="280" cy="60" r="6" fill="#ccc"/>
  <circle cx="320" cy="60" r="6" fill="#ccc"/>
  <text x="40" y="100" font-size="11">hits = A_n occurred (filled)</text>
  <text x="40" y="130" font-size="11">i.o. = infinitely many filled circles</text>
</svg>
{box("example", "Eventually forever",
     '''Complementary picture: from some $N(\\omega)$ on, no more hits — that is what BC I concludes a.s.''')}
{box("whatif", "Sparse but infinite hits?",
     '''Still i.o. BC I forbids that almost surely when summable.''')}
""",
            refs=[R_NAJAFI, R_BARTLETT],
        )
    )

    slides.append(
        slide(
            "numeric-bci",
            "Worked numeric: Hoeffding tails + BC I",
            f"""
{box("think", "Orient",
     '''Fix $\\varepsilon=0.1$. Let $A_n=\\{{|\\bar X_n-\\mu|\\ge 0.1\\}}$ for i.i.d. $[0,1]$ variables. Hoeffding: $\\mathbb{{P}}(A_n)\\le 2e^{{-2n(0.01)}}=2e^{{-0.02 n}}$.''')}
{box("step", "Sum",
     '''$\\sum_{{n\\ge 1}}2e^{{-0.02 n}}=2\\cdot e^{{-0.02}}/(1-e^{{-0.02}})\\approx 2\\cdot 0.980/0.0198\\approx 99&lt;\\infty$.''')}
{box("step", "Conclusion",
     '''BC I ⇒ $\\mathbb{{P}}(A_n\\text{{ i.o.}})=0$. Almost every outcome has only finitely many $n$ with deviation $\\ge 0.1$.''')}
{box("whatif", "Replace by $1/n$?",
     '''Sum diverges; BC I gives nothing. (Dependent or independent structure would matter for BC II.)''')}
{box("result", "Put together",
     '''Exponential tails + BC I = a.s. eventual good behavior at fixed $\\varepsilon$.''')}
""",
            refs=[R_CONC, R_NAJAFI, R_WLLN],
        )
    )

    slides.append(
        slide(
            "playground-bci",
            "Playground: partial sums of tails",
            f"""
{box("think", "See remainders shrink",
     '''Compare cumulative sums of $2e^{{-0.02 n}}$ vs $1/n$ up to $N$.''')}
<pre class="playground">
import math

N = 200
s_exp = 0.0
s_harm = 0.0
for n in range(1, N + 1):
    s_exp += 2 * math.exp(-0.02 * n)
    s_harm += 1.0 / n
print(f"sum exp tails up to {{N}}: {{s_exp:.4f}}")
print(f"harmonic up to {{N}}: {{s_harm:.4f}}")
print("exp series converges as N→∞; harmonic grows like log N")
</pre>
{box("practice", "Practice",
     '''Raise $N$ to 2000 and watch harmonic keep growing while exp sum stabilizes.''')}
""",
            refs=[R_CONC, R_LLN_VID],
        )
    )

    slides.append(
        slide(
            "hw-sample-bc",
            "HW sample: modes on HW1",
            f"""
{box("hwq", "Sample from HW1 Problem 1(c),(e) spirit",
     '''Distinguish “for every fixed $t$, empirical CDF converges” (pointwise) from uniform/a.s. upgrades that need grids + BC.''')}
{box("practice", "Practice",
     '''If $\\mathbb{{P}}(A_n)\\le 1/n^{{1.1}}$, does BC I apply? Yes. If $\\le 1/n$, BC I silent.''')}
{box("hwsol", "Pointer",
     '''Module 08 carries the GC argument; Shaikh/Bartlett notes show countable unions of null sets.''')}
{box("whatif", "Claiming a.s. from Chebyshev alone?",
     '''Chebyshev gives in-probability rates $O(1/n)$. Without summability along a subsequence / stronger tails, a.s. needs more work.''')}
""",
            refs=[R_HW1, R_SHAIKH, R_BARTLETT, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "quiz-further-conv",
            "Micro-quiz & further study",
            f"""
{box("result", "Takeaway",
     '''In-probability vs a.s.; limsup/i.o.; BC I from summable probabilities via union-bound remainders; BC II needs independence.''')}
{box("further", "Further",
     '''StatProofBook WLLN · Shaikh GC notes · Bartlett L9 · LLN intuition video · modules 06 and 08.''')}
""",
            refs=[R_WLLN, R_SHAIKH, R_BARTLETT, R_LLN_VID, R_NAJAFI],
            quiz=[
                {
                    "q": "Borel–Cantelli I requires independence of the events A_n?",
                    "choices": ["Yes", "No", "Only if P(A_n)=1/n", "Only for Gaussians"],
                    "answer": "No",
                    "why": "BC I is the summable direction and needs no independence.",
                },
                {
                    "q": "Convergence a.s. implies convergence in probability?",
                    "choices": ["Yes", "No", "Only for bounded r.v.s", "Never"],
                    "answer": "Yes",
                    "why": "A.s. is the stronger mode; converse fails in general.",
                },
                {
                    "q": "If P(A_n)≤2e^{−cn} for c>0, BC I concludes…",
                    "choices": [
                        "P(A_n i.o.)=1",
                        "P(A_n i.o.)=0",
                        "Nothing",
                        "Independence of A_n",
                    ],
                    "answer": "P(A_n i.o.)=0",
                    "why": "Geometric tails are summable ⇒ BC I.",
                },
                {
                    "q": "BC II’s divergent+independent conclusion fails without…",
                    "choices": ["Finite variance", "Independence (or suitable substitute)", "Gaussianity", "Bounded differences"],
                    "answer": "Independence (or suitable substitute)",
                    "why": "The second lemma needs independence for the divergent case.",
                },
            ],
        )
    )

    dump_module(
        mid="05-convergence",
        title="05 · Modes of convergence & Borel–Cantelli",
        order=5,
        slides=slides,
    )

    # Topic-specific density (never re-run the banned Slow-down padder).
    from _unique_density_failed8 import apply_module, load_expand

    apply_module("05-convergence", load_expand(), inject=True)
    print(f"wrote 05-convergence ({len(slides)} slides)")


if __name__ == "__main__":
    build()
