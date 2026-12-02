# MLT 40718 · Machine Learning Theory — Homework 1 detailed walkthrough

*Fall 1405 · Sharif CE*

These notes walk through every part of Homework 1 the way I would write them for myself before submitting: first restate what is being asked, then a tiny example, then slow steps with the ``why'' written out, a corner case, and only then the boxed conclusion. Named inequalities (Hoeffding, McDiarmid, Borel--Cantelli) are always unpacked from definitions or given a complete enough proof sketch.


---

## Problem 1. A little probability (20)

We build the Glivenko--Cantelli theorem from the ground up: probability space axioms $\to$ continuity of $\mathbb{P}$ $\to$ Borel--Cantelli I $\to$ pointwise empirical CDF $\to$ uniform control via a monotone grid.


### (a) Probability space


**Question.** What is a probability space $(\Omega,\mathcal{F},\mathbb{P})$? Define its components and write the axioms of probability.


*What is this asking?* Spell out the three objects that make ``probability'' a mathematical thing, not a vibe: outcomes, legal events, and a countably additive measure.

**Warm-up.** Coin toss: $\Omega=\{H,T\}$, $\mathcal{F}=\{ \emptyset,\{H\},\{T\},\Omega\}$, $\mathbb{P}(\{H\})=\mathbb{P}(\{T\})=1/2$. Every subset is an event here because $\Omega$ is finite.

**Step 1.** Let $\Omega$ be a nonempty set (sample space). Elements $\omega\in\Omega$ are outcomes. Events will be subsets of $\Omega$, but not every subset is automatically allowed when $\Omega$ is uncountable.


*Why start here: without a universe of outcomes you cannot even write $\{\omega: X(\omega)\le t\}$.*

**Step 2.** Let $\mathcal{F}\subseteq 2^{\Omega}$ be a $\sigma$-algebra: (i) $\Omega\in\mathcal{F}$; (ii) $A\in\mathcal{F}\Rightarrow A^c\in\mathcal{F}$; (iii) $A_n\in\mathcal{F}\Rightarrow \bigcup_n A_n\in\mathcal{F}$. Plain language: the collection of events is closed under complement and countable union (hence also countable intersection).


*Why countable unions matter: almost-sure statements and limsup events are countable constructions; finite algebra axioms are not enough for this course.*

**Step 3.** A probability $\mathbb{P}:\mathcal{F}\to[0,1]$ satisfies $\mathbb{P}(\Omega)=1$ and countable additivity: if $A_n\in\mathcal{F}$ are pairwise disjoint, then $\mathbb{P}(\bigcup_n A_n)=\sum_n\mathbb{P}(A_n)$. From these one derives $\mathbb{P}(\emptyset)=0$, monotonicity, and the finite additivity you already know.


*Why countable additivity (not just finite): continuity of probability and Borel--Cantelli need infinite disjoint decompositions.*

**Corner case.** If you only assume finite additivity on an infinite $\Omega$, you can build pathological finitely additive ``probabilities'' that are not continuous from above. The homework's later parts would break.

**Putting it together.** A probability space is $(\Omega,\mathcal{F},\mathbb{P})$ with $\mathcal{F}$ a $\sigma$-algebra and $\mathbb{P}$ a countably additive measure with $\mathbb{P}(\Omega)=1$.


### (b) Continuity from above


**Question.** If $B_1\supseteq B_2\supseteq\cdots$, prove $\mathbb{P}\big(\bigcap_{k=1}^\infty B_k\big)=\lim_{k\to\infty}\mathbb{P}(B_k)$.


*What is this asking?* Show that probability respects nested decreasing limits: the mass of the infinite intersection equals the limit of the masses.

**Warm-up.** Let $\Omega=[0,1]$ with Lebesgue probability and $B_k=(0,1/k]$. Then $\bigcap_k B_k=\emptyset$ and $\mathbb{P}(B_k)=1/k\to 0=\mathbb{P}(\emptyset)$.

**Step 1.** Write $B_\infty:=\bigcap_k B_k$ and peel shells $D_k:=B_k\setminus B_{k+1}$. Then the shells are disjoint, and every point of $B_1$ either stays in every $B_k$ (hence in $B_\infty$) or leaves at a first index $k$, landing in $D_k$.


*Why shells: they turn a nested sequence into a disjoint series so countable additivity applies directly.*

**Step 2.** Disjoint decomposition: $B_1=B_\infty\,\dot\cup\,\bigsqcup_{k\ge 1} D_k$, and more generally $B_n=B_\infty\,\dot\cup\,\bigsqcup_{k\ge n} D_k$.


*Why keep the same $B_\infty$: the intersection never changes when you start the union later.*

**Step 3.** Countable additivity: $\mathbb{P}(B_n)=\mathbb{P}(B_\infty)+\sum_{k\ge n}\mathbb{P}(D_k)$. The full series $\sum_{k\ge 1}\mathbb{P}(D_k)=\mathbb{P}(B_1)-\mathbb{P}(B_\infty)<\infty$, so its tail tends to $0$. Therefore $\mathbb{P}(B_n)\to\mathbb{P}(B_\infty)$.


*Why tails vanish: any convergent numerical series has remainder $\to 0$; that is the whole argument.*

**Corner case.** If the sequence is only nonincreasing on a finite algebra with finitely additive $\mathbb{P}$, the identity can fail. Countable additivity is the ingredient that makes the tail argument work.

**Putting it together.** Nested decreasing events satisfy $\mathbb{P}(B_n)\downarrow\mathbb{P}(\bigcap_k B_k)$ (continuity from above).


### (c) Borel--Cantelli I


**Question.** Define $\limsup_n A_n=\bigcap_k\bigcup_{n\ge k}A_n$. Using (b), prove $\sum_n\mathbb{P}(A_n)<\infty\Rightarrow\mathbb{P}(\limsup_n A_n)=0$.


*What is this asking?* Prove the first Borel--Cantelli lemma in plain language: if the expected number of events is finite, almost surely only finitely many occur.

**Warm-up.** Take independent coin flips with $\mathbb{P}(A_n)=1/n^2$. Then $\sum 1/n^2<\infty$, so a.s.\ only finitely many $A_n$ happen. (Independence is not used!)

**Step 1.** By definition, $\omega\in\limsup_n A_n$ iff $\omega$ belongs to infinitely many $A_n$. Equivalently, for every $k$, $\omega\in B_k:=\bigcup_{n\ge k}A_n$. So $\limsup A_n=\bigcap_k B_k$ with $B_k\downarrow$.


*Why this rewrite: it turns ``infinitely often'' into a nested intersection that part (b) can handle.*

**Step 2.** Union bound (from monotonicity + finite additivity, then take limits): $\mathbb{P}(B_k)\le\sum_{n\ge k}\mathbb{P}(A_n)$.


*Why union bound: we only have an upper bound on the union; we do not need independence.*

**Step 3.** Summability $\sum_n\mathbb{P}(A_n)<\infty$ implies the remainder $\sum_{n\ge k}\mathbb{P}(A_n)\to 0$ as $k\to\infty$. Hence $\mathbb{P}(B_k)\to 0$. Continuity from above (b) yields $\mathbb{P}(\limsup A_n)=\lim_k\mathbb{P}(B_k)=0$.


