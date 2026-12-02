#!/usr/bin/env python3
"""Deep-teaching rewrite: 02-linalg (research pack → DEEP_TEACHING.md)."""
from __future__ import annotations

from _walkthrough_helpers import (
    box,
    dump_module,
    slide,
    R_NAJAFI,
    R_HW1,
    R_CONC,
    R_LA_VID,
    R_VERSH,
    R_UML,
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
            "ask-linalg",
            "What do we need from linear algebra?",
            f"""
{box("think", "What is this asking?",
     '''HW1’s combinatorial concentration problems are not about eigenvalues. They ask: if I change one coordinate of the input, how much can $f$ move?
That sensitivity is a Lipschitz-in-each-coordinate statement — the language of McDiarmid’s $c_i$.''')}
{box("prereq", "Two-hop map",
     '''<strong>Hop 0:</strong> vectors/norms; Lipschitz ↔ bounded differences; graph cut preview.<br/>
<strong>Hop 1:</strong> inner product / Euclidean norm; changing one coordinate; bounded-differences constants $c_i$.<br/>
<strong>Hop 2:</strong> coordinates as features; adjacency / cut viewpoint; why McDiarmid needs Lipschitz-in-each-coordinate.
You need hop 2 because “$c_i=1$” on chromatic number is a story about vertices, not a matrix identity.''')}
{box("def", "Glossary preview",
     '''A <dfn>norm</dfn> measures vector size. A <dfn>bounded-differences constant</dfn> $c_i$ upper-bounds how much $f$ changes when only coordinate $i$ changes.''')}
""",
            refs=[R_VERSH, R_CONC, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "history-linalg",
            "History & where norms meet concentration",
            f"""
{box("think", "Arc",
     '''Classical linear algebra gives inner products and norms. High-dimensional probability (Vershynin HDP) and concentration books reuse that language for Lipschitz functions of independent coordinates.
McDiarmid’s inequality is the bridge HW1 cares about: combinatorial $f$ + independent randomness → sub-Gaussian tails via $\\sum c_i^2$.''')}
{box("result", "Applications",
     '''Course: chromatic number, peaks, empirical CDF ($c_i=1/n$), cuts. Outside: algorithmic stability, graph functionals, robust statistics.''')}
{box("whatif", "Thinking only in matrices?",
     '''Useful later for Part 2 / spectral methods, but HW1 Part-1 problems are mostly coordinate-Lipschitz stories.''')}
{box("intuition", "Why this module before 06",
     '''Module 06 states McDiarmid; here you learn to <em>find</em> $c_i$ on a toy $f$.''')}
""",
            refs=[R_VERSH, R_BLM, R_CONC, R_UML],
        )
    )

    slides.append(
        slide(
            "hop2-coordinates",
            "Hop 2: coordinates as features",
            f"""
{box("def", "Glossary: coordinate / feature",
     '''A vector $x=(x_1,\\dots,x_n)$ has <strong>coordinates</strong> $x_i$. In learning they are features; in McDiarmid they are independent random inputs to $f$.''')}
{box("example", "Warm-up",
     '''$x=(1,0,2)$. Changing the third coordinate to $5$ yields $(1,0,5)$. Only one slot moved — that is the “one-coordinate change” thought experiment.''')}
{box("step", "Why this hop exists",
     '''Bounded differences asks: for every fixed values of the other coordinates, how much can tweaking $x_i$ swing $f(x)$? You must think coordinatewise, not only “$\\|x-y\\|$ small.”''')}
{box("whatif", "Dependent coordinates?",
     '''McDiarmid’s classical statement needs independent inputs. Dependence breaks the martingale/exposure argument — different tools required.''')}
{box("intuition", "You need this because…",
     '''People quote “Lipschitz” globally ($|f(x)-f(y)|\\le L\\|x-y\\|$) and forget McDiarmid wants per-coordinate constants, which can be tighter and more combinatorial.''')}
""",
            refs=[R_VERSH, R_CONC],
        )
    )

    slides.append(
        slide(
            "hop2-adjacency-cut",
            "Hop 2: adjacency / cut viewpoint",
            f"""
{box("def", "Glossary: cut / adjacency",
     '''For a graph on $n$ vertices, an <strong>adjacency</strong> pattern of edges can be thought of as coordinates (edge indicators). A <strong>cut</strong> value counts edges leaving a set $S$.''')}
{box("example", "Warm-up",
     '''Two vertices, one possible edge $X\\in\\{{0,1\\}}$. Cut size across the partition is $X$ itself. Changing that one edge flips the cut by at most 1.''')}
{box("step", "Link to HW1",
     '''Balanced cuts in ER graphs: many edge indicators; concentration uses Hoeffding/union (module 10) or sensitivity ideas. Chromatic number uses vertex exposure with $c_i\\le 1$.''')}
{box("whatif", "Dense vs sparse",
     '''Constants $c_i$ may stay $O(1)$ even if the graph is dense — what matters is the swing of $f$, not the number of edges alone.''')}
{box("intuition", "Why preview cuts here",
     '''So module 10 is not the first time you see “edge = coordinate.”''')}
""",
            refs=[R_NAJAFI, R_HW1, R_CONC],
        )
    )

    slides.append(
        slide(
            "hop1-inner-norm",
            "Hop 1: inner products and Euclidean norm",
            f"""
{box("def", "Glossary: inner product / $\\ell_2$ norm",
     '''$\\langle u,v\\rangle=\\sum_i u_i v_i$. Euclidean norm $\\|u\\|_2=\\sqrt{{\\langle u,u\\rangle}}$.''')}
{box("example", "Warm-up",
     '''$u=(3,4)$, $\\|u\\|_2=5$. $u=(1,1,1)$, $\\|u\\|_2=\\sqrt{{3}}$.''')}
{box("step", "Cauchy–Schwarz (local use)",
     '''$|\\langle u,v\\rangle|\\le\\|u\\|_2\\|v\\|_2$. <em>Why we care lightly:</em> Lipschitz of linear functionals $x\\mapsto\\langle w,x\\rangle$ has constant related to $\\|w\\|$.''')}
{box("whatif", "Other norms?",
     '''$\\|u\\|_\\infty=\\max_i|u_i|$ and $\\|u\\|_1=\\sum|u_i|$ appear in robustness / sparse models. McDiarmid itself is not tied to $\\ell_2$.''')}
{box("intuition", "Keep norms in the toolkit",
     '''Vershynin §1.2 refreshes this; HW1 mostly needs the coordinate story more than spectral norms.''')}
""",
            refs=[R_VERSH, R_LA_VID, R_UML],
        )
    )

    slides.append(
        slide(
            "hop1-one-coord",
            "Hop 1: changing one coordinate",
            f"""
{box("think", "Orient",
     '''Fix $x=(x_1,\\dots,x_n)$. Replace $x_i$ by $x_i'$ to get $x^{{(i)}}$. The difference $|f(x)-f(x^{{(i)}})|$ is the swing from coordinate $i$.''')}
{box("example", "Warm-up: average",
     '''$f(x)=n^{{-1}}\\sum_j x_j$ with $x_j\\in[0,1]$. Changing one coordinate changes $f$ by at most $1/n$. So $c_i=1/n$.''')}
{box("example", "Warm-up: max",
     '''$f(x)=\\max_j x_j$ on $[0,1]^n$. Changing one coordinate changes the max by at most $1$, so $c_i\\le 1$ (often loose if that coordinate was not the unique max).''')}
{box("whatif", "Looking only at typical $x$?",
     '''$c_i$ must work for <em>every</em> configuration of the other coordinates — worst case, not average case.''')}
{box("intuition", "This is the McDiarmid homework skill",
     '''Before naming the inequality, write the one-coordinate difference bound.''')}
""",
            refs=[R_CONC, R_HW1, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "hop1-ci-mcdiarmid",
            "Hop 1: bounded-differences constants $c_i$",
            f"""
{box("def", "Glossary: bounded differences",
     '''$f$ has bounded differences with constants $c_i$ if $|f(x)-f(x^{{(i)}})|\\le c_i$ for all $x,x^{{(i)}}$ differing only at $i$.''')}
{box("step", "Why McDiarmid needs this",
     '''Independent inputs $X_1,\\dots,X_n$ and such an $f$ yield
$\\mathbb{{P}}(|f(X)-\\mathbb{{E}}f|\\ge t)\\le 2\\exp(-2t^2/\\sum_i c_i^2)$.
<em>Why:</em> exposing one coordinate at a time builds a martingale with bounded increments (module 06).''')}
{box("example", "Empirical CDF at fixed $t$",
     '''$f=\\widehat{{F}}_n(t)=n^{{-1}}\\sum_i \\mathbf{{1}}_{{\\{{X_i\\le t\\}}}}$ ⇒ $c_i=1/n$, $\\sum c_i^2=1/n$, Hoeffding-scale tails.''')}
{box("whatif", "One huge $c_i$?",
     '''If some $c_j=\\Theta(1)$ while you hoped for $1/n$ rates, the denominator $\\sum c_i^2$ stays large and tails worsen. Find tighter $c_i$ or a different $f$.''')}
{box("result", "Put together",
     '''$\\boxed{{c_i=\\sup|f(x)-f(x^{{(i)}})|}}$ then plug into McDiarmid.''')}
""",
            refs=[R_CONC, R_BLM, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "diagram-ci",
            "Diagram: one-coordinate exposure",
            f"""
{box("think", "Picture McDiarmid’s setup",
     '''Imagine $n$ slots. Flip slot $i$; $f$ moves by at most $c_i$. The exponent uses $\\sum c_i^2$ like a variance proxy.''')}
<svg viewBox="0 0 460 140" width="100%" height="140" role="img" aria-label="Coordinate exposure">
  <rect x="20" y="40" width="50" height="40" fill="#e8eef5" stroke="#1a3a5c"/>
  <rect x="90" y="40" width="50" height="40" fill="#f5e8e8" stroke="#6b1d1d"/>
  <rect x="160" y="40" width="50" height="40" fill="#e8eef5" stroke="#1a3a5c"/>
  <rect x="230" y="40" width="50" height="40" fill="#e8eef5" stroke="#1a3a5c"/>
  <text x="30" y="65" font-size="12">x1</text>
  <text x="100" y="65" font-size="12">x2'</text>
  <text x="170" y="65" font-size="12">x3</text>
  <text x="240" y="65" font-size="12">x4</text>
  <text x="320" y="55" font-size="12">|Δf| ≤ c2</text>
  <path d="M140,60 L300,60" stroke="#6b1d1d" stroke-width="2"/>
</svg>
{box("example", "Peaks preview",
     '''If one $X_i$ affects at most three peak indicators, a valid choice is $c_i=3$ (HW1 style).''')}
{box("whatif", "Overlapping influences",
     '''Dependencies among indicators are fine — McDiarmid does not need $f$ to be a sum, only the $c_i$ bounds.''')}
""",
            refs=[R_HW1, R_CONC],
        )
    )

    slides.append(
        slide(
            "numeric-ci",
            "Worked numeric: average vs max",
            f"""
{box("think", "Orient",
     '''$n=100$, compare $\\sum c_i^2$ for the mean and for the max on $[0,1]^n$.''')}
{box("step", "Mean",
     '''$c_i=1/100$, $\\sum c_i^2=100\\cdot(1/100)^2=1/100=0.01$. McDiarmid: $2\\exp(-2t^2/0.01)=2e^{{-200 t^2}}$. At $t=0.1$, bound $2e^{{-2}}=2/e^2\\approx 0.27$.''')}
{box("step", "Max",
     '''$c_i=1$, $\\sum c_i^2=100$. Bound $2\\exp(-2t^2/100)$. At $t=0.1$, exponent $-0.002$, bound $\\approx 2$ — useless. Need larger $t$ (order $\\sqrt{{n}}$) for nontrivial tails.''')}
{box("intuition", "Why",
     '''Max is sensitive at scale 1 per coordinate; mean dilutes by $1/n$. Same inequality, different usefulness.''')}
{box("whatif", "Rescaling max?",
     '''Sometimes study $\\max/\\log n$ etc.; the $c_i$ change with the functional you chose.''')}
""",
            refs=[R_CONC, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "playground-ci",
            "Playground: find $c_i$ and the exponent",
            f"""
{box("think", "Experiment",
     '''Pick a mode: mean or max. Print $c_i$, $\\sum c_i^2$, and McDiarmid’s bound at a chosen $t$.''')}
<pre class="playground">
import math

n = 100
t = 0.1
mode = "mean"  # or "max"
if mode == "mean":
    c = 1.0 / n
else:
    c = 1.0
sum_c2 = n * c * c
bound = min(1.0, 2 * math.exp(-2 * t * t / sum_c2))
print(f"mode={{mode}} c_i={{c}} sum c_i^2={{sum_c2}}")
print(f"McDiarmid bound at t={{t}}: {{bound:.6f}}")
</pre>
{box("practice", "Practice",
     '''Switch to max; raise $t$ until the bound drops below $0.05$. Roughly $t\\sim\\sqrt{{(n/2)\\log(40)}}$.''')}
""",
            refs=[R_CONC, R_LA_VID],
        )
    )

    slides.append(
        slide(
            "hw-sample-linalg",
            "HW sample: coloring & peaks",
            f"""
{box("hwq", "Sample from HW1",
     '''Problem 4 (coloring): argue $\\chi(G)-\\chi(G-v)\\in\\{{0,1\\}}$ so vertex exposure has $c_i\\le 1$.
Problem 5 (peaks): one $X_i$ affects at most three peak indicators ⇒ $c_i=3$.''')}
{box("hwsol", "Sketch",
     '''Coloring: removing/adding a vertex changes chromatic number by at most 1 (you never need more than one extra color for that vertex’s constraints in the difference argument used on the homework).
Peaks: write the peak indicators that mention index $i$; at most three involve $i$.''')}
{box("practice", "Practice",
     '''Let $f(X_1,\\dots,X_n)=\\max_i X_i$ with $X_i\\in[0,1]$. What is a valid $c_i$? Answer: $c_i\\le 1$.''')}
{box("whatif", "Using Hoeffding on χ(G) as if it were a sum?",
     '''Illegal — $\\chi(G)$ is not a sum of independent edge bits. Bounded differences is the right language.''')}
""",
            refs=[R_HW1, R_NAJAFI, R_CONC],
        )
    )

    slides.append(
        slide(
            "quiz-further-linalg",
            "Micro-quiz & further study",
            f"""
{box("result", "Takeaway",
     '''Coordinates → one-coordinate swings → $c_i$ → McDiarmid via $\\sum c_i^2$. Norms/inner products are background; cuts/adjacency preview HW apps.''')}
{box("further", "Further",
     '''Vershynin HDP §1.2 · concentration notes · Boucheron–Lugosi–Massart · 3Blue1Brown LA · modules 06 and 10.''')}
""",
            refs=[R_VERSH, R_CONC, R_BLM, R_LA_VID, R_HW1],
            quiz=[
                {
                    "q": "For the average of n bounded [0,1] coordinates, a valid c_i is?",
                    "choices": ["1", "1/n", "n", "√n"],
                    "answer": "1/n",
                    "why": "Changing one coordinate changes the mean by at most 1/n.",
                },
                {
                    "q": "McDiarmid’s exponent uses which quantity?",
                    "choices": ["∑ c_i", "∑ c_i²", "max c_i only", "∏ c_i"],
                    "answer": "∑ c_i²",
                    "why": "Bound is 2exp(−2t²/∑c_i²).",
                },
                {
                    "q": "Why is Hoeffding-on-a-sum the wrong first tool for χ(G)?",
                    "choices": [
                        "χ(G) is always Gaussian",
                        "χ(G) is not a sum of independent edge bits; use bounded differences",
                        "Graphs have no edges",
                        "c_i must be zero",
                    ],
                    "answer": "χ(G) is not a sum of independent edge bits; use bounded differences",
                    "why": "Combinatorial functionals need sensitivity constants.",
                },
                {
                    "q": "Bounded-differences c_i must hold…",
                    "choices": [
                        "Only in expectation",
                        "For every configuration of the other coordinates",
                        "Only at the mean vector",
                        "Only when n is even",
                    ],
                    "answer": "For every configuration of the other coordinates",
                    "why": "Worst-case one-coordinate Lipschitz.",
                },
            ],
        )
    )

    dump_module(
        mid="02-linalg",
        title="02 · Linear algebra prerequisites",
        order=2,
        slides=slides,
    )

    # Topic-specific density (never re-run the banned Slow-down padder).
    from _unique_density_failed8 import apply_module, load_expand

    apply_module("02-linalg", load_expand(), inject=True)
    print(f"wrote 02-linalg ({len(slides)} slides)")


if __name__ == "__main__":
    build()
