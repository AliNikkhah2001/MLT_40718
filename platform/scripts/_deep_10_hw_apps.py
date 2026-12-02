#!/usr/bin/env python3
"""Deep-teaching rewrite: 10-hw-apps (research pack → DEEP_TEACHING.md)."""
from __future__ import annotations

from _walkthrough_helpers import (
    box,
    dump_module,
    slide,
    R_NAJAFI,
    R_HW1,
    R_CONC,
    R_MIT_GC,
)

R_BLM = {
    "id": "boucheron-concentration",
    "label": "Boucheron–Lugosi–Massart",
    "url": "https://stephane-v-boucheron.fr/publication/mr-3185193/",
}


def build() -> None:
    slides = []

    slides.append(
        slide(
            "ask-apps",
            "What is the HW1 attack checklist asking?",
            f"""
{box("think", "What is this asking?",
     '''Before writing symbols on Problems 4–7: name the random object, pick the inequality, get constants,
decide whether a union bound or BC upgrade is needed, and only then chase $\\varepsilon,\\delta$ algebra.''')}
{box("prereq", "Two-hop map",
     '''<strong>Hop 0:</strong> amplification, chromatic number, peaks, balanced cuts — apply the toolkit.<br/>
<strong>Hop 1:</strong> McDiarmid on combinatorial functionals; amplifying weak random algorithms; union bounds over peaks/cuts.<br/>
<strong>Hop 2:</strong> bounded-differences constants; Chernoff for amplification; when dependence blocks naive Hoeffding.
You need hop 2 because “Hoeffding on $\\chi(G)$” is the wrong first move — dependence/nonlinearity force $c_i$.''')}
{box("def", "Glossary preview",
     '''An <dfn>amplification</dfn> repeats a weak random procedure and majority-votes.
A <dfn>combinatorial functional</dfn> (e.g. $\\chi(G)$) is not a plain sum of edge bits.''')}
""",
            refs=[R_HW1, R_NAJAFI, R_CONC],
        )
    )

    slides.append(
        slide(
            "history-apps",
            "History & applications of these HW patterns",
            f"""
{box("think", "Where these patterns come from",
     '''Majority amplification is classical randomized-algorithms folklore (boost success probability with independent repeats).
McDiarmid-style concentration of graph parameters appears throughout Boucheron–Lugosi–Massart and MIT 18.657 problem sets (bin packing is the cousin of HW chromatic/peaks).''')}
{box("result", "Course + outside",
     '''HW1 Problems 4–7. Outside: randomized algorithms textbooks; algorithmic concentration surveys; ER-graph cut phenomena.''')}
{box("whatif", "Treating every problem as a sum?",
     '''Cuts can be sums of edge indicators; $\\chi$ and peaks cannot. The checklist’s first line (“name the object”) exists to catch that.''')}
{box("intuition", "MIT PS1 Problem 4.1",
     '''Bin packing $B_n$ with $c_i=1$ is the same bounded-differences move as chromatic number — research hard problem for this module.''')}
""",
            refs=[R_BLM, R_MIT_GC, R_HW1, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "hop2-ci-again",
            "Hop 2: bounded-differences constants (applied)",
            f"""
{box("think", "Orient",
     '''Module 02 defined $c_i$. Here we compute them for HW functionals.''')}
{box("example", "Dictionary",
     '''<ul>
<li>$\\widehat{{F}}_n(t)$: $c_i=1/n$</li>
<li>$\\chi(G)$ under vertex exposure: $c_i\\le 1$</li>
<li>Peaks: $c_i=3$ if one coordinate touches three peak indicators</li>
<li>Bin packing $B_n$ (MIT): $c_i=1$</li>
</ul>''')}
{box("step", "Why recompute each time",
     '''Wrong $c_i$ ⇒ wrong exponent. Always argue the one-coordinate swing from definitions, not by memory.''')}
{box("whatif", "Edge exposure for $\\chi$?",
     '''Possible with different constants; HW1’s intended path is vertex exposure with $c_i\\le 1$.''')}
""",
            refs=[R_CONC, R_HW1, R_MIT_GC],
        )
    )

    slides.append(
        slide(
            "hop2-chernoff-amp",
            "Hop 2: Chernoff/Hoeffding for amplification",
            f"""
{box("def", "Glossary: weak learner / gap",
     '''A random algorithm succeeds with probability $\\ge 1/2+\\gamma$ for gap $\\gamma\\in(0,1/2]$. Amplification boosts this toward $1-\\varepsilon$.''')}
{box("step", "Why Hoeffding appears",
     '''$N$ independent runs → majority. Let $S$ count successes. Centered bounded bits ⇒ Hoeffding/Chernoff on $S/N-(1/2+\\gamma)$.
Failure when majority is wrong relates to $S$ falling below $N/2$.''')}
{box("example", "Warm-up algebra",
     '''Want $2e^{{-2N\\gamma^2}}\\le\\varepsilon$ (order-of-magnitude form used on HW). Then $N\\ge \\log(2/\\varepsilon)/(2\\gamma^2)$.''')}
{box("whatif", "Dependent repeats?",
     '''Product/MGF step fails. HW1 asks why independence of runs is required.''')}
""",
            refs=[R_CONC, R_HW1, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "hop2-dependence",
            "Hop 2: when dependence blocks naive Hoeffding",
            f"""
{box("think", "Orient",
     '''Hoeffding needs independent summands (or a reduction to them). Graph functionals of shared edges are dependent across “parts” of $f$.''')}
{box("example", "Peaks indicators",
     '''Peak bits at neighboring indices share $X_i$ values — dependent Bernoulli-like bits. Summing them and citing Hoeffding on dependent bits is unjustified; McDiarmid on the whole count is safe.''')}
{box("example", "Cuts",
     '''For a <em>fixed</em> cut, edge indicators in ER are independent — Hoeffding applies to that sum.
Uniformly over many cuts, dependence across cut events is handled by union bound, not by pretending one big independent sum.''')}
{box("whatif", "Ignoring dependence?",
     '''Silent invalid proofs — the most common HW1 combinatorial failure mode.''')}
""",
            refs=[R_HW1, R_CONC, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "checklist",
            "Hop 1: HW1 attack checklist",
            f"""
{box("step", "Five lines",
     '''<ol>
<li><strong>Name the object</strong> — sum? function of independents? median of blocks?</li>
<li><strong>Pick the inequality</strong> — Chebyshev / Hoeffding / McDiarmid.</li>
<li><strong>Get constants</strong> — ranges $(b_i-a_i)$ or differences $c_i$.</li>
<li><strong>Union bound?</strong> — finite grid / finite class / $2^n$ cuts.</li>
<li><strong>Asymptotics?</strong> — invert for $n(\\varepsilon,\\delta)$ or feed BC I for a.s.</li>
</ol>''')}
{box("practice", "Practice",
     '''For each of Problems 4–7, say which checklist line is the bottleneck before opening solutions.''')}
{box("whatif", "Skipping line 1?",
     '''You will apply Hoeffding to $\\chi(G)$ and lose points.''')}
{box("thm", "Common pitfall",
     '''Applying a pointwise bound to a data-dependent $\\hat h$ (or to $\\sup_h$) without a union / complexity step.''')}
""",
            refs=[R_HW1, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "amplification",
            "Hop 1: amplifying a weak random algorithm",
            f"""
{box("think", "Orient",
     '''Success probability $\\ge 1/2+\\gamma$. Repeat $N$ (odd) times, take majority. Hoeffding ⇒ error $\\le e^{{-\\Theta(N\\gamma^2)}}$; invert to pick $N$.''')}
{box("example", "Warm-up numbers",
     '''$\\gamma=0.1$, want error $\\le 0.01$. Using $e^{{-2N\\gamma^2}}\\le 0.01$: $2N(0.01)\\ge\\log 100\\approx 4.605$ ⇒ $N\\ge 231$ roughly (natural log).''')}
{box("step", "Why majority",
     '''Each run is a bit with bias $\\gamma$ above $1/2$. Majority fails only if the empirical mean of success bits drops by about $\\gamma$ — a concentration event.''')}
{box("whatif", "Even $N$?",
     '''Ties complicate majority; HW usually takes $N$ odd.''')}
{box("hwq", "HW1 Problem 6 map",
     '''6(a) Relate majority error to a sum $S_N$. 6(b) Hoeffding tail. 6(c) Invert. 6(d) Why independence?''')}
""",
            refs=[R_NAJAFI, R_CONC, R_HW1],
        )
    )

    slides.append(
        slide(
            "coloring-peaks",
            "Hop 1: chromatic number & peaks",
            f"""
{box("example", "Coloring warm-up Lipschitz",
     '''$\\chi(G-v)\\le\\chi(G)\\le\\chi(G-v)+1$ ⇒ vertex exposure has $c_i\\le 1$.
McDiarmid ⇒ $\\mathbb{{P}}(|\\chi-\\mathbb{{E}}\\chi|\\ge t)\\le 2e^{{-2t^2/n}}$.''')}
{box("intuition", "Why vertex exposure",
     '''Reveal vertices one by one; each reveal changes chromatic number by at most 1 — bounded-differences martingale.''')}
{box("example", "Peaks",
     '''$\\mathbb{{P}}(\\mathrm{{peak}})=1/3$ by symmetry of $3!$ orders among a triple.
Changing one $X_i$ affects at most 3 peak bits ⇒ McDiarmid with $\\sum c_i^2=9n$.''')}
{box("result", "a.s. upgrade",
     '''BC upgrades concentration of $P_n/n$ to $1/3$ a.s. along the usual exponential tails.''')}
{box("whatif", "c_i=1 for peaks?",
     '''Too optimistic — one index participates in three overlapping peak windows.''')}
""",
            refs=[R_NAJAFI, R_HW1, R_CONC],
        )
    )

    slides.append(
        slide(
            "cuts",
            "Hop 1: balanced cut densities",
            f"""
{box("example", "One cut",
     '''For a fixed balanced $S$, the cut is a sum of $m=|S|(n-|S|)=\\Theta(n^2)$ independent ER edge bits — Hoeffding applies with that $m$.''')}
{box("step", "All balanced cuts",
     '''Union bound $\\le 2^n$ (or $\\binom{{n}}{{n/2}}$). Need the Hoeffding exponent with $m=\\Theta(n^2)$ to beat $n\\log 2$.
Then BC along nested graphs ⇒ a.s. uniform convergence statements on HW1.''')}
{box("whatif", "Union without rate?",
     '''A $2^n$ factor destroys polynomial tails; the quadratic number of edges in the exponent is essential.''')}
{box("intuition", "Checklist lines 4–5",
     '''Cuts are the poster child for “union bound + invert / BC.”''')}
""",
            refs=[R_NAJAFI, R_HW1, R_CONC],
        )
    )

    slides.append(
        slide(
            "diagram-checklist",
            "Diagram: which tool for which HW object?",
            f"""
{box("think", "Decision picture",
     '''Match object → tool before algebra.''')}
<svg viewBox="0 0 500 160" width="100%" height="160" role="img" aria-label="HW tool map">
  <rect x="10" y="20" width="100" height="40" fill="#e8eef5" stroke="#1a3a5c"/>
  <text x="25" y="45" font-size="11">majority bits</text>
  <text x="120" y="45" font-size="12">→ Hoeffding</text>
  <rect x="10" y="70" width="100" height="40" fill="#e8eef5" stroke="#1a3a5c"/>
  <text x="30" y="95" font-size="11">χ / peaks</text>
  <text x="120" y="95" font-size="12">→ McDiarmid</text>
  <rect x="10" y="120" width="100" height="30" fill="#e8eef5" stroke="#1a3a5c"/>
  <text x="35" y="140" font-size="11">one cut</text>
  <text x="120" y="140" font-size="12">→ Hoeffding on edges</text>
  <rect x="280" y="70" width="200" height="40" fill="#f5e8e8" stroke="#6b1d1d"/>
  <text x="300" y="95" font-size="11">many cuts → union + BC</text>
</svg>
{box("example", "Numeric cut scale",
     '''$n=100$, $m\\approx 2500$ for balanced cuts. Exponent $-2m\\varepsilon^2$ dominates $\\log(2^n)=n\\log 2$ for fixed $\\varepsilon&gt;0$.''')}
""",
            refs=[R_HW1, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "numeric-amp",
            "Worked numeric: amplification $N(\\gamma,\\varepsilon)$",
            f"""
{box("think", "Orient",
     '''$\\gamma=0.05$, $\\varepsilon=10^{{-3}}$. Use $2e^{{-2N\\gamma^2}}\\le\\varepsilon$.''')}
{box("step", "Algebra",
     '''$\\log(2/\\varepsilon)=\\log(2000)\\approx 7.6$. $2\\gamma^2=2(0.0025)=0.005$. $N\\ge 7.6/0.005=1520$.''')}
{box("example", "Compare $\\gamma=0.1$",
     '''$2\\gamma^2=0.02$, $N\\ge 7.6/0.02=380$. Doubling the gap quarters $N$ — same $1/\\gamma^2$ lesson as sample complexity.''')}
{box("whatif", "Dropping the leading 2?",
     '''Small $\\log 2$ shift; still write two-sided constants carefully on exams.''')}
{box("result", "Put together",
     '''$\\boxed{{N\\gtrsim \\log(2/\\varepsilon)/(2\\gamma^2)}}$ under the Hoeffding majority model.''')}
""",
            refs=[R_HW1, R_CONC],
        )
    )

    slides.append(
        slide(
            "playground-amp",
            "Playground: amplification sample size",
            f"""
{box("think", "Edit γ and ε",
     '''Print the Hoeffding-style $N$ lower bound.''')}
<pre class="playground">
import math

gamma = 0.05
eps = 1e-3
N = math.ceil(math.log(2 / eps) / (2 * gamma ** 2))
print(f"gamma={{gamma}} eps={{eps}} => N >= {{N}}")
print("bound", 2 * math.exp(-2 * N * gamma ** 2))
</pre>
{box("practice", "Practice",
     '''Set $\\gamma=0.1$, $\\varepsilon=0.01$ and compare to the warm-up slide.''')}
""",
            refs=[R_CONC, R_HW1],
        )
    )

    slides.append(
        slide(
            "mit-hard-binpack",
            "Hard practice: MIT 18.657 PS1 Problem 4.1",
            f"""
{box("hwq", "Real OCW problem (from research pack)",
     '''Packages $X_i\\in[0,1]$, $B_n=$ minimal number of unit bins. Show
$\\mathbb{{P}}(|B_n-\\mathbb{{E}}B_n|\\ge t)\\le 2e^{{-2t^2/n}}$.''')}
{box("hwsol", "Walkthrough",
     '''$B_n=f(X_1,\\dots,X_n)$. Changing one package’s size changes the optimal packing by at most one bin
(you can always open/close at most one extra bin for that item). So McDiarmid constants $c_i=1$, $\\sum c_i^2=n$, and the bound is exactly McDiarmid.
<em>Why not Hoeffding on a sum?</em> $B_n$ is a nonlinear combinatorial functional — same lesson as $\\chi(G)$.''')}
{box("intuition", "Link to HW1",
     '''Coloring/peaks are the course’s versions of this move. Bin packing is the MIT twin listed in research.json.''')}
{box("further", "Do not invent extras",
     '''Only this MIT PS1 Problem 4.1 is listed as a hard problem for this module. Full PDF: OCW / local mirror.''')}
""",
            refs=[R_MIT_GC, R_CONC, R_BLM, R_HW1],
        )
    )

    slides.append(
        slide(
            "quiz-further-apps",
            "Micro-quiz & further study",
            f"""
{box("result", "Takeaway",
     '''Checklist first; amplification = Hoeffding on majority; $\\chi$/peaks/bin packing = McDiarmid; cuts = Hoeffding + union + BC.''')}
{box("further", "Further",
     '''HW1 guide · concentration notes · Boucheron–Lugosi–Massart · MIT PS1 · bridge module 11.''')}
""",
            refs=[R_HW1, R_NAJAFI, R_CONC, R_MIT_GC, R_BLM],
            quiz=[
                {
                    "q": "For χ(G) under vertex exposure, a valid c_i is?",
                    "choices": ["1/n", "1", "n", "√n"],
                    "answer": "1",
                    "why": "Chromatic number changes by at most 1 when one vertex is modified.",
                },
                {
                    "q": "Amplification’s N scales with gap γ as?",
                    "choices": ["1/γ", "1/γ²", "γ", "log γ"],
                    "answer": "1/γ²",
                    "why": "Hoeffding exponent −Θ(Nγ²) inverted for fixed ε.",
                },
                {
                    "q": "Why is Hoeffding-on-dependent peak bits unjustified?",
                    "choices": [
                        "Peaks are continuous",
                        "Neighboring peak indicators share X_i (dependence)",
                        "McDiarmid forbids indicators",
                        "n must be odd",
                    ],
                    "answer": "Neighboring peak indicators share X_i (dependence)",
                    "why": "Use McDiarmid on the whole peak count instead.",
                },
                {
                    "q": "MIT bin packing uses McDiarmid with c_i=1 because…",
                    "choices": [
                        "B_n is a sum of X_i",
                        "Changing one package changes B_n by at most 1",
                        "Packages are Gaussian",
                        "Union bound over bins",
                    ],
                    "answer": "Changing one package changes B_n by at most 1",
                    "why": "Bounded differences for the packing functional.",
                },
            ],
        )
    )

    dump_module(
        mid="10-hw-apps",
        title="10 · HW1 applications",
        order=10,
        slides=slides,
    )

    # Topic-specific density (never re-run the banned Slow-down padder).
    from _unique_density_failed8 import apply_module, load_expand

    apply_module("10-hw-apps", load_expand(), inject=True)
    print(f"wrote 10-hw-apps ({len(slides)} slides)")


if __name__ == "__main__":
    build()