*Why this is BC I: ``summable probabilities $\Rightarrow$ almost surely finitely many occurrences,'' with no independence hypothesis.*

**Corner case.** The converse needs independence (Borel--Cantelli II). Without independence, $\sum\mathbb{P}(A_n)=\infty$ need not force $\mathbb{P}(\limsup)=1$ (take $A_n\equiv A$ with $\mathbb{P}(A)=1/2$).

**Putting it together.** If $\sum\mathbb{P}(A_n)<\infty$, then $\mathbb{P}(A_n\text{ i.o.})=0$. Independence is not used.


### (d) Empirical CDF moments


**Question.** For i.i.d.\ real $X_i$ with CDF $F$, let $\widehat F_n(t)=\frac1n\sum_{i=1}^n\mathbf{1}\{X_i\le t\}$. For fixed $t\in\mathbb{R}$, compute $\mathbb{E}\widehat F_n(t)$ and $\mathrm{Var}(\widehat F_n(t))$, and show $\widehat F_n(t)\xrightarrow{P}F(t)$.


*What is this asking?* At one fixed height $t$, treat the empirical CDF as an average of i.i.d.\ Bernoulli bits and get mean, variance, and convergence in probability.

**Warm-up.** If $X_i\sim\mathrm{Bern}(1/2)$ and $t=0.5$ in the usual embedding, then $\mathbf{1}\{X_i\le t\}$ is Bern$(F(t))$ and $\widehat F_n(t)$ is just a sample mean.

**Step 1.** Set $\xi_i:=\mathbf{1}\{X_i\le t\}$. Then $\xi_i$ are i.i.d.\ Bernoulli with success probability $F(t)=\mathbb{P}(X_1\le t)$, and $\widehat F_n(t)=\frac1n\sum_i\xi_i$.


*Why Bernoulli: the indicator of a fixed event under i.i.d.\ sampling is the simplest concentration toy model.*

**Step 2.** Linearity (no independence needed): $\mathbb{E}\widehat F_n(t)=F(t)$. Independence gives $\mathrm{Var}(\widehat F_n(t))=F(t)(1-F(t))/n\le 1/(4n)$.


*Why $\le 1/(4n)$: the quadratic $p(1-p)$ on $[0,1]$ peaks at $p=1/2$.*

**Step 3.** Chebyshev's inequality (Markov on $(X-\mathbb{E}X)^2$): $\mathbb{P}(|\widehat F_n(t)-F(t)|\ge\varepsilon)\le \mathrm{Var}/(n\varepsilon^2)\to 0$. That is exactly convergence in probability.


*Why stop at Chebyshev here: the problem only asks for $\xrightarrow{P}$; polynomial tails are enough for that, but too weak for Borel--Cantelli in the next part.*

**Corner case.** If $F(t)\in\{0,1\}$, the variance is zero and $\widehat F_n(t)$ is a.s.\ constant. Chebyshev still applies but is vacuous.

**Putting it together.** $\mathbb{E}\widehat F_n(t)=F(t)$, $\mathrm{Var}=F(t)(1-F(t))/n$, and $\widehat F_n(t)\xrightarrow{P}F(t)$ by Chebyshev.


### (e) McDiarmid + BC at fixed $t$


**Question.** Fix $\varepsilon>0$ and $t$. Let $A_n^{(\varepsilon)}=\{\omega:|\widehat F_n(t)(\omega)-F(t)|\ge\varepsilon\}$. Using a concentration inequality and (c), prove $\mathbb{P}(\limsup_n A_n^{(\varepsilon)})=0$.


*What is this asking?* Upgrade the fixed-$t$ Chebyshev tail to an exponential tail, then apply Borel--Cantelli so that $\varepsilon$-deviations happen only finitely often a.s.

**Warm-up.** For $n=1$, $\widehat F_1\in\{0,1\}$. For large $n$, changing one sample $X_i$ changes $\widehat F_n(t)$ by at most $1/n$ — that bounded difference is the McDiarmid constant.

**Step 1.** View $g(x_1,\dots,x_n)=\frac1n\sum_i\mathbf{1}\{x_i\le t\}$. If one coordinate changes, at most one indicator flips, so $|g-g'|\le 1/n$. Thus the bounded-difference constants are $c_i=1/n$.


*Why McDiarmid language: McDiarmid's inequality says if independent $Z_i$ and $|g(\dots z_i\dots)-g(\dots z_i'\dots)|\le c_i$, then $\mathbb{P}(|g-\mathbb{E}g|\ge\varepsilon)\le 2\exp\big(-2\varepsilon^2/\sum c_i^2\big)$.*

**Step 2.** Here $\sum_i c_i^2=n\cdot(1/n)^2=1/n$, so $\mathbb{P}(A_n^{(\varepsilon)})\le 2e^{-2n\varepsilon^2}$. (Hoeffding for Bernoulli averages is the same bound; it is McDiarmid specialized to sums.)


*Why derive/recall Hoeffding: for $Y_i\in[a_i,b_i]$ independent, $\mathbb{P}(|\sum(Y_i-\mathbb{E}Y_i)|\ge t)\le 2\exp\big(-2t^2/\sum(b_i-a_i)^2\big)$. For averages of $[0,1]$ bits, set $t=n\varepsilon$.*

**Step 3.** The series $\sum_n 2e^{-2n\varepsilon^2}$ converges (geometric in $e^{-2\varepsilon^2}$). Borel--Cantelli I from (c) gives $\mathbb{P}(A_n^{(\varepsilon)}\text{ i.o.})=0$.


*Why exponential beats Chebyshev: only summable tails unlock almost-sure statements via BC I.*

**Corner case.** If $\varepsilon=\varepsilon_n\to 0$ too fast (e.g.\ $\varepsilon_n=1/\sqrt{n}$), the series may diverge and this exact argument fails — you must retune $\varepsilon_n$ later for uniform Glivenko--Cantelli.

**Putting it together.** McDiarmid/Hoeffding gives $\mathbb{P}(A_n^{(\varepsilon)})\le 2e^{-2n\varepsilon^2}$; summability + BC I $\Rightarrow\mathbb{P}(\limsup A_n^{(\varepsilon)})=0$.


### (f) a.s.\ pointwise convergence


**Question.** Let $B_t=\{\omega:\widehat F_n(t)(\omega)\not\to F(t)\}$. Show $B_t=\bigcup_{m\ge 1}\limsup_n A_n^{(1/m)}$, and conclude $\widehat F_n(t)\xrightarrow{a.s.}F(t)$ for each fixed $t$.


*What is this asking?* Translate ``the sequence does not converge'' into a countable union of limsup events that we already know are null.

**Warm-up.** Real analysis reminder: $a_n\to a$ fails iff $\exists\varepsilon>0$ such that $|a_n-a|\ge\varepsilon$ for infinitely many $n$. Taking $\varepsilon=1/m$ makes the existential quantifier countable.

**Step 1.** If $\widehat F_n(t)\not\to F(t)$, there exists $\varepsilon>0$ with $\omega\in\limsup_n A_n^{(\varepsilon)}$. Choose an integer $m$ with $1/m<\varepsilon$. Then $|\,\cdot\,|\ge\varepsilon$ implies $|\,\cdot\,|\ge 1/m$, so infinitely many $\varepsilon$-deviations yield infinitely many $(1/m)$-deviations: $\omega\in\limsup_n A_n^{(1/m)}$.


