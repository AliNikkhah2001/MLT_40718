#!/usr/bin/env python3
"""Generate minimal-academic hw1-theory-guide.html."""
from pathlib import Path

OUT = Path(__file__).with_name("hw1-theory-guide.html")


def why(tid: str, label: str = "why?") -> str:
    return f'<a class="why" href="#{tid}">{label}</a>'


def qa(qid: str, title: str, question_html: str, solution_html: str, q_open: bool = True) -> str:
    qo = " open" if q_open else ""
    return f'''
<details class="qa q" id="{qid}"{qo}>
  <summary><span class="kind">Question</span><span class="summary-title">{title}</span></summary>
  <div class="qa-body">{question_html}</div>
</details>
<details class="qa a" id="{qid}-sol">
  <summary><span class="kind">Solution</span><span class="summary-title">{title}</span></summary>
  <div class="qa-body">{solution_html}</div>
</details>
'''


def teach(tid: str, kind: str, css: str, title: str, body: str) -> str:
    return f'''
<article class="teach {css} anchor-target" id="{tid}">
  <header><span class="kind">{kind}</span><h3>{title}</h3></header>
  <div class="body">{body}</div>
</article>
'''


# —— SVG visualizations ——
VIZ_CONVERGENCE = r'''
<figure class="viz">
<svg viewBox="0 0 420 110" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Convergence ladder">
  <defs><marker id="arr" markerWidth="7" markerHeight="7" refX="5" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#333"/></marker></defs>
  <rect x="20" y="35" width="100" height="36" fill="#fff" stroke="#111"/>
  <text x="70" y="57" text-anchor="middle" font-size="13" font-family="Georgia,serif">a.s.</text>
  <line x1="125" y1="53" x2="165" y2="53" stroke="#333" marker-end="url(#arr)"/>
  <rect x="170" y="35" width="110" height="36" fill="#fff" stroke="#111"/>
  <text x="225" y="57" text-anchor="middle" font-size="13" font-family="Georgia,serif">in probability</text>
  <line x1="285" y1="53" x2="325" y2="53" stroke="#333" stroke-dasharray="3 3" marker-end="url(#arr)"/>
  <rect x="330" y="35" width="70" height="36" fill="#f7f7f7" stroke="#888"/>
  <text x="365" y="57" text-anchor="middle" font-size="12" font-family="Georgia,serif">L¹</text>
  <text x="210" y="98" text-anchor="middle" font-size="11" fill="#555" font-family="Helvetica,sans-serif">solid = always; dashed = needs extra conditions (e.g. BC I)</text>
</svg>
<figcaption>Lesson Ch. 2 “convergence ladder”: almost-sure is stronger than in-probability; climbing up needs Borel–Cantelli.</figcaption>
</figure>
'''

VIZ_LIMSUP = r'''
<figure class="viz">
<svg viewBox="0 0 440 130" xmlns="http://www.w3.org/2000/svg" role="img">
  <text x="10" y="18" font-size="12" font-family="Helvetica,sans-serif" fill="#555">timeline of trials n = 1,2,3,…</text>
  <line x1="20" y1="70" x2="420" y2="70" stroke="#111"/>
  <!-- events as ticks that hit -->
  <g stroke="#6b1d1d" stroke-width="3">
    <line x1="50" y1="55" x2="50" y2="85"/><line x1="95" y1="55" x2="95" y2="85"/>
    <line x1="180" y1="55" x2="180" y2="85"/><line x1="260" y1="55" x2="260" y2="85"/>
    <line x1="340" y1="55" x2="340" y2="85"/><line x1="390" y1="55" x2="390" y2="85"/>
  </g>
  <text x="50" y="48" text-anchor="middle" font-size="10" fill="#6b1d1d">A₁</text>
  <text x="95" y="48" text-anchor="middle" font-size="10" fill="#6b1d1d">A₂</text>
  <text x="180" y="48" text-anchor="middle" font-size="10" fill="#6b1d1d">A₅</text>
  <text x="260" y="48" text-anchor="middle" font-size="10" fill="#6b1d1d">A₈</text>
  <text x="340" y="48" text-anchor="middle" font-size="10" fill="#6b1d1d">A₁₂</text>
  <text x="390" y="48" text-anchor="middle" font-size="10" fill="#6b1d1d">…</text>
  <text x="220" y="118" text-anchor="middle" font-size="12" font-family="Georgia,serif">ω ∈ limsup Aₙ  ⇔  infinitely many ticks hit ω</text>
</svg>
<figcaption>$\limsup A_n$ = “$A_n$ happens infinitely often”. BC I says: if $\sum\mathbb{P}(A_n)&lt;\infty$, that set has probability 0.</figcaption>
</figure>
'''

