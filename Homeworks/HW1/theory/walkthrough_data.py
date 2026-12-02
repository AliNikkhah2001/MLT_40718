# -*- coding: utf-8 -*-
"""Structured Master's-student walkthrough content for MLT HW1."""

COURSE = "MLT 40718 · Machine Learning Theory"
HW = "Homework 1"
TERM = "Fall 1405 · Sharif CE"

INTRO = (
    "These notes walk through every part of Homework 1 the way I would write them for "
    "myself before submitting: first restate what is being asked, then a tiny example, "
    "then slow steps with the ``why'' written out, a corner case, and only then the "
    "boxed conclusion. Named inequalities (Hoeffding, McDiarmid, Borel--Cantelli) are "
    "always unpacked from definitions or given a complete enough proof sketch."
)

PROBLEMS = []


def P(num, title, points, parts, setup=""):
    PROBLEMS.append(
        {"num": num, "title": title, "points": points, "setup": setup, "parts": parts}
    )


def part(pid, title, question, asking, example, steps, corner, final):
    return {
        "id": pid,
        "title": title,
        "question": question,
        "asking": asking,
        "example": example,
        "steps": steps,
        "corner": corner,
        "final": final,
    }


# ---------------------------------------------------------------------------
# Problem 1
# ---------------------------------------------------------------------------
P(
    1,
    "A little probability",
    "20",
    setup=(
        "We build the Glivenko--Cantelli theorem from the ground up: probability space "
        "axioms $\\to$ continuity of $\\mathbb{P}$ $\\to$ Borel--Cantelli I $\\to$ "
        "pointwise empirical CDF $\\to$ uniform control via a monotone grid."
    ),
    parts=[
        part(
            "a",
            "Probability space",
            r"What is a probability space $(\Omega,\mathcal{F},\mathbb{P})$? Define its components and write the axioms of probability.",
            r"Spell out the three objects that make ``probability'' a mathematical thing, not a vibe: outcomes, legal events, and a countably additive measure.",
            r"Coin toss: $\Omega=\{H,T\}$, $\mathcal{F}=\{ \emptyset,\{H\},\{T\},\Omega\}$, $\mathbb{P}(\{H\})=\mathbb{P}(\{T\})=1/2$. Every subset is an event here because $\Omega$ is finite.",
            [
                {
                    "text": r"Let $\Omega$ be a nonempty set (sample space). Elements $\omega\in\Omega$ are outcomes. Events will be subsets of $\Omega$, but not every subset is automatically allowed when $\Omega$ is uncountable.",
                    "why": r"Why start here: without a universe of outcomes you cannot even write $\{\omega: X(\omega)\le t\}$.",
                },
                {
                    "text": r"Let $\mathcal{F}\subseteq 2^{\Omega}$ be a $\sigma$-algebra: (i) $\Omega\in\mathcal{F}$; (ii) $A\in\mathcal{F}\Rightarrow A^c\in\mathcal{F}$; (iii) $A_n\in\mathcal{F}\Rightarrow \bigcup_n A_n\in\mathcal{F}$. Plain language: the collection of events is closed under complement and countable union (hence also countable intersection).",
                    "why": r"Why countable unions matter: almost-sure statements and limsup events are countable constructions; finite algebra axioms are not enough for this course.",
                },
                {
                    "text": r"A probability $\mathbb{P}:\mathcal{F}\to[0,1]$ satisfies $\mathbb{P}(\Omega)=1$ and countable additivity: if $A_n\in\mathcal{F}$ are pairwise disjoint, then $\mathbb{P}(\bigcup_n A_n)=\sum_n\mathbb{P}(A_n)$. From these one derives $\mathbb{P}(\emptyset)=0$, monotonicity, and the finite additivity you already know.",
                    "why": r"Why countable additivity (not just finite): continuity of probability and Borel--Cantelli need infinite disjoint decompositions.",
                },
            ],
            r"If you only assume finite additivity on an infinite $\Omega$, you can build pathological finitely additive ``probabilities'' that are not continuous from above. The homework's later parts would break.",
            r"A probability space is $(\Omega,\mathcal{F},\mathbb{P})$ with $\mathcal{F}$ a $\sigma$-algebra and $\mathbb{P}$ a countably additive measure with $\mathbb{P}(\Omega)=1$.",
        ),
        part(
            "b",
            "Continuity from above",
            r"If $B_1\supseteq B_2\supseteq\cdots$, prove $\mathbb{P}\big(\bigcap_{k=1}^\infty B_k\big)=\lim_{k\to\infty}\mathbb{P}(B_k)$.",
            r"Show that probability respects nested decreasing limits: the mass of the infinite intersection equals the limit of the masses.",
            r"Let $\Omega=[0,1]$ with Lebesgue probability and $B_k=(0,1/k]$. Then $\bigcap_k B_k=\emptyset$ and $\mathbb{P}(B_k)=1/k\to 0=\mathbb{P}(\emptyset)$.",
            [
                {
                    "text": r"Write $B_\infty:=\bigcap_k B_k$ and peel shells $D_k:=B_k\setminus B_{k+1}$. Then the shells are disjoint, and every point of $B_1$ either stays in every $B_k$ (hence in $B_\infty$) or leaves at a first index $k$, landing in $D_k$.",
                    "why": r"Why shells: they turn a nested sequence into a disjoint series so countable additivity applies directly.",
                },
                {
                    "text": r"Disjoint decomposition: $B_1=B_\infty\,\dot\cup\,\bigsqcup_{k\ge 1} D_k$, and more generally $B_n=B_\infty\,\dot\cup\,\bigsqcup_{k\ge n} D_k$.",
                    "why": r"Why keep the same $B_\infty$: the intersection never changes when you start the union later.",
                },
                {
                    "text": r"Countable additivity: $\mathbb{P}(B_n)=\mathbb{P}(B_\infty)+\sum_{k\ge n}\mathbb{P}(D_k)$. The full series $\sum_{k\ge 1}\mathbb{P}(D_k)=\mathbb{P}(B_1)-\mathbb{P}(B_\infty)<\infty$, so its tail tends to $0$. Therefore $\mathbb{P}(B_n)\to\mathbb{P}(B_\infty)$.",
                    "why": r"Why tails vanish: any convergent numerical series has remainder $\to 0$; that is the whole argument.",
                },
            ],
            r"If the sequence is only nonincreasing on a finite algebra with finitely additive $\mathbb{P}$, the identity can fail. Countable additivity is the ingredient that makes the tail argument work.",
            r"Nested decreasing events satisfy $\mathbb{P}(B_n)\downarrow\mathbb{P}(\bigcap_k B_k)$ (continuity from above).",
        ),
        part(
            "c",
            "Borel--Cantelli I",
            r"Define $\limsup_n A_n=\bigcap_k\bigcup_{n\ge k}A_n$. Using (b), prove $\sum_n\mathbb{P}(A_n)<\infty\Rightarrow\mathbb{P}(\limsup_n A_n)=0$.",
            r"Prove the first Borel--Cantelli lemma in plain language: if the expected number of events is finite, almost surely only finitely many occur.",
            r"Take independent coin flips with $\mathbb{P}(A_n)=1/n^2$. Then $\sum 1/n^2<\infty$, so a.s.\ only finitely many $A_n$ happen. (Independence is not used!)",
            [
                {
                    "text": r"By definition, $\omega\in\limsup_n A_n$ iff $\omega$ belongs to infinitely many $A_n$. Equivalently, for every $k$, $\omega\in B_k:=\bigcup_{n\ge k}A_n$. So $\limsup A_n=\bigcap_k B_k$ with $B_k\downarrow$.",
                    "why": r"Why this rewrite: it turns ``infinitely often'' into a nested intersection that part (b) can handle.",
                },
                {
                    "text": r"Union bound (from monotonicity + finite additivity, then take limits): $\mathbb{P}(B_k)\le\sum_{n\ge k}\mathbb{P}(A_n)$.",
                    "why": r"Why union bound: we only have an upper bound on the union; we do not need independence.",
                },
                {
                    "text": r"Summability $\sum_n\mathbb{P}(A_n)<\infty$ implies the remainder $\sum_{n\ge k}\mathbb{P}(A_n)\to 0$ as $k\to\infty$. Hence $\mathbb{P}(B_k)\to 0$. Continuity from above (b) yields $\mathbb{P}(\limsup A_n)=\lim_k\mathbb{P}(B_k)=0$.",
                    "why": r"Why this is BC I: ``summable probabilities $\Rightarrow$ almost surely finitely many occurrences,'' with no independence hypothesis.",
                },
            ],
            r"The converse needs independence (Borel--Cantelli II). Without independence, $\sum\mathbb{P}(A_n)=\infty$ need not force $\mathbb{P}(\limsup)=1$ (take $A_n\equiv A$ with $\mathbb{P}(A)=1/2$).",
            r"If $\sum\mathbb{P}(A_n)<\infty$, then $\mathbb{P}(A_n\text{ i.o.})=0$. Independence is not used.",
        ),
        part(
            "d",
            "Empirical CDF moments",
            r"For i.i.d.\ real $X_i$ with CDF $F$, let $\widehat F_n(t)=\frac1n\sum_{i=1}^n\mathbf{1}\{X_i\le t\}$. For fixed $t\in\mathbb{R}$, compute $\mathbb{E}\widehat F_n(t)$ and $\mathrm{Var}(\widehat F_n(t))$, and show $\widehat F_n(t)\xrightarrow{P}F(t)$.",
            r"At one fixed height $t$, treat the empirical CDF as an average of i.i.d.\ Bernoulli bits and get mean, variance, and convergence in probability.",
            r"If $X_i\sim\mathrm{Bern}(1/2)$ and $t=0.5$ in the usual embedding, then $\mathbf{1}\{X_i\le t\}$ is Bern$(F(t))$ and $\widehat F_n(t)$ is just a sample mean.",
            [
                {
                    "text": r"Set $\xi_i:=\mathbf{1}\{X_i\le t\}$. Then $\xi_i$ are i.i.d.\ Bernoulli with success probability $F(t)=\mathbb{P}(X_1\le t)$, and $\widehat F_n(t)=\frac1n\sum_i\xi_i$.",
                    "why": r"Why Bernoulli: the indicator of a fixed event under i.i.d.\ sampling is the simplest concentration toy model.",
                },
                {
                    "text": r"Linearity (no independence needed): $\mathbb{E}\widehat F_n(t)=F(t)$. Independence gives $\mathrm{Var}(\widehat F_n(t))=F(t)(1-F(t))/n\le 1/(4n)$.",
                    "why": r"Why $\le 1/(4n)$: the quadratic $p(1-p)$ on $[0,1]$ peaks at $p=1/2$.",
                },
                {
                    "text": r"Chebyshev's inequality (Markov on $(X-\mathbb{E}X)^2$): $\mathbb{P}(|\widehat F_n(t)-F(t)|\ge\varepsilon)\le \mathrm{Var}/(n\varepsilon^2)\to 0$. That is exactly convergence in probability.",
                    "why": r"Why stop at Chebyshev here: the problem only asks for $\xrightarrow{P}$; polynomial tails are enough for that, but too weak for Borel--Cantelli in the next part.",
                },
            ],
            r"If $F(t)\in\{0,1\}$, the variance is zero and $\widehat F_n(t)$ is a.s.\ constant. Chebyshev still applies but is vacuous.",
            r"$\mathbb{E}\widehat F_n(t)=F(t)$, $\mathrm{Var}=F(t)(1-F(t))/n$, and $\widehat F_n(t)\xrightarrow{P}F(t)$ by Chebyshev.",
        ),
        part(
            "e",
            "McDiarmid + BC at fixed $t$",
            r"Fix $\varepsilon>0$ and $t$. Let $A_n^{(\varepsilon)}=\{\omega:|\widehat F_n(t)(\omega)-F(t)|\ge\varepsilon\}$. Using a concentration inequality and (c), prove $\mathbb{P}(\limsup_n A_n^{(\varepsilon)})=0$.",
            r"Upgrade the fixed-$t$ Chebyshev tail to an exponential tail, then apply Borel--Cantelli so that $\varepsilon$-deviations happen only finitely often a.s.",
            r"For $n=1$, $\widehat F_1\in\{0,1\}$. For large $n$, changing one sample $X_i$ changes $\widehat F_n(t)$ by at most $1/n$ — that bounded difference is the McDiarmid constant.",
            [
                {
                    "text": r"View $g(x_1,\dots,x_n)=\frac1n\sum_i\mathbf{1}\{x_i\le t\}$. If one coordinate changes, at most one indicator flips, so $|g-g'|\le 1/n$. Thus the bounded-difference constants are $c_i=1/n$.",
                    "why": r"Why McDiarmid language: McDiarmid's inequality says if independent $Z_i$ and $|g(\dots z_i\dots)-g(\dots z_i'\dots)|\le c_i$, then $\mathbb{P}(|g-\mathbb{E}g|\ge\varepsilon)\le 2\exp\big(-2\varepsilon^2/\sum c_i^2\big)$.",
                },
                {
                    "text": r"Here $\sum_i c_i^2=n\cdot(1/n)^2=1/n$, so $\mathbb{P}(A_n^{(\varepsilon)})\le 2e^{-2n\varepsilon^2}$. (Hoeffding for Bernoulli averages is the same bound; it is McDiarmid specialized to sums.)",
                    "why": r"Why derive/recall Hoeffding: for $Y_i\in[a_i,b_i]$ independent, $\mathbb{P}(|\sum(Y_i-\mathbb{E}Y_i)|\ge t)\le 2\exp\big(-2t^2/\sum(b_i-a_i)^2\big)$. For averages of $[0,1]$ bits, set $t=n\varepsilon$.",
                },
                {
                    "text": r"The series $\sum_n 2e^{-2n\varepsilon^2}$ converges (geometric in $e^{-2\varepsilon^2}$). Borel--Cantelli I from (c) gives $\mathbb{P}(A_n^{(\varepsilon)}\text{ i.o.})=0$.",
                    "why": r"Why exponential beats Chebyshev: only summable tails unlock almost-sure statements via BC I.",
                },
            ],
            r"If $\varepsilon=\varepsilon_n\to 0$ too fast (e.g.\ $\varepsilon_n=1/\sqrt{n}$), the series may diverge and this exact argument fails — you must retune $\varepsilon_n$ later for uniform Glivenko--Cantelli.",
            r"McDiarmid/Hoeffding gives $\mathbb{P}(A_n^{(\varepsilon)})\le 2e^{-2n\varepsilon^2}$; summability + BC I $\Rightarrow\mathbb{P}(\limsup A_n^{(\varepsilon)})=0$.",
        ),
        part(
            "f",
            "a.s.\ pointwise convergence",
            r"Let $B_t=\{\omega:\widehat F_n(t)(\omega)\not\to F(t)\}$. Show $B_t=\bigcup_{m\ge 1}\limsup_n A_n^{(1/m)}$, and conclude $\widehat F_n(t)\xrightarrow{a.s.}F(t)$ for each fixed $t$.",
            r"Translate ``the sequence does not converge'' into a countable union of limsup events that we already know are null.",
            r"Real analysis reminder: $a_n\to a$ fails iff $\exists\varepsilon>0$ such that $|a_n-a|\ge\varepsilon$ for infinitely many $n$. Taking $\varepsilon=1/m$ makes the existential quantifier countable.",
            [
                {
                    "text": r"If $\widehat F_n(t)\not\to F(t)$, there exists $\varepsilon>0$ with $\omega\in\limsup_n A_n^{(\varepsilon)}$. Choose an integer $m$ with $1/m<\varepsilon$. Then $|\,\cdot\,|\ge\varepsilon$ implies $|\,\cdot\,|\ge 1/m$, so infinitely many $\varepsilon$-deviations yield infinitely many $(1/m)$-deviations: $\omega\in\limsup_n A_n^{(1/m)}$.",
                    "why": r"Why rational tolerances: a countable list of $\varepsilon$'s is enough to catch every possible failure.",
                },
                {
                    "text": r"Conversely, membership in some $\limsup A_n^{(1/m)}$ clearly prevents convergence. Hence $B_t=\bigcup_m\limsup_n A_n^{(1/m)}$.",
                    "why": r"Why equality of events: both directions are just the definition of sequential convergence in $\mathbb{R}$.",
                },
                {
                    "text": r"Each $\limsup A_n^{(1/m)}$ is null by (e). A countable union of null sets is null, so $\mathbb{P}(B_t)=0$, i.e.\ $\widehat F_n(t)\xrightarrow{a.s.}F(t)$.",
                    "why": r"Why countable union: $\sigma$-additivity implies continuity from below for increasing unions; null+null+$\cdots$ stays null.",
                },
            ],
            r"This is still only pointwise in $t$. The null set may depend on $t$; we have not yet controlled $\sup_t|\widehat F_n-F|$.",
            r"$B_t=\bigcup_m\limsup_n A_n^{(1/m)}$ is null, so $\widehat F_n(t)\xrightarrow{a.s.}F(t)$ for each fixed $t$.",
        ),
        part(
            "g",
            "Monotone discretization",
            r"For $m\ge 2$ set $t_j=\inf\{t:F(t)\ge j/m\}$, $j=1,\dots,m-1$. Prove $\sup_t|\widehat F_n(t)-F(t)|\le \frac1m+\max_{1\le j<m}\big\{|\widehat F_n(t_j)-F(t_j)|,\,|\widehat F_n(t_j^-)-F(t_j^-)|\,\big\}$.",
            r"Use monotonicity of CDFs so that controlling a finite grid of quantile points controls the whole continuum, up to a $1/m$ slack.",
            r"If $F$ is continuous and strictly increasing, the $t_j$ are ordinary $j/m$-quantiles and $F(t_j)=j/m$. Between $t_j$ and $t_{j+1}$, both $F$ and $\widehat F_n$ can move by at most about $1/m$ plus the endpoint errors.",
            [
                {
                    "text": r"By construction, $F(t_j)\ge j/m$ and $F(t_j^-)\le j/m$, so consecutive $F$-levels on the grid differ by at most $1/m$. The same is true for any CDF because CDFs are nondecreasing and cadlag.",
                    "why": r"Why quantiles: they place checkpoints at equal probability mass, which is the natural scale for CDF deviation.",
                },
                {
                    "text": r"Fix $t$. Find neighboring grid abscissae so that monotonicity sandwiches $\widehat F_n(t)-F(t)$ between endpoint deviations plus the $1/m$ gap in $F$. Left limits $H(t^-)$ handle atoms: jumps of $F$ are checked from both sides.",
                    "why": r"Why left limits: if $F$ jumps at $t_j$, the value just before the jump is not controlled by $F(t_j)$ alone.",
                },
                {
                    "text": r"Taking the supremum over $t$ yields the claimed inequality: the uniform error is at most $1/m$ plus the worst grid (two-sided) deviation.",
                    "why": r"Why this unlocks Glivenko--Cantelli: a continuum of $t$'s is reduced to $O(m)$ random variables we can concentration-bound.",
                },
            ],
            r"If $F$ has a huge atom, left and right values differ; omitting left limits would leave a hole in the argument exactly at the atom.",
            r"Monotonicity + quantile grid $\Rightarrow$ $\sup_t|\widehat F_n-F|\le 1/m+\max_j\{\text{endpoint deviations}\}$.",
        ),
        part(
            "h",
            "Glivenko--Cantelli",
            r"Using Hoeffding/McDiarmid and the union bound, prove $\mathbb{P}\big(\sup_t|\widehat F_n-F|>\tfrac1m+\varepsilon\big)\le 4(m-1)e^{-2n\varepsilon^2}$. Then with $m=n$ and Borel--Cantelli I, conclude $\sup_t|\widehat F_n-F|\xrightarrow{a.s.}0$.",
            r"Finish the classical Glivenko--Cantelli theorem: uniform convergence of the empirical CDF, almost surely.",
            r"Think of $m-1$ quantile points, each with a left and right evaluation: $2(m-1)$ one-dimensional averages. If the uniform error exceeds $1/m+\varepsilon$, at least one of those averages is off by more than $\varepsilon$.",
            [
                {
                    "text": r"From (g), the event $\{\sup_t|\widehat F_n-F|>1/m+\varepsilon\}$ is contained in the event that some grid endpoint (value or left limit) deviates by more than $\varepsilon$. There are at most $2(m-1)$ such endpoints.",
                    "why": r"Why containment: contrapositive of the discretization inequality.",
                },
                {
                    "text": r"Each fixed endpoint is an average of i.i.d.\ $[0,1]$ indicators (for a left limit, use $\mathbf{1}\{X_i<t_j\}$). Hoeffding/McDiarmid as in (e) gives probability $\le 2e^{-2n\varepsilon^2}$ per endpoint.",
                    "why": r"Why the same tail: bounded differences still $1/n$ per coordinate.",
                },
                {
                    "text": r"Union bound: $\le 2(m-1)\cdot 2e^{-2n\varepsilon^2}=4(m-1)e^{-2n\varepsilon^2}$.",
                    "why": r"Why union bound is acceptable: $m$ will grow only linearly in $n$, while the exponential is $e^{-2n\varepsilon^2}$.",
                },
                {
                    "text": r"Choose $m=n$ and a vanishing sequence $\varepsilon_n\to 0$ with $\sum_n n\,e^{-2n\varepsilon_n^2}<\infty$, e.g.\ $\varepsilon_n=n^{-1/4}$. Then $\sum_n\mathbb{P}(\sup|\widehat F_n-F|>n^{-1}+\varepsilon_n)<\infty$. BC I $\Rightarrow$ a.s.\ only finitely many violations. Hence $\sup_t|\widehat F_n-F|\to 0$ a.s.",
                    "why": r"Why $m=n$: discretization slack $1/n\to 0$ while the union-bound factor $4n$ is killed by any $\varepsilon_n$ decaying slower than $1/\sqrt{n}$.",
                },
            ],
            r"Pointwise a.s.\ convergence from (f) does not automatically upgrade to uniform; you need the discretization + union bound. Problem 3 will show pointwise and uniform can diverge wildly.",
            r"Union bound gives $4(m-1)e^{-2n\varepsilon^2}$; with $m=n$ and BC I one obtains Glivenko--Cantelli: $\sup_t|\widehat F_n-F|\xrightarrow{a.s.}0$.",
        ),
    ],
)