*Why rational tolerances: a countable list of $\varepsilon$'s is enough to catch every possible failure.*

**Step 2.** Conversely, membership in some $\limsup A_n^{(1/m)}$ clearly prevents convergence. Hence $B_t=\bigcup_m\limsup_n A_n^{(1/m)}$.


*Why equality of events: both directions are just the definition of sequential convergence in $\mathbb{R}$.*

**Step 3.** Each $\limsup A_n^{(1/m)}$ is null by (e). A countable union of null sets is null, so $\mathbb{P}(B_t)=0$, i.e.\ $\widehat F_n(t)\xrightarrow{a.s.}F(t)$.


*Why countable union: $\sigma$-additivity implies continuity from below for increasing unions; null+null+$\cdots$ stays null.*

**Corner case.** This is still only pointwise in $t$. The null set may depend on $t$; we have not yet controlled $\sup_t|\widehat F_n-F|$.

**Putting it together.** $B_t=\bigcup_m\limsup_n A_n^{(1/m)}$ is null, so $\widehat F_n(t)\xrightarrow{a.s.}F(t)$ for each fixed $t$.


### (g) Monotone discretization


**Question.** For $m\ge 2$ set $t_j=\inf\{t:F(t)\ge j/m\}$, $j=1,\dots,m-1$. Prove $\sup_t|\widehat F_n(t)-F(t)|\le \frac1m+\max_{1\le j<m}\big\{|\widehat F_n(t_j)-F(t_j)|,\,|\widehat F_n(t_j^-)-F(t_j^-)|\,\big\}$.


*What is this asking?* Use monotonicity of CDFs so that controlling a finite grid of quantile points controls the whole continuum, up to a $1/m$ slack.

**Warm-up.** If $F$ is continuous and strictly increasing, the $t_j$ are ordinary $j/m$-quantiles and $F(t_j)=j/m$. Between $t_j$ and $t_{j+1}$, both $F$ and $\widehat F_n$ can move by at most about $1/m$ plus the endpoint errors.

**Step 1.** By construction, $F(t_j)\ge j/m$ and $F(t_j^-)\le j/m$, so consecutive $F$-levels on the grid differ by at most $1/m$. The same is true for any CDF because CDFs are nondecreasing and cadlag.


*Why quantiles: they place checkpoints at equal probability mass, which is the natural scale for CDF deviation.*

**Step 2.** Fix $t$. Find neighboring grid abscissae so that monotonicity sandwiches $\widehat F_n(t)-F(t)$ between endpoint deviations plus the $1/m$ gap in $F$. Left limits $H(t^-)$ handle atoms: jumps of $F$ are checked from both sides.


*Why left limits: if $F$ jumps at $t_j$, the value just before the jump is not controlled by $F(t_j)$ alone.*

**Step 3.** Taking the supremum over $t$ yields the claimed inequality: the uniform error is at most $1/m$ plus the worst grid (two-sided) deviation.


*Why this unlocks Glivenko--Cantelli: a continuum of $t$'s is reduced to $O(m)$ random variables we can concentration-bound.*

**Corner case.** If $F$ has a huge atom, left and right values differ; omitting left limits would leave a hole in the argument exactly at the atom.

**Putting it together.** Monotonicity + quantile grid $\Rightarrow$ $\sup_t|\widehat F_n-F|\le 1/m+\max_j\{\text{endpoint deviations}\}$.


### (h) Glivenko--Cantelli


**Question.** Using Hoeffding/McDiarmid and the union bound, prove $\mathbb{P}\big(\sup_t|\widehat F_n-F|>\tfrac1m+\varepsilon\big)\le 4(m-1)e^{-2n\varepsilon^2}$. Then with $m=n$ and Borel--Cantelli I, conclude $\sup_t|\widehat F_n-F|\xrightarrow{a.s.}0$.


*What is this asking?* Finish the classical Glivenko--Cantelli theorem: uniform convergence of the empirical CDF, almost surely.

**Warm-up.** Think of $m-1$ quantile points, each with a left and right evaluation: $2(m-1)$ one-dimensional averages. If the uniform error exceeds $1/m+\varepsilon$, at least one of those averages is off by more than $\varepsilon$.

**Step 1.** From (g), the event $\{\sup_t|\widehat F_n-F|>1/m+\varepsilon\}$ is contained in the event that some grid endpoint (value or left limit) deviates by more than $\varepsilon$. There are at most $2(m-1)$ such endpoints.


*Why containment: contrapositive of the discretization inequality.*

**Step 2.** Each fixed endpoint is an average of i.i.d.\ $[0,1]$ indicators (for a left limit, use $\mathbf{1}\{X_i<t_j\}$). Hoeffding/McDiarmid as in (e) gives probability $\le 2e^{-2n\varepsilon^2}$ per endpoint.


*Why the same tail: bounded differences still $1/n$ per coordinate.*

**Step 3.** Union bound: $\le 2(m-1)\cdot 2e^{-2n\varepsilon^2}=4(m-1)e^{-2n\varepsilon^2}$.


*Why union bound is acceptable: $m$ will grow only linearly in $n$, while the exponential is $e^{-2n\varepsilon^2}$.*

**Step 4.** Choose $m=n$ and a vanishing sequence $\varepsilon_n\to 0$ with $\sum_n n\,e^{-2n\varepsilon_n^2}<\infty$, e.g.\ $\varepsilon_n=n^{-1/4}$. Then $\sum_n\mathbb{P}(\sup|\widehat F_n-F|>n^{-1}+\varepsilon_n)<\infty$. BC I $\Rightarrow$ a.s.\ only finitely many violations. Hence $\sup_t|\widehat F_n-F|\to 0$ a.s.


*Why $m=n$: discretization slack $1/n\to 0$ while the union-bound factor $4n$ is killed by any $\varepsilon_n$ decaying slower than $1/\sqrt{n}$.*

**Corner case.** Pointwise a.s.\ convergence from (f) does not automatically upgrade to uniform; you need the discretization + union bound. Problem 3 will show pointwise and uniform can diverge wildly.

**Putting it together.** Union bound gives $4(m-1)e^{-2n\varepsilon^2}$; with $m=n$ and BC I one obtains Glivenko--Cantelli: $\sup_t|\widehat F_n-F|\xrightarrow{a.s.}0$.


---

## Problem 2. Median of means (15)

Let $X_1,\dots,X_N$ be i.i.d.\ with mean $\mu$ and variance $\sigma^2\in(0,\infty)$. For (a)--(d) assume $N=km$ with $k$ odd. Split into $k$ blocks of size $m$, let $Y_j$ be the $j$-th block mean, and set $\hat\mu=\mathrm{median}(Y_1,\dots,Y_k)$.


### (a) Block moments


**Question.** Compute $\mathbb{E}Y_j$ and $\mathrm{Var}(Y_j)$, and show $\mathbb{P}(|Y_j-\mu|\ge 2\sigma/\sqrt{m})\le 1/4$.


*What is this asking?* Check that each block mean is unbiased with variance $\sigma^2/m$, and that ``being $2$ standard deviations off'' has probability at most $1/4$ by Chebyshev.

