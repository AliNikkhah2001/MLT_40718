#!/usr/bin/env python3
"""Idempotent unique-prose expander for MLT 07–09 slides that went thin after pad strip.

Does NOT inject Slow-down / Self-check pads. Safe to re-run: skips a slide if its
fingerprint title is already present. Leave pipeline verdict as needs_rewrite.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from _walkthrough_helpers import box, sanitize_html

ROOT = Path(__file__).resolve().parent
MOD = ROOT.parents[0] / "content" / "modules"

# Distinctive label → boxes to append (or orient replacement).
EXPAND: dict[tuple[str, str], dict] = {
    ("07-learning", "hop2-hoeffding-union"): {
        "fingerprint": "Why union is the tax, not the hard part",
        "append": [
            (
                "intuition",
                "Why union is the tax, not the hard part",
                """Hoeffding for one fixed hypothesis is already in module 06. The learning twist is only that ERM looks at all M of them before choosing.
Union bound is crude — it pretends the bad events could all happen at once — but for a finite dictionary it is honest and gives the familiar square-root log-M rate.
When I rewrite the invert step on scratch paper I always circle the 2M first, then dig out the log; skipping that is how the constants get mangled on homework.""",
            ),
            (
                "corner",
                "What if losses are correlated across h?",
                """They usually are: two similar classifiers have similar losses on the same sample. Union bound ignores that dependence and still upper-bounds the probability.
Sharper tools (chaining, Rademacher) recover dependence structure later; for Part 1 the point is that finiteness alone already closes the ERM argument.""",
            ),
        ],
    },
    ("07-learning", "numeric-finite-class"): {
        "fingerprint": "Why I bother plugging numbers",
        "append": [
            (
                "intuition",
                "Why I bother plugging numbers",
                """Symbolic big-O hides whether n is hundreds or tens of thousands. After I solve for n I force myself to plug back into the exponential and check that the union bound actually hits delta.
That habit catches ln-vs-log10 mistakes and missing factors of two. On design questions the grader cares that you inverted the same inequality you would use for analysis, only solving for n instead of epsilon.""",
            ),
            (
                "whatif",
                "What if delta is tiny?",
                """Pushing delta from 0.01 down to 1e-6 only multiplies the log term; n grows slowly. That is the good news of exponential tails.
Pushing epsilon from 0.05 to 0.01 multiplies n by about 25 — quadratic pain. Capacity M sits in the log, so dictionary size is rarely the dominant cost compared with wanting a tight epsilon.""",
            ),
        ],
    },
    ("07-learning", "quiz-further-learning"): {
        "fingerprint": "Self-drill before flipping answers",
        "append": [
            (
                "practice",
                "Self-drill before flipping answers",
                """Without looking: write the three-term excess-risk identity, mark which term is nonpositive by ERM, and state the finite-class epsilon in terms of M, n, and delta.
Then name one infinite class where uniform convergence still holds (hint: next module) and one cartoon where pointwise LLN holds but the supremum does not.
If either story feels fuzzy, revisit the uniform-deviation slide before moving on.""",
            ),
            (
                "intuition",
                "What I want burned into memory",
                """Training loss is R_n; the thing we actually care about is R. ERM couples them only through a uniform gap.
Finite hypothesis classes pay a logarithmic capacity price; infinite classes without structure can refuse to pay any finite price. That single contrast is the whole Part 1 learning punchline.""",
            ),
        ],
    },
    ("07-learning", "playground-sample-complexity"): {
        "fingerprint": "Orient the calculator like a design problem",
        "orient_old_label": "Interactive calculator",
        "orient": (
            "think",
            "Orient the calculator like a design problem",
            """This cell inverts the same Hoeffding–union inequality we derived for finite dictionaries: given a target uniform accuracy epsilon, a confidence delta, and a dictionary size M, it returns the smallest n that makes the union bound at most delta.