# ---------------------------------------------------------------------------
# Problem 2
# ---------------------------------------------------------------------------
P(
    2,
    "Median of means",
    "15",
    setup=(
        "Let $X_1,\dots,X_N$ be i.i.d.\ with mean $\\mu$ and variance $\\sigma^2\\in(0,\\infty)$. "
        "For (a)--(d) assume $N=km$ with $k$ odd. Split into $k$ blocks of size $m$, let $Y_j$ be "
        "the $j$-th block mean, and set $\\hat\\mu=\\mathrm{median}(Y_1,\\dots,Y_k)$."
    ),
    parts=[
        part(
            "a",
            "Block moments",
            r"Compute $\mathbb{E}Y_j$ and $\mathrm{Var}(Y_j)$, and show $\mathbb{P}(|Y_j-\mu|\ge 2\sigma/\sqrt{m})\le 1/4$.",
            r"Check that each block mean is unbiased with variance $\sigma^2/m$, and that ``being $2$ standard deviations off'' has probability at most $1/4$ by Chebyshev.",
            r"One block of $m$ samples: $Y=(X_1+\cdots+X_m)/m$. If $\sigma=1$, $m=100$, then $2\sigma/\sqrt{m}=0.2$, and Chebyshev says $\mathbb{P}(|Y-\mu|\ge 0.2)\le 1/4$.",
            [
                {
                    "text": r"Linearity: $\mathbb{E}Y_j=\mu$. Independence inside the block: $\mathrm{Var}(Y_j)=\sigma^2/m$.",
                    "why": r"Why this is the whole mean/variance computation: averages always shrink variance by $1/m$ under i.i.d.",
                },
                {
                    "text": r"Chebyshev: $\mathbb{P}(|Y_j-\mu|\ge t)\le\mathrm{Var}(Y_j)/t^2$. Set $t=2\sigma/\sqrt{m}$ to get $\le (\sigma^2/m)/(4\sigma^2/m)=1/4$.",
                    "why": r"Why threshold $2\sigma/\sqrt{m}$: it is exactly two block-standard-deviations, forcing the tidy constant $1/4$.",
                },
            ],
            r"Chebyshev is distribution-free and sharp in the worst case; for light tails the true probability is much smaller, but we only need $\le 1/4$.",
            r"$\mathbb{E}Y_j=\mu$, $\mathrm{Var}(Y_j)=\sigma^2/m$, and each block is ``bad'' with probability $\le 1/4$.",
        ),
        part(
            "b",
            "Bad-block indicators",
            r"Let $Z_j=\mathbf{1}\{|Y_j-\mu|\ge 2\sigma/\sqrt{m}\}$. Prove the $Z_j$ are independent with $\mathbb{E}Z_j\le 1/4$.",
            r"Turn the geometric idea ``most blocks are good'' into independent Bernoulli random variables with mean at most $1/4$.",
            r"Two disjoint blocks of i.i.d.\ data are independent as $\sigma$-algebras, so any functions of them — including the indicators $Z_1,Z_2$ — are independent.",
            [
                {
                    "text": r"Blocks use disjoint index sets of i.i.d.\ variables, so $(Y_1,\dots,Y_k)$ are independent, hence so are $Z_j=f(Y_j)$.",
                    "why": r"Why independence is precious: the next step feeds the $Z_j$ into Hoeffding, which needs independent coordinates.",
                },
                {
                    "text": r"Each $Z_j\in\{0,1\}$ and $\mathbb{E}Z_j=\mathbb{P}(Z_j=1)\le 1/4$ by (a).",
                    "why": r"Why this reduces heavy tails: whatever the law of $X_i$ (only finite variance), the bad-block problem is bounded Bernoulli.",
                },
            ],
            r"If blocks overlapped, the $Z_j$ would not be independent and the Hoeffding step would need a different tool.",
            r"The $Z_j$ are independent Bernoullis with mean $\le 1/4$.",
        ),
        part(
            "c",
            "Median implies majority bad",
            r"Prove $|\hat\mu-\mu|\ge 2\sigma/\sqrt{m}\ \Rightarrow\ \sum_{j=1}^k Z_j\ge (k+1)/2$.",
            r"Show that if the median of the block means is far from $\mu$, then a majority of blocks must themselves be far from $\mu$.",
            r"Odd $k=5$, threshold $\varepsilon=2\sigma/\sqrt{m}$. If at most $2$ blocks are bad, at least $3$ good $Y_j$ lie in $(\mu-\varepsilon,\mu+\varepsilon)$. The median of five numbers, three of which sit in an interval, cannot leave that interval.",
            [
                {
                    "text": r"Let $\varepsilon=2\sigma/\sqrt{m}$. Suppose $\sum Z_j\le (k-1)/2$, i.e.\ at most $(k-1)/2$ blocks are bad. Then at least $(k+1)/2$ blocks are good: $Y_j\in(\mu-\varepsilon,\mu+\varepsilon)$.",
                    "why": r"Why odd $k$: it gives a strict majority size $(k+1)/2$ with no ties in the median definition used here.",
                },
                {
                    "text": r"For a list of $k$ real numbers, if more than half of them lie in an open interval $I$, the median lies in the closure of $I$ (hence in $[\mu-\varepsilon,\mu+\varepsilon]$). Therefore $|\hat\mu-\mu|<\varepsilon$ fails only if we are on the boundary edge-case; the homework's nonstrict inequality is handled by using closed/open conventions consistently — the implication as stated uses the closed bad event, so median outside the closed interval forces a majority of bad indicators.",
                    "why": r"Why median geometry: the median is a majority vote on the real line.",
                },
                {
                    "text": r"Contrapositive: $|\hat\mu-\mu|\ge\varepsilon$ implies $\sum Z_j\ge(k+1)/2$.",
                    "why": r"Why contrapositive: it is cleaner than arguing directly about the median being extreme.",
                },
            ],
            r"For even $k$ the median is often defined as the average of two central values; the homework forces odd $k$ to avoid that mess.",
            r"Median outside the $\varepsilon$-neighborhood $\Rightarrow$ at least $(k+1)/2$ bad blocks.",
        ),
        part(
            "d",
            "Exponential MoM tail",
            r"Using Hoeffding, conclude $\mathbb{P}\big(|\hat\mu-\mu|\ge 2\sigma/\sqrt{m}\big)\le e^{-k/8}$.",
            r"Concentration for the median of means: the failure probability decays exponentially in the number of blocks $k$, not merely like $1/k$.",
            r"If each block is bad with probability $\le 1/4$, the chance that a majority are bad should be exponentially small in $k$ — like a biased coin majority vote.",
            [
                {
                    "text": r"By (c), the bad event sits inside $\{\sum_j Z_j\ge(k+1)/2\}$. Note $\mathbb{E}\sum Z_j\le k/4$, so the threshold $(k+1)/2$ is at least roughly $k/4$ above the mean (for large $k$; precisely $(k+1)/2-k/4=(k+2)/4\ge k/4$).",
                    "why": r"Why shift by $k/4$: Hoeffding needs a deviation parameter $t$ with $t\ge k/4$.",
                },
                {
                    "text": r"Hoeffding for independent $[0,1]$-bounded summands: $\mathbb{P}(\sum Z_j-\mathbb{E}\sum Z_j\ge t)\le e^{-2t^2/k}$. With $t=k/4$, get $e^{-2(k/4)^2/k}=e^{-k/8}$.",
                    "why": r"Why Hoeffding applies: part (b) gave independence and boundedness; the mean gap gave $t$.",
                },
            ],
            r"If the bad probability were $1/2$ instead of $1/4$, the mean gap would vanish and this exponential bound would fail — the constant $2$ in $2\sigma/\sqrt{m}$ is load-bearing.",
            r"$\mathbb{P}(|\hat\mu-\mu|\ge 2\sigma/\sqrt{m})\le e^{-k/8}$.",
        ),
        part(
            "e",
            "Finite-sample rate",
            r"Now allow general $N$ and $\delta\in(0,1)$ with $N\ge 16\log(2/\delta)+4$. Choose the smallest odd $k\ge 8\log(2/\delta)$, set $m=\lfloor N/k\rfloor$, discard fewer than $k$ leftover samples. Prove that with probability at least $1-\delta$, $|\hat\mu-\mu|\le 10\sigma\sqrt{\log(2/\delta)/N}$. State the error rate in $N,\delta$.",
            r"Pick the number of blocks large enough for a $\delta$-tail, keep $m$ large enough for a small $\varepsilon=2\sigma/\sqrt{m}$, and read off the final high-probability rate.",
            r"Want failure $\le\delta$. From (d), $e^{-k/8}\le\delta/2$ forces $k\ge 8\log(2/\delta)$. Then $m\approx N/k$ gives $\varepsilon\asymp\sigma\sqrt{k/N}\asymp\sigma\sqrt{\log(1/\delta)/N}$.",
            [
                {
                    "text": r"Let $k$ be the smallest odd integer $\ge 8\log(2/\delta)$. Then $k\le 8\log(2/\delta)+2$. The hypothesis $N\ge 16\log(2/\delta)+4$ yields $k\le N/2$.",
                    "why": r"Why $k\le N/2$: we need room for block length $m=\lfloor N/k\rfloor\ge 2$ in the algebra below; more precisely $N/k\ge 2$ so $m\ge N/(2k)$ after flooring.",
                },
                {
                    "text": r"Set $m=\lfloor N/k\rfloor$. Since $N/k\ge 2$, one has $m\ge N/(2k)$. Apply (d) on $km\le N$ samples (discard $<k$ points): failure probability $\le e^{-k/8}\le\delta/2\le\delta$.",
                    "why": r"Why discard leftovers: keeps equal block sizes; fewer than $k$ points cannot hurt the asymptotics.",
                },
                {
                    "text": r"On the good event, $|\hat\mu-\mu|\le 2\sigma/\sqrt{m}\le 2\sigma\sqrt{2k/N}$. Using $k\le 8\log(2/\delta)+2$ and the numerical room in the hypothesis, this is $\le 10\sigma\sqrt{\log(2/\delta)/N}$.",
                    "why": r"Why the constant $10$: it absorbs the $\sqrt{2}$, the $+2$ in $k$, and $\sigma$ factors cleanly for the homework write-up.",
                },
            ],
            r"Compared with a plain empirical mean + Chebyshev, MoM replaces a $1/\sqrt{\delta}$ blow-up by $\sqrt{\log(1/\delta)}$. That is the point of the estimator under only finite variance.",
            r"With prob.\ $\ge 1-\delta$, $|\hat\mu-\mu|\le 10\sigma\sqrt{\log(2/\delta)/N}$; rate $O\big(\sigma\sqrt{\log(1/\delta)/N}\big)$.",
        ),
    ],
)