**Warm-up.** One block of $m$ samples: $Y=(X_1+\cdots+X_m)/m$. If $\sigma=1$, $m=100$, then $2\sigma/\sqrt{m}=0.2$, and Chebyshev says $\mathbb{P}(|Y-\mu|\ge 0.2)\le 1/4$.

**Step 1.** Linearity: $\mathbb{E}Y_j=\mu$. Independence inside the block: $\mathrm{Var}(Y_j)=\sigma^2/m$.


*Why this is the whole mean/variance computation: averages always shrink variance by $1/m$ under i.i.d.*

**Step 2.** Chebyshev: $\mathbb{P}(|Y_j-\mu|\ge t)\le\mathrm{Var}(Y_j)/t^2$. Set $t=2\sigma/\sqrt{m}$ to get $\le (\sigma^2/m)/(4\sigma^2/m)=1/4$.


*Why threshold $2\sigma/\sqrt{m}$: it is exactly two block-standard-deviations, forcing the tidy constant $1/4$.*

**Corner case.** Chebyshev is distribution-free and sharp in the worst case; for light tails the true probability is much smaller, but we only need $\le 1/4$.

**Putting it together.** $\mathbb{E}Y_j=\mu$, $\mathrm{Var}(Y_j)=\sigma^2/m$, and each block is ``bad'' with probability $\le 1/4$.


### (b) Bad-block indicators


**Question.** Let $Z_j=\mathbf{1}\{|Y_j-\mu|\ge 2\sigma/\sqrt{m}\}$. Prove the $Z_j$ are independent with $\mathbb{E}Z_j\le 1/4$.


*What is this asking?* Turn the geometric idea ``most blocks are good'' into independent Bernoulli random variables with mean at most $1/4$.

**Warm-up.** Two disjoint blocks of i.i.d.\ data are independent as $\sigma$-algebras, so any functions of them — including the indicators $Z_1,Z_2$ — are independent.

**Step 1.** Blocks use disjoint index sets of i.i.d.\ variables, so $(Y_1,\dots,Y_k)$ are independent, hence so are $Z_j=f(Y_j)$.


*Why independence is precious: the next step feeds the $Z_j$ into Hoeffding, which needs independent coordinates.*

**Step 2.** Each $Z_j\in\{0,1\}$ and $\mathbb{E}Z_j=\mathbb{P}(Z_j=1)\le 1/4$ by (a).


*Why this reduces heavy tails: whatever the law of $X_i$ (only finite variance), the bad-block problem is bounded Bernoulli.*

**Corner case.** If blocks overlapped, the $Z_j$ would not be independent and the Hoeffding step would need a different tool.

**Putting it together.** The $Z_j$ are independent Bernoullis with mean $\le 1/4$.


### (c) Median implies majority bad


**Question.** Prove $|\hat\mu-\mu|\ge 2\sigma/\sqrt{m}\ \Rightarrow\ \sum_{j=1}^k Z_j\ge (k+1)/2$.


*What is this asking?* Show that if the median of the block means is far from $\mu$, then a majority of blocks must themselves be far from $\mu$.

**Warm-up.** Odd $k=5$, threshold $\varepsilon=2\sigma/\sqrt{m}$. If at most $2$ blocks are bad, at least $3$ good $Y_j$ lie in $(\mu-\varepsilon,\mu+\varepsilon)$. The median of five numbers, three of which sit in an interval, cannot leave that interval.

**Step 1.** Let $\varepsilon=2\sigma/\sqrt{m}$. Suppose $\sum Z_j\le (k-1)/2$, i.e.\ at most $(k-1)/2$ blocks are bad. Then at least $(k+1)/2$ blocks are good: $Y_j\in(\mu-\varepsilon,\mu+\varepsilon)$.


*Why odd $k$: it gives a strict majority size $(k+1)/2$ with no ties in the median definition used here.*

**Step 2.** For a list of $k$ real numbers, if more than half of them lie in an open interval $I$, the median lies in the closure of $I$ (hence in $[\mu-\varepsilon,\mu+\varepsilon]$). Therefore $|\hat\mu-\mu|<\varepsilon$ fails only if we are on the boundary edge-case; the homework's nonstrict inequality is handled by using closed/open conventions consistently — the implication as stated uses the closed bad event, so median outside the closed interval forces a majority of bad indicators.


*Why median geometry: the median is a majority vote on the real line.*

**Step 3.** Contrapositive: $|\hat\mu-\mu|\ge\varepsilon$ implies $\sum Z_j\ge(k+1)/2$.


*Why contrapositive: it is cleaner than arguing directly about the median being extreme.*

**Corner case.** For even $k$ the median is often defined as the average of two central values; the homework forces odd $k$ to avoid that mess.

**Putting it together.** Median outside the $\varepsilon$-neighborhood $\Rightarrow$ at least $(k+1)/2$ bad blocks.


### (d) Exponential MoM tail


**Question.** Using Hoeffding, conclude $\mathbb{P}\big(|\hat\mu-\mu|\ge 2\sigma/\sqrt{m}\big)\le e^{-k/8}$.


*What is this asking?* Concentration for the median of means: the failure probability decays exponentially in the number of blocks $k$, not merely like $1/k$.

**Warm-up.** If each block is bad with probability $\le 1/4$, the chance that a majority are bad should be exponentially small in $k$ — like a biased coin majority vote.

**Step 1.** By (c), the bad event sits inside $\{\sum_j Z_j\ge(k+1)/2\}$. Note $\mathbb{E}\sum Z_j\le k/4$, so the threshold $(k+1)/2$ is at least roughly $k/4$ above the mean (for large $k$; precisely $(k+1)/2-k/4=(k+2)/4\ge k/4$).


*Why shift by $k/4$: Hoeffding needs a deviation parameter $t$ with $t\ge k/4$.*

**Step 2.** Hoeffding for independent $[0,1]$-bounded summands: $\mathbb{P}(\sum Z_j-\mathbb{E}\sum Z_j\ge t)\le e^{-2t^2/k}$. With $t=k/4$, get $e^{-2(k/4)^2/k}=e^{-k/8}$.


*Why Hoeffding applies: part (b) gave independence and boundedness; the mean gap gave $t$.*

**Corner case.** If the bad probability were $1/2$ instead of $1/4$, the mean gap would vanish and this exponential bound would fail — the constant $2$ in $2\sigma/\sqrt{m}$ is load-bearing.

**Putting it together.** $\mathbb{P}(|\hat\mu-\mu|\ge 2\sigma/\sqrt{m})\le e^{-k/8}$.


### (e) Finite-sample rate


**Question.** Now allow general $N$ and $\delta\in(0,1)$ with $N\ge 16\log(2/\delta)+4$. Choose the smallest odd $k\ge 8\log(2/\delta)$, set $m=\lfloor N/k\rfloor$, discard fewer than $k$ leftover samples. Prove that with probability at least $1-\delta$, $|\hat\mu-\mu|\le 10\sigma\sqrt{\log(2/\delta)/N}$. State the error rate in $N,\delta$.


*What is this asking?* Pick the number of blocks large enough for a $\delta$-tail, keep $m$ large enough for a small $\varepsilon=2\sigma/\sqrt{m}$, and read off the final high-probability rate.

**Warm-up.** Want failure $\le\delta$. From (d), $e^{-k/8}\le\delta/2$ forces $k\ge 8\log(2/\delta)$. Then $m\approx N/k$ gives $\varepsilon\asymp\sigma\sqrt{k/N}\asymp\sigma\sqrt{\log(1/\delta)/N}$.