I treat it as a design desk, not a black box — change one knob at a time. First bump M by ten and watch n barely move (log capacity). Then halve epsilon and watch n roughly quadruple (quadratic accuracy). Finally shrink delta by a factor of e and check that n only picks up about 1/(2 epsilon squared) extra samples.
The printed “achieved union bound” line is the honesty check: after ceiling n you should land at or under the requested delta. If you ever see the bound overshoot, you probably used log10 or forgot the leading 2M inside the log.""",
        ),
    },
    ("08-glivenko", "hop2-indicators"): {
        "fingerprint": "Why variance maxes at one quarter",
        "append": [
            (
                "intuition",
                "Why variance maxes at one quarter",
                """The quadratic F(1-F) on the unit interval peaks at F equals one half. That is why textbooks casually say “variance at most one quarter” when they feed Hoeffding or Chebyshev without tracking the unknown F(t).
For empirical CDF work I keep both pictures: Chebyshev cares about that peak variance, while Hoeffding only needs the [0,1] bound and never mentions F at all. Either way, mid-quantiles are where the noise is largest; the far tails of F are almost deterministic indicators.""",
            ),
            (
                "example",
                "Two thresholds side by side",
                """Pick t with F(t)=0.1 and t' with F(t')=0.5, same n. The Bernoulli at t' has variance 0.25 versus 0.09 at t, so the empirical CDF wiggles more in the middle of the distribution.
Uniform statements must cover the worst t, which is why constants often look like they came from the F=1/2 case even if your favorite threshold sits in a tail.""",
            ),
        ],
    },
    ("08-glivenko", "mcdiarmid-ecdf"): {
        "fingerprint": "Why sensitivity is exactly one over n",
        "append": [
            (
                "intuition",
                "Why sensitivity is exactly one over n",
                """The empirical measure gives each sample mass 1/n. Flip one point and every indicator 1{X_i ≤ t} can change for a whole ray of t, but the average can move by at most that single mass.
So both the pointwise CDF estimator and the Kolmogorov statistic (the supremum over t) are 1/n-Lipschitz in each coordinate. McDiarmid then hands you a sub-Gaussian tail around the mean of that statistic — concentration for free from bounded differences.
What McDiarmid does not hand you is a small mean: E[sup |Fhat-F|] still needs the grid or chaining argument. Students sometimes stop after writing c_i=1/n and think GC is done; that only controls deviations about the mean.""",
            ),
            (
                "whatif",
                "Replace two samples at once?",
                """Bounded-differences still works with a larger Lipschitz constant, but the cleanest statement is one coordinate at a time. If you bootstrap or leave-one-out, the same 1/n scale explains why removing a point barely moves the whole empirical CDF curve.""",
            ),
        ],
    },
    ("08-glivenko", "numeric-worked-gc"): {
        "fingerprint": "Reading the loose 0.27",
        "append": [
            (
                "intuition",
                "Reading the loose 0.27",
                """At n=100 and epsilon=0.1, Hoeffding’s 2e^{-2}≈0.27 is a reminder that “exponential” is not automatically tiny. You need either larger n, a milder epsilon, or a sharper tool before a single-t statement looks useful for practice.
Once you multiply by a grid size m, the union bound gets worse before bracketing constants get absorbed into C. That is why the MIT high-probability GC rate carries a log n: you paid for many grid points up front.""",
            ),
            (
                "corner",
                "What if I only care about one quantile?",
                """Then you do not need GC at all — fix that t and use ordinary Hoeffding or a binomial interval. GC is the price of wanting every t simultaneously, which is what KS tests and threshold-class ERM actually demand.