# ---------------------------------------------------------------------------
# Problem 3
# ---------------------------------------------------------------------------
P(
    3,
    "Infinite coins!",
    "15",
    setup=(
        "Infinitely many fair coins. At stage $i=1,2,\\dots$ toss all coins independently; "
        "$X_{i,j}\\in\\{0,1\\}$ is the $i$-th toss of coin $j$, with $\\mathbb{P}(X_{i,j}=1)=1/2$. "
        "Write $\\widehat p_n(j)=\\frac1n\\sum_{i=1}^n X_{i,j}$."
    ),
    parts=[
        part(
            "a",
            "Simultaneous LLN",
            r"Using Hoeffding and Borel--Cantelli I, show that almost surely, for every $j\ge 1$, $\widehat p_n(j)\to 1/2$.",
            r"Prove a strong law for every coin at once: countable many almost-sure statements still leave an almost-sure statement.",
            r"Coin $j=1$ alone is the ordinary SLLN for fair Bernoulli averages. The new issue is doing it for coins $1,2,3,\dots$ on one probability space.",
            [
                {
                    "text": r"Fix $j$. Hoeffding: $\mathbb{P}(|\widehat p_n(j)-1/2|\ge\varepsilon)\le 2e^{-2n\varepsilon^2}$. Summing over $n$ is finite, so BC I $\Rightarrow\widehat p_n(j)\to 1/2$ a.s.",
                    "why": r"Why fix $j$ first: for each coin the null set of failures is well-defined.",
                },
                {
                    "text": r"Let $N_j$ be the null set where coin $j$ fails. Then $\bigcup_{j=1}^\infty N_j$ is a countable union of null sets, hence null. On its complement, every coin converges.",
                    "why": r"Why countable union works: this is simultaneous pointwise convergence over a countable index set — still not uniformity in $j$.",
                },
            ],
            r"If there were uncountably many coins, the union of null sets could be the whole space; countability is essential.",
            r"a.s., for all $j$, $\widehat p_n(j)\to 1/2$ (simultaneous pointwise LLN).",
        ),
        part(
            "b",
            "All-heads coin",
            r"Prove that for every $n\ge 1$, almost surely there exists a coin that landed heads in all of the first $n$ rounds.",
            r"With infinitely many independent coins, even an exponentially rare $n$-head streak must occur somewhere.",
            r"Probability that coin $1$ is all heads in $n$ tosses is $2^{-n}$. That is tiny, but we have as many coins as we want.",
            [
                {
                    "text": r"For a fixed coin, $\mathbb{P}(\text{$n$ heads})=2^{-n}$. Among the first $m$ coins, independence gives $\mathbb{P}(\text{none all-heads})=(1-2^{-n})^m$.",
                    "why": r"Why first $m$ coins: a finite calculation, then send $m\to\infty$.",
                },
                {
                    "text": r"As $m\to\infty$, $(1-2^{-n})^m\to 0$. So the probability that at least one of the infinitely many coins is all-heads equals $1$.",
                    "why": r"Why this is probability $1$: the complementary probability is the limit $0$.",
                },
            ],
            r"For finite $m=2^{n}$ coins the complementary probability is about $e^{-1}$, not negligible. Infinity is doing real work.",
            r"For each $n$, a.s.\ some coin has $n$ initial heads.",
        ),
        part(
            "c",
            "Uniform failure vs pointwise success",
            r"Conclude that a.s., for every $n\ge 1$, $\sup_{j\ge 1}|\widehat p_n(j)-1/2|=1/2$. Explain why this does not contradict (a), and what differs between simultaneous pointwise and uniform convergence.",
            r"Exhibit a brutal gap between ``each coin settles'' and ``the worst coin at sample size $n$ settles.''",
            r"On the event of (b), some coin has $\widehat p_n(j)=1$, whose distance to $1/2$ is exactly $1/2$. So the supremum over coins is pinned at $1/2$.",
            [
                {
                    "text": r"Part (b) gives, for each $n$, a probability-$1$ set $\Omega_n$ on which $\sup_j|\widehat p_n(j)-1/2|=1/2$. The intersection $\bigcap_n\Omega_n$ still has probability $1$ (countable intersection of probability-$1$ sets).",
                    "why": r"Why intersect over $n$: we want one null set outside which the claim holds for every sample size.",
                },
                {
                    "text": r"No contradiction with (a): in (a) the coin index $j$ is fixed before $n\to\infty$. In the supremum, the maximizing coin $j_n$ is allowed to depend on $n$ and can run off to infinity.",
                    "why": r"Why this matters in learning theory: pointwise concentration of $\widehat R_n(h)$ for each fixed $h$ does not control $\widehat R_n(\hat h)$ for a data-dependent ERM — you need uniform convergence.",
                },
            ],
            r"Uniform convergence would say $\sup_j|\widehat p_n(j)-1/2|\to 0$. Here the supremum is stuck at $1/2$ forever, while every fixed coordinate goes to $0$ deviation.",
            r"a.s.\ $\sup_j|\widehat p_n-1/2|=1/2$ for every $n$; pointwise $\neq$ uniform.",
        ),
    ],
)