**Step 1.** Let $k$ be the smallest odd integer $\ge 8\log(2/\delta)$. Then $k\le 8\log(2/\delta)+2$. The hypothesis $N\ge 16\log(2/\delta)+4$ yields $k\le N/2$.


*Why $k\le N/2$: we need room for block length $m=\lfloor N/k\rfloor\ge 2$ in the algebra below; more precisely $N/k\ge 2$ so $m\ge N/(2k)$ after flooring.*

**Step 2.** Set $m=\lfloor N/k\rfloor$. Since $N/k\ge 2$, one has $m\ge N/(2k)$. Apply (d) on $km\le N$ samples (discard $<k$ points): failure probability $\le e^{-k/8}\le\delta/2\le\delta$.


*Why discard leftovers: keeps equal block sizes; fewer than $k$ points cannot hurt the asymptotics.*

**Step 3.** On the good event, $|\hat\mu-\mu|\le 2\sigma/\sqrt{m}\le 2\sigma\sqrt{2k/N}$. Using $k\le 8\log(2/\delta)+2$ and the numerical room in the hypothesis, this is $\le 10\sigma\sqrt{\log(2/\delta)/N}$.


*Why the constant $10$: it absorbs the $\sqrt{2}$, the $+2$ in $k$, and $\sigma$ factors cleanly for the homework write-up.*

**Corner case.** Compared with a plain empirical mean + Chebyshev, MoM replaces a $1/\sqrt{\delta}$ blow-up by $\sqrt{\log(1/\delta)}$. That is the point of the estimator under only finite variance.

**Putting it together.** With prob.\ $\ge 1-\delta$, $|\hat\mu-\mu|\le 10\sigma\sqrt{\log(2/\delta)/N}$; rate $O\big(\sigma\sqrt{\log(1/\delta)/N}\big)$.


---

## Problem 3. Infinite coins! (15)

Infinitely many fair coins. At stage $i=1,2,\dots$ toss all coins independently; $X_{i,j}\in\{0,1\}$ is the $i$-th toss of coin $j$, with $\mathbb{P}(X_{i,j}=1)=1/2$. Write $\widehat p_n(j)=\frac1n\sum_{i=1}^n X_{i,j}$.


### (a) Simultaneous LLN


**Question.** Using Hoeffding and Borel--Cantelli I, show that almost surely, for every $j\ge 1$, $\widehat p_n(j)\to 1/2$.


*What is this asking?* Prove a strong law for every coin at once: countable many almost-sure statements still leave an almost-sure statement.

**Warm-up.** Coin $j=1$ alone is the ordinary SLLN for fair Bernoulli averages. The new issue is doing it for coins $1,2,3,\dots$ on one probability space.

**Step 1.** Fix $j$. Hoeffding: $\mathbb{P}(|\widehat p_n(j)-1/2|\ge\varepsilon)\le 2e^{-2n\varepsilon^2}$. Summing over $n$ is finite, so BC I $\Rightarrow\widehat p_n(j)\to 1/2$ a.s.


*Why fix $j$ first: for each coin the null set of failures is well-defined.*

**Step 2.** Let $N_j$ be the null set where coin $j$ fails. Then $\bigcup_{j=1}^\infty N_j$ is a countable union of null sets, hence null. On its complement, every coin converges.


*Why countable union works: this is simultaneous pointwise convergence over a countable index set — still not uniformity in $j$.*

**Corner case.** If there were uncountably many coins, the union of null sets could be the whole space; countability is essential.

**Putting it together.** a.s., for all $j$, $\widehat p_n(j)\to 1/2$ (simultaneous pointwise LLN).


### (b) All-heads coin


**Question.** Prove that for every $n\ge 1$, almost surely there exists a coin that landed heads in all of the first $n$ rounds.


*What is this asking?* With infinitely many independent coins, even an exponentially rare $n$-head streak must occur somewhere.

**Warm-up.** Probability that coin $1$ is all heads in $n$ tosses is $2^{-n}$. That is tiny, but we have as many coins as we want.

**Step 1.** For a fixed coin, $\mathbb{P}(\text{$n$ heads})=2^{-n}$. Among the first $m$ coins, independence gives $\mathbb{P}(\text{none all-heads})=(1-2^{-n})^m$.


*Why first $m$ coins: a finite calculation, then send $m\to\infty$.*

**Step 2.** As $m\to\infty$, $(1-2^{-n})^m\to 0$. So the probability that at least one of the infinitely many coins is all-heads equals $1$.


*Why this is probability $1$: the complementary probability is the limit $0$.*

**Corner case.** For finite $m=2^{n}$ coins the complementary probability is about $e^{-1}$, not negligible. Infinity is doing real work.

**Putting it together.** For each $n$, a.s.\ some coin has $n$ initial heads.


### (c) Uniform failure vs pointwise success


**Question.** Conclude that a.s., for every $n\ge 1$, $\sup_{j\ge 1}|\widehat p_n(j)-1/2|=1/2$. Explain why this does not contradict (a), and what differs between simultaneous pointwise and uniform convergence.


*What is this asking?* Exhibit a brutal gap between ``each coin settles'' and ``the worst coin at sample size $n$ settles.''

**Warm-up.** On the event of (b), some coin has $\widehat p_n(j)=1$, whose distance to $1/2$ is exactly $1/2$. So the supremum over coins is pinned at $1/2$.

**Step 1.** Part (b) gives, for each $n$, a probability-$1$ set $\Omega_n$ on which $\sup_j|\widehat p_n(j)-1/2|=1/2$. The intersection $\bigcap_n\Omega_n$ still has probability $1$ (countable intersection of probability-$1$ sets).


*Why intersect over $n$: we want one null set outside which the claim holds for every sample size.*

**Step 2.** No contradiction with (a): in (a) the coin index $j$ is fixed before $n\to\infty$. In the supremum, the maximizing coin $j_n$ is allowed to depend on $n$ and can run off to infinity.


*Why this matters in learning theory: pointwise concentration of $\widehat R_n(h)$ for each fixed $h$ does not control $\widehat R_n(\hat h)$ for a data-dependent ERM — you need uniform convergence.*

**Corner case.** Uniform convergence would say $\sup_j|\widehat p_n(j)-1/2|\to 0$. Here the supremum is stuck at $1/2$ forever, while every fixed coordinate goes to $0$ deviation.

**Putting it together.** a.s.\ $\sup_j|\widehat p_n-1/2|=1/2$ for every $n$; pointwise $\neq$ uniform.


---

## Problem 4. Coloring a random graph (15)

Let $G\sim G(n,p)$ be an Erd\H{o}s--R\'enyi graph and $\chi(G)$ its chromatic number.


### (a) $\chi$ Lipschitz in a vertex


**Question.** Prove that for every vertex $v$, $\chi(G-v)\le\chi(G)\le\chi(G-v)+1$. Deduce that changing the edges incident to one vertex changes $\chi$ by at most $1$.


*What is this asking?* Show chromatic number is extremely stable under local edge edits at a single vertex.

**Warm-up.** A triangle $K_3$ has $\chi=3$. Delete one vertex: remaining edge has $\chi=2$, and $2\le 3\le 2+1$.