I keep that contrast taped next to the numeric example so I do not over-apply uniform machinery to a one-point question.""",
            ),
        ],
    },
    ("08-glivenko", "quiz-further-gc"): {
        "fingerprint": "Drill the architecture, not the name",
        "append": [
            (
                "practice",
                "Drill the architecture, not the name",
                """Cover the takeaway and sketch from memory: (1) pointwise mean and variance of the empirical CDF, (2) why a countable grid plus monotonicity upgrades pointwise a.s. convergence to a uniform statement, (3) where log n enters the finite-sample inequality, (4) why McDiarmid’s c_i equals 1/n for the Kolmogorov statistic.
If you catch yourself writing “by Glivenko–Cantelli” without a grid or monotone sandwich on the page, that answer is incomplete for this course.""",
            ),
            (
                "intuition",
                "What I carry into MoM next",
                """GC taught me that infinite classes can still concentrate uniformly when they have order structure. Median of means (next) leaves function classes and returns to scalar means under weak moments — different failure mode, same theme: vanilla averages need help when assumptions thin out.
Together with the finite-dictionary ERM theorem, that is the Part 1 trilogy of “when does empirical tracking become trustworthy?”""",
            ),
            (
                "example",
                "Tiny numeric recall",
                """For F(t)=1/2 and n=100, Var(Fhat)=1/(4n)=0.0025. A crude Chebyshev at epsilon=0.1 gives at most 0.25 — same ballpark as the Hoeffding number we computed on the worked slide. Exponential tails pull ahead only once n epsilon squared gets large; do not expect miracles at n=100.""",
            ),
        ],
    },
    ("08-glivenko", "playground-ecdf"): {
        "fingerprint": "Orient: watch the Kolmogorov statistic",
        "orient_old_label": "See the sup-norm shrink",
        "orient": (
            "think",
            "Orient: watch the Kolmogorov statistic",
            """The snippet draws n Uniform(0,1) points, builds the empirical CDF, and walks a fine grid to approximate the supremum distance to the true F(t)=t.
That supremum is exactly the Kolmogorov–Smirnov / GC error we bound in the notes. Re-run with n=50, 200, 800 and compare the printed error to the scale sqrt(log n / n) — not because the constant is sharp here, but because you should see the same 1/sqrt(n) decay with a slow log.
If the grid is coarser than the jumps of Fhat you can under-estimate the true continuous supremum; that is why the code uses 500 bins. Try changing the seed or adding a non-uniform law later: GC still applies, but you must plug in the right F when scoring the error.""",
        ),
    },
    ("09-mom", "numeric-worked-mom"): {
        "fingerprint": "Why the mean can “look better” at mild delta",
        "append": [
            (
                "intuition",
                "Why the mean can “look better” at mild delta",
                """In the n=512, t=0.5 comparison, Chebyshev on the grand mean gave a smaller numerical upper bound than MoM’s Hoeffding-on-blocks bound. That does not kill MoM: Chebyshev’s delta scales only like 1/(n t^2), so demanding delta=1e-12 forces enormous n, whereas MoM grows k like log(1/delta) and keeps the same deviation scale.
I read the worked numbers as a reminder to compare apples to apples — fix the target (epsilon, delta) pair, then ask which method needs fewer samples under only finite variance.""",
            ),
            (
                "whatif",
                "What if I take k too large?",
                """Then m=n/k shrinks and each block mean becomes noisy; the radius 2 sigma/sqrt(m) blows up even though the majority vote is extremely reliable.
MoM is a budget split between accuracy per block and confidence across blocks. The worked example’s (k=32,m=16) is one balanced point; sliding k without resizing n is how people accidentally “prove” MoM is inaccurate.""",
            ),
        ],
    },
    ("09-mom", "quiz-further-mom"): {
        "fingerprint": "Cold recall checklist",
        "append": [
            (
                "practice",
                "Cold recall checklist",
                """Write Chebyshev with t=2 sigma/sqrt(m) and simplify to 1/4 without peeking. Argue in one paragraph why a median of scalars stays inside an interval that contains more than half the points.