VIZ_HOEFFDING = r'''
<figure class="viz">
<svg viewBox="0 0 440 150" xmlns="http://www.w3.org/2000/svg" role="img">
  <text x="20" y="22" font-size="12" font-family="Helvetica,sans-serif" fill="#555">average of n bounded variables</text>
  <!-- bell-ish curve -->
  <path d="M40,120 C80,120 100,40 160,40 C220,40 240,120 280,120" fill="none" stroke="#1a3a5c" stroke-width="2"/>
  <line x1="160" y1="35" x2="160" y2="125" stroke="#111" stroke-dasharray="2 2"/>
  <text x="160" y="140" text-anchor="middle" font-size="12">μ</text>
  <rect x="210" y="40" width="70" height="80" fill="rgba(107,29,29,0.08)" stroke="#6b1d1d"/>
  <text x="245" y="30" text-anchor="middle" font-size="11" fill="#6b1d1d">tail ≥ ε</text>
  <text x="360" y="70" font-size="13" font-family="Georgia,serif">≤ 2e^{−2nε²}</text>
  <text x="360" y="92" font-size="11" fill="#555" font-family="Helvetica,sans-serif">independent of variance</text>
</svg>
<figcaption>Hoeffding: only needs bounds $[a_i,b_i]$, not a variance. Doubling $n$ squares the exponent.</figcaption>
</figure>
'''

VIZ_MCDIARMID = r'''
<figure class="viz">
<svg viewBox="0 0 440 130" xmlns="http://www.w3.org/2000/svg" role="img">
  <text x="16" y="20" font-size="12" fill="#555" font-family="Helvetica,sans-serif">f(Z₁,…,Zₙ) with |Δᵢ f| ≤ cᵢ</text>
  <g font-family="Georgia,serif" font-size="13">
    <rect x="30" y="45" width="40" height="28" fill="#fff" stroke="#111"/><text x="50" y="63" text-anchor="middle">Z₁</text>
    <rect x="85" y="45" width="40" height="28" fill="#fff" stroke="#111"/><text x="105" y="63" text-anchor="middle">Z₂</text>
    <rect x="140" y="45" width="40" height="28" fill="#faf4f4" stroke="#6b1d1d" stroke-width="2"/><text x="160" y="63" text-anchor="middle">Zᵢ</text>
    <text x="195" y="63">…</text>
    <rect x="220" y="45" width="40" height="28" fill="#fff" stroke="#111"/><text x="240" y="63" text-anchor="middle">Zₙ</text>
  </g>
  <path d="M160,78 L160,95 L300,95 L300,78" fill="none" stroke="#6b1d1d"/>
  <text x="300" y="112" font-size="12" font-family="Helvetica,sans-serif">change Zᵢ ⇒ f moves ≤ cᵢ</text>
  <text x="360" y="55" font-size="12" font-family="Georgia,serif">2e^{−2t²/∑cᵢ²}</text>
</svg>
<figcaption>McDiarmid = Hoeffding for Lipschitz functions of independent inputs. Same proof idea as bounded martingale differences.</figcaption>
</figure>
'''