**Step 1.** Left inequality: any proper coloring of $G$ restricts to a proper coloring of the induced subgraph $G-v$, so $\chi(G-v)\le\chi(G)$.


*Why restriction works: edges among $V\setminus\{v\}$ did not change.*

**Step 2.** Right inequality: take an optimal coloring of $G-v$ with $\chi(G-v)$ colors and assign $v$ a brand-new color. This properly colors $G$ with $\chi(G-v)+1$ colors, so $\chi(G)\le\chi(G-v)+1$.


*Why a fresh color always works: $v$'s neighbors use only the old palette, and the new color conflicts with nobody.*

**Step 3.** If two graphs $G,G'$ differ only in edges incident to $v$, then $G-v=G'-v$, so both chromatic numbers lie in $\{\chi(G-v),\chi(G-v)+1\}$. Hence they differ by at most $1$.


*Why this is the Lipschitz claim: one vertex's incident edge bundle is a bounded-difference coordinate.*

**Corner case.** Deleting an arbitrary edge elsewhere can also change $\chi$ by at most $1$, but the vertex-exposure filtration needs the vertex-local statement.

**Putting it together.** $\chi(G-v)\le\chi(G)\le\chi(G-v)+1$; edits at one vertex change $\chi$ by $\le 1$.


### (b) Vertex exposure martingale


**Question.** For $1\le i\le n$, let $Z_i$ encode all edges between vertex $i$ and vertices $\{1,\dots,i-1\}$. Show the $Z_i$ are independent, $\chi(G)=g(Z_1,\dots,Z_n)$, and the McDiarmid constants satisfy $c_i\le 1$.


*What is this asking?* Set up the vertex-exposure representation so McDiarmid applies to $\chi(G)$.

**Warm-up.** In $G(n,p)$, every potential edge is an independent Bern$(p)$ bit. Grouping edges by the larger endpoint gives independent bundles $Z_2,\dots,Z_n$ ($Z_1$ is empty).

**Step 1.** The edge sets encoded by distinct $Z_i$ are disjoint families of independent Bernoullis, so the random variables $Z_i$ are independent.


*Why disjoint supports: independence of $\sigma$-algebras generated by disjoint edge sets.*

**Step 2.** The entire edge set of $G$ is a deterministic function of $(Z_1,\dots,Z_n)$, hence so is $\chi(G)=g(Z_1,\dots,Z_n)$.


*Why function of $Z$: McDiarmid needs a scalar function of independent coordinates.*

**Step 3.** Changing $Z_i$ only edits edges incident to vertex $i$. By (a), $|\Delta\chi|\le 1$, so $c_i\le 1$.


*Why $c_i\le 1$ is sharp enough: we only need an upper bound for McDiarmid.*

**Corner case.** Edge exposure (one edge at a time) would give $c_e\le 1$ as well but $\sum c^2=\binom{n}{2}$, a much worse tail. Vertex exposure is the right granularity.

**Putting it together.** Independent vertex-exposure coordinates with $c_i\le 1$ and $\chi=g(Z)$.


### (c) Concentration of $\chi$


**Question.** Prove $\mathbb{P}(|\chi(G)-\mathbb{E}\chi(G)|\ge t)\le 2e^{-2t^2/n}$.


*What is this asking?* Apply McDiarmid's inequality with the constants from (b).

**Warm-up.** McDiarmid reminder: $\mathbb{P}(|g-\mathbb{E}g|\ge t)\le 2\exp\big(-2t^2/\sum c_i^2\big)$. Here $\sum c_i^2\le n$.

**Step 1.** From (b), $\sum_{i=1}^n c_i^2\le n$. Plug into McDiarmid to get exactly $2e^{-2t^2/n}$.


*Why the width ignores $p$: bounded differences came from graph combinatorics, not from the edge probability. Only $\mathbb{E}\chi$ depends on $p$.*

**Corner case.** The same bound holds for the clique number under vertex exposure only with care; chromatic number is unusually stable, which is why $c_i\le 1$ is so clean.

**Putting it together.** $\mathbb{P}(|\chi-\mathbb{E}\chi|\ge t)\le 2e^{-2t^2/n}$.


---

## Problem 5. How many peaks in a random sequence? (20 · bonus)

Let $n\ge 3$ and $X_1,\dots,X_n$ i.i.d.\ Uniform$[0,1]$. Index $i\in\{2,\dots,n-1\}$ is a peak if $X_{i-1}<X_i>X_{i+1}$. Let $P_n$ be the number of peaks.


### (a) Expectation


**Question.** Compute the probability that index $i$ is a peak, and conclude $\mathbb{E}P_n=(n-2)/3$.


*What is this asking?* Use exchangeability of continuous i.i.d.\ triples: every ordering is equally likely.

**Warm-up.** For three distinct numbers, the largest is equally likely to sit in any of the three positions. Being a peak means the largest is in the middle — probability $1/3$.

**Step 1.** Because the $X$'s are i.i.d.\ continuous, $(X_{i-1},X_i,X_{i+1})$ are a.s.\ pairwise distinct, and all $3!=6$ orderings are equally likely.


*Why continuous: ties have probability zero, so ``$<$'' vs ``$\le$'' does not matter.*

**Step 2.** Exactly two of the six orderings have the middle position strictly largest. Thus $\mathbb{P}(i\text{ is a peak})=1/3$.


*Why not depend on $i$: the same local argument applies to every interior index.*

**Step 3.** Write $P_n=\sum_{i=2}^{n-1}\mathbf{1}_{\{i\text{ peak}\}}$. Linearity gives $\mathbb{E}P_n=(n-2)/3$ even though neighboring indicators are dependent.


*Why linearity wins: expectation never needs independence.*

**Corner case.** For discrete distributions with ties, the probability is not exactly $1/3$; Uniform$[0,1]$ avoids that.

**Putting it together.** $\mathbb{P}(\text{peak at }i)=1/3$ and $\mathbb{E}P_n=(n-2)/3$.


### (b) Local Lipschitz


**Question.** Show that changing one observation $X_i$ alters the peak status of at most three indices.


*What is this asking?* Establish the bounded-difference constants $c_i=3$ for $P_n$ as a function of $(X_1,\dots,X_n)$.

**Warm-up.** Peak status at site $j$ depends only on the triple $(X_{j-1},X_j,X_{j+1})$. The coordinate $X_i$ appears in at most the triples centered at $i-1,i,i+1$.

**Step 1.** The indicator that $j$ is a peak is a function of $(X_{j-1},X_j,X_{j+1})$ only (for $j\in\{2,\dots,n-1\}$).


*Why locality: peaks are a sliding-window property of width $3$.*

**Step 2.** The variable $X_i$ appears in those windows only for $j\in\{i-1,i,i+1\}$ (intersected with the legal range). Hence at most three indicators can flip, so $|\Delta P_n|\le 3$.


*Why $c_i=3$: McDiarmid constant is the worst-case absolute change.*

**Corner case.** At the boundary, e.g.\ changing $X_1$ can affect only the peak at index $2$, so $c_1\le 1$; using $c_i=3$ uniformly is a convenient overestimate.

**Putting it together.** Changing one $X_i$ changes $P_n$ by at most $3$.


### (c) Concentration