# ---------------------------------------------------------------------------
# Problem 4
# ---------------------------------------------------------------------------
P(
    4,
    "Coloring a random graph",
    "15",
    setup=(
        "Let $G\\sim G(n,p)$ be an Erd\\H{o}s--R\\'enyi graph and $\\chi(G)$ its chromatic number."
    ),
    parts=[
        part(
            "a",
            r"$\chi$ Lipschitz in a vertex",
            r"Prove that for every vertex $v$, $\chi(G-v)\le\chi(G)\le\chi(G-v)+1$. Deduce that changing the edges incident to one vertex changes $\chi$ by at most $1$.",
            r"Show chromatic number is extremely stable under local edge edits at a single vertex.",
            r"A triangle $K_3$ has $\chi=3$. Delete one vertex: remaining edge has $\chi=2$, and $2\le 3\le 2+1$.",
            [
                {
                    "text": r"Left inequality: any proper coloring of $G$ restricts to a proper coloring of the induced subgraph $G-v$, so $\chi(G-v)\le\chi(G)$.",
                    "why": r"Why restriction works: edges among $V\setminus\{v\}$ did not change.",
                },
                {
                    "text": r"Right inequality: take an optimal coloring of $G-v$ with $\chi(G-v)$ colors and assign $v$ a brand-new color. This properly colors $G$ with $\chi(G-v)+1$ colors, so $\chi(G)\le\chi(G-v)+1$.",
                    "why": r"Why a fresh color always works: $v$'s neighbors use only the old palette, and the new color conflicts with nobody.",
                },
                {
                    "text": r"If two graphs $G,G'$ differ only in edges incident to $v$, then $G-v=G'-v$, so both chromatic numbers lie in $\{\chi(G-v),\chi(G-v)+1\}$. Hence they differ by at most $1$.",
                    "why": r"Why this is the Lipschitz claim: one vertex's incident edge bundle is a bounded-difference coordinate.",
                },
            ],
            r"Deleting an arbitrary edge elsewhere can also change $\chi$ by at most $1$, but the vertex-exposure filtration needs the vertex-local statement.",
            r"$\chi(G-v)\le\chi(G)\le\chi(G-v)+1$; edits at one vertex change $\chi$ by $\le 1$.",
        ),
        part(
            "b",
            "Vertex exposure martingale",
            r"For $1\le i\le n$, let $Z_i$ encode all edges between vertex $i$ and vertices $\{1,\dots,i-1\}$. Show the $Z_i$ are independent, $\chi(G)=g(Z_1,\dots,Z_n)$, and the McDiarmid constants satisfy $c_i\le 1$.",
            r"Set up the vertex-exposure representation so McDiarmid applies to $\chi(G)$.",
            r"In $G(n,p)$, every potential edge is an independent Bern$(p)$ bit. Grouping edges by the larger endpoint gives independent bundles $Z_2,\dots,Z_n$ ($Z_1$ is empty).",
            [
                {
                    "text": r"The edge sets encoded by distinct $Z_i$ are disjoint families of independent Bernoullis, so the random variables $Z_i$ are independent.",
                    "why": r"Why disjoint supports: independence of $\sigma$-algebras generated by disjoint edge sets.",
                },
                {
                    "text": r"The entire edge set of $G$ is a deterministic function of $(Z_1,\dots,Z_n)$, hence so is $\chi(G)=g(Z_1,\dots,Z_n)$.",
                    "why": r"Why function of $Z$: McDiarmid needs a scalar function of independent coordinates.",
                },
                {
                    "text": r"Changing $Z_i$ only edits edges incident to vertex $i$. By (a), $|\Delta\chi|\le 1$, so $c_i\le 1$.",
                    "why": r"Why $c_i\le 1$ is sharp enough: we only need an upper bound for McDiarmid.",
                },
            ],
            r"Edge exposure (one edge at a time) would give $c_e\le 1$ as well but $\sum c^2=\binom{n}{2}$, a much worse tail. Vertex exposure is the right granularity.",
            r"Independent vertex-exposure coordinates with $c_i\le 1$ and $\chi=g(Z)$.",
        ),
        part(
            "c",
            "Concentration of $\chi$",
            r"Prove $\mathbb{P}(|\chi(G)-\mathbb{E}\chi(G)|\ge t)\le 2e^{-2t^2/n}$.",
            r"Apply McDiarmid's inequality with the constants from (b).",
            r"McDiarmid reminder: $\mathbb{P}(|g-\mathbb{E}g|\ge t)\le 2\exp\big(-2t^2/\sum c_i^2\big)$. Here $\sum c_i^2\le n$.",
            [
                {
                    "text": r"From (b), $\sum_{i=1}^n c_i^2\le n$. Plug into McDiarmid to get exactly $2e^{-2t^2/n}$.",
                    "why": r"Why the width ignores $p$: bounded differences came from graph combinatorics, not from the edge probability. Only $\mathbb{E}\chi$ depends on $p$.",
                },
            ],
            r"The same bound holds for the clique number under vertex exposure only with care; chromatic number is unusually stable, which is why $c_i\le 1$ is so clean.",
            r"$\mathbb{P}(|\chi-\mathbb{E}\chi|\ge t)\le 2e^{-2t^2/n}$.",
        ),
    ],
)