Then set k so that e^{-Theta(k)} matches a target delta, and express the resulting deviation in terms of sigma, n, and delta. If the 1/4 or the median geometry wobbles, redo the hop-2 slides before the quiz choices.""",
            ),
            (
                "intuition",
                "Story I want intact",
                """Empirical means are fragile under heavy tails and outliers; MoM repairs them by isolating damage inside blocks and outvoting bad blocks.
The price is a sqrt(log(1/delta)) factor in the deviation, which is exactly the sub-Gaussian confidence dependence people wish they had under only two moments. Cauchy is the corner case that warns you: no mean, no theorem.""",
            ),
            (
                "example",
                "One numeric anchor",
                """Remember m=16, t=0.5, k=32 → failure about e^{-4}. Doubling k at fixed m halves the failure probability on the exponential scale (constants depending on the Chernoff form) but needs twice the samples if m stays put. That single anchor keeps the algebra from floating away on the quiz.""",
            ),
        ],
    },
    ("09-mom", "playground-mom"): {
        "fingerprint": "Orient: one spike versus block median",
        "orient_old_label": "Research-pack gap: outlier vs median",
        "orient": (
            "think",
            "Orient: one spike versus block median",
            """The playground plants a single value 100 inside otherwise N(0,1) draws, then compares the grand mean to the median of k block means.
Watch which block absorbs the spike: that block mean jumps, but as long as fewer than half the blocks are poisoned the median stays near zero — exactly the majority-vote geometry from the proof sketch.
Try moving the outlier index, changing k (hence m), or adding a second spike in a different block. Two corrupted blocks with k=10 still leave a blue majority; five corrupted blocks can flip the median. That breakdown experiment makes the 1/4-bad / 1/2-median thresholds feel less abstract than the algebra alone.""",
        ),
    },
}


def words(html: str) -> int:
    text = re.sub(r"\$\$.*?\$\$", " ", html, flags=re.S)
    text = re.sub(r"\$[^$]+\$", " ", text)
    text = re.sub(r"<[^>]+>", " ", text)
    return len(re.findall(r"[A-Za-z]{2,}", text))


def replace_first_box_by_label(html: str, old_label: str, new_html: str) -> str:
    pat = re.compile(
        rf'<div class="box [^"]+"><span class="label">{re.escape(old_label)}</span>.*?</div>',
        re.S,
    )
    m = pat.search(html)
    if not m:
        raise RuntimeError(f"missing orient label {old_label!r}")
    return html[: m.start()] + new_html + html[m.end() :]


def apply_module(mid: str) -> list[tuple[str, int, str]]:
    path = MOD / f"{mid}.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    report: list[tuple[str, int, str]] = []
    for s in data["slides"]:
        key = (mid, s["id"])
        if key not in EXPAND:
            continue
        spec = EXPAND[key]
        html = s["html"]
        status = "kept"
        if spec["fingerprint"] not in html:
            status = "expanded"
            if "orient" in spec:
                kind, title, body = spec["orient"]
                html = replace_first_box_by_label(
                    html, spec["orient_old_label"], box(kind, title, body)
                )
            for kind, title, body in spec.get("append", []):
                html = html.rstrip() + "\n" + box(kind, title, body) + "\n"
            s["html"] = sanitize_html(html)
        report.append((s["id"], words(s["html"]), status))
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return report


def main() -> None:
    print("--- expand 07/08/09 (idempotent) ---")
    for mid in ("07-learning", "08-glivenko", "09-mom"):
        for sid, w, status in apply_module(mid):
            print(f"{mid}/{sid}: {w} [{status}]")
    finger = "Slow down / re-read"
    hits = [p.name for p in sorted(MOD.glob("*.json")) if finger in p.read_text(encoding="utf-8")]
    if hits:
        raise SystemExit(f"stock pad fingerprint in: {hits}")
    print("OK: no Slow-down pads; verdict left untouched (needs_rewrite).")


if __name__ == "__main__":
    main()
