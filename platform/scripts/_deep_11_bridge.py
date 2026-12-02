#!/usr/bin/env python3
"""Deep-teaching rewrite: 11-bridge (research pack → DEEP_TEACHING.md)."""
from __future__ import annotations

from _walkthrough_helpers import (
    box,
    dump_module,
    slide,
    R_NAJAFI,
    R_HW1,
    R_UML,
    R_MOHRI,
    R_CONC,
    R_WAIN,
    R_VERSH,
    R_MIT_GC,
)

R_BARTLETT = {
    "id": "bartlett-gc-notes",
    "label": "Bartlett Stat210b L9",
    "url": "https://www.stat.berkeley.edu/~bartlett/courses/2013spring-stat210b/notes/9notes.pdf",
}
R_BLM = {
    "id": "boucheron-concentration",
    "label": "Boucheron–Lugosi–Massart Ch.13 pointer",
    "url": "https://academic.oup.com/book/26549/chapter/195079051",
}


def build() -> None:
    slides = []

    slides.append(
        slide(
            "ask-bridge",
            "What is Part 2 asking that Part 1 does not?",
            f"""
{box("think", "What is this asking?",
     '''Finite classes and monotone CDF classes are only the beginning.
Part 2 measures the effective size of rich infinite classes (Rademacher / VC) for uniform deviation bounds that still look like $\\sqrt{{\\log(\\cdot)/n}}$ or better.''')}
{box("prereq", "Two-hop map",
     '''<strong>Hop 0:</strong> why Rademacher / capacity after finite-class arguments break.<br/>
<strong>Hop 1:</strong> finite $|\\mathcal{{H}}|$ $\\log|\\mathcal{{H}}|$ barrier; need complexity measures; Rademacher preview.<br/>
<strong>Hop 2:</strong> uniform convergence from modules 07–08; symmetrization idea (Bartlett); VC dimension as one path.
You need hop 2 because Rademacher proofs still sit on concentration + symmetrization — Part 1 is not disposable.''')}
{box("def", "Glossary preview",
     '''<dfn>Rademacher complexity</dfn> averages how well a class correlates with random $\\pm 1$ noise.
<dfn>VC dimension</dfn> is a combinatorial capacity for binary classes.''')}
""",
            refs=[R_NAJAFI, R_MOHRI, R_WAIN],
        )
    )

    slides.append(
        slide(
            "history-bridge",
            "History: from finite classes to complexity",
            f"""
{box("think", "Arc",
     '''Vapnik–Chervonenkis theory (1970s) gave combinatorial dimensions for uniform convergence.
Rademacher / Gaussian complexities (Koltchinskii, Bartlett, Mendelson, …) gave data-dependent capacity measures popular in modern learning theory texts (UML, Mohri FML, Wainwright HDS).
Boucheron–Lugosi–Massart Ch. 13 frames empirical-process suprema — the analytic sibling.''')}
{box("result", "Applications",
     '''Part 2 course modules; SVMs / neural net capacity heuristics; MIT 18.657 PS1 VC warm-ups.''')}
{box("whatif", "Stopping at Part 1?",
     '''Enough for HW1’s finite/monotone tools; not enough for general infinite $\\mathcal{{H}}$.''')}
{box("intuition", "Bridge mindset",
     '''Keep the concentration ladder; upgrade the “union bound over $M$” step to a complexity integral / covering number / Rademacher term.''')}
""",
            refs=[R_UML, R_MOHRI, R_BLM, R_WAIN],
        )
    )

    slides.append(
        slide(
            "hop2-uniform-recall",
            "Hop 2: uniform convergence recall (07–08)",
            f"""
{box("think", "What Part 1 already solved",
     '''Finite $|\\mathcal{{H}}|$: Hoeffding + union ⇒ $\\sup_h |R_n-R|=O(\\sqrt{{\\log(|\\mathcal{{H}}|/\\delta)/n}})$.
Monotone CDF class: discretize + union + BC ⇒ Glivenko–Cantelli.''')}
{box("example", "Warm-up numbers",
     '''$M=1000$, $\\delta=0.01$, $\\varepsilon$ scale $\\sqrt{{\\log(2M/\\delta)/n}}$. The $\\log M$ is the entire finite-class price.''')}
{box("step", "Why recall here",
     '''Rademacher bounds replace $\\log M$ by $2\\mathfrak{{R}}_n(\\mathcal{{H}})$ (plus concentration). Same architecture, new capacity.''')}
{box("whatif", "Infinite coins again?",
     '''Pointwise OK, uniform fails — Part 1’s warning that capacity can be infinite in the wrong topology.''')}
""",
            refs=[R_NAJAFI, R_UML, R_CONC],
        )
    )

    slides.append(
        slide(
            "hop2-symmetrization",
            "Hop 2: symmetrization idea (Bartlett)",
            f"""
{box("def", "Glossary: symmetrization",
     '''Compare the empirical process to a ghost sample / Rademacher randomization so that
$\\mathbb{{E}}\\sup_h (R-R_n)$ is controlled by an average of $\\sup_h \\frac{{1}}{{n}}\\sum \\varepsilon_i \\ell(h(x_i),y_i)$ with random signs $\\varepsilon_i$.''')}
{box("example", "Toy intuition",
     '''If a class can fit arbitrary $\\pm 1$ labels on the sample, the Rademacher average is large — high capacity, weak uniform guarantee.''')}
{box("step", "Why this hop exists",
     '''Bartlett Stat210b notes sketch this bridge from GC empirical processes to Rademacher averages. You need the picture before Part 2 calculations.''')}
{box("whatif", "Skipping concentration after symmetrization?",
     '''Still need a concentration tool for the Rademacher process / bounded differences — module 06 remains underneath.''')}
""",
            refs=[R_BARTLETT, R_MOHRI, R_UML],
        )
    )

    slides.append(
        slide(
            "hop2-vc-path",
            "Hop 2: VC dimension as one path",
            f"""
{box("def", "Glossary: shattering / VC dimension",
     '''A binary class <strong>shatters</strong> a set of points if all $2^{{|S|}}$ labelings are realizable.
<dfn>VC dimension</dfn> is the size of the largest shattered set (or $\\infty$).''')}
{box("example", "Warm-up",
     '''Thresholds on $\\mathbb{{R}}$: VC dimension 1. Half-planes in $\\mathbb{{R}}^2$: VC dimension 3.''')}
{box("step", "Why mention VC on the bridge",
     '''VC is the combinatorial route to uniform convergence rates; Rademacher is the analytic/data-dependent route. Part 2 develops both.''')}
{box("whatif", "VC infinite?",
     '''Need restrictions (margins, norms) or other complexities — raw ERM over all functions fails.''')}
""",
            refs=[R_UML, R_MIT_GC, R_MOHRI],
        )
    )

    slides.append(
        slide(
            "hop1-logM-barrier",
            "Hop 1: the finite $|\\mathcal{{H}}|$ log barrier",
            f"""
{box("think", "Orient",
     '''Union bound replaces $\\delta$ by $\\delta/M$, inserting $\\log M$ into sample size. That is perfect when $M&lt;\\infty$ and painful when $M=\\infty$.''')}
{box("example", "Warm-up break",
     '''Linear classifiers in $\\mathbb{{R}}^d$ form an infinite $\\mathcal{{H}}$. A naive union bound over “all” hyperplanes is meaningless.''')}
{box("step", "What must replace $\\log M$",
     '''Covering numbers, VC / fat-shattering dimensions, or Rademacher complexity — quantities that can be finite for infinite classes.''')}
{box("whatif", "Discretizing parameters on a grid?",
     '''Sometimes works (like GC), but grid size explodes with dimension unless you exploit Lipschitz structure — already a complexity argument.''')}
""",
            refs=[R_UML, R_NAJAFI, R_MOHRI],
        )
    )

    slides.append(
        slide(
            "hop1-need-complexity",
            "Hop 1: why complexity measures",
            f"""
{box("think", "Orient",
     '''Uniform deviation $\\sup_{{h\\in\\mathcal{{H}}}}|R_n(h)-R(h)|$ scales with “how big $\\mathcal{{H}}$ looks on $n$ samples,” not raw cardinality.''')}
{box("example", "Two infinite classes",
     '''All functions $\\{{0,1\\}}^\\mathcal{{X}}$: maximal complexity, no learning.
Thresholds: infinite set, tiny complexity, learns from few samples.''')}
{box("step", "Part 2’s job",
     '''Define and bound those complexities; prove generalization bounds; connect to algorithms (SRM, regularization).''')}
{box("whatif", "Complexity large but sample huge?",
     '''Rates still exist; constants matter. High-capacity models need more $n$ or stronger regularization.''')}
""",
            refs=[R_WAIN, R_UML, R_MOHRI],
        )
    )

    slides.append(
        slide(
            "hop1-rademacher",
            "Hop 1: Rademacher complexity preview",
            f"""
{box("def", "Glossary: empirical Rademacher complexity",
     '''For a class $\\mathcal{{F}}$ of functions on a sample $S=(z_1,\\dots,z_n)$,
$\\mathfrak{{R}}_S(\\mathcal{{F}})=\\mathbb{{E}}_\\varepsilon \\sup_{{f\\in\\mathcal{{F}}}} \\frac{{1}}{{n}}\\sum_{{i=1}}^n \\varepsilon_i f(z_i)$
with $\\varepsilon_i$ i.i.d. uniform on $\\{{\\pm 1\\}}$.''')}
{box("example", "Toy $|\\mathcal{{H}}|=2$",
     '''Two constant functions $f\\equiv 0$ and $f\\equiv 1$. The sup correlation with signs is order $1$ or $0$ depending on the average of $\\varepsilon_i$; $\\mathfrak{{R}}_S$ is $O(1/\\sqrt{{n}})$ scale after expectation — finite-class behavior.''')}
{box("step", "Bridge statement",
     '''With high probability, $\\sup_f (\\mathbb{{E}}f-\\hat{{\\mathbb{{E}}}}_n f)\\le 2\\mathfrak{{R}}_n(\\mathcal{{F}})+\\mathrm{{concentration\\ term}}$.
Part 1 tools remain; Part 2 upgrades “structure.”''')}
{box("whatif", "Skipping Part 1 fluency?",
     '''Rademacher proofs still lean on symmetrization and concentration — the ladder in module 06 stays underneath.''')}
""",
            refs=[R_UML, R_MOHRI, R_BARTLETT, R_WAIN],
        )
    )

    slides.append(
        slide(
            "diagram-bridge",
            "Diagram: Part 1 tools under Part 2",
            f"""
{box("think", "Stack picture",
     '''Complexity sits on top of the same concentration engine.''')}
<svg viewBox="0 0 440 170" width="100%" height="170" role="img" aria-label="Part1 under Part2">
  <rect x="40" y="20" width="360" height="40" fill="#f5e8e8" stroke="#6b1d1d"/>
  <text x="100" y="45" font-size="13">Part 2: Rademacher / VC / coverings</text>
  <rect x="40" y="70" width="360" height="40" fill="#d6e4f5" stroke="#1a3a5c"/>
  <text x="90" y="95" font-size="13">Part 1: uniform deviation architecture</text>
  <rect x="40" y="120" width="360" height="40" fill="#e8eef5" stroke="#1a3a5c"/>
  <text x="70" y="145" font-size="13">Concentration ladder (Markov…McDiarmid)</text>
</svg>
{box("example", "Finite-class special case",
     '''Rademacher of a finite class is $O(\\sqrt{{\\log M/n}})$ — recovers the union-bound rate.''')}
{box("whatif", "Removing the bottom layer?",
     '''No high-probability statements; only expectations of suprema.''')}
""",
            refs=[R_MOHRI, R_CONC, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "numeric-rad-toy",
            "Worked numeric: $|\\mathcal{{H}}|=2$ Rademacher sketch",
            f"""
{box("think", "Orient",
     '''Sample size $n=100$. Class $\\{{f_0\\equiv 0, f_1\\equiv 1\\}}$ on points (functions constant on $z_i$).''')}
{box("step", "Computation sketch",
     '''$\\frac{{1}}{{n}}\\sum \\varepsilon_i f_0=0$. $\\frac{{1}}{{n}}\\sum \\varepsilon_i f_1=\\bar\\varepsilon$.
$\\sup_f =\\max(0,\\bar\\varepsilon)$ if we only allow these two (actually $\\sup$ is $\\max(0,\\bar\\varepsilon)$ when comparing $0$ and $\\bar\\varepsilon$).
$\\mathbb{{E}}|\\bar\\varepsilon|$ for Rademacher averages is order $1/\\sqrt{{n}}\\approx 0.1$.''')}
{box("example", "Compare to union bound",
     '''$\\log(2)/n$ scale under squared rates — same ballpark $O(1/\\sqrt{{n}})$ for deviations.''')}
{box("whatif", "Rich class fitting all sign patterns?",
     '''$\\sup_f \\frac{{1}}{{n}}\\sum \\varepsilon_i f(z_i)$ can be near $1$ — complexity does not shrink.''')}
{box("result", "Put together",
     '''Tiny finite classes ⇒ small Rademacher ⇒ Part 1 union bound regenerated.''')}
""",
            refs=[R_UML, R_MOHRI],
        )
    )

    slides.append(
        slide(
            "playground-rad",
            "Playground: finite-class Rademacher Monte Carlo",
            f"""
{box("think", "Simulate",
     '''Estimate $\\mathbb{{E}}\\max(0,\\bar\\varepsilon)$ for $n$ Rademacher signs (toy $|\\mathcal{{H}}|=2$ sketch).''')}
<pre class="playground">
import random, statistics

n = 100
reps = 2000
vals = []
for _ in range(reps):
    s = sum(1 if random.random() < 0.5 else -1 for _ in range(n)) / n
    vals.append(max(0.0, s))
print(f"mean max(0, mean ε) ≈ {{statistics.mean(vals):.4f}}")
print(f"1/sqrt(n) = {{n ** -0.5:.4f}}")
</pre>
{box("practice", "Practice",
     '''Raise $n$ to 400; confirm the mean shrinks like $1/\\sqrt{{n}}$.''')}
""",
            refs=[R_UML, R_MOHRI],
        )
    )

    slides.append(
        slide(
            "mit-vc-hard",
            "Hard practice: MIT 18.657 PS1 Problem 2 (VC)",
            f"""
{box("hwq", "Real OCW problem (from research pack)",
     '''MIT 18.657 PS1 Problem 2 asks VC-dimension questions (polygons / compact convex sets — see OCW PDF).
This is a Part-2 teaser: optional hard practice, not fully taught in Part 1.''')}
{box("hwsol", "How to use it now",
     '''Read the problem statement; try to shatter small point sets with the described classes; compare to the threshold / half-plane warm-ups above.
Full solutions belong in Part 2 — here the goal is to feel why a combinatorial dimension is the right next object.''')}
{box("intuition", "Link",
     '''If you can already compute a VC dimension for thresholds, you are ready for PS1 Problem 2’s geometry variants.''')}
{box("further", "Do not invent extras",
     '''Only this MIT PS1 Problem 2 is listed as hard practice in research.json for the bridge module.''')}
""",
            refs=[R_MIT_GC, R_UML, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "checklist-hw1",
            "Self-check before HW1 + further",
            f"""
{box("practice", "Part 1 fluency checklist",
     '''<ul class="checklist">
<li>State probability axioms &amp; continuity of $\\mathbb{{P}}$</li>
<li>Prove Borel–Cantelli I</li>
<li>Derive Chebyshev and state Hoeffding</li>
<li>Explain McDiarmid constants for $\\widehat F_n$, $\\chi$, peaks</li>
<li>Sketch Glivenko–Cantelli discretization</li>
<li>Prove MoM $e^{{-k/8}}$-style tail</li>
<li>Explain infinite-coins non-uniformity</li>
</ul>''')}
{box("hwq", "HW1 final pointer",
     '''Problems 1–2 theorem engine; 3 conceptual warning; 4–7 McDiarmid/union apps. Attempt warm-up + steps + corner before solutions.''')}
{box("result", "Library",
     '''Local: Najafi Part 1, UML, concentration notes, MIT PS1. Library: Mohri FML, Wainwright HDS. Open: Vershynin HDP.''')}
{box("further", "Standards",
     '''Student walkthrough README · DEEP_TEACHING.md · course AGENTS.md.''')}
""",
            refs=[R_NAJAFI, R_UML, R_CONC, R_HW1, R_VERSH, R_MOHRI, R_WAIN],
            quiz=[
                {
                    "q": "Finite-class uniform bounds pay which leading complexity price?",
                    "choices": ["log|H|", "|H|", "1/|H|", "VC=∞ always"],
                    "answer": "log|H|",
                    "why": "Union bound replaces δ by δ/|H|.",
                },
                {
                    "q": "Rademacher complexity measures capacity by correlating the class with…",
                    "choices": ["Gaussians only", "random ±1 signs", "deterministic +1 labels", "Cauchy noise"],
                    "answer": "random ±1 signs",
                    "why": "Definition uses Rademacher variables ε_i.",
                },
                {
                    "q": "Symmetrization is used to relate uniform deviations to…",
                    "choices": [
                        "Only Markov’s inequality",
                        "Rademacher averages of the class on the sample",
                        "Almost-sure equality R_n=R",
                        "Finite |H| only",
                    ],
                    "answer": "Rademacher averages of the class on the sample",
                    "why": "Bartlett-style bridge from empirical processes to Rademacher.",
                },
                {
                    "q": "Part 1 concentration tools become unnecessary in Part 2?",
                    "choices": [
                        "Yes",
                        "No — they remain under complexity arguments",
                        "Only for VC",
                        "Only for neural nets",
                    ],
                    "answer": "No — they remain under complexity arguments",
                    "why": "Rademacher proofs still use concentration/symmetrization.",
                },
            ],
        )
    )

    dump_module(
        mid="11-bridge",
        title="11 · Bridge to Part 2",
        order=11,
        slides=slides,
    )

    # Topic-specific density (never re-run the banned Slow-down padder).
    from _unique_density_failed8 import apply_module, load_expand

    apply_module("11-bridge", load_expand(), inject=True)
    print(f"wrote 11-bridge ({len(slides)} slides)")


if __name__ == "__main__":
    build()