# ---------------------------------------------------------------------------
# Problem 5
# ---------------------------------------------------------------------------
P(
    5,
    "How many peaks in a random sequence?",
    "20 · bonus",
    setup=(
        "Let $n\\ge 3$ and $X_1,\\dots,X_n$ i.i.d.\\ Uniform$[0,1]$. Index $i\\in\\{2,\\dots,n-1\\}$ is a peak "
        "if $X_{i-1}<X_i>X_{i+1}$. Let $P_n$ be the number of peaks."
    ),
    parts=[
        part(
            "a",
            "Expectation",
            r"Compute the probability that index $i$ is a peak, and conclude $\mathbb{E}P_n=(n-2)/3$.",
            r"Use exchangeability of continuous i.i.d.\ triples: every ordering is equally likely.",
            r"For three distinct numbers, the largest is equally likely to sit in any of the three positions. Being a peak means the largest is in the middle — probability $1/3$.",
            [
                {
                    "text": r"Because the $X$'s are i.i.d.\ continuous, $(X_{i-1},X_i,X_{i+1})$ are a.s.\ pairwise distinct, and all $3!=6$ orderings are equally likely.",
                    "why": r"Why continuous: ties have probability zero, so ``$<$'' vs ``$\le$'' does not matter.",
                },
                {
                    "text": r"Exactly two of the six orderings have the middle position strictly largest. Thus $\mathbb{P}(i\text{ is a peak})=1/3$.",
                    "why": r"Why not depend on $i$: the same local argument applies to every interior index.",
                },
                {
                    "text": r"Write $P_n=\sum_{i=2}^{n-1}\mathbf{1}_{\{i\text{ peak}\}}$. Linearity gives $\mathbb{E}P_n=(n-2)/3$ even though neighboring indicators are dependent.",
                    "why": r"Why linearity wins: expectation never needs independence.",
                },
            ],
            r"For discrete distributions with ties, the probability is not exactly $1/3$; Uniform$[0,1]$ avoids that.",
            r"$\mathbb{P}(\text{peak at }i)=1/3$ and $\mathbb{E}P_n=(n-2)/3$.",
        ),
        part(
            "b",
            "Local Lipschitz",
            r"Show that changing one observation $X_i$ alters the peak status of at most three indices.",
            r"Establish the bounded-difference constants $c_i=3$ for $P_n$ as a function of $(X_1,\dots,X_n)$.",
            r"Peak status at site $j$ depends only on the triple $(X_{j-1},X_j,X_{j+1})$. The coordinate $X_i$ appears in at most the triples centered at $i-1,i,i+1$.",
            [
                {
                    "text": r"The indicator that $j$ is a peak is a function of $(X_{j-1},X_j,X_{j+1})$ only (for $j\in\{2,\dots,n-1\}$).",
                    "why": r"Why locality: peaks are a sliding-window property of width $3$.",
                },
                {
                    "text": r"The variable $X_i$ appears in those windows only for $j\in\{i-1,i,i+1\}$ (intersected with the legal range). Hence at most three indicators can flip, so $|\Delta P_n|\le 3$.",
                    "why": r"Why $c_i=3$: McDiarmid constant is the worst-case absolute change.",
                },
            ],
            r"At the boundary, e.g.\ changing $X_1$ can affect only the peak at index $2$, so $c_1\le 1$; using $c_i=3$ uniformly is a convenient overestimate.",
            r"Changing one $X_i$ changes $P_n$ by at most $3$.",
        ),
        part(
            "c",
            "Concentration",
            r"Prove $\mathbb{P}\big(|P_n-(n-2)/3|\ge t\big)\le 2\exp\big(-2t^2/(9n)\big)$.",
            r"Feed $c_i=3$ into McDiarmid.",
            r"With $c_i=3$ for all $i$, $\sum c_i^2=9n$, so the McDiarmid exponent is $-2t^2/(9n)$.",
            [
                {
                    "text": r"McDiarmid with $\sum c_i^2=9n$ and centering at $\mathbb{E}P_n=(n-2)/3$ yields the stated tail.",
                    "why": r"Why not Chernoff on dependent indicators: dependence is messy; bounded differences ignore dependence structure beyond the Lipschitz constants.",
                },
            ],
            r"A Bernstein-type bound could exploit variance $O(n)$, but McDiarmid is what the homework asks for.",
            r"McDiarmid gives $2\exp(-2t^2/(9n))$.",
        ),
        part(
            "d",
            "a.s.\ law of large numbers",
            r"Using Borel--Cantelli, prove $P_n/n\xrightarrow{a.s.}1/3$.",
            r"Combine the expectation asymptotics with summable concentration tails.",
            r"Choose deviations $t_n=n^{2/3}$. Then $t_n/n\to 0$ while $\exp(-2t_n^2/(9n))=\exp(-2n^{1/3}/9)$ is summable.",
            [
                {
                    "text": r"First, $\mathbb{E}P_n/n=(n-2)/(3n)\to 1/3$.",
                    "why": r"Why start with means: a.s.\ convergence of $P_n/n$ will follow from means plus a.s.\ vanishing noise.",
                },
                {
                    "text": r"Set $t_n=n^{2/3}$. Part (c): $\mathbb{P}(|P_n-\mathbb{E}P_n|\ge t_n)\le 2\exp(-2n^{1/3}/9)$. The right-hand side sums over $n$.",
                    "why": r"Why this $t_n$: any $t_n=n^{1/2+\delta}$ works; $2/3$ is a concrete choice.",
                },
                {
                    "text": r"Borel--Cantelli I $\Rightarrow$ a.s.\ only finitely many violations, so $(P_n-\mathbb{E}P_n)/n\to 0$ a.s.\ Combined with the mean limit, $P_n/n\to 1/3$ a.s.",
                    "why": r"Why BC I again: exponential tails + polynomial $t_n$ is the standard SLLN route without ergodic theorems.",
                },
            ],
            r"Dependence between peak indicators would obstruct a naive i.i.d.\ SLLN; McDiarmid bypasses that.",
            r"$P_n/n\xrightarrow{a.s.}1/3$.",
        ),
    ],
)