VIZ_POINTWISE_UNIFORM = r'''
<figure class="viz">
<svg viewBox="0 0 460 160" xmlns="http://www.w3.org/2000/svg" role="img">
  <text x="20" y="20" font-size="12" font-family="Helvetica,sans-serif" fill="#555">each row = one coin j; each column = time n</text>
  <!-- grid of dots: each row converges, but a bad red moves rightward -->
  <g fill="#1a3a5c">
    <circle cx="60" cy="50" r="3"/><circle cx="100" cy="50" r="3"/><circle cx="140" cy="50" r="3"/><circle cx="180" cy="50" r="3"/><circle cx="220" cy="50" r="3"/><circle cx="260" cy="50" r="3"/>
    <circle cx="60" cy="75" r="3"/><circle cx="100" cy="75" r="3"/><circle cx="140" cy="75" r="3"/><circle cx="180" cy="75" r="3"/><circle cx="220" cy="75" r="3"/><circle cx="260" cy="75" r="3"/>
    <circle cx="60" cy="100" r="3"/><circle cx="100" cy="100" r="3"/><circle cx="140" cy="100" r="3"/><circle cx="180" cy="100" r="3"/><circle cx="220" cy="100" r="3"/><circle cx="260" cy="100" r="3"/>
    <circle cx="60" cy="125" r="3"/><circle cx="100" cy="125" r="3"/><circle cx="140" cy="125" r="3"/><circle cx="180" cy="125" r="3"/><circle cx="220" cy="125" r="3"/><circle cx="260" cy="125" r="3"/>
  </g>
  <g fill="#6b1d1d">
    <circle cx="60" cy="50" r="5"/><circle cx="100" cy="75" r="5"/><circle cx="140" cy="100" r="5"/><circle cx="180" cy="125" r="5"/><circle cx="220" cy="50" r="5"/><circle cx="260" cy="100" r="5"/>
  </g>
  <text x="320" y="70" font-size="12" font-family="Georgia,serif">blue: each fixed j → ½</text>
  <text x="320" y="95" font-size="12" font-family="Georgia,serif" fill="#6b1d1d">red: argmaxⱼ drifts with n</text>
  <text x="320" y="120" font-size="12" font-family="Georgia,serif">⇒ supⱼ stays large</text>
</svg>
<figcaption>Problem 3 picture: pointwise (even simultaneous over countable j) ≠ uniform in j.</figcaption>
</figure>
'''

VIZ_MOM = r'''
<figure class="viz">
<svg viewBox="0 0 460 140" xmlns="http://www.w3.org/2000/svg" role="img">
  <text x="16" y="20" font-size="12" fill="#555" font-family="Helvetica,sans-serif">N samples → k block means → median</text>
  <g font-size="11" font-family="Helvetica,sans-serif">
    <rect x="20" y="40" width="70" height="50" fill="#eef3f7" stroke="#1a3a5c"/><text x="55" y="68" text-anchor="middle">block 1</text>
    <rect x="100" y="40" width="70" height="50" fill="#eef3f7" stroke="#1a3a5c"/><text x="135" y="68" text-anchor="middle">block 2</text>
    <rect x="180" y="40" width="70" height="50" fill="#faf4f4" stroke="#6b1d1d"/><text x="215" y="68" text-anchor="middle">outlier</text>
    <rect x="260" y="40" width="70" height="50" fill="#eef3f7" stroke="#1a3a5c"/><text x="295" y="68" text-anchor="middle">block k</text>
  </g>
  <path d="M55,95 L55,110 L295,110 L295,95" fill="none" stroke="#111"/>
  <text x="175" y="132" text-anchor="middle" font-size="13" font-family="Georgia,serif">median(Y₁,…,Yₖ) ignores a minority of bad blocks</text>
</svg>
<figcaption>Only need $\mathrm{Var}&lt;\infty$ (Chebyshev on blocks) + Hoeffding on the $0/1$ “bad-block” bits.</figcaption>
</figure>
'''

