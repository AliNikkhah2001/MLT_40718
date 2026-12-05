# -*- coding: utf-8 -*-
"""Notation + in-words hints for every HW1 part (merged by the emitter).

Keys: (problem_number, part_id) -> {notation, in_words}
"""

HINTS = {
    # ─── Problem 1 ───────────────────────────────────────────────────────────
    (1, "a"): {
        "notation": r'''$\Omega$ = sample space (all possible outcomes). $\omega\in\Omega$ = one outcome. $\mathcal{F}$ = $\sigma$-algebra = the legal events. $2^\Omega$ = all subsets of $\Omega$. $A^c$ = complement of $A$. $\mathbb{P}$ = probability. Countable additivity: for pairwise disjoint $A_n$, $\mathbb{P}(\bigcup_n A_n)=\sum_n\mathbb{P}(A_n)$.''',
        "in_words": r'''In words: a probability space is just ``what can happen,'' ``which questions about outcomes are allowed,'' and ``how much mass each allowed question gets.'' Finite coin-toss examples hide the $\sigma$-algebra; once $\Omega$ is continuous you need it.''',
    },
    (1, "b"): {
        "notation": r'''$B_1\supseteq B_2\supseteq\cdots$ means nested decreasing events. $\bigcap_k B_k$ = outcomes that stay in every $B_k$ forever. $D_k:=B_k\setminus B_{k+1}$ = the ``shell'' of points that leave exactly at step $k$. $B_\infty$ is shorthand for the infinite intersection.''',
        "in_words": r'''In words: if events shrink, their probabilities shrink to the probability of whatever is left in the end. The proof peels the nest into disjoint shells so countable additivity can talk about an infinite sum whose tail goes to zero.''',
    },
    (1, "c"): {
        "notation": r'''$\limsup_n A_n=\bigcap_k\bigcup_{n\ge k}A_n$ = ``$A_n$ happens for infinitely many $n$'' (also written $A_n$ i.o.). $B_k:=\bigcup_{n\ge k}A_n$ = ``at least one $A_n$ from $k$ onward.'' Union bound: $\mathbb{P}(\bigcup A_n)\le\sum\mathbb{P}(A_n)$.''',
        "in_words": r'''In words: Borel--Cantelli I says that if the expected number of bad events is finite ($\sum\mathbb{P}(A_n)<\infty$), then almost surely only finitely many bad events occur. Independence is not used. The limsup rewrite turns ``infinitely often'' into a nested intersection that part (b) can handle.''',
    },
    (1, "d"): {
        "notation": r'''$F(t)=\mathbb{P}(X\le t)$ = true CDF. $\mathbf{1}\{X_i\le t\}$ = $1$ if true, else $0$. $\widehat F_n(t)=\frac1n\sum_i\mathbf{1}\{X_i\le t\}$ = empirical CDF (fraction of samples $\le t$). $\xrightarrow{P}$ = convergence in probability. $\mathrm{Var}=$ variance. Chebyshev: $\mathbb{P}(|Y-\mathbb{E}Y|\ge\varepsilon)\le\mathrm{Var}(Y)/\varepsilon^2$.''',
        "in_words": r'''In words: fix one height $t$. Each sample contributes a coin flip ``is it $\le t$?'' with success chance $F(t)$. The empirical CDF is just the average of those flips, so its mean is $F(t)$ and its variance shrinks like $1/n$. Chebyshev then says it concentrates in probability — but the $1/n$ tail is too fat for almost-sure arguments later.''',
    },
    (1, "e"): {
        "notation": r'''$A_n^{(\varepsilon)}=\{\omega:|\widehat F_n(t)(\omega)-F(t)|\ge\varepsilon\}$ = the bad event at sample size $n$. McDiarmid / Hoeffding: if changing one input changes $g$ by at most $c_i$, then $\mathbb{P}(|g-\mathbb{E}g|\ge\varepsilon)\le 2\exp(-2\varepsilon^2/\sum c_i^2)$. Here $c_i=1/n$, so $\sum c_i^2=1/n$.''',
        "in_words": r'''In words: upgrade Chebyshev's polynomial tail to an exponential tail. Changing one data point moves $\widehat F_n(t)$ by at most $1/n$, which is why McDiarmid applies. Exponential tails are summable, so Borel--Cantelli I concludes that $\varepsilon$-sized mistakes happen only finitely often almost surely.''',
    },
    (1, "f"): {
        "notation": r'''$B_t=\{\omega:\widehat F_n(t)(\omega)\not\to F(t)\}$ = worlds where the sequence fails to converge at this $t$. $\xrightarrow{a.s.}$ means $\mathbb{P}(\text{convergence})=1$. $A_n^{(1/m)}$ = deviation of size at least $1/m$.''',
        "in_words": r'''In words: ``does not converge'' means ``there exists some $\varepsilon>0$ with infinitely many $\varepsilon$-mistakes.'' Using countable tolerances $\varepsilon=1/m$ turns that existential into a countable union of limsup events we already know are null. Still only one fixed $t$ — the null set may depend on $t$.''',
    },
    (1, "g"): {
        "notation": r'''$t_j=\inf\{t:F(t)\ge j/m\}$ = $j/m$-quantile checkpoint of $F$. $H(t^-)=\lim_{s\uparrow t}H(s)$ = left limit (needed at jumps/atoms). $\sup_t$ = worst-case error over all real $t$. $\Delta$ = max absolute error of $\widehat F_n$ vs $F$ at the finite grid points (values and left limits).''',
        "in_words": r'''In words: you cannot check every $t$, so place finitely many checkpoints at equal probability steps $1/m$. Between checkpoints both CDFs can move by at most about $1/m$. So controlling the grid (plus the $1/m$ slack) controls the whole continuum. Left limits matter whenever $F$ jumps.''',
    },
    (1, "h"): {
        "notation": r'''Glivenko--Cantelli: $\sup_t|\widehat F_n(t)-F(t)|\xrightarrow{a.s.}0$. Union bound: $\mathbb{P}(\bigcup E_i)\le\sum\mathbb{P}(E_i)$. Choosing $m=n$ and a slowly vanishing $\varepsilon_n$ makes failure probabilities summable.''',
        "in_words": r'''In words: if the uniform error exceeds $1/m+\varepsilon$, some grid point must be off by more than $\varepsilon$. Bound each grid point by Hoeffding, multiply by how many grid points there are, then pick $m$ growing with $n$ and apply Borel--Cantelli. Pointwise a.s.\ convergence does not automatically become uniform — the grid + union bound is the upgrade.''',
    },
    # ─── Problem 2 ───────────────────────────────────────────────────────────
    (2, "a"): {
        "notation": r'''$X_1,\dots,X_N$ i.i.d.\ with mean $\mu$ and variance $\sigma^2$. $N=km$ with $k$ odd. Block $j$ has mean $Y_j$. Chebyshev: $\mathbb{P}(|Y-\mathbb{E}Y|\ge t)\le\mathrm{Var}(Y)/t^2$. Threshold $2\sigma/\sqrt{m}$ is two block-standard-deviations.''',
        "in_words": r'''In words: each block mean is unbiased for $\mu$ with variance $\sigma^2/m$. Being ``two standard deviations off'' has Chebyshev probability at most $1/4$, no matter what the underlying distribution is (only finite variance needed).''',
    },
    (2, "b"): {
        "notation": r'''$Z_j=\mathbf{1}\{|Y_j-\mu|\ge 2\sigma/\sqrt{m}\}$ = ``block $j$ is bad.'' Bernoulli means $Z_j\in\{0,1\}$. Independence of blocks follows because they use disjoint i.i.d.\ samples.''',
        "in_words": r'''In words: turn the geometric idea ``most blocks look OK'' into independent coin flips with success probability $\le 1/4$. Independence is the ingredient Hoeffding will need next.''',
    },
    (2, "c"): {
        "notation": r'''$\hat\mu=\mathrm{median}(Y_1,\dots,Y_k)$. Sorted values $Y_{(1)}\le\cdots\le Y_{(k)}$. For odd $k$, median is $Y_{(r)}$ with $r=(k+1)/2$. Implication: far median $\Rightarrow$ majority of blocks are themselves far.''',
        "in_words": r'''In words: the median can only sit far from $\mu$ if a majority of the block means sit far from $\mu$ on the same side. So ``median fails'' is implied by ``too many bad blocks.'' Odd $k$ keeps the median equal to one of the $Y_j$.''',
    },
    (2, "d"): {
        "notation": r'''Hoeffding for independent $[0,1]$ summands: $\mathbb{P}(\sum Z_j-\mathbb{E}\sum Z_j\ge t)\le e^{-2t^2/k}$. Here mean of $\sum Z_j$ is $\le k/4$ and threshold is $(k+1)/2$, so deviation $t\ge k/4$, giving $e^{-k/8}$.''',
        "in_words": r'''In words: majority-of-blocks-bad is a biased-coin majority vote. Because each block is bad with chance only $\le 1/4$, the chance that a majority are bad decays exponentially in the number of blocks $k$.''',
    },
    (2, "e"): {
        "notation": r'''$\delta$ = allowed failure probability. Choose smallest odd $k\ge 8\log(2/\delta)$, set $m=\lfloor N/k\rfloor$. Final high-probability bound $|\hat\mu-\mu|\le 10\sigma\sqrt{\log(2/\delta)/N}$. Rate $O\big(\sigma\sqrt{\log(1/\delta)/N}\big)$.''',
        "in_words": r'''In words: pick enough blocks so the exponential MoM tail is $\le\delta$, keep blocks long enough so each block mean is accurate, discard a few leftover samples. Compared with Chebyshev on the plain mean, $\sqrt{\log(1/\delta)}$ replaces a $1/\sqrt{\delta}$ blow-up — that is why MoM is used under only finite variance.''',
    },
    # ─── Problem 3 ───────────────────────────────────────────────────────────
    (3, "a"): {
        "notation": r'''Infinitely many fair coins. $X_{i,j}$ = toss $i$ of coin $j$. $\widehat p_n(j)=\frac1n\sum_{i=1}^n X_{i,j}$ = empirical heads rate of coin $j$. Simultaneous LLN: a.s., every $j$ has $\widehat p_n(j)\to 1/2$.''',
        "in_words": r'''In words: each single coin obeys the strong law. Countably many coins still OK: countable union of null failure sets is null. This is simultaneous pointwise convergence — not yet uniform over coins.''',
    },
    (3, "b"): {
        "notation": r'''``All-heads in the first $n$ rounds'' for one coin has probability $2^{-n}$. Among first $m$ coins: $\mathbb{P}(\text{none all-heads})=(1-2^{-n})^m\to 0$ as $m\to\infty$.''',
        "in_words": r'''In words: an exponentially rare streak still happens somewhere if you have infinitely many independent coins. Fix $n$, look at more and more coins, and the chance that none of them is all-heads vanishes.''',
    },
    (3, "c"): {
        "notation": r'''$\sup_{j\ge 1}|\widehat p_n(j)-1/2|$ = worst-coin deviation at sample size $n$. On the event of (b) some coin has $\widehat p_n=1$, so the supremum equals $1/2$. Pointwise $\neq$ uniform.''',
        "in_words": r'''In words: every fixed coin settles to $1/2$, but at each finite $n$ there is always some wild coin whose empirical rate is still $1$. The maximizing coin is allowed to depend on $n$ and runs off to infinity. Same moral as learning theory: pointwise concentration of $\widehat R_n(h)$ does not control a data-dependent $\hat h$.''',
    },
    # ─── Problem 4 ───────────────────────────────────────────────────────────
    (4, "a"): {
        "notation": r'''$G\sim G(n,p)$ Erd\H{o}s--R\'enyi. $\chi(G)$ = chromatic number (min colors for a proper coloring). $G-v$ = delete vertex $v$ and its edges. Lipschitz: changing edges at one vertex changes $\chi$ by at most $1$.''',
        "in_words": r'''In words: coloring without $v$ cannot need more colors than coloring with $v$. And you can always color $v$ with one brand-new color. So $\chi$ is extremely stable under local edits at a single vertex.''',
    },
    (4, "b"): {
        "notation": r'''Vertex exposure: $Z_i$ encodes all edges between vertex $i$ and $\{1,\dots,i-1\}$. Then $\chi(G)=g(Z_1,\dots,Z_n)$ with McDiarmid constants $c_i\le 1$.''',
        "in_words": r'''In words: reveal the graph vertex by vertex. Bundles $Z_i$ are independent because they use disjoint edge sets. Changing one bundle only edits edges at one vertex, so $\chi$ moves by at most $1$ by part (a).''',
    },
    (4, "c"): {
        "notation": r'''McDiarmid: $\mathbb{P}(|g-\mathbb{E}g|\ge t)\le 2\exp(-2t^2/\sum c_i^2)$. With $\sum c_i^2\le n$ get $2e^{-2t^2/n}$. The width does not depend on $p$; only $\mathbb{E}\chi$ does.''',
        "in_words": r'''In words: chromatic number concentrates in a $\sqrt{n}$-width window around its mean. Bounded differences come from combinatorics, not from the edge probability $p$.''',
    },
    # ─── Problem 5 ───────────────────────────────────────────────────────────
    (5, "a"): {
        "notation": r'''$X_1,\dots,X_n$ i.i.d.\ Uniform$[0,1]$. Index $i$ is a peak if $X_{i-1}<X_i>X_{i+1}$. $P_n=$ number of peaks. Linearity of expectation does not need independence of the indicators.''',
        "in_words": r'''In words: in a random triple of distinct numbers, the largest is equally likely in any of the three positions. Being a peak means the middle is largest — chance $1/3$. There are $n-2$ interior indices, so $\mathbb{E}P_n=(n-2)/3$.''',
    },
    (5, "b"): {
        "notation": r'''Peak indicator at site $j$ depends only on the window $(X_{j-1},X_j,X_{j+1})$. Changing $X_i$ can affect windows centered at $i-1,i,i+1$ — at most three. McDiarmid constant $c_i=3$.''',
        "in_words": r'''In words: peaks are a sliding window of width 3. One coordinate appears in at most three windows, so flipping one sample changes the peak count by at most 3.''',
    },
    (5, "c"): {
        "notation": r'''McDiarmid with $\sum c_i^2=9n$ and center $\mathbb{E}P_n=(n-2)/3$ gives $\mathbb{P}(|P_n-\mathbb{E}P_n|\ge t)\le 2\exp(-2t^2/(9n))$.''',
        "in_words": r'''In words: even though neighboring peak indicators are dependent, bounded differences still give a clean exponential concentration around the mean.''',
    },
    (5, "d"): {
        "notation": r'''Want $P_n/n\xrightarrow{a.s.}1/3$. Choose deviations $t_n=n^{2/3}$ so $t_n/n\to 0$ while the McDiarmid probabilities are summable; then apply Borel--Cantelli I.''',
        "in_words": r'''In words: means go to $1/3$, and noise $|P_n-\mathbb{E}P_n|/n$ goes to $0$ almost surely because the concentration tails are summable. Dependence among peaks would break a naive i.i.d.\ SLLN; McDiarmid + BC bypasses that.''',
    },
    # ─── Problem 6 ───────────────────────────────────────────────────────────
    (6, "a"): {
        "notation": r'''Each run is correct with probability $\ge 1/2+\gamma$. $X_i=$ correctness of run $i$. $S_N=\sum_i X_i$. $N$ odd so majority has no ties. Majority errs iff $S_N<N/2$.''',
        "in_words": r'''In words: majority vote fails exactly when fewer than half the independent runs are correct. The expected number of correct runs is at least $N/2+N\gamma$.''',
    },
    (6, "b"): {
        "notation": r'''One-sided Hoeffding: $\mathbb{P}(S_N-\mathbb{E}S_N\le -t)\le e^{-2t^2/N}$. Error needs a downward gap of size $t=N\gamma$, giving $e^{-2N\gamma^2}$.''',
        "in_words": r'''In words: to fool majority, the sum of correct runs must fall at least $N\gamma$ below its mean. Hoeffding says that large downward swing is exponentially unlikely in $N\gamma^2$.''',
    },
    (6, "c"): {
        "notation": r'''Invert $e^{-2N\gamma^2}\le\varepsilon$ to get $N\ge\frac1{2\gamma^2}\log\frac1\varepsilon$. Take the smallest odd integer at least that large.''',
        "in_words": r'''In words: exponential tails invert to a logarithmic number of repetitions. Amplification cost is $\Theta(\gamma^{-2}\log(1/\varepsilon))$.''',
    },
    (6, "d"): {
        "notation": r'''Independence is used when the moment generating function of the sum factors: $\mathbb{E}e^{\lambda(S_N-\mathbb{E}S_N)}=\prod_i\mathbb{E}e^{\lambda(X_i-\mathbb{E}X_i)}$. Pairwise independence only gives Chebyshev $O(1/N)$, not exponential decay.''',
        "in_words": r'''In words: if every run reuses the same randomness, majority of $N$ runs is just one run — error never improves. Fresh independent randomness is what makes repetition amplify. Pairwise independence is not enough for the exponential bound.''',
    },
    # ─── Problem 7 ───────────────────────────────────────────────────────────
    (7, "a"): {
        "notation": r'''Cut density $\widehat p_n(S)=e(S,S^c)/(|S|(n-|S|))$ = fraction of possible cross edges that are present. For fixed $S$, this is an average of $m=|S|(n-|S|)$ i.i.d.\ Bern$(p)$ bits. $\mathbb{E}\widehat p_n(S)=p$.''',
        "in_words": r'''In words: one deterministic balanced cut is easy — just Hoeffding on its cross edges. The cut must be fixed before seeing the graph; a data-dependent cut would break this step.''',
    },
    (7, "b"): {
        "notation": r'''$\mathcal{S}_n$ = balanced cuts ($n/3\le|S|\le 2n/3$). $|\mathcal{S}_n|\le 2^n$. For balanced $S$, $|S|(n-|S|)\ge 2n^2/9$. Uniform tail $\le 2^{n+1}e^{-4n^2\varepsilon^2/9}$.''',
        "in_words": r'''In words: union-bound over all balanced cuts. Combinatorial cost $2^n$ is only exponential in $n$, while each cut concentrates with exponent $\Omega(n^2\varepsilon^2)$. Balance is crucial: tiny cuts have too few edges and the $n^2$ disappears.''',
    },
    (7, "c"): {
        "notation": r'''Invert the uniform tail: set $2^{n+1}e^{-4n^2\varepsilon^2/9}\le\delta$ and solve for $\varepsilon^\star=\sqrt{9\big((n+1)\log 2+\log(1/\delta)\big)/(4n^2)}$. Then w.p.\ $\ge 1-\delta$ the supremum is $<\varepsilon^\star$.''',
        "in_words": r'''In words: same algebra as ``how many samples for confidence $\delta$.'' The rate looks like $1/\sqrt{n}$ times $\sqrt{\log}$ factors — all balanced empirical cut densities hug $p$.''',
    },
    (7, "d"): {
        "notation": r'''Nest all $G_n$ into one infinite ER graph so every $n$ lives on the same sample space. Choose $\varepsilon_n\to 0$ slowly (e.g.\ $n^{-1/4}$) so $\sum_n\mathbb{P}(\sup|\widehat p_n-p|\ge\varepsilon_n)<\infty$, then Borel--Cantelli I.''',
        "in_words": r'''In words: this is the cut-density analogue of Glivenko--Cantelli. Nesting matters: without a coupling, ``a.s.\ for each $n$'' lives on different spaces and cannot be intersected into one almost-sure statement for all $n$.''',
    },
}