**Question.** Prove $\mathbb{P}\big(|P_n-(n-2)/3|\ge t\big)\le 2\exp\big(-2t^2/(9n)\big)$.


*What is this asking?* Feed $c_i=3$ into McDiarmid.

**Warm-up.** With $c_i=3$ for all $i$, $\sum c_i^2=9n$, so the McDiarmid exponent is $-2t^2/(9n)$.

**Step 1.** McDiarmid with $\sum c_i^2=9n$ and centering at $\mathbb{E}P_n=(n-2)/3$ yields the stated tail.


*Why not Chernoff on dependent indicators: dependence is messy; bounded differences ignore dependence structure beyond the Lipschitz constants.*

**Corner case.** A Bernstein-type bound could exploit variance $O(n)$, but McDiarmid is what the homework asks for.

**Putting it together.** McDiarmid gives $2\exp(-2t^2/(9n))$.


### (d) a.s.\ law of large numbers


**Question.** Using Borel--Cantelli, prove $P_n/n\xrightarrow{a.s.}1/3$.


*What is this asking?* Combine the expectation asymptotics with summable concentration tails.

**Warm-up.** Choose deviations $t_n=n^{2/3}$. Then $t_n/n\to 0$ while $\exp(-2t_n^2/(9n))=\exp(-2n^{1/3}/9)$ is summable.

**Step 1.** First, $\mathbb{E}P_n/n=(n-2)/(3n)\to 1/3$.


*Why start with means: a.s.\ convergence of $P_n/n$ will follow from means plus a.s.\ vanishing noise.*

**Step 2.** Set $t_n=n^{2/3}$. Part (c): $\mathbb{P}(|P_n-\mathbb{E}P_n|\ge t_n)\le 2\exp(-2n^{1/3}/9)$. The right-hand side sums over $n$.


*Why this $t_n$: any $t_n=n^{1/2+\delta}$ works; $2/3$ is a concrete choice.*

**Step 3.** Borel--Cantelli I $\Rightarrow$ a.s.\ only finitely many violations, so $(P_n-\mathbb{E}P_n)/n\to 0$ a.s.\ Combined with the mean limit, $P_n/n\to 1/3$ a.s.


*Why BC I again: exponential tails + polynomial $t_n$ is the standard SLLN route without ergodic theorems.*

**Corner case.** Dependence between peak indicators would obstruct a naive i.i.d.\ SLLN; McDiarmid bypasses that.

**Putting it together.** $P_n/n\xrightarrow{a.s.}1/3$.


---

## Problem 6. Amplifying randomized algorithms (15)

A randomized algorithm for a YES/NO decision problem is correct with probability at least $1/2+\gamma$ for some $\gamma\in(0,1/2)$. Run it independently $N$ times ($N$ odd) and take majority.


### (a) Majority vs $S_N$


**Question.** Let $X_i$ indicate correctness of the $i$-th run and $S_N=\sum_{i=1}^N X_i$. Show $\mathbb{E}S_N\ge N(1/2+\gamma)$, and that majority errs iff $S_N<N/2$.


*What is this asking?* Translate majority vote into a statement about a binomial-type sum.

**Warm-up.** If each run is a coin with bias $\gamma$ toward truth, majority fails only when the number of correct runs is a minority.

**Step 1.** Each $\mathbb{E}X_i\ge 1/2+\gamma$, so linearity yields $\mathbb{E}S_N\ge N(1/2+\gamma)$.


*Why linearity: even without identical distributions, the lower bound adds.*

**Step 2.** For odd $N$ there is no tie. Majority returns the wrong answer precisely when fewer than half the runs are correct, i.e.\ $S_N<N/2$.


*Why odd $N$: avoids defining a tie-breaking rule.*

**Corner case.** If $N$ were even, $S_N=N/2$ would need a separate convention; the homework excludes that.

**Putting it together.** $\mathbb{E}S_N\ge N(1/2+\gamma)$; majority errs iff $S_N<N/2$.


### (b) Hoeffding tail


**Question.** Prove $\mathbb{P}(\text{majority error})\le e^{-2N\gamma^2}$.


*What is this asking?* One-sided Hoeffding: the sum would have to fall at least $N\gamma$ below its mean.

**Warm-up.** Mean is at least $N/2+N\gamma$; error needs $S_N<N/2$, a gap of more than $N\gamma$.

**Step 1.** On the error event, $S_N-\mathbb{E}S_N\le N/2-\mathbb{E}S_N\le -N\gamma$.


*Why $\le -N\gamma$: plug in the mean lower bound from (a).*

**Step 2.** Hoeffding's inequality for independent $[0,1]$ variables: $\mathbb{P}(S_N-\mathbb{E}S_N\le -t)\le e^{-2t^2/N}$. With $t=N\gamma$, get $e^{-2N\gamma^2}$.


*Why one-sided form: majority error is only a lower tail event.*

**Corner case.** If correctness probability is exactly $1/2$, then $\gamma=0$ and the bound is $1$, correctly refusing to amplify a fair coin.

**Putting it together.** Majority error probability $\le e^{-2N\gamma^2}$.


### (c) Sample complexity


**Question.** Conclude that any odd $N\ge\frac1{2\gamma^2}\log\frac1\varepsilon$ yields success probability at least $1-\varepsilon$.


*What is this asking?* Invert the exponential tail to read off how many repetitions are enough.

**Warm-up.** Solve $e^{-2N\gamma^2}\le\varepsilon$ for $N$.

**Step 1.** Need $e^{-2N\gamma^2}\le\varepsilon$, i.e.\ $N\ge\frac1{2\gamma^2}\log\frac1\varepsilon$. Take the smallest odd integer at least this large.


*Why logarithmic in $1/\varepsilon$: exponential tails invert to logs — the usual amplification cost.*

**Corner case.** The dependence $1/\gamma^2$ is information-theoretically of the right order for distinguishing bias $\gamma$ from zero.

**Putting it together.** Odd $N\ge\frac1{2\gamma^2}\log(1/\varepsilon)$ suffices for success probability $\ge 1-\varepsilon$.


### (d) Why independence?


**Question.** Why is independence of the runs necessary for this argument?


*What is this asking?* Locate exactly where the proof used independence, and give a counterexample intuition when it fails.

**Warm-up.** If every ``independent'' run secretly reuses the same random bits, majority of $N$ copies is the same as one run.

**Step 1.** Hoeffding's proof multiplies moment generating functions, which factors only under independence. McDiarmid likewise needs independent coordinates.


*Why this is fatal without independence: the MGF bound becomes uncontrolled.*

**Step 2.** Without independence, $N$ perfectly correlated copies of a weak algorithm have majority error still $\approx 1/2-\gamma$; repetition does not amplify.


*Why the homework asks: amplification is a randomness-complexity idea, not a formatting trick.*

**Corner case.** Pairwise independence can sometimes salvage Chernoff-type bounds with worse constants, but the plain Hoeffding argument needs full independence.

**Putting it together.** Independence is required for Hoeffding/McDiarmid; correlated reruns need not amplify.


---

## Problem 7. All balanced cuts look alike (20)

Let $n\ge 3$, $p\in(0,1)$, and $G_n\sim G(n,p)$. For $S\subseteq[n]$, write $e(S,S^c)$ for the number of cross edges and $\widehat p_n(S)=e(S,S^c)/(|S|(n-|S|))$. A cut is balanced if $n/3\le|S|\le 2n/3$; let $\mathcal{S}_n$ be that family.