VIZ_ECDF = r'''
<figure class="viz">
<svg viewBox="0 0 440 150" xmlns="http://www.w3.org/2000/svg" role="img">
  <line x1="40" y1="120" x2="400" y2="120" stroke="#111"/>
  <line x1="40" y1="120" x2="40" y2="20" stroke="#111"/>
  <path d="M40,120 C120,120 140,80 220,55 C300,30 340,25 400,20" fill="none" stroke="#888" stroke-width="2"/>
  <path d="M40,120 L90,120 L90,95 L150,95 L150,70 L240,70 L240,45 L320,45 L320,28 L400,28" fill="none" stroke="#1a3a5c" stroke-width="2"/>
  <text x="300" y="55" font-size="12" fill="#888" font-family="Georgia,serif">F</text>
  <text x="250" y="90" font-size="12" fill="#1a3a5c" font-family="Georgia,serif">F̂ₙ</text>
  <line x1="200" y1="55" x2="200" y2="70" stroke="#6b1d1d"/>
  <text x="210" y="65" font-size="11" fill="#6b1d1d">|F̂ₙ−F|</text>
</svg>
<figcaption>Glivenko–Cantelli: the whole staircase tracks $F$ uniformly, not just at one $t$.</figcaption>
</figure>
'''

VIZ_UNION = r'''
<figure class="viz">
<svg viewBox="0 0 420 120" xmlns="http://www.w3.org/2000/svg" role="img">
  <circle cx="130" cy="60" r="38" fill="rgba(26,58,92,.12)" stroke="#1a3a5c"/>
  <circle cx="170" cy="60" r="38" fill="rgba(26,58,92,.12)" stroke="#1a3a5c"/>
  <circle cx="210" cy="60" r="38" fill="rgba(26,58,92,.12)" stroke="#1a3a5c"/>
  <text x="300" y="45" font-size="12" font-family="Georgia,serif">P(∪ Aᵢ) ≤ ∑ P(Aᵢ)</text>
  <text x="300" y="70" font-size="11" fill="#555" font-family="Helvetica,sans-serif">overlaps counted twice</text>
  <text x="300" y="90" font-size="11" fill="#555" font-family="Helvetica,sans-serif">→ pay log |H| in sample size</text>
</svg>
<figcaption>Finite-class uniform convergence (Lesson Ch. 5): union bound turns one Hoeffding into $|\mathcal{H}|$ many.</figcaption>
</figure>
'''

VIZ_VERTEX = r'''
<figure class="viz">
<svg viewBox="0 0 420 130" xmlns="http://www.w3.org/2000/svg" role="img">
  <circle cx="80" cy="65" r="14" fill="#fff" stroke="#111"/><text x="80" y="69" text-anchor="middle" font-size="12">1</text>
  <circle cx="160" cy="40" r="14" fill="#fff" stroke="#111"/><text x="160" y="44" text-anchor="middle" font-size="12">2</text>
  <circle cx="160" cy="90" r="14" fill="#fff" stroke="#111"/><text x="160" y="94" text-anchor="middle" font-size="12">3</text>
  <circle cx="260" cy="65" r="16" fill="#faf4f4" stroke="#6b1d1d" stroke-width="2"/><text x="260" y="69" text-anchor="middle" font-size="12">i</text>
  <line x1="94" y1="65" x2="244" y2="65" stroke="#6b1d1d" stroke-width="2"/>
  <line x1="172" y1="48" x2="246" y2="58" stroke="#6b1d1d" stroke-width="2"/>
  <line x1="172" y1="82" x2="246" y2="72" stroke="#6b1d1d" stroke-width="2"/>
  <text x="320" y="55" font-size="12" font-family="Georgia,serif">Zᵢ = edges from i</text>
  <text x="320" y="75" font-size="12" font-family="Georgia,serif">to {1..i−1}</text>
  <text x="320" y="100" font-size="11" fill="#555" font-family="Helvetica,sans-serif">Δ χ ≤ 1 ⇒ cᵢ ≤ 1</text>
</svg>
<figcaption>Vertex exposure: rewrite $\chi(G)$ as a bounded-difference function of independent edge-bundles $Z_i$.</figcaption>
</figure>
'''