# ---------------------------------------------------------------------------
# Problem 6
# ---------------------------------------------------------------------------
P(
    6,
    "Amplifying randomized algorithms",
    "15",
    setup=(
        "A randomized algorithm for a YES/NO decision problem is correct with probability at least "
        "$1/2+\\gamma$ for some $\\gamma\\in(0,1/2)$. Run it independently $N$ times ($N$ odd) and take majority."
    ),
    parts=[
        part(
            "a",
            "Majority vs $S_N$",
            r"Let $X_i$ indicate correctness of the $i$-th run and $S_N=\sum_{i=1}^N X_i$. Show $\mathbb{E}S_N\ge N(1/2+\gamma)$, and that majority errs iff $S_N<N/2$.",
            r"Translate majority vote into a statement about a binomial-type sum.",
            r"If each run is a coin with bias $\gamma$ toward truth, majority fails only when the number of correct runs is a minority.",
            [
                {
                    "text": r"Each $\mathbb{E}X_i\ge 1/2+\gamma$, so linearity yields $\mathbb{E}S_N\ge N(1/2+\gamma)$.",
                    "why": r"Why linearity: even without identical distributions, the lower bound adds.",
                },
                {
                    "text": r"For odd $N$ there is no tie. Majority returns the wrong answer precisely when fewer than half the runs are correct, i.e.\ $S_N<N/2$.",
                    "why": r"Why odd $N$: avoids defining a tie-breaking rule.",
                },
            ],
            r"If $N$ were even, $S_N=N/2$ would need a separate convention; the homework excludes that.",
            r"$\mathbb{E}S_N\ge N(1/2+\gamma)$; majority errs iff $S_N<N/2$.",
        ),
        part(
            "b",
            "Hoeffding tail",
            r"Prove $\mathbb{P}(\text{majority error})\le e^{-2N\gamma^2}$.",
            r"One-sided Hoeffding: the sum would have to fall at least $N\gamma$ below its mean.",
            r"Mean is at least $N/2+N\gamma$; error needs $S_N<N/2$, a gap of more than $N\gamma$.",
            [
                {
                    "text": r"On the error event, $S_N-\mathbb{E}S_N\le N/2-\mathbb{E}S_N\le -N\gamma$.",
                    "why": r"Why $\le -N\gamma$: plug in the mean lower bound from (a).",
                },
                {
                    "text": r"Hoeffding's inequality for independent $[0,1]$ variables: $\mathbb{P}(S_N-\mathbb{E}S_N\le -t)\le e^{-2t^2/N}$. With $t=N\gamma$, get $e^{-2N\gamma^2}$.",
                    "why": r"Why one-sided form: majority error is only a lower tail event.",
                },
            ],
            r"If correctness probability is exactly $1/2$, then $\gamma=0$ and the bound is $1$, correctly refusing to amplify a fair coin.",
            r"Majority error probability $\le e^{-2N\gamma^2}$.",
        ),
        part(
            "c",
            "Sample complexity",
            r"Conclude that any odd $N\ge\frac1{2\gamma^2}\log\frac1\varepsilon$ yields success probability at least $1-\varepsilon$.",
            r"Invert the exponential tail to read off how many repetitions are enough.",
            r"Solve $e^{-2N\gamma^2}\le\varepsilon$ for $N$.",
            [
                {
                    "text": r"Need $e^{-2N\gamma^2}\le\varepsilon$, i.e.\ $N\ge\frac1{2\gamma^2}\log\frac1\varepsilon$. Take the smallest odd integer at least this large.",
                    "why": r"Why logarithmic in $1/\varepsilon$: exponential tails invert to logs — the usual amplification cost.",
                },
            ],
            r"The dependence $1/\gamma^2$ is information-theoretically of the right order for distinguishing bias $\gamma$ from zero.",
            r"Odd $N\ge\frac1{2\gamma^2}\log(1/\varepsilon)$ suffices for success probability $\ge 1-\varepsilon$.",
        ),
        part(
            "d",
            "Why independence?",
            r"Why is independence of the runs necessary for this argument?",
            r"Locate exactly where the proof used independence, and give a counterexample intuition when it fails.",
            r"If every ``independent'' run secretly reuses the same random bits, majority of $N$ copies is the same as one run.",
            [
                {
                    "text": r"Hoeffding's proof multiplies moment generating functions, which factors only under independence. McDiarmid likewise needs independent coordinates.",
                    "why": r"Why this is fatal without independence: the MGF bound becomes uncontrolled.",
                },
                {
                    "text": r"Without independence, $N$ perfectly correlated copies of a weak algorithm have majority error still $\approx 1/2-\gamma$; repetition does not amplify.",
                    "why": r"Why the homework asks: amplification is a randomness-complexity idea, not a formatting trick.",
                },
            ],
            r"Pairwise independence can sometimes salvage Chernoff-type bounds with worse constants, but the plain Hoeffding argument needs full independence.",
            r"Independence is required for Hoeffding/McDiarmid; correlated reruns need not amplify.",
        ),
    ],
)

