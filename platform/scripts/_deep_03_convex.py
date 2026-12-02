#!/usr/bin/env python3
"""Deep-teaching rewrite: 03-convex (research pack → DEEP_TEACHING.md)."""
from __future__ import annotations

from _walkthrough_helpers import (
    box,
    dump_module,
    slide,
    R_NAJAFI,
    R_HW1,
    R_UML,
    R_BOYD,
    R_CONC,
)

R_JENSEN = {
    "id": "statproof-jensen",
    "label": "StatProofBook Jensen",
    "url": "https://statproofbook.github.io/P/jens-ineq.html",
}
R_BOYD_BOOK = {
    "id": "boyd-cvxbook",
    "label": "Boyd & Vandenberghe",
    "url": "https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf",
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
            "ask-convex",
            "What is the convex preview asking?",
            f"""
{box("think", "What is this asking?",
     '''Part 1 is mostly concentration + generalization. Convexity shows up as the reason many ERM problems are “nice”: local minima are global, first-order conditions mean something, and regularized losses stay tractable.
This module is a preview — not a full convex-optimization course.''')}
{box("prereq", "Two-hop map",
     '''<strong>Hop 0:</strong> convex sets/functions; subgradients; regularized ERM hook.<br/>
<strong>Hop 1:</strong> convex combination / epigraph; subgradient inequality; regularized ERM.<br/>
<strong>Hop 2:</strong> first-order methods intuition; where convexity meets concentration; why convex losses simplify analysis.
You need hop 2 because “ERM works” in module 07 is about generalization; convexity is about computational / structural niceness.''')}
{box("def", "Glossary preview",
     '''A set is <dfn>convex</dfn> if segment endpoints stay inside when the segment does. A function is convex if its epigraph is a convex set (equivalently, Jensen’s inequality holds).''')}
""",
            refs=[R_BOYD_BOOK, R_UML, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "history-convex",
            "History & applications",
            f"""
{box("think", "Arc",
     '''Convex analysis (Rockafellar) and Boyd–Vandenberghe’s course/book made convex optimization the default language for many ML losses.
UML discusses convex learning problems; MIT 18.657 L3 already mixes finite-dictionary ERM with concentration — convexity is optional there, but when present it guides algorithms.''')}
{box("result", "Applications",
     '''Course: regularized ERM preview; hinge/logistic intuition. Outside: SVMs, logistic regression, lasso, projected gradient methods.''')}
{box("whatif", "Deep nets?",
     '''Training is nonconvex. Part 1 still uses convex examples because guarantees are cleaner; nonconvex analysis is a different story.''')}
{box("intuition", "Keep concentration separate",
     '''Convexity does not replace Hoeffding. It tells you the optimization landscape; concentration tells you the sample landscape.''')}
""",
            refs=[R_BOYD_BOOK, R_UML, R_MIT_L3, R_BOYD],
        )
    )

    slides.append(
        slide(
            "hop2-first-order",
            "Hop 2: first-order methods intuition",
            f"""
{box("def", "Glossary: gradient step",
     '''For differentiable $f$, a <strong>gradient descent</strong> step is $x\\leftarrow x-\\eta\\nabla f(x)$. For convex smooth $f$, sufficiently small $\\eta$ decreases $f$ and heads toward a global minimizer.''')}
{box("example", "Warm-up 1-D",
     '''$f(x)=x^2$, $\\nabla f=2x$. From $x=3$, step $\\eta=0.1$ → $3-0.6=2.4$. Keep stepping toward 0.''')}
{box("step", "Why this hop exists",
     '''Regularized ERM is often solved by first-order methods. You should picture “follow $-\\nabla$” before seeing subgradients for nondifferentiable penalties like $\\|w\\|_1$.''')}
{box("whatif", "Step size too large?",
     '''Even convex smooth functions can diverge if $\\eta$ exceeds $2/L$ for $L$-smooth $f$. Convexity alone does not forgive wild steps.''')}
{box("intuition", "Link",
     '''Boyd Ch. 9 sketches unconstrained minimization; we only need the geometric picture.''')}
""",
            refs=[R_BOYD_BOOK, R_BOYD],
        )
    )

    slides.append(
        slide(
            "hop2-meets-conc",
            "Hop 2: where convexity meets concentration",
            f"""
{box("think", "Two different jobs",
     '''Concentration (module 06–07): with high probability, $R_n$ is close to $R$ uniformly on a class.
Convexity: the map $w\\mapsto R_n(w)$ (or regularized version) is convex in the parameter, so optimization is tractable.''')}
{box("example", "MIT L3 finite dictionary",
     '''For finite $|\\mathcal{{H}}|=M$, concentration alone gives
$R(\\hat h)\\le R(h_*)+\\sqrt{{2\\log(2M/\\delta)/n}}$-style bounds — no convexity used.
Convexity becomes crucial when $\\mathcal{{H}}$ is parameterized by a continuous convex set.''')}
{box("whatif", "Convex but no concentration?",
     '''You can minimize $R_n$ perfectly and still overfit if the class is too rich. Convexity ≠ generalization.''')}
{box("intuition", "You need this because…",
     '''Students conflate “convex ERM” with “learns.” Module 07 separates the statistical claim.''')}
""",
            refs=[R_MIT_L3, R_UML, R_CONC],
        )
    )

    slides.append(
        slide(
            "hop2-why-convex-losses",
            "Hop 2: why convex losses simplify analysis",
            f"""
{box("def", "Glossary: convex loss",
     '''A loss $\\ell(\\cdot,y)$ is convex in the prediction/parameter if segments between losses lie above the graph — e.g. squared loss, hinge, logistic in the linear predictor.''')}
{box("example", "Squared loss",
     '''$\\ell(\\hat y,y)=(\\hat y-y)^2$ is convex in $\\hat y$. Average over samples keeps convexity.''')}
{box("step", "Simplifications",
     '''<ul>
<li>Every local minimum is global.</li>
<li>Subgradient inequality gives certificates $f(y)\\ge f(x)+\\langle g,y-x\\rangle$.</li>
<li>Jensen: $\\mathbb{{E}}f(X)\\ge f(\\mathbb{{E}}X)$ for convex $f$ (StatProofBook).</li>
</ul>''')}
{box("whatif", "0–1 loss?",
     '''Nonconvex in the predictor; ERM is combinatorial. Surrogate convex losses are used because of this hop.''')}
""",
            refs=[R_JENSEN, R_UML, R_BOYD_BOOK],
        )
    )

    slides.append(
        slide(
            "hop1-sets-fns",
            "Hop 1: convex sets, combinations, epigraph",
            f"""
{box("def", "Glossary: convex set / combination",
     '''$C$ is convex if $x,y\\in C$ ⇒ $\\theta x+(1-\\theta)y\\in C$ for all $\\theta\\in[0,1]$. That point is a <strong>convex combination</strong>.''')}
{box("def", "Glossary: epigraph",
     '''$\\mathrm{{epi}} f=\\{{(x,t): t\\ge f(x)\\}}$. $f$ is convex iff $\\mathrm{{epi}} f$ is a convex set.''')}
{box("example", "Warm-up",
     '''$[0,1]$ is convex. $\\{{0,1\\}}$ is not — the midpoint $1/2$ is missing. $f(x)=x^2$ has convex epigraph; $f(x)=-x^2$ does not.''')}
{box("step", "Chord picture",
     '''For convex $f$, the graph lies below chords: $f(\\theta x+(1-\\theta)y)\\le\\theta f(x)+(1-\\theta)f(y)$.''')}
{box("whatif", "Open vs closed?",
     '''Optimization often wants closed convex sets so projections / minima exist; open balls are convex but may lack minimizers of continuous functions.''')}
""",
            refs=[R_BOYD_BOOK, R_BOYD],
        )
    )

    slides.append(
        slide(
            "hop1-subgrad",
            "Hop 1: gradients and subgradient inequality",
            f"""
{box("def", "Glossary: subgradient",
     '''$g$ is a <strong>subgradient</strong> of $f$ at $x$ if $f(y)\\ge f(x)+\\langle g,y-x\\rangle$ for all $y$. If $f$ is differentiable and convex, $\\nabla f(x)$ is the unique subgradient.''')}
{box("example", "Warm-up: absolute value",
     '''$f(x)=|x|$ at $0$: any $g\\in[-1,1]$ is a subgradient. At $x=2$, only $g=1$.''')}
{box("step", "Why the inequality matters",
     '''It is the first-order characterization of convexity. Minimality: $0$ is a subgradient at $x^*$ ⇒ $x^*$ minimizes $f$.''')}
{box("whatif", "Nonconvex differentiable?",
     '''$\\nabla f(x)=0$ may be a saddle or local max. Subgradient certificates fail without convexity.''')}
{box("intuition", "Link to ERM",
     '''Nonsmooth regularizers ($\\|w\\|_1$) use subgradients; smooth losses use gradients.''')}
""",
            refs=[R_BOYD_BOOK, R_UML],
        )
    )

    slides.append(
        slide(
            "hop1-reg-erm",
            "Hop 1: regularized ERM",
            f"""
{box("def", "Glossary: regularized ERM",
     '''Minimize $R_n(w)+\\lambda\\Omega(w)$ with $\\lambda&gt;0$ and penalty $\\Omega$ (e.g. $\\|w\\|_2^2$ or $\\|w\\|_1$).''')}
{box("example", "Ridge intuition",
     '''$\\Omega(w)=\\|w\\|_2^2$ keeps weights from exploding; with squared loss the objective is strongly convex in $w$ for linear models.''')}
{box("step", "Why regularization",
     '''Statistically: restrict effective hypothesis complexity. Computationally: improve conditioning. Convexity: if $R_n$ and $\\Omega$ are convex, the sum is convex.''')}
{box("whatif", "$\\lambda=0$?",
     '''Unregularized ERM may still be convex (least squares) but can overfit rich features; concentration/generalization must carry more burden.''')}
{box("result", "Bridge to 07",
     '''Module 07 treats risk/ERM statistically; here we only plant the convex objective picture.''')}
""",
            refs=[R_UML, R_NAJAFI, R_MIT_L3],
        )
    )

    slides.append(
        slide(
            "diagram-epigraph",
            "Diagram: chord and epigraph",
            f"""
{box("think", "See convexity",
     '''The chord lies above the graph for a convex function; the epigraph is the region above the graph.''')}
<svg viewBox="0 0 420 160" width="100%" height="160" role="img" aria-label="Convex chord schematic">
  <path d="M40,120 Q210,20 380,120" fill="none" stroke="#1a3a5c" stroke-width="2"/>
  <line x1="80" y1="100" x2="320" y2="100" stroke="#6b1d1d" stroke-width="2" stroke-dasharray="4"/>
  <text x="150" y="30" font-size="12">graph of convex f</text>
  <text x="200" y="95" font-size="11" fill="#6b1d1d">chord</text>
</svg>
{box("example", "Numeric chord",
     '''$f(x)=x^2$, $x=0$, $y=2$: midpoint value $f(1)=1$, chord average $(0+4)/2=2\\ge 1$.''')}
{box("whatif", "Concave inverted",
     '''$-f$ convex means $f$ concave; chords go below the graph.''')}
""",
            refs=[R_BOYD_BOOK, R_JENSEN],
        )
    )

    slides.append(
        slide(
            "numeric-jensen",
            "Worked numeric: Jensen on $x^2$",
            f"""
{box("think", "Orient",
     '''Jensen (StatProofBook): for convex $f$, $f(\\mathbb{{E}}X)\\le\\mathbb{{E}}f(X)$.''')}
{box("step", "Coin example",
     '''$X\\in\\{{0,2\\}}$ with equal probability. $\\mathbb{{E}}X=1$, $f(x)=x^2$. Left: $f(1)=1$. Right: $\\mathbb{{E}}X^2=(0+4)/2=2$. Indeed $1\\le 2$.''')}
{box("step", "Local derivation sketch",
     '''For finite support, $f(\\sum p_i x_i)\\le\\sum p_i f(x_i)$ by iterating the chord definition — that <em>is</em> Jensen for simple r.v.s.''')}
{box("whatif", "f concave?",
     '''Inequality flips. Variance identity $\\mathbb{{E}}X^2-(\\mathbb{{E}}X)^2\\ge 0$ is Jensen for $x^2$.''')}
{box("result", "Put together",
     '''$\\boxed{{f(\\mathbb{{E}}X)\\le\\mathbb{{E}}f(X)}}$ for convex $f$ (when expectations exist).''')}
""",
            refs=[R_JENSEN, R_BOYD_BOOK],
        )
    )

    slides.append(
        slide(
            "playground-convex",
            "Playground: check a chord inequality",
            f"""
{box("think", " numerically",
     '''For $f(x)=x^2$, sample $\\theta$, $x$, $y$ and verify $f(\\theta x+(1-\\theta)y)\\le\\theta f(x)+(1-\\theta)f(y)$.''')}
<pre class="playground">
import random

def f(x):
    return x * x

ok = 0
for _ in range(20):
    x, y = random.uniform(-2, 2), random.uniform(-2, 2)
    theta = random.random()
    left = f(theta * x + (1 - theta) * y)
    right = theta * f(x) + (1 - theta) * f(y)
    ok += int(left <= right + 1e-9)
    print(f"θ={{theta:.2f}} left={{left:.4f}} right={{right:.4f}}")
print("satisfied", ok, "/20")
</pre>
{box("practice", "Practice",
     '''Replace $f$ by $-x^2$ and watch failures appear.''')}
""",
            refs=[R_BOYD_BOOK, R_JENSEN],
        )
    )

    slides.append(
        slide(
            "quiz-further-convex",
            "Micro-quiz & further study",
            f"""
{box("result", "Takeaway",
     '''Convex sets/epigraphs; subgradient inequality; regularized ERM stays convex; convexity ≠ generalization — concentration still required.''')}
{box("further", "Further",
     '''Boyd & Vandenberghe Ch. 2–3,9 · StatProofBook Jensen · UML convex learning · MIT 18.657 L3 · module 07 for ERM statistics.''')}
""",
            refs=[R_BOYD_BOOK, R_JENSEN, R_UML, R_MIT_L3, R_NAJAFI],
            quiz=[
                {
                    "q": "f is convex iff which set is convex?",
                    "choices": ["graph(f)", "epi(f)", "sublevel empty set only", "domain complement"],
                    "answer": "epi(f)",
                    "why": "Epigraph characterization of convex functions.",
                },
                {
                    "q": "Jensen for convex f says:",
                    "choices": [
                        "E f(X) ≤ f(E X)",
                        "f(E X) ≤ E f(X)",
                        "f(E X) = E f(X) always",
                        "Var(f(X))=0",
                    ],
                    "answer": "f(E X) ≤ E f(X)",
                    "why": "StatProofBook Jensen / chord definition.",
                },
                {
                    "q": "Convexity of the ERM objective primarily helps with…",
                    "choices": [
                        "Replacing the need for concentration",
                        "Optimization / landscape (local=global)",
                        "Making VC dimension finite",
                        "Forcing independence of samples",
                    ],
                    "answer": "Optimization / landscape (local=global)",
                    "why": "Generalization still needs uniform deviation control.",
                },
                {
                    "q": "A subgradient g of f at x satisfies…",
                    "choices": [
                        "f(y) ≤ f(x)+⟨g,y−x⟩",
                        "f(y) ≥ f(x)+⟨g,y−x⟩ for all y",
                        "g=0 always",
                        "g is the Hessian",
                    ],
                    "answer": "f(y) ≥ f(x)+⟨g,y−x⟩ for all y",
                    "why": "First-order convex supporting hyperplane inequality.",
                },
            ],
        )
    )

    dump_module(
        mid="03-convex",
        title="03 · Convex optimization (preview)",
        order=3,
        slides=slides,
    )

    # Topic-specific density (never re-run the banned Slow-down padder).
    from _unique_density_failed8 import apply_module, load_expand

    apply_module("03-convex", load_expand(), inject=True)
    print(f"wrote 03-convex ({len(slides)} slides)")


if __name__ == "__main__":
    build()
