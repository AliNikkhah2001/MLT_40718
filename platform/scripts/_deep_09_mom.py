#!/usr/bin/env python3
"""Deep-teaching rewrite: 09-mom (research pack → DEEP_TEACHING.md)."""
from __future__ import annotations

from _walkthrough_helpers import (
    box,
    dump_module,
    slide,
    R_NAJAFI,
    R_HW1,
    R_MOM,
    R_CONC,
)

R_LUGOSI = {
    "id": "lugosi-mendelson-mom",
    "label": "Lugosi–Mendelson MoM survey",
    "url": "https://arxiv.org/abs/1906.04280",
}
R_LUGOSI17 = {
    "id": "lugosi-mendelson-2017",
    "label": "Lugosi–Mendelson 2017",
    "url": "https://arxiv.org/abs/1702.00482",
}


def build() -> None:
    slides = []

    slides.append(
        slide(
            "ask-mom",
            "What is median-of-means asking?",
            f"""
{box("think", "What is this asking?",
     '''Estimate a mean $\\mu=\\mathbb{{E}}X$ from i.i.d. samples when only a variance $\\sigma^2&lt;\\infty$ is assumed — not boundedness, not sub-Gaussian tails.
The vanilla empirical mean can be ruined by a single huge outlier. <strong>Median of means (MoM)</strong> splits the sample into blocks, averages within blocks, then takes a median of those block means — robust and still nearly sub-Gaussian rates.''')}
{box("prereq", "Two-hop map",
     '''<strong>Hop 0:</strong> MoM estimator; sub-Gaussian-style rates under finite variance.<br/>
<strong>Hop 1:</strong> split into $k$ blocks; block means $Z_j$; median $M(Z_1,\\dots,Z_k)$; Chebyshev on a block + binomial/Hoeffding on majority.<br/>
<strong>Hop 2:</strong> why the mean fails under heavy tails/outliers; choose $k\\sim\\log(1/\\delta)$, $m=n/k$; the $1/4$ bad-block threshold.
You need Chebyshev (module 06) because blocks are not assumed bounded — only finite variance.''')}
{box("def", "Glossary preview",
     '''A <dfn>block mean</dfn> is the average of $m$ samples inside one partition block.
The <dfn>median</dfn> of numbers $z_1,\\dots,z_k$ is a middle value after sorting (for odd $k$, the central one).''')}
""",
            refs=[R_LUGOSI, R_MOM, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "history-apps-mom",
            "History & applications",
            f"""
{box("think", "Where MoM came from",
     '''Median-of-means estimators appear in robust statistics and were popularized in high-dimensional probability / learning theory by work surveyed in Lugosi &amp; Mendelson
“Mean estimation and regression under i.i.d. sampling” (arXiv:1906.04280), with earlier multivariate tournament versions (2017).
Course-adjacent: Lerasle’s robust learning notes (local PDF).''')}
{box("result", "Applications",
     '''Course HW1 Problem 2; robust mean estimation; building blocks for robust ERM.
Outside: heavy-tailed bandits, secure aggregation heuristics, any pipeline where a few corrupted samples must not dominate.''')}
{box("intuition", "Vs trimming",
     '''Trimmed means also fight outliers; MoM’s analysis is especially clean with Chebyshev + majority vote and gives explicit $\\delta$-dependence through $k$.''')}
{box("example", "Course anchor",
     '''HW1 Problem 2 is the first place I must cite the $1/4$ bad-block bound and the $k\\sim\\log(1/\\delta)$ choice with a straight face — not as folklore pulled from a slide title.''')}
""",
            refs=[R_LUGOSI, R_LUGOSI17, R_MOM, R_HW1],
        )
    )

    slides.append(
        slide(
            "hop2-mean-fails",
            "Hop 2: why the mean alone fails",
            f"""
{box("example", "Outlier cartoon",
     '''Nine samples near $0$, one sample equal to $10^6$. Empirical mean $\\approx 10^5$, useless for estimating a small true mean.
A median of block means can isolate the catastrophic sample inside one block and outvote it.''')}
{box("think", "Heavy tails without literal outliers",
     '''Even without adversarial corruption, infinite higher moments make sub-Gaussian concentration of $\\bar X$ false.
Finite variance still allows Chebyshev on averages of size $m$, which is enough for MoM.''')}
{box("whatif", "Bounded data?",
     '''If $X_i\\in[a,b]$, Hoeffding already gives sub-Gaussian tails for $\\bar X$ — MoM is optional. MoM shines when boundedness is unrealistic.''')}
{box("intuition", "Need this hop",
     '''Otherwise MoM looks like pointless complication. The point is robustness + correct $\\delta$-dependence under weak moment assumptions.''')}
{box("corner", "One spike vs many small",
     '''A single $10^6$ outlier is dramatic, but Pareto-like tails can ruin $\\bar X$ without any obvious spike — the variance is already telling you the mean is the wrong object to average.''')}
""",
            refs=[R_LUGOSI, R_CONC],
        )
    )

    slides.append(
        slide(
            "hop2-choose-k",
            "Hop 2: choosing $k\\sim\\log(1/\\delta)$ and $m=n/k$",
            f"""
{box("def", "Glossary: block parameters",
     '''Split $n$ samples into $k$ disjoint blocks of length $m=\\lfloor n/k\\rfloor$ (ignore leftovers or fold them).
Each block mean $Z_j$ has variance $\\sigma^2/m$.''')}
{box("intuition", "Role split",
     '''<strong>$m$ large</strong> ⇒ each $Z_j$ close to $\\mu$ in Chebyshev scale $\\sigma/\\sqrt{{m}}$.<br/>
<strong>$k$ large</strong> ⇒ median concentrates by majority: probability many blocks are simultaneously bad decays as $e^{{-\\Theta(k)}}$.
Set $k\\asymp\\log(1/\\delta)$ to hit failure probability $\\delta$; then $m\\approx n/k$ yields deviation $\\asymp\\sigma\\sqrt{{k/n}}$.''')}
{box("example", "Numbers",
     '''$n=1000$, $\\delta=e^{{-10}}\\approx 4.5\\cdot 10^{{-5}}$. Take $k=80\\approx 8\\cdot 10$, $m=12$.
Deviation scale $\\sigma\\sqrt{{4/m}}$ (survey constant) vs $\\sigma/\\sqrt{{n}}$ for the mean — pay a $\\sqrt{{k}}$ factor to buy exponential $\\delta$ tails without boundedness.''')}
{box("whatif", "$k=n$, $m=1$?",
     '''Median of the raw samples estimates a median, not the mean, unless the distribution is symmetric. Keep $m$ large enough that block means are about $\\mu$.''')}
{box("think", "Orient the knob turning",
     '''When homework asks for confidence $\\delta$, I solve for $k$ first from the exponential tail, then read $m=n/k$, then translate back to a deviation radius. Reversing that order is how I accidentally report a tight $\\delta$ with a huge $\\varepsilon$.''')}
""",
            refs=[R_LUGOSI, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "hop2-quarter",
            "Hop 2: the 1/4 bad-block threshold",
            f"""
{box("think", "Why 1/4?",
     '''Chebyshev: $\\mathbb{{P}}(|Z_j-\\mu|\\ge 2\\sigma/\\sqrt{{m}})\\le \\mathrm{{Var}}(Z_j)/(4\\sigma^2/m)=(\\sigma^2/m)/(4\\sigma^2/m)=1/4$.
So each block is “bad” with probability at most $1/4$ at that threshold. A block is <strong>good</strong> if $|Z_j-\\mu|&lt;2\\sigma/\\sqrt{{m}}$.''')}
{box("intuition", "Median needs a majority of goods",
     '''If strictly more than half the blocks are good, the median of the $Z_j$ must lie in the good interval (any median is between the lower and upper halves).
Actually: if at least half are inside an interval, the median is inside that interval. With bad-prob $\\le 1/4$, expected bad fraction $1/4$; concentration of the binomial keeps bad count $\\le k/2$ with probability $1-e^{{-\\Theta(k)}}$.''')}
{box("whatif", "Threshold $t=\\sigma/\\sqrt{{m}}$?",
     '''Chebyshev would only give bad-prob $\\le 1$, useless. The factor 2 is the cheapest clean number that yields $\\le 1/4$.''')}
{box("example", "Count good blocks by hand",
     '''With $k=7$ blocks and threshold $t$, if at most two blocks land outside $[\\mu-t,\\mu+t]$, at least five are inside — strictly more than half, so the median of the seven $Z_j$ must sit in the good interval.''')}
""",
            refs=[R_LUGOSI, R_CONC, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "hop1-split-blocks",
            "Hop 1: split sample into $k$ blocks",
            f"""
{box("step", "Procedure",
     '''<ol>
<li>Permute / partition $\\{{1,\\dots,n\\}}$ into $k$ blocks $B_1,\\dots,B_k$ of size $m$.</li>
<li>Compute $Z_j=\\frac{{1}}{{m}}\\sum_{{i\\in B_j}} X_i$.</li>
<li>Return $\\hat\\mu_{{\\mathrm{{MoM}}}}=\\mathrm{{median}}(Z_1,\\dots,Z_k)$.</li>
</ol>''')}
<figure class="viz">
<canvas class="plot" data-plot="mom-blocks" width="640" height="260"></canvas>
<figcaption>Block means: red blocks are outliers; the median can ignore a minority of bad blocks.</figcaption>
</figure>
{box("example", "Toy partition",
     '''$n=12$, $k=3$, $m=4$. Blocks averages $0.1$, $0.0$, $5.0$ (third block hit by outlier). Median $=0.1$, near the truth; grand mean $\\approx 1.7$.''')}
{box("think", "Orient: what MoM is buying",
     '''I still only have $n$ numbers, but I refuse to let one corrupted chunk move the whole estimate.
Block means localize damage; the median acts like a majority vote among those local summaries.''')}
{box("step", "Why permute or shuffle indices",
     '''If I always put the freshest outliers in block one, an adversarial data order could poison a fixed block. Random split makes each index equally likely to land in any block, matching the i.i.d. story in the proof sketch.''')}
{box("intuition", "Budget between $k$ and $m$",
     '''With $n\\approx km$, larger $k$ means more votes but noisier block means (smaller $m$). Larger $m$ sharpens each $Z_j$ but leaves fewer blocks to outvote a minority of disasters.
The canvas plot is where I sanity-check that tradeoff before touching Chernoff on bad-block counts.''')}
{box("whatif", "$n$ not divisible by $k$?",
     '''Drop a few points or pad the last block with a smaller $m$. Proofs often assume $n=km$ for cleanliness; implementations round and absorb the slack into constants.
If the stray tail is huge, that is exactly the pathology MoM is meant to survive inside one block, not across the whole sample.''')}
{box("corner", "Median of block means vs trimmed mean",
     '''Trimmed means delete extreme points outright. MoM only deletes <em>whole-block</em> catastrophes via the median gate — a different robustness grammar, tuned to heavy-tailed variance rather than Huber loss.''')}
""",
            refs=[R_MOM, R_LUGOSI, R_HW1],
        )
    )

    slides.append(
        slide(
            "hop1-chebyshev-binom",
            "Hop 1: Chebyshev on blocks + majority",
            f"""
{box("step", "Proof sketch (Lugosi–Mendelson Thm 2 style)",
     '''Let $t=2\\sigma/\\sqrt{{m}}$. Each block is bad with $p\\le 1/4$ independently (disjoint i.i.d. blocks).
Let $N_{{\\mathrm{{bad}}}}=\\sum_{{j=1}}^k \\mathbf{{1}}_{{\\mathrm{{block}}\\,j\\,\\mathrm{{bad}}}}$. Then $\\mathbb{{E}}N_{{\\mathrm{{bad}}}}\\le k/4$.
By Hoeffding/Chernoff on these indicators,
$\\mathbb{{P}}(N_{{\\mathrm{{bad}}}}\\ge k/2)\\le e^{{-k/8}}$ (constants as in the survey).
On the complement, median is within $t$ of $\\mu$.''')}
{box("result", "Rate",
     '''With $m=\\lfloor n/k\\rfloor$ and suitable $k$, 
$\\mathbb{{P}}\\big(|\\hat\\mu_{{\\mathrm{{MoM}}}}-\\mu| &gt; \\sigma\\sqrt{{4/m}}\\big)\\le e^{{-k/8}}$
(as quoted in research pack from Lugosi–Mendelson).''')}
{box("intuition", "*Why* median not mean of $Z_j$",
     '''Mean of block means $=$ grand mean — no robustness. Median discards minority extremes.''')}
{box("think", "Orient the two-layer randomness",
     '''Layer one: each block mean fluctuates around $\\mu$ via Chebyshev. Layer two: count how many blocks are simultaneously far — that count is a binomial/Hoeffding problem on $k$ independent votes.
Only when layer two says a majority is good do I trust the median of the $Z_j$.''')}
{box("example", "Align symbols with HW",
     '''If I write $N_{{\\mathrm{{bad}}}}\\ge k/2$, I must immediately translate that to failure probability $e^{{-k/8}}$ and match $\\delta$. Stopping at the Chebyshev line leaves the median step unjustified.''')}
{box("whatif", "Blocks not i.i.d.?",
     '''The clean proof assumes disjoint i.i.d. blocks after permutation. Time-series dependence can correlate bad blocks and break the binomial tail — MoM is not a magic wand on dependent data without extra structure.''')}
""",
            refs=[R_LUGOSI, R_CONC, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "hop0-mom-estimator",
            "Hop 0: MoM estimator & sub-Gaussian claim",
            f"""
{box("def", "Glossary: MoM estimator",
     '''The <strong>median-of-means estimator</strong> is the median of $k$ disjoint block empirical means.''')}
{box("think", "Sub-Gaussian under finite variance",
     '''Classical sub-Gaussian concentration of $\\bar X$ needs Orlicz norms / boundedness.
MoM achieves
$\\mathbb{{P}}(|\\hat\\mu-\\mu|\\ge c\\sigma\\sqrt{{\\log(1/\\delta)/n}})\\le\\delta$
by setting $k\\asymp\\log(1/\\delta)$ — same $\\delta$ dependence as sub-Gaussian means, assuming only $\\sigma^2&lt;\\infty$.''')}
{box("example", "Match parameters",
     '''Want $\\delta=e^{{-k/8}}$ ⇒ $k=8\\log(1/\\delta)$. Then $m=n/k$ and deviation $2\\sigma/\\sqrt{{m}}=2\\sigma\\sqrt{{k/n}}=O\\big(\\sigma\\sqrt{{\\log(1/\\delta)/n}}\\big)$.''')}
{box("whatif", "Infinite variance?",
     '''Chebyshev step fails. Need weaker estimators (medians of the samples, truncated means with different analyses) under only fractional moments.''')}
{box("step", "Box the claim before using it",
     '''Sub-Gaussian-style means $\\mathbb{{P}}(|\\hat\\mu-\\mu|\\ge \\text{{radius}})\\le\\delta$ usually need bounded Orlicz norms. MoM’s radius picks up $\\sqrt{{\\log(1/\\delta)/n}}$ while only assuming $\\sigma^2&lt;\\infty$ — that mismatch is exactly what this estimator is selling.''')}
{box("corner", "Compare to Hoeffding on $\\bar X$",
     '''If data were in $[a,b]$, I would not bother with blocks — Hoeffding already delivers exponential $\\delta$ at the empirical mean. MoM is the finite-variance story when boundedness is off the table.''')}
""",
            refs=[R_LUGOSI, R_MOM],
        )
    )

    slides.append(
        slide(
            "numeric-worked-mom",
            "Worked numerical: Chebyshev 1/4 + majority",
            f"""
{box("example", "End-to-end arithmetic",
     '''$\\sigma=1$, $m=16$, threshold $t=2/\\sqrt{{16}}=0.5$. Each block bad-prob $\\le 1/4$.
Take $k=32$. Expected bad blocks $\\le 8$. Probability $\\ge 16$ bad:
use Hoeffding on Bernoullis with mean $\\le 1/4$:
$\\mathbb{{P}}(\\bar B\\ge 1/2)\\le \\exp(-2k(1/2-1/4)^2)=\\exp(-2\\cdot 32\\cdot 1/16)=\\exp(-4)\\approx 0.018$.
(Survey’s $e^{{-k/8}}=e^{{-4}}$ matches this scale.)
Deviation guarantee: $|\\mathrm{{median}}-\\mu|\\le 0.5$ except with probability $\\approx 0.018$.''')}
{box("practice", "Practice",
     '''Recompute $t$ for $m=100$. How does the failure exponent change if $k$ doubles?''')}
{box("intuition", "Why the mean can “look better” at mild delta",
     '''In the n=512, t=0.5 comparison, Chebyshev on the grand mean gave a smaller numerical upper bound than MoM’s Hoeffding-on-blocks bound. That does not kill MoM: Chebyshev’s delta scales only like 1/(n t^2), so demanding delta=1e-12 forces enormous n, whereas MoM grows k like log(1/delta) and keeps the same deviation scale.
I read the worked numbers as a reminder to compare apples to apples — fix the target (epsilon, delta) pair, then ask which method needs fewer samples under only finite variance.''')}
{box("whatif", "What if I take k too large?",
     '''Then m=n/k shrinks and each block mean becomes noisy; the radius 2 sigma/sqrt(m) blows up even though the majority vote is extremely reliable.
MoM is a budget split between accuracy per block and confidence across blocks. The worked example’s (k=32,m=16) is one balanced point; sliding k without resizing n is how people accidentally “prove” MoM is inaccurate.''')}
""",
            refs=[R_LUGOSI, R_CONC],
        )
    )

    slides.append(
        slide(
            "playground-mom",
            "Playground: mean vs MoM with an outlier",
            f"""
{box("think", "Orient: one spike versus block median",
     '''The playground plants a single value 100 inside otherwise N(0,1) draws, then compares the grand mean to the median of k block means.
Watch which block absorbs the spike: that block mean jumps, but as long as fewer than half the blocks are poisoned the median stays near zero — exactly the majority-vote geometry from the proof sketch.
Try moving the outlier index, changing k (hence m), or adding a second spike in a different block. Two corrupted blocks with k=10 still leave a blue majority; five corrupted blocks can flip the median. That breakdown experiment makes the 1/4-bad / 1/2-median thresholds feel less abstract than the algebra alone.''')}
<pre class="playground">
import random, statistics

random.seed(1)
n, k = 60, 10
m = n // k
data = [random.gauss(0, 1) for _ in range(n)]
data[0] = 100.0  # single outlier

mean_est = sum(data) / n
blocks = [sum(data[j*m:(j+1)*m]) / m for j in range(k)]
mom_est = statistics.median(blocks)

print(f"true mean ≈ 0 (before outlier)")
print(f"empirical mean = {{mean_est:.3f}}")
print("block means =", [round(z, 3) for z in blocks])
print(f"MoM median = {{mom_est:.3f}}")
</pre>
{box("intuition", "Expected behavior",
     '''Mean jumps toward the outlier; MoM stays near 0 if the outlier sits in one block.''')}
""",
            refs=[R_LUGOSI, R_MOM],
        )
    )

    slides.append(
        slide(
            "diagram-majority",
            "Diagram: good vs bad blocks → median",
            f"""
{box("think", "Visual majority vote",
     '''Think of each block voting “near $\\mu$” or “far.” Median is a majority vote in one dimension.''')}
<svg viewBox="0 0 460 170" width="100%" height="170" role="img" aria-label="MoM number line">
  <line x1="30" y1="80" x2="430" y2="80" stroke="#333"/>
  <circle cx="120" cy="80" r="8" fill="#1a3a5c"/>
  <circle cx="150" cy="80" r="8" fill="#1a3a5c"/>
  <circle cx="180" cy="80" r="8" fill="#1a3a5c"/>
  <circle cx="210" cy="80" r="8" fill="#1a3a5c"/>
  <circle cx="240" cy="80" r="8" fill="#1a3a5c"/>
  <circle cx="360" cy="80" r="8" fill="#6b1d1d"/>
  <circle cx="390" cy="80" r="8" fill="#6b1d1d"/>
  <text x="100" y="50" font-size="12" fill="#1a3a5c">good Z_j near μ</text>
  <text x="330" y="50" font-size="12" fill="#6b1d1d">bad</text>
  <text x="160" y="130" font-size="12">median sits among the blue majority</text>
  <polygon points="210,100 200,115 220,115" fill="#111"/>
</svg>
{box("whatif", "Half the blocks corrupted?",
     '''If an adversary controls $\\ge k/2$ blocks, the median can be forced arbitrarily far. Breakdown point is essentially 50% of blocks (hence $&lt;25\\%$ samples if corruption is concentrated, depending on packing).''')}
""",
            refs=[R_LUGOSI, R_MOM],
        )
    )

    slides.append(
        slide(
            "proof-sourced-mom",
            "Proof pointer: Lugosi–Mendelson survey",
            f"""
{box("step", "Local summary of Thm 2",
     '''Assume $\\mathbb{{E}}X=\\mu$, $\\mathrm{{Var}}(X)\\le\\sigma^2$. Form $k$ block means of size $m$.
Chebyshev ⇒ each $|Z_j-\\mu|\\ge 2\\sigma/\\sqrt{{m}}$ with prob $\\le 1/4$.
Binomial / Hoeffding tail on the number of bad blocks ⇒ median deviation bound with probability $e^{{-k/8}}$.
Cite: arXiv:1906.04280; also Lerasle notes for course flavor; HW1 Problem 2 for exercises.''')}
{box("further", "Multivariate",
     '''Lugosi–Mendelson 2017 tournament / geometric medians extend beyond 1-D medians — out of scope for the 1-D MoM core here.''')}
{box("practice", "HW1-style",
     '''Prove the $1/4$ claim carefully from Chebyshev with $t=2\\sigma/\\sqrt{{m}}$. Then argue why median of mostly-good scalars is good.''')}
{box("intuition", "How I cite without black boxes",
     '''I quote arXiv:1906.04280 for the block–median architecture, then reproduce the Chebyshev-to-$1/4$ and majority steps locally so a reader never has to trust a theorem name they did not check.''')}
{box("whatif", "Constants differ by paper?",
     '''Survey statements hide absolute constants inside $e^{{-\\Theta(k)}}$; course homework fixes a convenient $e^{{-k/8}}$ exponent. I track which version I am using before comparing numeric failure rates.''')}
""",
            refs=[R_LUGOSI, R_LUGOSI17, R_MOM, R_HW1],
        )
    )

    slides.append(
        slide(
            "cauchy-corner",
            "Corner: Cauchy vs finite variance",
            f"""
{box("whatif", "Cauchy noise?",
     '''Standard Cauchy has no mean (and infinite variance). MoM’s theorem simply does not apply — there is no $\\mu=\\mathbb{{E}}X$ to estimate.
If you still run MoM on Cauchy samples, block “means” are unstable; the median of samples (not MoM) estimates the Cauchy location parameter.''')}
{box("example", "Finite-variance heavy tail",
     '''Student-$t$ with $\\nu=3$ has finite mean and variance but heavy tails — empirical mean has ugly finite-sample behavior; MoM is designed for this regime.''')}
{box("intuition", "Assumptions are not optional",
     '''Always check: does $\\mathbb{{E}}X$ exist? Is $\\sigma^2&lt;\\infty$? MoM answers a precise question under those hypotheses.''')}
{box("step", "What still works on Cauchy",
     '''The sample median estimates the symmetric location even when $\\mathbb{{E}}X$ diverges — but that is a different estimand. I do not call it MoM unless block means target a mean that actually exists.''')}
{box("corner", "Simulate before debating",
     '''Drawing Cauchy samples and running the block-median code from the playground shows medians wobbling while block means drift — a quick sanity check that hypothesis checking is not pedantry.''')}
""",
            refs=[R_LUGOSI, R_NAJAFI],
        )
    )

    slides.append(
        slide(
            "quiz-further-mom",
            "Micro-quiz & further study",
            f"""
{box("result", "Takeaway",
     '''MoM = block means + median. Chebyshev gives $\\le 1/4$ bad blocks at radius $2\\sigma/\\sqrt{{m}}$; majority concentration gives $e^{{-\\Theta(k)}}$ failure probability; choose $k\\sim\\log(1/\\delta)$ for sub-Gaussian $\\delta$-dependence under only finite variance.''')}
{box("further", "Further",
     '''Lugosi–Mendelson survey · Lerasle notes · HW1 Problem 2 · bridge module 10 for HW apps · Part 2 for uniform complexities.''')}
{box("practice", "Cold recall checklist",
     '''Write Chebyshev with t=2 sigma/sqrt(m) and simplify to 1/4 without peeking. Argue in one paragraph why a median of scalars stays inside an interval that contains more than half the points.
Then set k so that e^{{-Theta(k)}} matches a target delta, and express the resulting deviation in terms of sigma, n, and delta. If the 1/4 or the median geometry wobbles, redo the hop-2 slides before the quiz choices.''')}
{box("intuition", "Story I want intact",
     '''Empirical means are fragile under heavy tails and outliers; MoM repairs them by isolating damage inside blocks and outvoting bad blocks.
The price is a sqrt(log(1/delta)) factor in the deviation, which is exactly the sub-Gaussian confidence dependence people wish they had under only two moments. Cauchy is the corner case that warns you: no mean, no theorem.''')}
{box("example", "One numeric anchor",
     '''Remember m=16, t=0.5, k=32 → failure about e^{{-4}}. Doubling k at fixed m halves the failure probability on the exponential scale (constants depending on the Chernoff form) but needs twice the samples if m stays put. That single anchor keeps the algebra from floating away on the quiz.''')}
""",
            refs=[R_LUGOSI, R_MOM, R_HW1, R_NAJAFI],
            quiz=[
                {
                    "q": "At threshold t=2σ/√m, Chebyshev bounds the bad-block probability by?",
                    "choices": ["1", "1/2", "1/4", "e^{−m}"],
                    "answer": "1/4",
                    "why": "Var(Z)=σ²/m so P(|Z−μ|≥2σ/√m)≤ (σ²/m)/(4σ²/m)=1/4.",
                },
                {
                    "q": "To achieve failure probability ≈δ, MoM typically takes k of order?",
                    "choices": ["n", "1/ε", "log(1/δ)", "σ²"],
                    "answer": "log(1/δ)",
                    "why": "Binomial/Hoeffding tails on bad blocks are e^{−Θ(k)}; set equal to δ.",
                },
                {
                    "q": "Why not average the block means?",
                    "choices": [
                        "Too slow to compute",
                        "Average of block means equals the grand mean (no robustness)",
                        "Median is unbiased only then",
                        "Chebyshev forbids it",
                    ],
                    "answer": "Average of block means equals the grand mean (no robustness)",
                    "why": "MoM’s robustness comes from the median step.",
                },
                {
                    "q": "MoM’s finite-variance guarantee fails for standard Cauchy because:",
                    "choices": [
                        "Cauchy is bounded",
                        "Mean/variance assumptions fail",
                        "k must be even",
                        "Blocks must overlap",
                    ],
                    "answer": "Mean/variance assumptions fail",
                    "why": "Cauchy has no expectation (hence no variance); the theorem’s hypothesis is missing.",
                },
            ],
        )
    )

    dump_module(
        mid="09-mom",
        title="09 · Median of means",
        order=9,
        slides=slides,
    )
    print(f"wrote 09-mom ({len(slides)} slides)")


if __name__ == "__main__":
    build()