# ---------------------------------------------------------------------------
# Problem 7
# ---------------------------------------------------------------------------
P(
    7,
    "All balanced cuts look alike",
    "20",
    setup=(
        "Let $n\\ge 3$, $p\\in(0,1)$, and $G_n\\sim G(n,p)$. For $S\\subseteq[n]$, write $e(S,S^c)$ for the number of "
        "cross edges and $\\widehat p_n(S)=e(S,S^c)/(|S|(n-|S|))$. A cut is balanced if $n/3\\le|S|\\le 2n/3$; "
        "let $\\mathcal{S}_n$ be that family."
    ),
    parts=[
        part(
            "a",
            "One-cut concentration",
            r"For fixed $S\in\mathcal{S}_n$, find $\mathbb{E}\widehat p_n(S)$ and prove $\mathbb{P}(|\widehat p_n(S)-p|\ge\varepsilon)\le 2e^{-2|S|(n-|S|)\varepsilon^2}$.",
            r"For one deterministic cut, the empirical cut density is an average of independent Bernoullis.",
            r"If $|S|=n/2$, there are $n^2/4$ possible cross edges. Each is present independently with probability $p$, so the fraction concentrates around $p$.",
            [
                {
                    "text": r"There are $m=|S|(n-|S|)$ potential cross edges, each i.i.d.\ Bern$(p)$. Hence $\widehat p_n(S)$ is their average and $\mathbb{E}\widehat p_n(S)=p$.",
                    "why": r"Why exactly $p$: unbiasedness of each edge indicator.",
                },
                {
                    "text": r"Hoeffding for $m$ independent $[0,1]$ variables: $\mathbb{P}(|\mathrm{avg}-p|\ge\varepsilon)\le 2e^{-2m\varepsilon^2}=2e^{-2|S|(n-|S|)\varepsilon^2}$.",
                    "why": r"Why Hoeffding: same MGF argument as in Problems 1--2; edges are independent by the ER definition.",
                },
            ],
            r"If $S$ were random and dependent on $G_n$, this would fail; here $S$ is fixed before seeing the graph.",
            r"$\mathbb{E}\widehat p_n(S)=p$ and the Hoeffding tail is $2e^{-2|S|(n-|S|)\varepsilon^2}$.",
        ),
        part(
            "b",
            "Uniform over balanced cuts",
            r"Show $|\mathcal{S}_n|\le 2^n$ and prove $\mathbb{P}\big(\sup_{S\in\mathcal{S}_n}|\widehat p_n(S)-p|\ge\varepsilon\big)\le 2^{n+1}e^{-4n^2\varepsilon^2/9}$.",
            r"Lift one-cut concentration to all balanced cuts by a union bound, using $|S|(n-|S|)\ge 2n^2/9$.",
            r"Worst balanced cut for concentration is the most unbalanced allowed: $|S|=n/3$, giving $m=(n/3)(2n/3)=2n^2/9$.",
            [
                {
                    "text": r"Trivially $|\mathcal{S}_n|\le 2^n$ because there are only $2^n$ subsets of $[n]$.",
                    "why": r"Why crude cardinality: a tighter binomial count is unnecessary; $2^n$ already loses to $e^{c n^2}$.",
                },
                {
                    "text": r"For balanced $S$, $|S|(n-|S|)\ge (n/3)(2n/3)=2n^2/9$. Hence each one-cut failure probability is $\le 2e^{-2(2n^2/9)\varepsilon^2}=2e^{-4n^2\varepsilon^2/9}$.",
                    "why": r"Why minimize $m$: the union bound must use a lower bound on every exponent.",
                },
                {
                    "text": r"Union bound over $\mathcal{S}_n$: $\le 2^n\cdot 2e^{-4n^2\varepsilon^2/9}=2^{n+1}e^{-4n^2\varepsilon^2/9}$.",
                    "why": r"Why this works for large $n$: combinatorial $2^n=e^{O(n)}$ vs Gaussian-type $e^{-\Omega(n^2\varepsilon^2)}$.",
                },
            ],
            r"Without the balanced restriction, a cut with $|S|=1$ has only $n-1$ edges and the $n^2$ in the exponent disappears — uniformity over all cuts is harder.",
            r"$|\mathcal{S}_n|\le 2^n$ and the uniform tail is $\le 2^{n+1}e^{-4n^2\varepsilon^2/9}$.",
        ),
        part(
            "c",
            "High-probability rate",
            r"Show that with probability at least $1-\delta$, $\sup_{S\in\mathcal{S}_n}|\widehat p_n(S)-p|\le\sqrt{9\big((n+1)\log 2+\log(1/\delta)\big)/(4n^2)}$.",
            r"Invert the uniform tail from (b) to get an explicit $\varepsilon(n,\delta)$.",
            r"Set the right-hand side of (b) $\le\delta$ and solve for $\varepsilon$.",
            [
                {
                    "text": r"Require $2^{n+1}e^{-4n^2\varepsilon^2/9}\le\delta$. Take logs: $(n+1)\log 2+\log(1/\delta)\le 4n^2\varepsilon^2/9$.",
                    "why": r"Why natural log: any base works; $\log$ here matches the homework's $\log$.",
                },
                {
                    "text": r"Solve: $\varepsilon\ge\sqrt{9((n+1)\log 2+\log(1/\delta))/(4n^2)}$. The displayed high-probability bound is the matching upper bound on the supremum.",
                    "why": r"Why the rate looks like $O(n^{-1/2})$: $\sqrt{(n\log 2)/n^2}=\sqrt{(\log 2)/n}$, with an extra $\sqrt{\log(1/\delta)}/n$ term from the confidence level.",
                },
            ],
            r"As $n\to\infty$ with fixed $\delta$, the right-hand side tends to $0$: all balanced empirical cut densities hug $p$.",
            r"W.p.\ $\ge 1-\delta$, the supremum is at most the displayed square-root expression.",
        ),
        part(
            "d",
            "a.s.\ along nested graphs",
            r"Suppose all $G_n$ arise by restricting one infinite ER graph to vertices $\{1,\dots,n\}$. Prove $\sup_{S\in\mathcal{S}_n}|\widehat p_n(S)-p|\xrightarrow{a.s.}0$.",
            r"Use Borel--Cantelli on a vanishing sequence $\varepsilon_n$, now that everything lives on one probability space.",
            r"Choose $\varepsilon_n\to 0$ slowly, e.g.\ $\varepsilon_n^2\asymp (\log n)/n$, so that $\sum_n 2^{n}e^{-c n^2\varepsilon_n^2}<\infty$.",
            [
                {
                    "text": r"From (b), $\mathbb{P}(\sup|\widehat p_n-p|\ge\varepsilon_n)\le 2^{n+1}\exp(-4n^2\varepsilon_n^2/9)$.",
                    "why": r"Why reuse (b): the finite-$n$ uniform inequality is the input to BC.",
                },
                {
                    "text": r"Pick $\varepsilon_n\to 0$ slowly enough that the series converges. A safe explicit choice is $\varepsilon_n=n^{-1/4}$: then $n^2\varepsilon_n^2=n^{3/2}$ dwarfs the $n\log 2$ from $2^n$, so the probabilities are summable.",
                    "why": r"Why this works: the exponent is $-\Omega(n^2\varepsilon_n^2)$, which still goes to $-\infty$ faster than any linear term in $n$.",
                },
                {
                    "text": r"Borel--Cantelli I $\Rightarrow$ a.s.\ only finitely many $n$ violate $\sup|\widehat p_n-p|<\varepsilon_n$. Since $\varepsilon_n\to 0$, the supremum tends to $0$ a.s. Nesting into one infinite graph supplies a single sample space for all $n$.",
                    "why": r"Why nesting matters: without a coupling, ``a.s.\ for each $n$'' lives on different spaces and cannot be intersected.",
                },
            ],
            r"This is the cut-density analogue of Glivenko--Cantelli: uniform convergence over a growing — but not too rich — class of sets.",
            r"On the nested infinite ER graph, $\sup_{S\in\mathcal{S}_n}|\widehat p_n(S)-p|\xrightarrow{a.s.}0$.",
        ),
    ],
)
