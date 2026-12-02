#!/usr/bin/env python3
"""Deep-teaching rewrite: 00-welcome (research pack → DEEP_TEACHING.md)."""
from __future__ import annotations

from _walkthrough_helpers import (
    box,
    dump_module,
    slide,
    R_NAJAFI,
    R_HW1,
    R_UML,
    R_CONC,
)


def build() -> None:
    slides = []

    slides.append(
        slide(
            "ask-welcome",
            "What is this deck asking you to do?",
            f"""
{box("think", "What is this asking?",
     '''Not to memorize theorem names. To rebuild each argument the way you would on scrap paper
the night before HW1: orient → toy numbers → steps with italic <em>why</em> → corner cases → a tiny practice check.
This module is the map of that habit and of the Part-1 → HW1 path.''')}
{box("prereq", "Two-hop map (why these first)",
     '''<strong>Hop 0:</strong> how to use the interactive deck; map HW1 themes to modules.<br/>
<strong>Hop 1:</strong> the walkthrough habit; the module roadmap calculus→…→MoM; the HW1 question→theory table.<br/>
<strong>Hop 2:</strong> what concentration inequalities buy you (finite-$n$ high-probability $\\varepsilon$); why ERM needs uniform convergence (pointwise control is not enough).
You need hop 2 because otherwise the later modules look like disconnected tricks.''')}
{box("def", "Glossary preview",
     '''A <dfn>walkthrough</dfn> is a slow derivation with warm-ups and what-ifs, not a cheat sheet.
A <dfn>module</dfn> here is one JSON deck under <code>content/modules/</code>.
We redefine each term on first use below.''')}
""",
            kicker="Bottom-up path from calculus & probability to the HW1 theorems.",
            refs=[R_NAJAFI, R_UML, R_HW1],
        )
    )

    slides.append(
        slide(
            "history-deck",
            "Where this course arc comes from",
            f"""
{box("think", "History / course arc",
     '''MLT Part 1 (Najafi notes / local lesson PDF) is the classical “nonasymptotic learning” opening:
probability refreshers → concentration ladder → risk/ERM → empirical processes lite (Glivenko–Cantelli) → robust mean estimation (MoM) → combinatorial HW applications.
The interactive deck is a Student Walkthrough packaging of that arc so you can drill before writing HW1.''')}
{box("result", "Applications of the deck itself",
     '''Course: every theory line on HW1 should trace to a module. Outside: the same ladder appears in bandits, randomized algorithms, and robust statistics textbooks (UML, Boucheron–Lugosi–Massart, Vershynin).''')}
{box("whatif", "What if you only watch lecture once?",
     '''Lecture pace skips the toy cases. The deck exists so you can pause on $\\varepsilon=0.1$, $n=100$, and rebuild the exponent before the exam.''')}
{box("intuition", "Why a “welcome” module at all",
     '''Without a map, people jump to Hoeffding, skip indicators/MGFs, then freeze on McDiarmid constants.
This module forces the hop-2 motivations into the open before calculus.''')}
""",
            refs=[R_NAJAFI, R_HW1, R_CONC],
        )
    )

    slides.append(
        slide(
            "hop2-concentration-buys",
            "Hop 2: what concentration buys you",
            f"""
{box("def", "Glossary: high-probability bound",
     '''A statement “with probability at least $1-\\delta$, $|\\widehat{{\\theta}}-\\theta|\\le\\varepsilon$” is a <strong>high-probability</strong> (finite-sample) guarantee.
It is stronger than “in expectation” and more homework-usable than a bare CLT approximation.''')}
{box("example", "Warm-up numbers",
     '''Suppose i.i.d. bits and Hoeffding gives $\\mathbb{{P}}(|\\bar X-\\mathbb{{E}}\\bar X|\\ge 0.1)\\le 2e^{{-2n(0.1)^2}}$.
For $n=185$, the right-hand side is about $0.05$. So concentration converted a range assumption into a concrete $(n,\\varepsilon,\\delta)$ triple.''')}
{box("step", "Why you need this hop before module 06",
     '''Every HW1 “show that with high probability…” is asking for a tail tool + often an inversion $n(\\varepsilon,\\delta)$.
Without knowing that goal, the Markov→Hoeffding ladder looks like pure probability trivia.''')}
{box("whatif", "What if you only know a CLT?",
     '''“$\\approx$ Gaussian for large $n$” does not by itself give a legal finite-$n$ $\\varepsilon$ with explicit $\\delta$ on a problem set. Concentration inequalities are the homework-safe substitute.''')}
{box("intuition", "Link forward",
     '''Module 06 teaches the ladder in full. Here we only need the <em>purpose</em>: buy $\\varepsilon$ that shrinks with $n$ at a rate you can invert.''')}
""",
            refs=[R_CONC, R_NAJAFI, R_HW1],
        )
    )

    slides.append(
        slide(
            "hop2-uniform-need",
            "Hop 2: why ERM needs uniform convergence",
            f"""
{box("def", "Glossary: pointwise vs uniform",
     '''<strong>Pointwise</strong> control: for each fixed predictor $h$, $|R_n(h)-R(h)|$ is small w.h.p.
<strong>Uniform</strong> control: $\\sup_{{h\\in\\mathcal{{H}}}}|R_n(h)-R(h)|$ is small w.h.p. — simultaneously for the whole class.''')}
{box("example", "Toy failure mode (preview of 07)",
     '''Infinite fair-coin thresholds: for each fixed $t$, the empirical frequency converges, but you can always pick a threshold that overfits the sample.
Pointwise OK, uniform fails — ERM can chase noise.''')}
{box("step", "Why this hop exists in the welcome",
     '''Modules 07–08 exist because minimizing empirical risk only transfers to true risk when the deviation is controlled uniformly (or via a surrogate like a finite $\\varepsilon$-net / Glivenko grid).''')}
{box("whatif", "Finite class?",
     '''If $|\\mathcal{{H}}|&lt;\\infty$, union bound + Hoeffding gives uniform control with a $\\log|\\mathcal{{H}}|$ price. Infinite classes need more structure (GC, VC, Rademacher — Part 2 bridge).''')}
{box("intuition", "You need this because…",
     '''Otherwise “just ERM” sounds complete after module 04. It is not — the learning spine is the uniform step.''')}
""",
            refs=[R_UML, R_NAJAFI, R_HW1],
        )
    )

    slides.append(
        slide(
            "hop1-walkthrough-habit",
            "Hop 1: the walkthrough habit",
            f"""
{box("think", "Orient",
     '''Every topic in this deck (and every HW theory subpart) is supposed to follow six roles. Skipping warm-ups is how you “recognize the theorem” and still freeze on constants.''')}
{box("step", "The six roles",
     '''<ol>
<li><strong>Ask / orient</strong> — restate the goal in your own words.</li>
<li><strong>Warm-up</strong> — plug in $n=2$, a fair coin, or $\\varepsilon=0.1$.</li>
<li><strong>Steps + why</strong> — each non-obvious line gets an italic <em>why</em>.</li>
<li><strong>Corner / what-if</strong> — break an assumption on purpose.</li>
<li><strong>Practice</strong> — one short check without looking.</li>
<li><strong>HW1 sample</strong> — when the topic feeds the homework, quote a tiny piece and open the guide chip.</li>
</ol>''')}
{box("example", "Warm-up of the habit itself",
     '''Claim: “$\\sum e^{{-cn}}&lt;\\infty$ for $c&gt;0$.” Orient: geometric series. Warm-up: $c=1$, ratio $e^{{-1}}\\approx 0.37$. Why: $|r|&lt;1$. What-if: $c=0$ then every term is 1 and the sum diverges.''')}
{box("whatif", "What if you write “by Hoeffding” with no setup?",
     '''The walkthrough standard fails. Rebuild ranges, independence, and the exponent — or cite McDiarmid constants explicitly.''')}
{box("intuition", "Voice",
     '''Write like a Master’s student a bit behind the course thinking out loud — not like a textbook abstract.''')}
""",
            refs=[R_HW1, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "hop1-roadmap",
            "Hop 1: roadmap of modules",
            f"""
{box("think", "Where are we going?",
     '''Five layers. Each later layer assumes you can rebuild the earlier one with a toy example.''')}
{box("step", "The five layers",
     '''<ol>
<li><strong>Prerequisites:</strong> 01 calculus (series + Chernoff dial) → 02 linear algebra (norms / $c_i$) → 03 convex preview (ERM losses).</li>
<li><strong>Probability core:</strong> 04 spaces/expectation/MGF → 05 modes of convergence &amp; Borel–Cantelli.</li>
<li><strong>Concentration ladder:</strong> 06 Markov → Chebyshev → Chernoff/Hoeffding → McDiarmid → invert $n(\\varepsilon,\\delta)$.</li>
<li><strong>Learning spine:</strong> 07 risk/ERM/uniform → 08 Glivenko–Cantelli → 09 median of means.</li>
<li><strong>HW1 toolkits + bridge:</strong> 10 amplification/cuts/coloring/peaks → 11 Part-2 teaser (Rademacher/VC).</li>
</ol>''')}
{box("intuition", "Why this order",
     '''You cannot honestly say “by BC I” without series tails (01+05), or “McDiarmid $c_i=1$” without thinking about changing one coordinate (02).''')}
{box("whatif", "Jumping to 06 first?",
     '''Possible if your probability is strong — but HW1 combinatorial $c_i$ problems still need 02 and 10.''')}
<svg viewBox="0 0 520 120" width="100%" height="120" role="img" aria-label="Module roadmap schematic">
  <rect x="8" y="40" width="70" height="36" fill="#e8eef5" stroke="#1a3a5c"/>
  <text x="18" y="62" font-size="11">01–03</text>
  <rect x="110" y="40" width="70" height="36" fill="#e8eef5" stroke="#1a3a5c"/>
  <text x="120" y="62" font-size="11">04–05</text>
  <rect x="212" y="40" width="70" height="36" fill="#d6e4f5" stroke="#1a3a5c"/>
  <text x="228" y="62" font-size="11">06</text>
  <rect x="314" y="40" width="70" height="36" fill="#d6e4f5" stroke="#1a3a5c"/>
  <text x="322" y="62" font-size="11">07–09</text>
  <rect x="416" y="40" width="90" height="36" fill="#f5e8e8" stroke="#6b1d1d"/>
  <text x="428" y="62" font-size="11">10–11 HW</text>
  <path d="M78,58 L110,58 M180,58 L212,58 M282,58 L314,58 M384,58 L416,58" stroke="#333" stroke-width="2" marker-end="url(#a)"/>
</svg>
""",
            refs=[R_NAJAFI, R_HW1],
        )
    )

    slides.append(
        slide(
            "hw1-map-deep",
            "Hop 1: HW1 question → theory map",
            f"""
{box("example", "Warm-up jump table",
     '''Pick one HW1 theme. Jump to the module in the right column, work the practice slides, then open the HW1 guide chip for the full write-up.''')}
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
{box("intuition", "How to use the table",
     '''Do not read every module linearly before starting HW1. Start from the row that matches the problem, drill that module’s quiz, then branch to prerequisites named in its two-hop map.''')}
{box("whatif", "Theme not listed?",
     '''Check the HW1 theory guide index; Part-2 ideas (VC) live in module 11 as a teaser only.''')}
""",
            kicker="Jump table → drill modules → open HW1 guide.",
            refs=[R_HW1, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "numeric-welcome",
            "Worked numeric: pick $(\\varepsilon,\\delta)$ → which tool?",
            f"""
{box("think", "Orient",
     '''A concrete planning exercise: you want $|\\bar X-\\mu|\\le 0.05$ with probability $\\ge 0.99$ for bounded $[0,1]$ averages. Which module’s formula do you open?''')}
{box("step", "Steps + why",
     '''<ol>
<li>Structure: i.i.d. bounded → Hoeffding (module 06), not raw Markov.</li>
<li>Bound: $2e^{{-2n\\varepsilon^2}}\\le\\delta$ with $\\varepsilon=0.05$, $\\delta=0.01$.</li>
<li>Invert: $n\\ge \\log(2/0.01)/(2\\cdot 0.0025)=\\log(200)/0.005$. Since $\\log 200\\approx 5.3$, $n\\ge 1060$ roughly (natural log).</li>
<li><em>Why natural log:</em> the exponent is written with $e^{{\\cdot}}$, so take $\\ln$.</li>
</ol>''')}
{box("example", "If you only had variance",
     '''Chebyshev needs $\\mathrm{{Var}}(\\bar X)/\\varepsilon^2\\le\\delta$. With variance proxy $1/(4n)$: $1/(4n\\varepsilon^2)\\le 0.01$ ⇒ $n\\ge 1/(4\\cdot 0.0025\\cdot 0.01)=10000$. Same $\\varepsilon,\\delta$, much larger $n$ — why boundedness buys exponential tails.''')}
{box("whatif", "Unbounded with only finite variance?",
     '''Hoeffding illegal. MoM (module 09) restores high-probability rates with $k\\sim\\log(1/\\delta)$ blocks.''')}
{box("result", "Put together",
     '''Bounded i.i.d. → 06 + invert. Variance-only → 09 or Chebyshev. Combinatorial $f$ → McDiarmid $c_i$ in 06/10.''')}
""",
            refs=[R_CONC, R_HW1, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "playground-welcome",
            "Playground: invert Hoeffding for sample size",
            f"""
{box("think", "Verify the arithmetic yourself",
     '''Edit $\\varepsilon$ and $\\delta$. The playground prints the Hoeffding sample-size lower bound for $[0,1]$ averages. This is the same algebra as the previous slide.''')}
<pre class="playground">
import math

eps = 0.05
delta = 0.01
# Hoeffding: 2 exp(-2 n eps^2) <= delta  =>  n >= log(2/delta) / (2 eps^2)
n = math.ceil(math.log(2 / delta) / (2 * eps ** 2))
print(f"eps={{eps}}, delta={{delta}}")
print(f"n >= {{n}}")
print("check bound:", 2 * math.exp(-2 * n * eps ** 2))
</pre>
{box("intuition", "What you should see",
     '''Smaller $\\varepsilon$ explodes $n$ like $1/\\varepsilon^2$. Smaller $\\delta$ only costs a log. That asymmetry is why learning theory cares so much about the rate in $\\varepsilon$.''')}
{box("practice", "Practice",
     '''Set $\\varepsilon=0.1$, $\\delta=0.05$. Confirm $n$ near 185. Then change $\\delta$ to $10^{{-6}}$ and watch $n$ grow only modestly.''')}
""",
            refs=[R_CONC, R_NAJAFI, R_HW1],
        )
    )

    slides.append(
        slide(
            "nav-howto",
            "How to navigate the platform",
            f"""
{box("def", "Glossary: manifest / catalog",
     '''<dfn>manifest.json</dfn> lists module files the deck loads.
<dfn>catalog.json</dfn> holds source chips (PDFs, videos) referenced by <code>refs</code> ids on each slide.''')}
{box("step", "Controls",
     '''Sidebar TOC · keyboard <span class="kbd">←</span> <span class="kbd">→</span> <span class="kbd">Space</span> · toggle TOC <span class="kbd">T</span> · fullscreen <span class="kbd">F</span>.
Serve via <code>./scripts/serve.sh</code> from the course root so HW1 guide chips resolve.''')}
{box("example", "Warm-up",
     '''Open module 06, jump to the playground slide, change $n$, then open a StatProofBook chip from refs — that is the intended loop.''')}
{box("whatif", "Opening JSON files alone?",
     '''You lose KaTeX, quizzes, and Pyodide. Always use the platform shell.''')}
{box("result", "Design reminder",
     '''Content lives in <code>content/modules/*.json</code>. Deep-teaching density rules live in <code>DEEP_TEACHING.md</code>; this welcome module is your on-ramp.''')}
""",
            refs=[R_NAJAFI, R_HW1],
        )
    )

    slides.append(
        slide(
            "practice-start",
            "Practice — pick your first drill",
            f"""
{box("practice", "Practice check",
     '''Without looking ahead: name one inequality that needs only a mean, one that needs a variance, and one that needs bounded independent summands. (Answers live in module 06: Markov / Chebyshev / Hoeffding.)''')}
{box("hwq", "Sample from HW1 mindset",
     '''Before writing Problem 1, ask: am I proving a mode of convergence (05), a finite-$n$ tail (06), or a uniform statement (07–08)? The welcome map should pick the lane in under a minute.''')}
{box("whatif", "What if you skip warm-ups?",
     '''You will recognize the theorem statement and still freeze on HW1 when the constants or the union bound show up. The warm-up is the rehearsal.''')}
{box("result", "Further",
     '''Next: module 01 refreshes series tails and the one-variable calculus behind Chernoff optimization. Full boxed solutions: HW1 theory guide / walkthrough HTML.''')}
""",
            refs=[R_HW1, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "quiz-further-welcome",
            "Micro-quiz & further study",
            f"""
{box("result", "Takeaway",
     '''Use the walkthrough habit; follow the five-layer roadmap; jump from the HW1 table; remember concentration buys $(n,\\varepsilon,\\delta)$ and ERM needs uniform control.''')}
{box("further", "Further study",
     '''Course Part 1 notes · HW1 PDF + theory guide · DEEP_TEACHING.md bar · next module 01 calculus.''')}
""",
            refs=[R_NAJAFI, R_HW1, R_UML, R_CONC],
            quiz=[
                {
                    "q": "Which module is the first place to drill Borel–Cantelli I / limsup?",
                    "choices": ["01 · Calculus", "05 · Convergence", "09 · MoM", "11 · Bridge"],
                    "answer": "05 · Convergence",
                    "why": "Modes of convergence and BC live in module 05; 01 only supplies series tails.",
                },
                {
                    "q": "Why is a CLT alone not enough for typical HW1 high-probability ε?",
                    "choices": [
                        "CLT needs infinite variance",
                        "CLT is asymptotic and does not by itself give a finite-n (ε,δ) guarantee",
                        "CLT forbids independence",
                        "CLT only applies to Bernoulli",
                    ],
                    "answer": "CLT is asymptotic and does not by itself give a finite-n (ε,δ) guarantee",
                    "why": "Concentration inequalities are the homework-safe finite-sample tool.",
                },
                {
                    "q": "ERM needs which kind of deviation control to transfer empirical to true risk?",
                    "choices": [
                        "Pointwise only",
                        "Uniform (or structured surrogate)",
                        "Only Markov on the loss",
                        "Only almost-sure pathwise equality",
                    ],
                    "answer": "Uniform (or structured surrogate)",
                    "why": "Pointwise convergence can hold while sup deviations stay large; see module 07.",
                },
                {
                    "q": "Inverting 2e^{−2nε²}≤δ, how does n scale in ε (leading order)?",
                    "choices": ["1/ε", "1/ε²", "ε", "log ε"],
                    "answer": "1/ε²",
                    "why": "n ≥ log(2/δ)/(2ε²) — quadratic in 1/ε.",
                },
            ],
        )
    )

    dump_module(
        mid="00-welcome",
        title="00 · How to use this deck",
        order=0,
        slides=slides,
    )

    # Topic-specific density (never re-run the banned Slow-down padder).
    from _unique_density_failed8 import apply_module, load_expand

    apply_module("00-welcome", load_expand(), inject=True)
    print(f"wrote 00-welcome ({len(slides)} slides)")


if __name__ == "__main__":
    build()