### (a) One-cut concentration


**Question.** For fixed $S\in\mathcal{S}_n$, find $\mathbb{E}\widehat p_n(S)$ and prove $\mathbb{P}(|\widehat p_n(S)-p|\ge\varepsilon)\le 2e^{-2|S|(n-|S|)\varepsilon^2}$.


*What is this asking?* For one deterministic cut, the empirical cut density is an average of independent Bernoullis.

**Warm-up.** If $|S|=n/2$, there are $n^2/4$ possible cross edges. Each is present independently with probability $p$, so the fraction concentrates around $p$.

**Step 1.** There are $m=|S|(n-|S|)$ potential cross edges, each i.i.d.\ Bern$(p)$. Hence $\widehat p_n(S)$ is their average and $\mathbb{E}\widehat p_n(S)=p$.


*Why exactly $p$: unbiasedness of each edge indicator.*

**Step 2.** Hoeffding for $m$ independent $[0,1]$ variables: $\mathbb{P}(|\mathrm{avg}-p|\ge\varepsilon)\le 2e^{-2m\varepsilon^2}=2e^{-2|S|(n-|S|)\varepsilon^2}$.


*Why Hoeffding: same MGF argument as in Problems 1--2; edges are independent by the ER definition.*

**Corner case.** If $S$ were random and dependent on $G_n$, this would fail; here $S$ is fixed before seeing the graph.

**Putting it together.** $\mathbb{E}\widehat p_n(S)=p$ and the Hoeffding tail is $2e^{-2|S|(n-|S|)\varepsilon^2}$.


### (b) Uniform over balanced cuts


**Question.** Show $|\mathcal{S}_n|\le 2^n$ and prove $\mathbb{P}\big(\sup_{S\in\mathcal{S}_n}|\widehat p_n(S)-p|\ge\varepsilon\big)\le 2^{n+1}e^{-4n^2\varepsilon^2/9}$.


*What is this asking?* Lift one-cut concentration to all balanced cuts by a union bound, using $|S|(n-|S|)\ge 2n^2/9$.

**Warm-up.** Worst balanced cut for concentration is the most unbalanced allowed: $|S|=n/3$, giving $m=(n/3)(2n/3)=2n^2/9$.

**Step 1.** Trivially $|\mathcal{S}_n|\le 2^n$ because there are only $2^n$ subsets of $[n]$.


*Why crude cardinality: a tighter binomial count is unnecessary; $2^n$ already loses to $e^{c n^2}$.*

**Step 2.** For balanced $S$, $|S|(n-|S|)\ge (n/3)(2n/3)=2n^2/9$. Hence each one-cut failure probability is $\le 2e^{-2(2n^2/9)\varepsilon^2}=2e^{-4n^2\varepsilon^2/9}$.


*Why minimize $m$: the union bound must use a lower bound on every exponent.*

**Step 3.** Union bound over $\mathcal{S}_n$: $\le 2^n\cdot 2e^{-4n^2\varepsilon^2/9}=2^{n+1}e^{-4n^2\varepsilon^2/9}$.


*Why this works for large $n$: combinatorial $2^n=e^{O(n)}$ vs Gaussian-type $e^{-\Omega(n^2\varepsilon^2)}$.*

**Corner case.** Without the balanced restriction, a cut with $|S|=1$ has only $n-1$ edges and the $n^2$ in the exponent disappears — uniformity over all cuts is harder.

**Putting it together.** $|\mathcal{S}_n|\le 2^n$ and the uniform tail is $\le 2^{n+1}e^{-4n^2\varepsilon^2/9}$.


### (c) High-probability rate


**Question.** Show that with probability at least $1-\delta$, $\sup_{S\in\mathcal{S}_n}|\widehat p_n(S)-p|\le\sqrt{9\big((n+1)\log 2+\log(1/\delta)\big)/(4n^2)}$.


*What is this asking?* Invert the uniform tail from (b) to get an explicit $\varepsilon(n,\delta)$.

**Warm-up.** Set the right-hand side of (b) $\le\delta$ and solve for $\varepsilon$.

**Step 1.** Require $2^{n+1}e^{-4n^2\varepsilon^2/9}\le\delta$. Take logs: $(n+1)\log 2+\log(1/\delta)\le 4n^2\varepsilon^2/9$.


*Why natural log: any base works; $\log$ here matches the homework's $\log$.*

**Step 2.** Solve: $\varepsilon\ge\sqrt{9((n+1)\log 2+\log(1/\delta))/(4n^2)}$. The displayed high-probability bound is the matching upper bound on the supremum.


*Why the rate looks like $O(n^{-1/2})$: $\sqrt{(n\log 2)/n^2}=\sqrt{(\log 2)/n}$, with an extra $\sqrt{\log(1/\delta)}/n$ term from the confidence level.*

**Corner case.** As $n\to\infty$ with fixed $\delta$, the right-hand side tends to $0$: all balanced empirical cut densities hug $p$.

**Putting it together.** W.p.\ $\ge 1-\delta$, the supremum is at most the displayed square-root expression.


### (d) a.s.\ along nested graphs


**Question.** Suppose all $G_n$ arise by restricting one infinite ER graph to vertices $\{1,\dots,n\}$. Prove $\sup_{S\in\mathcal{S}_n}|\widehat p_n(S)-p|\xrightarrow{a.s.}0$.


*What is this asking?* Use Borel--Cantelli on a vanishing sequence $\varepsilon_n$, now that everything lives on one probability space.

**Warm-up.** Choose $\varepsilon_n\to 0$ slowly, e.g.\ $\varepsilon_n^2\asymp (\log n)/n$, so that $\sum_n 2^{n}e^{-c n^2\varepsilon_n^2}<\infty$.

**Step 1.** From (b), $\mathbb{P}(\sup|\widehat p_n-p|\ge\varepsilon_n)\le 2^{n+1}\exp(-4n^2\varepsilon_n^2/9)$.


*Why reuse (b): the finite-$n$ uniform inequality is the input to BC.*

**Step 2.** Pick $\varepsilon_n\to 0$ slowly enough that the series converges. A safe explicit choice is $\varepsilon_n=n^{-1/4}$: then $n^2\varepsilon_n^2=n^{3/2}$ dwarfs the $n\log 2$ from $2^n$, so the probabilities are summable.


*Why this works: the exponent is $-\Omega(n^2\varepsilon_n^2)$, which still goes to $-\infty$ faster than any linear term in $n$.*

**Step 3.** Borel--Cantelli I $\Rightarrow$ a.s.\ only finitely many $n$ violate $\sup|\widehat p_n-p|<\varepsilon_n$. Since $\varepsilon_n\to 0$, the supremum tends to $0$ a.s. Nesting into one infinite graph supplies a single sample space for all $n$.


*Why nesting matters: without a coupling, ``a.s.\ for each $n$'' lives on different spaces and cannot be intersected.*

**Corner case.** This is the cut-density analogue of Glivenko--Cantelli: uniform convergence over a growing — but not too rich — class of sets.

**Putting it together.** On the nested infinite ER graph, $\sup_{S\in\mathcal{S}_n}|\widehat p_n(S)-p|\xrightarrow{a.s.}0$.


