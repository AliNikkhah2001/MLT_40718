# MLT 40718 · Machine Learning Theory — Homework 1 theory solutions

*Fall 1405 · Sharif CE*

Every part of Homework 1, written out in full: what is being asked; a detailed notation hint; an italic ``watch the notation'' box for symbols that are easy to misread or new; a longer in-words paraphrase; a small example; the derivation step by step with the reason for each step; a corner case; and the conclusion. Named inequalities (Hoeffding, McDiarmid, Borel--Cantelli) are stated precisely before they are used.


---

## Problem 1. A little probability (20)

We build the Glivenko--Cantelli theorem from the ground up: probability space axioms $\to$ continuity of $\mathbb{P}$ $\to$ Borel--Cantelli I $\to$ pointwise empirical CDF $\to$ uniform control via a monotone grid.


### (a) Probability space


**Question.** What is a probability space $(\Omega,\mathcal{F},\mathbb{P})$? Define its components and write the axioms of probability.


*What is being asked.* Spell out the three objects that make ``probability'' a mathematical object: outcomes, legal events, and a countably additive measure.

**Notation hint.** $\Omega$ is the sample space: the set of every possible outcome of the experiment. A single outcome is written $\omega\in\Omega$. An event is a subset $A\subseteq\Omega$ that we are allowed to talk about. The collection of all allowed events is $\mathcal{F}$ (a $\sigma$-algebra). The power set $2^\Omega$ means ``all subsets of $\Omega$,'' so writing $\mathcal{F}\subseteq 2^\Omega$ just says ``$\mathcal{F}$ is some family of subsets.'' The complement $A^c=\Omega\setminus A$ is ``everything not in $A$.'' A probability is a map $\mathbb{P}:\mathcal{F}\to[0,1]$ with $\mathbb{P}(\Omega)=1$. Countable additivity: if $A_1,A_2,\dots$ are pairwise disjoint events (no two share an outcome), then $\mathbb{P}(\bigcup_n A_n)=\sum_n\mathbb{P}(A_n)$.

*Watch the notation.* Do not confuse $\Omega$ (the whole universe) with $\omega$ (one point inside it). $\mathcal{F}$ is not ``one event'' — it is the list of legal events. $2^\Omega$ is not ``two times $\Omega$''; it is the power set. ``Countable additivity'' is strictly stronger than ``finite additivity'' (sums of two or three disjoint sets); later parts need the infinite version.

**In words.** In words: before any theorem, we need a precise meaning of ``probability.'' That meaning is a triple $(\Omega,\mathcal{F},\mathbb{P})$. Think of $\Omega$ as the set of all possible worlds, $\mathcal{F}$ as the questions you are allowed to ask about those worlds, and $\mathbb{P}$ as the weight of each allowed question. On a finite coin-toss space every subset is allowed, so $\mathcal{F}$ is invisible. As soon as $\Omega=\mathbb{R}$ (continuous samples), not every subset is measurable, and the $\sigma$-algebra axioms matter. Countable additivity is what lets us take limits of nested events and talk about ``infinitely often'' later in this problem.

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


*What is being asked.* Show that probability respects nested decreasing limits: the mass of the infinite intersection equals the limit of the masses.

**Notation hint.** $B_1\supseteq B_2\supseteq B_3\supseteq\cdots$ means each event is nested inside the previous one (decreasing). The infinite intersection $\bigcap_{k=1}^\infty B_k$ is the set of outcomes that belong to every $B_k$ forever. We write $B_\infty$ as shorthand for that intersection. The shell $D_k:=B_k\setminus B_{k+1}$ is ``in $B_k$ but not in $B_{k+1}$'' — the points that leave the nest exactly between step $k$ and $k+1$. The symbol $\dot\cup$ or $\bigsqcup$ means a union of pairwise disjoint pieces.

*Watch the notation.* $\supseteq$ is ``contains,'' not ``is contained in.'' $\bigcap$ shrinks the set; $\bigcup$ grows it — easy to flip under stress. $B_k\setminus B_{k+1}$ is set difference, not division. Continuity from above is about $\lim\mathbb{P}(B_k)=\mathbb{P}(\bigcap B_k)$, not about $\mathbb{P}(\lim B_k)$ as a separate object — those two meet because of countable additivity.

**In words.** In words: if a sequence of events is getting smaller and smaller, their probabilities must settle down to the probability of whatever is left at the end. The proof trick is to stop thinking about nested sets and instead cut them into disjoint onion layers $D_k$. Then countable additivity turns $\mathbb{P}(B_n)$ into $\mathbb{P}(B_\infty)$ plus a series tail, and any convergent series has remainder going to zero. That remainder $\to 0$ is exactly why $\mathbb{P}(B_n)\to\mathbb{P}(B_\infty)$.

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


*What is being asked.* Prove the first Borel--Cantelli lemma in plain language: if the expected number of events is finite, almost surely only finitely many occur.

**Notation hint.** $\limsup_n A_n$ is defined as $\bigcap_{k=1}^\infty\bigcup_{n\ge k}A_n$. Read inside-out: for a fixed $k$, $\bigcup_{n\ge k}A_n$ is ``at least one of $A_k,A_{k+1},\dots$ happens.'' Intersecting over $k$ says ``no matter how large $k$ is, some later $A_n$ still happens'' — that is exactly ``infinitely many $A_n$ occur.'' People also write $A_n$ i.o.\ (``infinitely often'') for the same event. The temporary events $B_k:=\bigcup_{n\ge k}A_n$ are nested decreasing: $B_1\supseteq B_2\supseteq\cdots$. The union bound says $\mathbb{P}(\bigcup A_n)\le\sum\mathbb{P}(A_n)$ always (no independence).

*Watch the notation.* $\limsup$ here is an event (a set of outcomes), not a number. Do not confuse $\limsup A_n$ with $\limsup$ of a sequence of real numbers. Borel--Cantelli I needs $\sum\mathbb{P}(A_n)<\infty$; Borel--Cantelli II (the converse direction) needs independence and is not this part. ``i.o.'' means infinitely often, not ``in order.'' 

**In words.** In words: Borel--Cantelli I is the slogan ``if the expected number of bad events is finite, then almost surely only finitely many bad events happen.'' You rewrite ``infinitely often'' as a nested intersection $B_k=\bigcup_{n\ge k}A_n$, bound $\mathbb{P}(B_k)$ by the tail of the series $\sum\mathbb{P}(A_n)$, send $k\to\infty$ so those tails vanish, and finish with continuity from above (part b). Independence is never used — that is the power (and the limitation) of BC I.

**Warm-up.** Take independent coin flips with $\mathbb{P}(A_n)=1/n^2$. Then $\sum 1/n^2<\infty$, so a.s.\ only finitely many $A_n$ happen. (Independence is not used.)

**Step 1.** By definition, $\omega\in\limsup_n A_n$ iff $\omega$ belongs to infinitely many $A_n$. Equivalently, for every $k$, $\omega\in B_k:=\bigcup_{n\ge k}A_n$. So $\limsup A_n=\bigcap_k B_k$ with $B_k\downarrow$.


*Why this rewrite: it turns ``infinitely often'' into a nested intersection that part (b) can handle.*

**Step 2.** Countable union bound: $\mathbb{P}(B_k)\le\sum_{n\ge k}\mathbb{P}(A_n)$. Proof from countable additivity: put $D_k=A_k$ and $D_n=A_n\setminus\bigcup_{k\le i<n}A_i$ for $n>k$. The $D_n$ are pairwise disjoint, $D_n\subseteq A_n$, and $\bigcup_{n\ge k}D_n=\bigcup_{n\ge k}A_n=B_k$ (each $\omega\in B_k$ lies in $D_n$ for the first $n\ge k$ with $\omega\in A_n$). Hence $$\mathbb{P}(B_k)=\sum_{n\ge k}\mathbb{P}(D_n)\le\sum_{n\ge k}\mathbb{P}(A_n),$$ using $\mathbb{P}(D_n)\le\mathbb{P}(A_n)$ by monotonicity.


*Why the union bound: only an upper bound on the probability of the union is needed, and it requires no independence.*

**Step 3.** Summability $\sum_n\mathbb{P}(A_n)<\infty$ implies the remainder $\sum_{n\ge k}\mathbb{P}(A_n)\to 0$ as $k\to\infty$. Hence $\mathbb{P}(B_k)\to 0$. Continuity from above (b) yields $\mathbb{P}(\limsup A_n)=\lim_k\mathbb{P}(B_k)=0$.


*Why this is BC I: ``summable probabilities $\Rightarrow$ almost surely finitely many occurrences,'' with no independence hypothesis.*

**Corner case.** The converse needs independence (Borel--Cantelli II). Without independence, $\sum\mathbb{P}(A_n)=\infty$ need not force $\mathbb{P}(\limsup)=1$ (take $A_n\equiv A$ with $\mathbb{P}(A)=1/2$).

**Putting it together.** If $\sum\mathbb{P}(A_n)<\infty$, then $\mathbb{P}(A_n\text{ i.o.})=0$. Independence is not used.


### (d) Empirical CDF moments


**Question.** For i.i.d.\ real $X_i$ with CDF $F$, let $\widehat F_n(t)=\frac1n\sum_{i=1}^n\mathbf{1}\{X_i\le t\}$. For fixed $t\in\mathbb{R}$, compute $\mathbb{E}\widehat F_n(t)$ and $\mathrm{Var}(\widehat F_n(t))$, and show $\widehat F_n(t)\xrightarrow{P}F(t)$.


*What is being asked.* At one fixed height $t$, treat the empirical CDF as an average of i.i.d.\ Bernoulli bits and get mean, variance, and convergence in probability.

**Notation hint.** The true CDF is $F(t)=\mathbb{P}(X\le t)$: the probability a fresh sample lands at most $t$. The indicator $\mathbf{1}\{X_i\le t\}$ equals $1$ when the inequality is true and $0$ otherwise. The empirical CDF $\widehat F_n(t)=\frac1n\sum_{i=1}^n\mathbf{1}\{X_i\le t\}$ is therefore ``what fraction of my $n$ samples are $\le t$.'' The hat on $\widehat F_n$ means ``estimated from data.'' Convergence in probability $Y_n\xrightarrow{P}Y$ means: for every $\varepsilon>0$, $\mathbb{P}(|Y_n-Y|\ge\varepsilon)\to 0$ as $n\to\infty$. Chebyshev's inequality: $\mathbb{P}(|Y-\mathbb{E}Y|\ge\varepsilon)\le\mathrm{Var}(Y)/\varepsilon^2$.

*Watch the notation.* $F$ is the unknown truth; $\widehat F_n$ is the data estimate — do not swap them. The $t$ in this part is fixed once and for all; we are not yet taking $\sup_t$. $\xrightarrow{P}$ is weaker than $\xrightarrow{a.s.}$ (almost sure). $\mathbf{1}\{\cdot\}$ is an indicator, not the number one sitting next to a brace. Variance $F(t)(1-F(t))/n$ is largest when $F(t)=1/2$, which is why $\le 1/(4n)$.

**In words.** In words: freeze one height $t$ on the real line. Each sample answers a yes/no question ``are you $\le t$?'' with success probability exactly $F(t)$. Averaging those yes/no answers gives $\widehat F_n(t)$. By linearity the average is unbiased for $F(t)$. Because the answers are independent Bernoulli bits, the variance of the average is $p(1-p)/n\le 1/(4n)$. Chebyshev then upgrades ``small variance'' into ``convergence in probability.'' The catch: Chebyshev only gives a $1/n$ tail, which is not summable in $n$, so it is too weak for the almost-sure Borel--Cantelli argument in the next part.

**Warm-up.** If $X_i\sim\mathrm{Bern}(1/2)$ and $t=1/2$, then $\mathbf{1}\{X_i\le 1/2\}=\mathbf{1}\{X_i=0\}$ is $\mathrm{Bern}(1/2)=\mathrm{Bern}(F(1/2))$, and $\widehat F_n(1/2)$ is the fraction of zeros in the sample: an ordinary sample mean.

**Step 1.** Set $\xi_i:=\mathbf{1}\{X_i\le t\}$. Then $\xi_i$ are i.i.d.\ Bernoulli with success probability $F(t)=\mathbb{P}(X_1\le t)$, and $\widehat F_n(t)=\frac1n\sum_i\xi_i$.


*Why Bernoulli: the indicator of a fixed event under i.i.d.\ sampling is the simplest concentration toy model.*

**Step 2.** Mean: by linearity, $\mathbb{E}\widehat F_n(t)=\frac1n\sum_i\mathbb{E}\xi_i=F(t)$ (no independence needed). Variance: $\mathrm{Var}(\xi_i)=\mathbb{E}\xi_i^2-(\mathbb{E}\xi_i)^2=F(t)-F(t)^2$ because $\xi_i^2=\xi_i$. The $\xi_i$ are independent, so their covariances vanish and $\mathrm{Var}(\sum_i\xi_i)=\sum_i\mathrm{Var}(\xi_i)$. Hence $$\mathrm{Var}(\widehat F_n(t))=\frac{1}{n^2}\cdot nF(t)(1-F(t))=\frac{F(t)(1-F(t))}{n}\le\frac{1}{4n}.$$


*Why $\le 1/(4n)$: $p(1-p)=\tfrac14-(p-\tfrac12)^2\le\tfrac14$ on $[0,1]$.*

**Step 3.** Chebyshev's inequality (Markov's inequality applied to $(\widehat F_n(t)-F(t))^2$): for every $\varepsilon>0$, $$\mathbb{P}\bigl(|\widehat F_n(t)-F(t)|\ge\varepsilon\bigr)\le\frac{\mathrm{Var}(\widehat F_n(t))}{\varepsilon^2}=\frac{F(t)(1-F(t))}{n\varepsilon^2}\le\frac{1}{4n\varepsilon^2}\xrightarrow[n\to\infty]{}0.$$ This is exactly $\widehat F_n(t)\xrightarrow{P}F(t)$.


*Why stop at Chebyshev here: only convergence in probability is asked; the bound $1/(4n\varepsilon^2)$ is not summable in $n$, so it is too weak for Borel--Cantelli, which is why (e) uses an exponential inequality.*

**Corner case.** If $F(t)\in\{0,1\}$, the variance is zero and $\widehat F_n(t)$ is a.s.\ constant. Chebyshev still applies but is vacuous.

**Putting it together.** $\mathbb{E}\widehat F_n(t)=F(t)$, $\mathrm{Var}(\widehat F_n(t))=F(t)(1-F(t))/n\le 1/(4n)$, and $\mathbb{P}(|\widehat F_n(t)-F(t)|\ge\varepsilon)\le 1/(4n\varepsilon^2)\to 0$, so $\widehat F_n(t)\xrightarrow{P}F(t)$.


### (e) McDiarmid + BC at fixed $t$


**Question.** Fix $\varepsilon>0$ and $t$. Let $A_n^{(\varepsilon)}=\{\omega:|\widehat F_n(t)(\omega)-F(t)|\ge\varepsilon\}$. Using a concentration inequality and (c), prove $\mathbb{P}(\limsup_n A_n^{(\varepsilon)})=0$.


*What is being asked.* Upgrade the fixed-$t$ Chebyshev tail to an exponential tail, then apply Borel--Cantelli so that $\varepsilon$-deviations happen only finitely often a.s.

**Notation hint.** Fix $\varepsilon>0$ and the same frozen $t$. The bad event at sample size $n$ is $A_n^{(\varepsilon)}=\{\omega:|\widehat F_n(t)(\omega)-F(t)|\ge\varepsilon\}$ — worlds where the empirical CDF at $t$ is at least $\varepsilon$ off. McDiarmid's inequality: if $Z_1,\dots,Z_n$ are independent and changing only $Z_i$ changes a function $g$ by at most $c_i$, then $\mathbb{P}(|g-\mathbb{E}g|\ge\varepsilon)\le 2\exp\big(-2\varepsilon^2/\sum_i c_i^2\big)$. For the empirical CDF, $c_i=1/n$, so $\sum c_i^2=1/n$ and the bound becomes $2e^{-2n\varepsilon^2}$. Hoeffding for averages of $[0,1]$ variables is the same bound specialized to sums.

*Watch the notation.* The superscript $(\varepsilon)$ on $A_n^{(\varepsilon)}$ is a label for the tolerance, not an exponent. $c_i$ is a Lipschitz / bounded-difference constant (how much $g$ can move), not a probability. The exponent is $-2n\varepsilon^2$, not $-2n\varepsilon$ — missing the square is a common slip. ``Summable'' means $\sum_n\mathbb{P}(A_n)<\infty$, which geometric series $e^{-cn}$ satisfy when $c>0$.

**In words.** In words: we need a much thinner tail than Chebyshev so that Borel--Cantelli I can fire. The key geometric fact: replace one sample $X_i$ by something else and $\widehat F_n(t)$ moves by at most $1/n$ (only one indicator can flip). That bounded-difference property is exactly McDiarmid's hypothesis, and it produces an exponential tail $2e^{-2n\varepsilon^2}$. Those probabilities form a convergent geometric series, so BC I says: almost surely, only finitely many $\varepsilon$-sized mistakes occur at this fixed $t$.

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


*What is being asked.* Translate ``the sequence does not converge'' into a countable union of limsup events that we already know are null.

**Notation hint.** $B_t=\{\omega:\widehat F_n(t)(\omega)\not\to F(t)\}$ is the set of worlds where the numerical sequence $\widehat F_n(t)$ fails to converge to $F(t)$. Almost-sure convergence $\widehat F_n(t)\xrightarrow{a.s.}F(t)$ means $\mathbb{P}(B_t)=0$. The events $A_n^{(1/m)}$ are the $\varepsilon$-bad events of part (e) with tolerance $\varepsilon=1/m$. The identity to prove is $B_t=\bigcup_{m=1}^\infty\limsup_n A_n^{(1/m)}$.

*Watch the notation.* $B_t$ depends on $t$: the null set where things go wrong may change when $t$ changes. Pointwise a.s.\ convergence is not uniform convergence. The $m$ in $1/m$ is a positive integer indexing rational tolerances, not the sample size. $\not\to$ means ``does not converge to,'' not ``converges to something else besides.'' 

**In words.** In words: real analysis says a sequence fails to converge to a limit iff there exists some $\varepsilon>0$ for which infinitely many terms stay $\varepsilon$-far away. That existential quantifier over $\varepsilon$ is uncountable, so we replace it by the countable list $\varepsilon=1,1/2,1/3,\dots$. Then ``failure'' becomes a countable union of limsup events. Each limsup is null by part (e), and a countable union of null sets is null. Conclusion: for this fixed $t$, $\widehat F_n(t)\to F(t)$ almost surely. We still have not controlled all $t$ at once.

**Warm-up.** Real analysis reminder: $a_n\to a$ fails iff $\exists\varepsilon>0$ such that $|a_n-a|\ge\varepsilon$ for infinitely many $n$. Taking $\varepsilon=1/m$ makes the existential quantifier countable.

**Step 1.** If $\widehat F_n(t)\not\to F(t)$, there exists $\varepsilon>0$ with $\omega\in\limsup_n A_n^{(\varepsilon)}$. Choose an integer $m$ with $1/m<\varepsilon$. Then $|\,\cdot\,|\ge\varepsilon$ implies $|\,\cdot\,|\ge 1/m$, so infinitely many $\varepsilon$-deviations yield infinitely many $(1/m)$-deviations: $\omega\in\limsup_n A_n^{(1/m)}$.


*Why rational tolerances: a countable list of $\varepsilon$'s is enough to catch every possible failure.*

**Step 2.** Conversely, suppose $\omega\in\limsup_n A_n^{(1/m)}$ for some $m$, i.e. $|\widehat F_n(t)(\omega)-F(t)|\ge 1/m$ for infinitely many $n$. If $\widehat F_n(t)(\omega)\to F(t)$, there would be an $N$ with $|\widehat F_n(t)(\omega)-F(t)|<1/m$ for all $n\ge N$, which contradicts infinitely many violations. So $\omega\in B_t$. Together with Step 1, $B_t=\bigcup_{m\ge 1}\limsup_n A_n^{(1/m)}$.


*Both inclusions are the definition of convergence of a real sequence, read once forwards and once backwards.*

**Step 3.** Each $\limsup A_n^{(1/m)}$ is null by (e). A countable union of null sets is null, so $\mathbb{P}(B_t)=0$, i.e.\ $\widehat F_n(t)\xrightarrow{a.s.}F(t)$.


*Why countable union: $\sigma$-additivity implies continuity from below for increasing unions; null+null+$\cdots$ stays null.*

**Corner case.** This is still only pointwise in $t$. The null set may depend on $t$; we have not yet controlled $\sup_t|\widehat F_n-F|$.

**Putting it together.** $B_t=\bigcup_m\limsup_n A_n^{(1/m)}$ is null, so $\widehat F_n(t)\xrightarrow{a.s.}F(t)$ for each fixed $t$.


### (g) Monotone discretization


**Question.** For $m\ge 2$ set $t_j=\inf\{t:F(t)\ge j/m\}$, $j=1,\dots,m-1$. Prove $\sup_t|\widehat F_n(t)-F(t)|\le \frac1m+\max_{1\le j<m}\big\{|\widehat F_n(t_j)-F(t_j)|,\,|\widehat F_n(t_j^-)-F(t_j^-)|\,\big\}$.


*What is being asked.* Use monotonicity of CDFs so that controlling a finite grid of quantile points controls the whole continuum, up to a $1/m$ slack.

**Notation hint.** Choose an integer $m\ge 2$. The checkpoints $t_j=\inf\{t\in\mathbb{R}:F(t)\ge j/m\}$ for $j=1,\dots,m-1$ are the smallest points where the true CDF has climbed to height $j/m$ (quantile-type grid). For any CDF-like function $H$, the left limit $H(t^-)=\lim_{s\uparrow t}H(s)$ is the value approached from below; it differs from $H(t)$ exactly when $H$ jumps at $t$ (an atom). The claim is a deterministic inequality: $\sup_t|\widehat F_n(t)-F(t)|\le\tfrac1m+\Delta$, where $\Delta$ is the max of $|\widehat F_n-F|$ at the finite list of grid values and left limits.

*Watch the notation.* $\inf$ is ``greatest lower bound / first time the set becomes nonempty,'' not ``minimum of a finite list'' in general. $F(t^-)$ is not $F(-t)$. $\widehat F_n(t_j^-)=\frac1n\sum_i\mathbf{1}\{X_i<t_j\}$ uses strict $<$, while $\widehat F_n(t_j)$ uses $\le$. The $1/m$ slack is not random — it comes from how much probability mass fits between consecutive checkpoints. $\sup_t$ looks at every real $t$, including places with no samples.

**In words.** In words: there are infinitely many heights $t$, so you cannot apply concentration to each one separately and union-bound. Instead, place finitely many checkpoints at equal probability steps $1/m$. Between two checkpoints both the true CDF and the empirical CDF can move by at most about $1/m$ (monotonicity). So if you control the error at the checkpoints, you automatically control every $t$ in between, up to that $1/m$ budget. Left limits are needed because a jump in $F$ would otherwise break the sandwich argument just to the left of the jump.

**Warm-up.** If $F$ is continuous and strictly increasing, the $t_j$ are ordinary $j/m$-quantiles and $F(t_j)=j/m$. Between $t_j$ and $t_{j+1}$, both $F$ and $\widehat F_n$ can move by at most about $1/m$ plus the endpoint errors.

**Step 1.** Properties of the grid. Let $1\le j\le m-1$. The set $\{t:F(t)\ge j/m\}$ is nonempty (because $F(t)\to 1>j/m$ as $t\to\infty$) and bounded below (because $F(t)\to 0<j/m$ as $t\to-\infty$), so $t_j\in\mathbb{R}$. Since $F$ is nondecreasing the set is an interval $[t_j,\infty)$ or $(t_j,\infty)$, and right-continuity of $F$ gives $F(t_j)=\lim_{t\downarrow t_j}F(t)\ge j/m$. For $t<t_j$, $F(t)<j/m$, hence the left limit satisfies $F(t_j^-)\le j/m$. Also $t_1\le t_2\le\cdots\le t_{m-1}$, because the sets $\{F\ge j/m\}$ shrink as $j$ grows. Add the endpoints $t_0=-\infty$ and $t_m=+\infty$ with the conventions $F(t_0)=\widehat F_n(t_0)=0$ and $F(t_m^-)=\widehat F_n(t_m^-)=1$ (the limits of the two CDFs at $\mp\infty$).


*Why quantiles: they place checkpoints at equal steps of probability mass, which is the natural scale for CDF errors.*

**Step 2.** The mass between consecutive grid points is at most $1/m$: for every $1\le j\le m$, $$F(t_j^-)-F(t_{j-1})\le\frac1m.$$ For $2\le j\le m-1$: $F(t_j^-)\le j/m$ and $F(t_{j-1})\ge (j-1)/m$. For $j=1$: $F(t_1^-)\le 1/m$ and $F(t_0)=0$. For $j=m$: $F(t_m^-)=1$ and $F(t_{m-1})\ge (m-1)/m$.


*Why left limits: if $F$ jumps at $t_j$, the value $F(t_j)$ already includes the jump, and only $F(t_j^-)$ is controlled by $j/m$ from above.*

**Step 3.** Sandwich on one cell. Let $\Delta=\max_{1\le j<m}\max\{|\widehat F_n(t_j)-F(t_j)|,\ |\widehat F_n(t_j^-)-F(t_j^-)|\}$, where $\widehat F_n(t_j^-)=\frac1n\sum_i\mathbf{1}\{X_i<t_j\}$. By the conventions of Step 1 the endpoint deviations at $t_0$ and $t_m^-$ are $0\le\Delta$. Fix $t$ and let $j$ be the index with $t_{j-1}\le t<t_j$ (it exists because $-\infty=t_0\le t_1\le\cdots\le t_m=+\infty$). Both $F$ and $\widehat F_n$ are nondecreasing, so $F(t)\ge F(t_{j-1})$, $\widehat F_n(t)\ge\widehat F_n(t_{j-1})$, $F(t)\le F(t_j^-)$ and $\widehat F_n(t)\le\widehat F_n(t_j^-)$ (the last two because $t<s<t_j$ implies $H(t)\le H(s)$, then let $s\uparrow t_j$). Upper side: $$\widehat F_n(t)-F(t)\le\widehat F_n(t_j^-)-F(t_{j-1})=\bigl[\widehat F_n(t_j^-)-F(t_j^-)\bigr]+\bigl[F(t_j^-)-F(t_{j-1})\bigr]\le\Delta+\frac1m.$$ Lower side: $$\widehat F_n(t)-F(t)\ge\widehat F_n(t_{j-1})-F(t_j^-)=\bigl[\widehat F_n(t_{j-1})-F(t_{j-1})\bigr]-\bigl[F(t_j^-)-F(t_{j-1})\bigr]\ge-\Delta-\frac1m.$$


*Why this works: inside a cell, monotonicity lets the unknown value at $t$ be replaced by a value at a grid point, at the cost of the $F$-mass of the cell, which Step 2 bounds by $1/m$.*

**Step 4.** Take the supremum. Step 3 gives $|\widehat F_n(t)-F(t)|\le\frac1m+\Delta$ for every real $t$, hence $$\sup_t|\widehat F_n(t)-F(t)|\le\frac1m+\max_{1\le j<m}\max\bigl\{|\widehat F_n(t_j)-F(t_j)|,\ |\widehat F_n(t_j^-)-F(t_j^-)|\bigr\}.$$ The inequality is deterministic: it holds for every $\omega$ and every $n$.


*Why this unlocks Glivenko--Cantelli: a continuum of values of $t$ is reduced to $2(m-1)$ random variables, each of which can be bounded by a concentration inequality.*

**Corner case.** If $F$ has an atom at $t_j$ (a jump), $F(t_j^-)<F(t_j)$, and a point $t$ just to the left of $t_j$ is controlled only through $\widehat F_n(t_j^-)$ and $F(t_j^-)$. Without the left-limit terms the upper side of Step 3 would fail exactly at atoms. Several $t_j$ may coincide (a big atom); then some cells $[t_{j-1},t_j)$ are empty and nothing changes.

**Putting it together.** For every $\omega$ and $n$: $\sup_t|\widehat F_n(t)-F(t)|\le\frac1m+\max_{1\le j<m}\max\{|\widehat F_n(t_j)-F(t_j)|,|\widehat F_n(t_j^-)-F(t_j^-)|\}$, by monotonicity on the cells $[t_{j-1},t_j)$ and $F(t_j^-)-F(t_{j-1})\le 1/m$.


### (h) Glivenko--Cantelli


**Question.** Using Hoeffding/McDiarmid and the union bound, prove $\mathbb{P}\big(\sup_t|\widehat F_n-F|>\tfrac1m+\varepsilon\big)\le 4(m-1)e^{-2n\varepsilon^2}$. Then with $m=n$ and Borel--Cantelli I, conclude $\sup_t|\widehat F_n-F|\xrightarrow{a.s.}0$.


*What is being asked.* Finish the classical Glivenko--Cantelli theorem: uniform convergence of the empirical CDF, almost surely.

**Notation hint.** Glivenko--Cantelli is the theorem $\sup_t|\widehat F_n(t)-F(t)|\xrightarrow{a.s.}0$: the entire empirical CDF curve converges uniformly to $F$. The finite-$n$ inequality is $\mathbb{P}(\sup_t|\widehat F_n-F|>\tfrac1m+\varepsilon)\le 4(m-1)e^{-2n\varepsilon^2}$, coming from a union bound over at most $2(m-1)$ grid endpoints, each with Hoeffding probability $\le 2e^{-2n\varepsilon^2}$. Choosing $m=n$ and a slowly vanishing sequence $\varepsilon_n$ (e.g.\ $n^{-1/4}$) makes the probabilities summable so Borel--Cantelli I applies.

*Watch the notation.* Uniform ($\sup_t$) is much stronger than pointwise (one $t$). The factor $4(m-1)$ is ``2 for the two-sided Hoeffding $\times$ 2(m-1) grid points,'' not a mysterious constant. You must send both $1/m\to 0$ and $\varepsilon\to 0$; fixing $m$ forever only proves $\limsup\sup|\widehat F_n-F|\le 1/m$. Do not take $\varepsilon_n$ as small as $1/\sqrt{n}$ with $m=n$ — the union-bound series may fail to converge.

**In words.** In words: finish the job. Part (g) says that if the uniform error is bigger than $1/m+\varepsilon$, then some grid point (value or left limit) must be more than $\varepsilon$ wrong. There are only finitely many such points; each has an exponential Hoeffding/McDiarmid tail; multiply by the count (union bound). Then let the grid get finer with $n$ ($m=n$) and choose $\varepsilon_n\to 0$ slowly enough that the failure probabilities still sum. Borel--Cantelli I gives: almost surely, for all large $n$, the uniform error is $\le 1/n+\varepsilon_n\to 0$. That is Glivenko--Cantelli. Pointwise a.s.\ from (f) was not enough by itself — the discretization was the missing upgrade.

**Warm-up.** Think of $m-1$ quantile points, each with a left and right evaluation: $2(m-1)$ one-dimensional averages. If the uniform error exceeds $1/m+\varepsilon$, at least one of those averages is off by more than $\varepsilon$.

**Step 1.** From (g), the event $\{\sup_t|\widehat F_n-F|>1/m+\varepsilon\}$ is contained in the event that some grid endpoint (value or left limit) deviates by more than $\varepsilon$. There are at most $2(m-1)$ such endpoints.


*Why containment: contrapositive of the discretization inequality.*

**Step 2.** Each fixed endpoint is an average of i.i.d.\ $[0,1]$ indicators (for a left limit, use $\mathbf{1}\{X_i<t_j\}$). Hoeffding/McDiarmid as in (e) gives probability $\le 2e^{-2n\varepsilon^2}$ per endpoint.


*Why the same tail: bounded differences still $1/n$ per coordinate.*

**Step 3.** Union bound: $\le 2(m-1)\cdot 2e^{-2n\varepsilon^2}=4(m-1)e^{-2n\varepsilon^2}$.


*Why union bound is acceptable: $m$ will grow only linearly in $n$, while the exponential is $e^{-2n\varepsilon^2}$.*

**Step 4.** Choose $m=n$ and $\varepsilon_n=n^{-1/4}$. Then $$\mathbb{P}\Bigl(\sup_t|\widehat F_n-F|>\tfrac1n+n^{-1/4}\Bigr)\le 4(n-1)e^{-2\sqrt n}\le 4n\,e^{-2\sqrt n}.$$ Summability: for $x\ge 0$, $e^x\ge x^6/720$ (one term of the exponential series), so with $x=2\sqrt n$, $e^{-2\sqrt n}\le 720/(64n^3)$ and $4n\,e^{-2\sqrt n}\le 45/n^2$, which is summable. Borel--Cantelli I gives: almost surely, $\sup_t|\widehat F_n-F|\le\frac1n+n^{-1/4}$ for all but finitely many $n$. Since $\frac1n+n^{-1/4}\to 0$, $\sup_t|\widehat F_n-F|\to 0$ almost surely.


*Why $\varepsilon_n$ cannot be too small: with $m=n$ the union bound has the factor $4n$, so one needs $\sum_n n\,e^{-2n\varepsilon_n^2}<\infty$. This holds if $2n\varepsilon_n^2\ge 3\log n$, i.e. $\varepsilon_n\ge\sqrt{3\log n/(2n)}$, because then $4n\,e^{-2n\varepsilon_n^2}\le 4/n^2$; it fails for $\varepsilon_n=1/\sqrt n$, where the terms are $4ne^{-2}$. So $\varepsilon_n$ must be at least of order $\sqrt{\log n/n}$; $n^{-1/4}$ is far above that. An alternative is to keep $m=k$ and $\varepsilon=1/k$ fixed, get $\limsup_n\sup_t|\widehat F_n-F|\le 2/k$ almost surely for each $k$, and intersect these countably many events.*

**Corner case.** Pointwise a.s.\ convergence from (f) does not automatically upgrade to uniform; you need the discretization + union bound. Problem 3 will show pointwise and uniform can diverge wildly.

**Putting it together.** Union bound gives $4(m-1)e^{-2n\varepsilon^2}$; with $m=n$ and BC I one obtains Glivenko--Cantelli: $\sup_t|\widehat F_n-F|\xrightarrow{a.s.}0$.


---

## Problem 2. Median of means (15)

Let $X_1,\dots,X_N$ be i.i.d.\ with mean $\mu$ and variance $\sigma^2\in(0,\infty)$. For (a)--(d) assume $N=km$ with $k$ odd. Split into $k$ blocks of size $m$, let $Y_j$ be the $j$-th block mean, and set $\hat\mu=\mathrm{median}(Y_1,\dots,Y_k)$.


### (a) Block moments


**Question.** Compute $\mathbb{E}Y_j$ and $\mathrm{Var}(Y_j)$, and show $\mathbb{P}(|Y_j-\mu|\ge 2\sigma/\sqrt{m})\le 1/4$.


*What is being asked.* Check that each block mean is unbiased with variance $\sigma^2/m$, and that ``being $2$ standard deviations off'' has probability at most $1/4$ by Chebyshev.

**Notation hint.** Samples $X_1,\dots,X_N$ are i.i.d.\ with unknown mean $\mu=\mathbb{E}X_i$ and finite variance $\sigma^2=\mathrm{Var}(X_i)\in(0,\infty)$. Split into $k$ blocks of length $m$ with $N=km$ and $k$ odd. The $j$-th block mean is $Y_j=\frac1m\sum_{i\in\text{block }j}X_i$. Chebyshev: $\mathbb{P}(|Y-\mathbb{E}Y|\ge t)\le\mathrm{Var}(Y)/t^2$. The threshold $2\sigma/\sqrt{m}$ is exactly two standard deviations of $Y_j$, because $\mathrm{Var}(Y_j)=\sigma^2/m$ so $\mathrm{sd}(Y_j)=\sigma/\sqrt{m}$.

*Watch the notation.* $N$ is the total sample size; $n$ is not used here. $k$ is the number of blocks; $m$ is the size of each block — easy to swap. $\sigma$ is the population standard deviation of one $X_i$, not of $Y_j$. The ``$2$'' in $2\sigma/\sqrt{m}$ is a design choice that forces Chebyshev's probability $\le 1/4$; a smaller constant would give a worse (larger) bad-block probability later.

**In words.** In words: median-of-means starts by chopping the data into several mini-experiments. Each mini-experiment's average $Y_j$ is still unbiased for $\mu$, but its variance is $\sigma^2/m$ instead of $\sigma^2$. Chebyshev then says: the chance that one block mean is more than two of its own standard deviations away from $\mu$ is at most $1/4$, and this holds for every distribution with finite variance — no sub-Gaussian assumption.

**Warm-up.** One block of $m$ samples: $Y=(X_1+\cdots+X_m)/m$. If $\sigma=1$, $m=100$, then $2\sigma/\sqrt{m}=0.2$, and Chebyshev says $\mathbb{P}(|Y-\mu|\ge 0.2)\le 1/4$.

**Step 1.** Linearity: $\mathbb{E}Y_j=\mu$. Independence inside the block: $\mathrm{Var}(Y_j)=\sigma^2/m$.


*Why this is the whole mean/variance computation: averages always shrink variance by $1/m$ under i.i.d.*

**Step 2.** Chebyshev: $\mathbb{P}(|Y_j-\mu|\ge t)\le\mathrm{Var}(Y_j)/t^2$. Set $t=2\sigma/\sqrt{m}$ to get $\le (\sigma^2/m)/(4\sigma^2/m)=1/4$.


*Why threshold $2\sigma/\sqrt{m}$: it is exactly two block-standard-deviations, forcing the tidy constant $1/4$.*

**Corner case.** Chebyshev is distribution-free and sharp in the worst case; for light tails the true probability is much smaller, but we only need $\le 1/4$.

**Putting it together.** $\mathbb{E}Y_j=\mu$, $\mathrm{Var}(Y_j)=\sigma^2/m$, and each block is ``bad'' with probability $\le 1/4$.


### (b) Bad-block indicators


**Question.** Let $Z_j=\mathbf{1}\{|Y_j-\mu|\ge 2\sigma/\sqrt{m}\}$. Prove the $Z_j$ are independent with $\mathbb{E}Z_j\le 1/4$.


*What is being asked.* Turn the geometric idea ``most blocks are good'' into independent Bernoulli random variables with mean at most $1/4$.

**Notation hint.** $Z_j=\mathbf{1}\{|Y_j-\mu|\ge 2\sigma/\sqrt{m}\}$ is the indicator that block $j$ is ``bad.'' So $Z_j\in\{0,1\}$ and $\mathbb{E}Z_j=\mathbb{P}(Z_j=1)\le 1/4$ by part (a). Independence of $(Z_1,\dots,Z_k)$ follows because the blocks use disjoint index sets of the underlying independent $X_i$'s: functions of disjoint independent groups remain independent.

*Watch the notation.* $Z_j$ is not the block mean — it is a yes/no bit about the block mean. $\mathbb{E}Z_j\le 1/4$ is an upper bound on a probability, not an equality. Independence here is across blocks $j$, not across samples inside a block (those were already independent by assumption).

**In words.** In words: rephrase ``a block looks suspicious'' as a Bernoulli coin flip with success probability at most $1/4$. Because different blocks see different independent samples, those coin flips are independent of each other. That turns a heavy-tailed mean-estimation problem into a bounded independent-bits problem that Hoeffding can handle.

**Warm-up.** Two disjoint blocks of i.i.d.\ data are independent as $\sigma$-algebras, so any functions of them — including the indicators $Z_1,Z_2$ — are independent.

**Step 1.** The blocks use disjoint sets of indices of the independent variables $X_1,\dots,X_N$. Grouping lemma: if $X_1,\dots,X_N$ are independent and $I_1,\dots,I_k$ are disjoint index sets, then the random vectors $(X_i)_{i\in I_1},\dots,(X_i)_{i\in I_k}$ are independent, and so are any measurable functions $h_j\bigl((X_i)_{i\in I_j}\bigr)$, one function per block. Each $Y_j$ is the average over block $I_j$ and $Z_j=\mathbf{1}\{|Y_j-\mu|\ge 2\sigma/\sqrt m\}$ is a function of $Y_j$, so $Z_1,\dots,Z_k$ are independent.


*Why independence is needed: the next step feeds the $Z_j$ into Hoeffding's inequality, which requires independent summands.*

**Step 2.** Each $Z_j\in\{0,1\}$ and $\mathbb{E}Z_j=\mathbb{P}(Z_j=1)\le 1/4$ by (a).


*Why this reduces heavy tails: whatever the law of $X_i$ (only finite variance), the bad-block problem is bounded Bernoulli.*

**Corner case.** If blocks overlapped, the $Z_j$ would not be independent and the Hoeffding step would need a different tool.

**Putting it together.** The $Z_j$ are independent Bernoullis with mean $\le 1/4$.


### (c) Median implies majority bad


**Question.** Prove $|\hat\mu-\mu|\ge 2\sigma/\sqrt{m}\ \Rightarrow\ \sum_{j=1}^k Z_j\ge (k+1)/2$.


*What is being asked.* Show that if the median of the block means is far from $\mu$, then a majority of blocks must themselves be far from $\mu$.

**Notation hint.** The median-of-means estimator is $\hat\mu=\mathrm{median}(Y_1,\dots,Y_k)$. Sort the block means as $Y_{(1)}\le Y_{(2)}\le\cdots\le Y_{(k)}$. When $k$ is odd, the median is the middle order statistic $Y_{(r)}$ with $r=(k+1)/2$. The claim is the implication $|\hat\mu-\mu|\ge 2\sigma/\sqrt{m}\ \Rightarrow\ \sum_{j=1}^k Z_j\ge(k+1)/2$: if the median is far from $\mu$, then at least a majority of blocks are themselves far from $\mu$.

*Watch the notation.* $\hat\mu$ (estimator) vs $\mu$ (truth) — the hat marks the data-dependent median. $Y_{(j)}$ with parentheses is the $j$-th smallest block mean, not the $j$-th block in original order $Y_j$. The threshold $(k+1)/2$ is a count of blocks, not a probability. The implication is one direction only: far median $\Rightarrow$ many bad blocks (used to upper-bound the failure probability).

**In words.** In words: picture the block means on the real line. If the middle one (the median) sits far to the right of $\mu$, then everything from the middle upward is at least that far right — that is already a majority of blocks. Same story to the left. So the only way the MoM estimator can fail by more than $2\sigma/\sqrt{m}$ is if a majority of blocks are individually bad. That reduces estimator failure to a majority-vote failure among the $Z_j$.

**Warm-up.** Odd $k=5$, threshold $\varepsilon=2\sigma/\sqrt{m}$. If at most $2$ blocks are bad, at least $3$ good $Y_j$ lie in $(\mu-\varepsilon,\mu+\varepsilon)$. The median of five numbers, three of which sit in an interval, cannot leave that interval.

**Step 1.** Let $\varepsilon=2\sigma/\sqrt m$ and sort the block means: $Y_{(1)}\le Y_{(2)}\le\cdots\le Y_{(k)}$. With $k$ odd the median is $\hat\mu=Y_{(r)}$ with $r=(k+1)/2$.


*Why odd $k$: the median is then one of the $Y_j$, with exactly $r-1$ values below it and $r-1$ above it in the sorted list.*

**Step 2.** Case $\hat\mu\ge\mu+\varepsilon$. For every $i\ge r$, $Y_{(i)}\ge Y_{(r)}=\hat\mu\ge\mu+\varepsilon$, so $|Y_{(i)}-\mu|\ge\varepsilon$ and the corresponding block has $Z=1$. There are $k-r+1=(k+1)/2$ indices $i\in\{r,\dots,k\}$, so $\sum_jZ_j\ge(k+1)/2$.


*Why the upper half: everything above the median is at least as far to the right as the median itself.*

**Step 3.** Case $\hat\mu\le\mu-\varepsilon$. For every $i\le r$, $Y_{(i)}\le\hat\mu\le\mu-\varepsilon$, so $|Y_{(i)}-\mu|\ge\varepsilon$ and $Z=1$ for these $r=(k+1)/2$ blocks. Again $\sum_jZ_j\ge(k+1)/2$.


*Symmetric argument with the lower half of the sorted list.*

**Step 4.** Since $|\hat\mu-\mu|\ge\varepsilon$ means exactly that one of the two cases holds, $$|\hat\mu-\mu|\ge\frac{2\sigma}{\sqrt m}\ \Longrightarrow\ \sum_{j=1}^kZ_j\ge\frac{k+1}{2}.$$


*The median acts as a majority vote on the real line: it can only be far from $\mu$ if a majority of the block means are far from $\mu$ on the same side.*

**Corner case.** For even $k$ the median is often defined as the average of the two middle values; that average can be far from $\mu$ while only $k/2$ blocks are bad, so the count $(k+1)/2$ needs odd $k$.

**Putting it together.** Median outside the $\varepsilon$-neighborhood $\Rightarrow$ at least $(k+1)/2$ bad blocks.


### (d) Exponential MoM tail


**Question.** Using Hoeffding, conclude $\mathbb{P}\big(|\hat\mu-\mu|\ge 2\sigma/\sqrt{m}\big)\le e^{-k/8}$.


*What is being asked.* Concentration for the median of means: the failure probability decays exponentially in the number of blocks $k$, not merely like $1/k$.

**Notation hint.** Hoeffding for independent $[0,1]$-bounded summands: $\mathbb{P}\big(\sum_j Z_j-\mathbb{E}\sum_j Z_j\ge t\big)\le\exp(-2t^2/k)$. Here $\mathbb{E}\sum Z_j\le k/4$ and the majority threshold is $(k+1)/2$, so the gap is at least $t=k/4$. Plugging in yields $\exp(-2(k/4)^2/k)=\exp(-k/8)$.

*Watch the notation.* The exponent $-k/8$ comes from $t=k/4$: $-2(k/4)^2/k=-2(k^2/16)/k=-k/8$. Losing a factor of $2$ in the algebra is a common mistake. This bound decays in $k$ (number of blocks), not in $m$ (block length). The constant $1/4$ from Chebyshev is load-bearing: if bad-block probability were $1/2$, the mean gap would vanish and this exponential bound would fail.

**In words.** In words: once failure of MoM implies ``majority of $Z_j$ equal 1,'' we have a biased-coin majority vote. Each coin is biased toward $0$ (bad chance $\le 1/4$), so the chance that a majority come up $1$ is exponentially small in the number of coins $k$. That exponential-in-$k$ tail is the whole point of median of means.

**Warm-up.** If each block is bad with probability $\le 1/4$, the chance that a majority are bad should be exponentially small in $k$ — like a biased coin majority vote.

**Step 1.** By (c), the bad event sits inside $\{\sum_j Z_j\ge(k+1)/2\}$. Note $\mathbb{E}\sum Z_j\le k/4$, so the threshold $(k+1)/2$ is at least roughly $k/4$ above the mean (for large $k$; precisely $(k+1)/2-k/4=(k+2)/4\ge k/4$).


*Why shift by $k/4$: Hoeffding needs a deviation parameter $t$ with $t\ge k/4$.*

**Step 2.** Hoeffding for independent $[0,1]$-bounded summands: $\mathbb{P}(\sum Z_j-\mathbb{E}\sum Z_j\ge t)\le e^{-2t^2/k}$. With $t=k/4$, get $e^{-2(k/4)^2/k}=e^{-k/8}$.


*Why Hoeffding applies: part (b) gave independence and boundedness; the mean gap gave $t$.*

**Corner case.** If the bad probability were $1/2$ instead of $1/4$, the mean gap would vanish and this exponential bound would fail — the constant $2$ in $2\sigma/\sqrt{m}$ is load-bearing.

**Putting it together.** $\mathbb{P}(|\hat\mu-\mu|\ge 2\sigma/\sqrt{m})\le e^{-k/8}$.


### (e) Finite-sample rate


**Question.** Now allow general $N$ and $\delta\in(0,1)$ with $N\ge 16\log(2/\delta)+4$. Choose the smallest odd $k\ge 8\log(2/\delta)$, set $m=\lfloor N/k\rfloor$, discard fewer than $k$ leftover samples. Prove that with probability at least $1-\delta$, $|\hat\mu-\mu|\le 10\sigma\sqrt{\log(2/\delta)/N}$. State the error rate in $N,\delta$.


*What is being asked.* Pick the number of blocks large enough for a $\delta$-tail, keep $m$ large enough for a small $\varepsilon=2\sigma/\sqrt{m}$, and read off the final high-probability rate.

**Notation hint.** Now $N$ is arbitrary (not necessarily $km$) and $\delta\in(0,1)$ is the allowed failure probability. Choose the smallest odd integer $k\ge 8\log(2/\delta)$, set $m=\lfloor N/k\rfloor$, and discard fewer than $k$ leftover samples. The final high-probability guarantee is: with probability at least $1-\delta$, $|\hat\mu-\mu|\le 10\sigma\sqrt{\log(2/\delta)/N}$. In big-O language the rate is $O\big(\sigma\sqrt{\log(1/\delta)/N}\big)$.

*Watch the notation.* $\log$ here is the natural logarithm matching the homework (any base only rescales constants). $\delta$ is a failure probability, so small $\delta$ means high confidence — and $\log(1/\delta)$ grows slowly. The constant $10$ is an artifact of flooring and the factors $2$ and $\sqrt 2$; the important shape is $\sigma\sqrt{\log(1/\delta)/N}$. Compare with Chebyshev on the plain mean, which pays $1/\sqrt{\delta}$ instead of $\sqrt{\log(1/\delta)}$.

**In words.** In words: pick enough blocks so that the exponential MoM tail $e^{-k/8}$ is at most about $\delta$; that forces $k$ on the order of $\log(1/\delta)$. With that many blocks, each block still has length $m\approx N/k$, so the per-block accuracy $2\sigma/\sqrt{m}$ becomes order $\sigma\sqrt{\log(1/\delta)/N}$. Throw away fewer than $k$ leftovers so all blocks have equal size. The payoff versus a plain empirical mean + Chebyshev is the replacement of a $1/\sqrt{\delta}$ blow-up by a mild $\sqrt{\log(1/\delta)}$ — crucial when you only assume finite variance.

**Warm-up.** Want failure $\le\delta$. From (d), $e^{-k/8}\le\delta/2$ forces $k\ge 8\log(2/\delta)$. Then $m\approx N/k$ gives $\varepsilon\asymp\sigma\sqrt{k/N}\asymp\sigma\sqrt{\log(1/\delta)/N}$.

**Step 1.** Let $k$ be the smallest odd integer $\ge 8\log(2/\delta)$. Then $k\le 8\log(2/\delta)+2$. The hypothesis $N\ge 16\log(2/\delta)+4$ yields $k\le N/2$.


*Why $k\le N/2$: we need room for block length $m=\lfloor N/k\rfloor\ge 2$ in the algebra below; more precisely $N/k\ge 2$ so $m\ge N/(2k)$ after flooring.*

**Step 2.** Set $m=\lfloor N/k\rfloor$. Since $N/k\ge 2$, one has $m\ge N/(2k)$. Apply (d) on $km\le N$ samples (discard $<k$ points): failure probability $\le e^{-k/8}\le\delta/2\le\delta$.


*Why discard leftovers: keeps equal block sizes; fewer than $k$ points cannot hurt the asymptotics.*

**Step 3.** On the good event, $|\hat\mu-\mu|<2\sigma/\sqrt m$. Write $L=\log(2/\delta)$. From $m\ge N/(2k)$ and $k\le 8L+2$, $$\frac{2\sigma}{\sqrt m}\le 2\sigma\sqrt{\frac{2k}{N}}\le 2\sigma\sqrt{\frac{2(8L+2)}{N}}=\sigma\sqrt{\frac{8(8L+2)}{N}}.$$ Now $8(8L+2)=64L+16\le 100L$ if and only if $L\ge 4/9$. Since $\delta<1$, $L=\log(2/\delta)>\log 2\approx 0.693>4/9$. Hence $\frac{2\sigma}{\sqrt m}\le\sigma\sqrt{100L/N}=10\sigma\sqrt{\log(2/\delta)/N}$.


*Where the $10$ comes from: it absorbs the factor $\sqrt 2$ from flooring, the factor $2$ in the threshold $2\sigma/\sqrt m$, and the $+2$ in the bound on $k$; the only fact needed is $\log(2/\delta)\ge 4/9$.*

**Corner case.** Compared with a plain empirical mean + Chebyshev, MoM replaces a $1/\sqrt{\delta}$ blow-up by $\sqrt{\log(1/\delta)}$. That is the point of the estimator under only finite variance.

**Putting it together.** With prob.\ $\ge 1-\delta$, $|\hat\mu-\mu|\le 10\sigma\sqrt{\log(2/\delta)/N}$; rate $O\big(\sigma\sqrt{\log(1/\delta)/N}\big)$.


---

## Problem 3. Infinitely many coins (15)

Infinitely many fair coins. At stage $i=1,2,\dots$ toss all coins independently; $X_{i,j}\in\{0,1\}$ is the $i$-th toss of coin $j$, with $\mathbb{P}(X_{i,j}=1)=1/2$. Write $\widehat p_n(j)=\frac1n\sum_{i=1}^n X_{i,j}$.


### (a) Simultaneous LLN


**Question.** Using Hoeffding and Borel--Cantelli I, show that almost surely, for every $j\ge 1$, $\widehat p_n(j)\to 1/2$.


*What is being asked.* Prove a strong law for every coin at once: countable many almost-sure statements still leave an almost-sure statement.

**Notation hint.** There are infinitely many fair coins, indexed by $j=1,2,3,\dots$. At round $i=1,2,\dots$ every coin is tossed independently. $X_{i,j}\in\{0,1\}$ is the result of toss $i$ for coin $j$, with $\mathbb{P}(X_{i,j}=1)=1/2$. The empirical heads rate of coin $j$ after $n$ rounds is $\widehat p_n(j)=\frac1n\sum_{i=1}^n X_{i,j}$. Simultaneous LLN: there is a single probability-$1$ set of worlds on which, for every $j$, $\widehat p_n(j)\to 1/2$ as $n\to\infty$.

*Watch the notation.* The index order in $X_{i,j}$ is (time, coin) — do not swap them. $\widehat p_n(j)$ is a sequence in $n$ for each fixed $j$; the $j$ is not going to infinity here. ``Simultaneous'' means one null set works for all coins at once, which uses that there are countably many coins. This is still pointwise in $j$, not uniform in $j$.

**In words.** In words: each single coin is an ordinary fair Bernoulli average, so Hoeffding + Borel--Cantelli give a strong law for that coin. To do every coin at once, take the null set $N_j$ where coin $j$ fails and form $\bigcup_j N_j$. A countable union of null sets is still null. Outside that big null set, every coin converges. Countability of the coin index is essential — an uncountable family of null sets can cover everything.

**Warm-up.** Coin $j=1$ alone is the ordinary SLLN for fair Bernoulli averages. The new issue is doing it for coins $1,2,3,\dots$ on one probability space.

**Step 1.** Fix a coin $j$ and $\varepsilon>0$. Hoeffding's inequality for the average of $n$ independent fair $\{0,1\}$ tosses gives $\mathbb{P}(|\widehat p_n(j)-\tfrac12|\ge\varepsilon)\le 2e^{-2n\varepsilon^2}$, and $\sum_n 2e^{-2n\varepsilon^2}<\infty$ (a geometric series with ratio $e^{-2\varepsilon^2}<1$). Borel--Cantelli I gives $\mathbb{P}(|\widehat p_n(j)-\tfrac12|\ge\varepsilon\text{ i.o.})=0$. Apply this with $\varepsilon=1/r$ for each $r\in\mathbb{N}$: the event $N_j=\bigcup_{r\ge 1}\{|\widehat p_n(j)-\tfrac12|\ge 1/r\text{ i.o.}\}$ is a countable union of null sets, hence null, and exactly as in 1(f) it equals $\{\widehat p_n(j)\not\to\tfrac12\}$. So $\widehat p_n(j)\to\tfrac12$ almost surely.


*Why $\varepsilon=1/r$: Borel--Cantelli handles one tolerance at a time, and countably many tolerances are enough to describe convergence.*

**Step 2.** Let $N_j$ be the null set where coin $j$ fails. Then $\bigcup_{j=1}^\infty N_j$ is a countable union of null sets, hence null. On its complement, every coin converges.


*Why countable union works: this is simultaneous pointwise convergence over a countable index set — still not uniformity in $j$.*

**Corner case.** If there were uncountably many coins, the union of null sets could be the whole space; countability is essential.

**Putting it together.** a.s., for all $j$, $\widehat p_n(j)\to 1/2$ (simultaneous pointwise LLN).


### (b) All-heads coin


**Question.** Prove that for every $n\ge 1$, almost surely there exists a coin that landed heads in all of the first $n$ rounds.


*What is being asked.* With infinitely many independent coins, even an exponentially rare $n$-head streak must occur somewhere.

**Notation hint.** Fix a round-horizon $n\ge 1$. For one coin, the chance of heads in all of the first $n$ tosses is $2^{-n}$. Among the first $m$ coins, independence gives $\mathbb{P}(\text{none of them is all-heads})=(1-2^{-n})^m$. Let $E$ be the event that at least one coin (among infinitely many) is all-heads in those $n$ rounds, and $E_m\subseteq E$ the same event restricted to the first $m$ coins.

*Watch the notation.* Here $n$ is fixed (the length of the streak) while $m\to\infty$ (how many coins you look at). Do not send $n\to\infty$ in this part. $(1-2^{-n})^m\to 0$ uses $0\le 1-2^{-n}<1$, not a Law of Large Numbers. ``Almost surely there exists a coin'' is $\exists j$ depending on the world and on $n$ — that $j$ may be huge.

**In words.** In words: an all-heads streak of length $n$ is exponentially rare for any one coin, but you have as many coins as you want. Look at the first $m$ coins; the chance that none of them shows the streak is $(1-2^{-n})^m$, which goes to $0$ as $m\to\infty$. Therefore the chance that some coin somewhere shows the streak must be $1$. Infinity is doing real work: with only $2^n$ coins the complementary probability is about $e^{-1}$, not negligible.

**Warm-up.** Probability that coin $1$ is all heads in $n$ tosses is $2^{-n}$. That is tiny, but we have as many coins as we want.

**Step 1.** For a fixed coin, $\mathbb{P}(\text{$n$ heads})=2^{-n}$. Among the first $m$ coins, independence gives $\mathbb{P}(\text{none all-heads})=(1-2^{-n})^m$.


*Why first $m$ coins: a finite calculation, then send $m\to\infty$.*

**Step 2.** Let $E$ be the event that some coin is all heads in the first $n$ rounds and $E_m\subseteq E$ the event that one of the first $m$ coins is. By monotonicity, for every $m$, $$\mathbb{P}(E)\ge\mathbb{P}(E_m)=1-(1-2^{-n})^m.$$ Since $0\le 1-2^{-n}<1$, $(1-2^{-n})^m\to 0$ as $m\to\infty$, so $\mathbb{P}(E)\ge 1$, i.e. $\mathbb{P}(E)=1$.


*Why the inclusion: $E$ involves infinitely many coins, so its probability is computed through the finite events $E_m$ inside it.*

**Corner case.** For finite $m=2^{n}$ coins the complementary probability is about $e^{-1}$, not negligible. Infinity is doing real work.

**Putting it together.** For each $n$, a.s.\ some coin has $n$ initial heads.


### (c) Uniform failure vs pointwise success


**Question.** Conclude that a.s., for every $n\ge 1$, $\sup_{j\ge 1}|\widehat p_n(j)-1/2|=1/2$. Explain why this does not contradict (a), and what differs between simultaneous pointwise and uniform convergence.


*What is being asked.* Exhibit a large gap between ``each coin settles'' and ``the worst coin at sample size $n$ settles.''

**Notation hint.** The worst-coin deviation at sample size $n$ is $\sup_{j\ge 1}|\widehat p_n(j)-1/2|$. On the probability-$1$ event of part (b), some coin has $\widehat p_n(j)=1$, hence distance exactly $1/2$ from $1/2$. Since every empirical rate lies in $[0,1]$, no coin can be farther than $1/2$ from $1/2$, so the supremum equals $1/2$ exactly. Intersecting over all $n$ keeps a single probability-$1$ set.

*Watch the notation.* $\sup_j$ lets the maximizing coin $j_n$ depend on $n$. That is the difference between pointwise and uniform. Part (a) fixes $j$ first, then sends $n\to\infty$. Part (c) fixes $n$ first, then looks at the worst $j$. These two quantifier orders are not interchangeable. Uniform convergence would require $\sup_j|\widehat p_n(j)-1/2|\to 0$, which fails spectacularly here.

**In words.** In words: every fixed coin eventually behaves, but at every finite $n$ there is always some wild coin that has been all heads so far, keeping the worst-case deviation pinned at $1/2$. There is no contradiction with (a): the wild coin is allowed to change with $n$ and run off to infinity. This is the same moral as in learning theory — concentration for each fixed hypothesis $h$ does not control a data-dependent ERM $\hat h$. You need uniform convergence over a class.

**Warm-up.** On the event of (b), some coin has $\widehat p_n(j)=1$, whose distance to $1/2$ is exactly $1/2$. So the supremum over coins is pinned at $1/2$.

**Step 1.** Part (b) gives, for each $n$, an event $\Omega_n$ of probability $1$ on which some coin $j$ has $\widehat p_n(j)=1$, so $|\widehat p_n(j)-\tfrac12|=\tfrac12$. For every coin, $\widehat p_n(j)\in[0,1]$, so $|\widehat p_n(j)-\tfrac12|\le\tfrac12$. Hence $\sup_j|\widehat p_n(j)-\tfrac12|=\tfrac12$ exactly on $\Omega_n$. The intersection $\bigcap_n\Omega_n$ has probability $1$, since its complement $\bigcup_n\Omega_n^c$ is a countable union of null sets.


*Why intersect over $n$: one null set is needed outside of which the claim holds for every sample size simultaneously.*

**Step 2.** No contradiction with (a): in (a) the coin index $j$ is fixed before $n\to\infty$. In the supremum, the maximizing coin $j_n$ is allowed to depend on $n$ and can run off to infinity.


*Why this matters in learning theory: pointwise concentration of $\widehat R_n(h)$ for each fixed $h$ does not control $\widehat R_n(\hat h)$ for a data-dependent ERM — you need uniform convergence.*

**Corner case.** Uniform convergence would say $\sup_j|\widehat p_n(j)-1/2|\to 0$. Here the supremum is stuck at $1/2$ forever, while every fixed coordinate goes to $0$ deviation.

**Putting it together.** a.s.\ $\sup_j|\widehat p_n-1/2|=1/2$ for every $n$; pointwise $\neq$ uniform.


---

## Problem 4. Coloring a random graph (15)

Let $G\sim G(n,p)$ be an Erd\H{o}s--R\'enyi graph and $\chi(G)$ its chromatic number.


### (a) $\chi$ Lipschitz in a vertex


**Question.** Prove that for every vertex $v$, $\chi(G-v)\le\chi(G)\le\chi(G-v)+1$. Deduce that changing the edges incident to one vertex changes $\chi$ by at most $1$.


*What is being asked.* Show chromatic number is extremely stable under local edge edits at a single vertex.

**Notation hint.** $G\sim G(n,p)$ is the Erd\H{o}s--R\'enyi random graph on $n$ vertices: each possible edge appears independently with probability $p$. The chromatic number $\chi(G)$ is the smallest number of colors needed so that every edge joins two differently colored vertices. $G-v$ is the induced subgraph on all vertices except $v$ (delete $v$ and every edge touching $v$). The Lipschitz claim: if two graphs differ only in edges incident to one vertex, their chromatic numbers differ by at most $1$.

*Watch the notation.* $\chi(G)$ is an integer graph parameter, not a random color assignment. $G-v$ is not ``$G$ minus a number $v$'' — it is vertex deletion. ``Edges incident to $v$'' means the whole star at $v$, not a single edge. The inequality $\chi(G-v)\le\chi(G)\le\chi(G-v)+1$ is deterministic for every graph, then applied to the random $G$.

**In words.** In words: any proper coloring of $G$ remains proper when you forget $v$, so $G-v$ cannot need more colors than $G$. Conversely, take an optimal coloring of $G-v$ and give $v$ a brand-new color — that always works, so $G$ needs at most one more color than $G-v$. Therefore editing only the edges that touch one vertex can move $\chi$ by at most $1$. That local stability is what McDiarmid will use.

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


*What is being asked.* Set up the vertex-exposure representation so McDiarmid applies to $\chi(G)$.

**Notation hint.** Vertex exposure: for $i=1,\dots,n$, the coordinate $Z_i$ encodes all edges between vertex $i$ and the earlier vertices $\{1,\dots,i-1\}$ (so $Z_1$ is empty). These $Z_i$ are independent because they are functions of disjoint sets of independent edge bits. The whole graph — hence $\chi(G)$ — is a deterministic function $g(Z_1,\dots,Z_n)$. The McDiarmid constants satisfy $c_i\le 1$ because changing $Z_i$ only edits edges at vertex $i$.

*Watch the notation.* $Z_i$ is a whole bundle of edge bits, not a single Bern$(p)$. Independence is across the bundles $Z_i$, which comes from disjoint supports. Edge-exposure (one edge at a time) would also give $c_e\le 1$ but with $\binom{n}{2}$ coordinates and a much worse $\sum c^2$. Vertex exposure is the right granularity.

**In words.** In words: reveal the random graph by walking through vertices and exposing each vertex's edges backward to earlier vertices. Those reveal-steps are independent. Chromatic number is a function of all those steps. Changing one step only rewires one vertex's incident edges, so by part (a) $\chi$ moves by at most $1$. That is the bounded-difference setup McDiarmid needs.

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


*What is being asked.* Apply McDiarmid's inequality with the constants from (b).

**Notation hint.** McDiarmid's inequality: $\mathbb{P}(|g-\mathbb{E}g|\ge t)\le 2\exp\big(-2t^2/\sum_i c_i^2\big)$. With $c_i\le 1$ we have $\sum_i c_i^2\le n$, and the bound becomes $2e^{-2t^2/n}$. (Since $Z_1$ encodes no edges one could use $n-1$, but replacing by the larger $n$ only weakens the bound slightly and matches the homework.)

*Watch the notation.* The concentration width is order $\sqrt{n}$, independent of $p$. The edge probability $p$ affects $\mathbb{E}\chi(G)$, not the McDiarmid Lipschitz constants. This does not prove concentration on a scale smaller than $\sqrt{n}$. The same argument works for other $1$-Lipschitz-in-a-vertex parameters (clique number, independence number, \ldots).

**In words.** In words: plug the constants from (b) into McDiarmid. Chromatic number concentrates in a window of width about $\sqrt{n}$ around its mean, with Gaussian-type tails. The randomness of edges is already packaged inside the independent coordinates $Z_i$; once you have bounded differences, you do not need a second argument about $p$.

**Warm-up.** McDiarmid reminder: $\mathbb{P}(|g-\mathbb{E}g|\ge t)\le 2\exp\big(-2t^2/\sum c_i^2\big)$. Here $\sum c_i^2\le n$.

**Step 1.** McDiarmid's inequality: if $Z_1,\dots,Z_n$ are independent and $g$ changes by at most $c_i$ when only $Z_i$ changes, then $\mathbb{P}(|g-\mathbb{E}g|\ge t)\le 2\exp(-2t^2/\sum_ic_i^2)$. From (b), $c_i\le 1$, so $\sum_{i=1}^nc_i^2\le n$ ($Z_1$ encodes no edges, so in fact $c_1=0$ and the sum is at most $n-1$). The bound $2\exp(-2t^2/s)$ increases with $s$, so replacing $\sum_ic_i^2$ by the larger number $n$ gives $\mathbb{P}(|\chi(G)-\mathbb{E}\chi(G)|\ge t)\le 2e^{-2t^2/n}$.


*Why the width ignores $p$: the bounded differences come from graph combinatorics, not from the edge probability; only $\mathbb{E}\chi$ depends on $p$.*

**Corner case.** The same argument applies to any graph parameter that changes by at most $1$ when the edges at one vertex are changed, for example the clique number or the independence number. It does not give concentration on a scale smaller than $\sqrt n$.

**Putting it together.** $\mathbb{P}(|\chi-\mathbb{E}\chi|\ge t)\le 2e^{-2t^2/n}$.


---

## Problem 5. How many peaks in a random sequence? (20 · bonus)

Let $n\ge 3$ and $X_1,\dots,X_n$ i.i.d.\ Uniform$[0,1]$. Index $i\in\{2,\dots,n-1\}$ is a peak if $X_{i-1}<X_i>X_{i+1}$. Let $P_n$ be the number of peaks.


### (a) Expectation


**Question.** Compute the probability that index $i$ is a peak, and conclude $\mathbb{E}P_n=(n-2)/3$.


*What is being asked.* Use exchangeability of continuous i.i.d.\ triples: every ordering is equally likely.

**Notation hint.** $X_1,\dots,X_n$ are i.i.d.\ Uniform on $[0,1]$ with $n\ge 3$. Interior index $i\in\{2,\dots,n-1\}$ is a peak when $X_{i-1}<X_i>X_{i+1}$ (strictly larger than both neighbors). $P_n=\sum_{i=2}^{n-1}\mathbf{1}_{\{i\text{ is a peak}\}}$ counts how many peaks appear. Linearity of expectation: $\mathbb{E}\sum I_i=\sum\mathbb{E}I_i$ even when the $I_i$ are dependent.

*Watch the notation.* Endpoints $i=1$ and $i=n$ are never peaks in this definition — only interior indices. Continuous Uniform$[0,1]$ makes ties probability zero, so $<$ vs $\le$ does not matter. $\mathbb{E}P_n=(n-2)/3$ is an expectation, not an almost-sure statement (that comes in (d)).

**In words.** In words: look at three consecutive samples. Because they are i.i.d.\ continuous, all $3!=6$ orderings are equally likely, and exactly two of those six put the largest value in the middle. So each interior site is a peak with probability $1/3$. There are $n-2$ interior sites; linearity adds the expectations even though neighboring peak indicators share variables and are dependent.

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


*What is being asked.* Establish the bounded-difference constants $c_i=3$ for $P_n$ as a function of $(X_1,\dots,X_n)$.

**Notation hint.** The peak indicator at site $j$ is a function only of the window $(X_{j-1},X_j,X_{j+1})$. The coordinate $X_i$ appears in those windows only for centers $j\in\{i-1,i,i+1\}$ (intersected with $\{2,\dots,n-1\}$). Therefore changing one $X_i$ can flip at most three peak indicators, i.e.\ $|\Delta P_n|\le 3$. In McDiarmid language the bounded-difference constants are $c_i=3$.

*Watch the notation.* $c_i=3$ is an absolute change in the count $P_n$, not a probability. At the boundary, changing $X_1$ can affect only the peak at index $2$, so the true $c_1$ is $\le 1$; using $c_i=3$ for every $i$ is a convenient overestimate that slightly weakens the later tail.

**In words.** In words: peaks are a sliding window of width three. One sample sits in at most three such windows, so rewriting that one sample can change the peak count by at most three. That local Lipschitz property is all McDiarmid needs — you do not have to understand the dependence graph beyond this worst-case change.

**Warm-up.** Peak status at site $j$ depends only on the triple $(X_{j-1},X_j,X_{j+1})$. The coordinate $X_i$ appears in at most the triples centered at $i-1,i,i+1$.

**Step 1.** The indicator that $j$ is a peak is a function of $(X_{j-1},X_j,X_{j+1})$ only (for $j\in\{2,\dots,n-1\}$).


*Why locality: peaks are a sliding-window property of width $3$.*

**Step 2.** The variable $X_i$ appears in those windows only for $j\in\{i-1,i,i+1\}$ (intersected with the legal range). Hence at most three indicators can flip, so $|\Delta P_n|\le 3$.


*Why $c_i=3$: McDiarmid constant is the worst-case absolute change.*

**Corner case.** At the boundary, e.g.\ changing $X_1$ can affect only the peak at index $2$, so $c_1\le 1$; using $c_i=3$ uniformly is a convenient overestimate.

**Putting it together.** Changing one $X_i$ changes $P_n$ by at most $3$.


### (c) Concentration


**Question.** Prove $\mathbb{P}\big(|P_n-(n-2)/3|\ge t\big)\le 2\exp\big(-2t^2/(9n)\big)$.


*What is being asked.* Feed $c_i=3$ into McDiarmid.

**Notation hint.** McDiarmid with every $c_i=3$ gives $\sum_i c_i^2=9n$. Centering at $\mathbb{E}P_n=(n-2)/3$ yields $\mathbb{P}\big(|P_n-(n-2)/3|\ge t\big)\le 2\exp\big(-2t^2/(9n)\big)$.

*Watch the notation.* The $9$ in the denominator is $3^2$ from $c_i=3$. Writing $2t^2/9n$ without parentheses is the same as $2t^2/(9n)$, not $(2t^2/9)n$. This bound does not require independence of peak indicators — that is why we use McDiarmid instead of a Chernoff bound on a sum of dependent Bernoullis.

**In words.** In words: feed the Lipschitz constants into McDiarmid. Even though peaks overlap and are dependent, the number of peaks still concentrates exponentially around its mean $(n-2)/3$, with width on the order of $\sqrt{n}$.

**Warm-up.** With $c_i=3$ for all $i$, $\sum c_i^2=9n$, so the McDiarmid exponent is $-2t^2/(9n)$.

**Step 1.** McDiarmid with $\sum c_i^2=9n$ and centering at $\mathbb{E}P_n=(n-2)/3$ yields the stated tail.


*Why not Chernoff on dependent indicators: dependence is messy; bounded differences ignore dependence structure beyond the Lipschitz constants.*

**Corner case.** A Bernstein-type bound could exploit variance $O(n)$, but McDiarmid is what the homework asks for.

**Putting it together.** McDiarmid gives $2\exp(-2t^2/(9n))$.


### (d) a.s.\ law of large numbers


**Question.** Using Borel--Cantelli, prove $P_n/n\xrightarrow{a.s.}1/3$.


*What is being asked.* Combine the expectation asymptotics with summable concentration tails.

**Notation hint.** We want $P_n/n\xrightarrow{a.s.}1/3$. First $\mathbb{E}P_n/n=(n-2)/(3n)\to 1/3$. Choose deviations $t_n=n^{2/3}$ so that $t_n/n=n^{-1/3}\to 0$ while part (c) gives $\mathbb{P}(|P_n-\mathbb{E}P_n|\ge t_n)\le 2\exp(-2n^{1/3}/9)$, which is summable. Borel--Cantelli I then upgrades concentration to almost-sure convergence of the noise term.

*Watch the notation.* $P_n/n\to 1/3$ is a law of large numbers for a dependent sequence; you cannot quote the classical i.i.d.\ SLLN directly. The specific exponent $2/3$ in $t_n=n^{2/3}$ is a convenient choice — any $t_n=n^{1/2+\eta}$ with $\eta>0$ works. Summability is about $\sum_n\mathbb{P}(\text{bad}_n)<\infty$, not about the bad events being independent.

**In words.** In words: the expected fraction of peaks goes to $1/3$. Choose a deviation window that is large enough for the McDiarmid probabilities to be summable, but still $o(n)$ so that after dividing by $n$ the noise vanishes. Borel--Cantelli says almost surely only finitely many $n$ escape that window. Therefore $P_n/n\to 1/3$ almost surely, dependence and all.

**Warm-up.** Choose deviations $t_n=n^{2/3}$. Then $t_n/n\to 0$ while $\exp(-2t_n^2/(9n))=\exp(-2n^{1/3}/9)$ is summable.

**Step 1.** First, $\mathbb{E}P_n/n=(n-2)/(3n)\to 1/3$.


*Why start with means: a.s.\ convergence of $P_n/n$ will follow from means plus a.s.\ vanishing noise.*

**Step 2.** Set $t_n=n^{2/3}$. Part (c) gives $\mathbb{P}(|P_n-\mathbb{E}P_n|\ge t_n)\le 2\exp(-2n^{1/3}/9)$. Summability: $e^x\ge x^6/720$ for $x\ge 0$, so with $x=2n^{1/3}/9$, $$2\exp(-2n^{1/3}/9)\le\frac{2\cdot 720}{(2/9)^6\,n^2},$$ which is summable in $n$.


*Why this $t_n$: any $t_n=n^{1/2+\eta}$ with $\eta>0$ works, since then the exponent is a positive power of $n$; $2/3$ is a concrete choice.*

**Step 3.** Borel--Cantelli I: almost surely $|P_n-\mathbb{E}P_n|<n^{2/3}$ for all but finitely many $n$, so $|P_n-\mathbb{E}P_n|/n<n^{-1/3}$ eventually and $(P_n-\mathbb{E}P_n)/n\to 0$ almost surely. Combined with $\mathbb{E}P_n/n\to 1/3$ from Step 1, $P_n/n\to 1/3$ almost surely.


*Why Borel--Cantelli again: an exponential tail at a polynomial deviation is summable, which is the standard route to almost-sure convergence without independence of the summands.*

**Corner case.** Dependence between peak indicators would obstruct a naive i.i.d.\ SLLN; McDiarmid bypasses that.

**Putting it together.** $P_n/n\xrightarrow{a.s.}1/3$.


---

## Problem 6. Amplifying randomized algorithms (15)

A randomized algorithm for a YES/NO decision problem is correct with probability at least $1/2+\gamma$ for some $\gamma\in(0,1/2)$. Run it independently $N$ times ($N$ odd) and take majority.


### (a) Majority vs $S_N$


**Question.** Let $X_i$ indicate correctness of the $i$-th run and $S_N=\sum_{i=1}^N X_i$. Show $\mathbb{E}S_N\ge N(1/2+\gamma)$, and that majority errs iff $S_N<N/2$.


*What is being asked.* Translate majority vote into a statement about a binomial-type sum.

**Notation hint.** A randomized algorithm for a YES/NO problem is correct with probability at least $1/2+\gamma$, where the advantage satisfies $0<\gamma<1/2$. Run it independently $N$ times with $N$ odd; let $X_i$ indicate that run $i$ was correct, and set $S_N=\sum_{i=1}^N X_i$. Majority vote errs if and only if fewer than half the runs are correct, i.e.\ $S_N<N/2$ (no ties because $N$ is odd).

*Watch the notation.* $\gamma$ is an advantage over $1/2$, not the whole success probability. $X_i$ is correctness of a run, not the YES/NO answer itself. $S_N<N/2$ is a strict inequality; with odd $N$ one never has $S_N=N/2$. Independence of runs is assumed here and used heavily in (b)--(d).

**In words.** In words: translate ``majority of independent runs'' into arithmetic on a sum of indicator variables. Each run contributes at least $1/2+\gamma$ to the expected number of correct runs, so $\mathbb{E}S_N\ge N/2+N\gamma$. Majority is wrong exactly when the correct runs are a minority, i.e.\ when $S_N$ falls below $N/2$.

**Warm-up.** If each run is a coin with bias $\gamma$ toward truth, majority fails only when the number of correct runs is a minority.

**Step 1.** Each $\mathbb{E}X_i\ge 1/2+\gamma$, so linearity yields $\mathbb{E}S_N\ge N(1/2+\gamma)$.


*Why linearity: even without identical distributions, the lower bound adds.*

**Step 2.** For odd $N$ there is no tie. Majority returns the wrong answer precisely when fewer than half the runs are correct, i.e.\ $S_N<N/2$.


*Why odd $N$: avoids defining a tie-breaking rule.*

**Corner case.** If $N$ were even, $S_N=N/2$ would need a separate convention; the homework excludes that.

**Putting it together.** $\mathbb{E}S_N\ge N(1/2+\gamma)$; majority errs iff $S_N<N/2$.


### (b) Hoeffding tail


**Question.** Prove $\mathbb{P}(\text{majority error})\le e^{-2N\gamma^2}$.


*What is being asked.* One-sided Hoeffding: the sum would have to fall at least $N\gamma$ below its mean.

**Notation hint.** One-sided Hoeffding for independent $[0,1]$ variables: $\mathbb{P}(S_N-\mathbb{E}S_N\le -t)\le e^{-2t^2/N}$. On the majority-error event one has $S_N-\mathbb{E}S_N\le N/2-\mathbb{E}S_N\le -N\gamma$, so take $t=N\gamma$ and obtain $e^{-2N\gamma^2}$.

*Watch the notation.* This is a lower-tail bound (error is falling below the mean), so the one-sided form is the right one; quoting a two-sided $2e^{-\cdots}$ is slightly looser but the homework's $e^{-2N\gamma^2}$ is the sharp one-sided statement. If $\gamma=0$ the bound becomes $1$ and correctly refuses to amplify a fair coin. The exponent has $\gamma^2$, not $\gamma$.

**In words.** In words: to fool majority, the number of correct runs has to sit at least $N\gamma$ below its mean. Hoeffding says such a large downward swing is exponentially unlikely in $N\gamma^2$. That is why repetition amplifies a slight advantage $\gamma$ into an arbitrarily small error probability.

**Warm-up.** Mean is at least $N/2+N\gamma$; error needs $S_N<N/2$, a gap of more than $N\gamma$.

**Step 1.** On the error event, $S_N-\mathbb{E}S_N\le N/2-\mathbb{E}S_N\le -N\gamma$.


*Why $\le -N\gamma$: plug in the mean lower bound from (a).*

**Step 2.** Hoeffding's inequality for independent $[0,1]$ variables: $\mathbb{P}(S_N-\mathbb{E}S_N\le -t)\le e^{-2t^2/N}$. With $t=N\gamma$, get $e^{-2N\gamma^2}$.


*Why one-sided form: majority error is only a lower tail event.*

**Corner case.** If correctness probability is exactly $1/2$, then $\gamma=0$ and the bound is $1$, correctly refusing to amplify a fair coin.

**Putting it together.** Majority error probability $\le e^{-2N\gamma^2}$.


### (c) Sample complexity


**Question.** Conclude that any odd $N\ge\frac1{2\gamma^2}\log\frac1\varepsilon$ yields success probability at least $1-\varepsilon$.


*What is being asked.* Invert the exponential tail to read off how many repetitions are enough.

**Notation hint.** Solve $e^{-2N\gamma^2}\le\varepsilon$ for the number of runs: $N\ge\frac1{2\gamma^2}\log\frac1\varepsilon$. Then take the smallest odd integer at least that large. The resulting majority vote is correct with probability at least $1-\varepsilon$.

*Watch the notation.* $\varepsilon$ here is the target error probability of the amplified algorithm, not the Hoeffding deviation parameter from earlier parts of the course. The cost is logarithmic in $1/\varepsilon$ and quadratic in $1/\gamma$. ``Smallest odd integer'' is only to keep the no-tie convention from (a).

**In words.** In words: invert the exponential tail. Exponential decay in $N$ becomes a logarithmic sample complexity in the desired confidence. That $\Theta(\gamma^{-2}\log(1/\varepsilon))$ repetition count is the standard amplification cost for bounded-advantage randomized decision algorithms.

**Warm-up.** Solve $e^{-2N\gamma^2}\le\varepsilon$ for $N$.

**Step 1.** Need $e^{-2N\gamma^2}\le\varepsilon$, i.e.\ $N\ge\frac1{2\gamma^2}\log\frac1\varepsilon$. Take the smallest odd integer at least this large.


*Why logarithmic in $1/\varepsilon$: exponential tails invert to logs — the usual amplification cost.*

**Corner case.** The dependence $1/\gamma^2$ is information-theoretically of the right order for distinguishing bias $\gamma$ from zero.

**Putting it together.** Odd $N\ge\frac1{2\gamma^2}\log(1/\varepsilon)$ suffices for success probability $\ge 1-\varepsilon$.


### (d) Why independence?


**Question.** Why is independence of the runs necessary for this argument?


*What is being asked.* Locate exactly where the proof used independence, and give a counterexample intuition when it fails.

**Notation hint.** Independence enters Hoeffding when the moment generating function factors: $\mathbb{E}e^{\lambda(S_N-\mathbb{E}S_N)}=\prod_{i=1}^N\mathbb{E}e^{\lambda(X_i-\mathbb{E}X_i)}$. Without mutual independence that product formula fails. If all runs share the same randomness then $X_1=\cdots=X_N$ and majority error stays $1/2-\gamma$ for every $N$. Pairwise independence still kills covariances, so Chebyshev gives only $\mathbb{P}(\text{error})\le 1/(4N\gamma^2)$ — polynomial, not exponential.

*Watch the notation.* Mutual independence (all $N$ together) is what the MGF proof uses; pairwise independence (every pair) is strictly weaker and only yields variance bounds. ``Same random seed'' is a dependence so strong that $S_N\in\{0,N\}$. Do not say ``Hoeffding never needs independence'' — its standard proof does.

**In words.** In words: repetition amplifies only when each run brings fresh randomness. If you replay the identical random bits, majority of $N$ copies is just one copy. The exponential $e^{-2N\gamma^2}$ comes from multiplying $N$ separate MGF factors; that multiplication is independence. With only pairwise independence you can still get a $1/N$ Chebyshev bound, but you lose the exponential and therefore the logarithmic sample complexity.

**Warm-up.** If every run reuses the same random seed, all $N$ runs return the same answer, so the majority of $N$ runs is just one run.

**Step 1.** Where independence is used. Hoeffding's inequality for $S_N=\sum_iX_i$ is proved by bounding $\mathbb{E}e^{\lambda(S_N-\mathbb{E}S_N)}$, and the proof uses $\mathbb{E}e^{\lambda(S_N-\mathbb{E}S_N)}=\prod_{i=1}^N\mathbb{E}e^{\lambda(X_i-\mathbb{E}X_i)}$, which holds because $X_1,\dots,X_N$ are mutually independent. Without it, the moment generating function of the sum does not factor and the bound $e^{-2N\gamma^2}$ is not available.


*Why this step is the crux: the exponential decay in $N$ comes entirely from multiplying $N$ separate factors.*

**Step 2.** Counterexample without independence. Let the algorithm be correct with probability exactly $\tfrac12+\gamma$, and let all $N$ runs use the same random bits, so $X_1=X_2=\cdots=X_N$. Then $S_N\in\{0,N\}$, the majority is correct exactly when the first run is, and $$\mathbb{P}(\text{majority error})=\tfrac12-\gamma\quad\text{for every odd }N.$$ The error does not decrease at all, although each run alone still has success probability $\tfrac12+\gamma$ and $\mathbb{E}S_N=N(\tfrac12+\gamma)$.


*Why this matters: repetition amplifies only fresh randomness; reusing randomness gives no new information.*

**Step 3.** Pairwise independence gives only a Chebyshev-type bound. If the $X_i$ are only pairwise independent, the covariances still vanish, so $\mathrm{Var}(S_N)=\sum_i\mathrm{Var}(X_i)\le N/4$. On the error event $S_N-\mathbb{E}S_N\le-N\gamma$ (as in (b)), so Chebyshev's inequality gives $$\mathbb{P}(\text{majority error})\le\mathbb{P}\bigl(|S_N-\mathbb{E}S_N|\ge N\gamma\bigr)\le\frac{N/4}{N^2\gamma^2}=\frac{1}{4N\gamma^2}.$$ This decays like $1/N$, not exponentially: reaching error $\varepsilon$ needs $N\ge 1/(4\gamma^2\varepsilon)$ runs instead of $N\ge\log(1/\varepsilon)/(2\gamma^2)$.


*Why only polynomial decay: the variance uses only pairs of variables, while the exponential bound needs the joint law of all $N$ variables.*

**Corner case.** Full mutual independence is sufficient but more than necessary for exponential amplification; what fails in general is any argument that uses only pairwise information, which cannot do better than the Chebyshev bound of Step 3.

**Putting it together.** Hoeffding needs mutual independence to factor the moment generating function. With fully correlated runs the majority error stays $\tfrac12-\gamma$ for every $N$; with pairwise independent runs Chebyshev gives only $1/(4N\gamma^2)$.


---

## Problem 7. All balanced cuts look alike (20)

Let $n\ge 3$, $p\in(0,1)$, and $G_n\sim G(n,p)$. For $S\subseteq[n]$, write $e(S,S^c)$ for the number of cross edges and $\widehat p_n(S)=e(S,S^c)/(|S|(n-|S|))$. A cut is balanced if $n/3\le|S|\le 2n/3$; let $\mathcal{S}_n$ be that family.


### (a) One-cut concentration


**Question.** For fixed $S\in\mathcal{S}_n$, find $\mathbb{E}\widehat p_n(S)$ and prove $\mathbb{P}(|\widehat p_n(S)-p|\ge\varepsilon)\le 2e^{-2|S|(n-|S|)\varepsilon^2}$.


*What is being asked.* For one deterministic cut, the empirical cut density is an average of independent Bernoullis.

**Notation hint.** For a vertex set $S\subseteq[n]=\{1,\dots,n\}$, write $S^c=[n]\setminus S$ and let $e(S,S^c)$ be the number of edges with one end in $S$ and one end in $S^c$ (the cut size). The empirical cut density is $\widehat p_n(S)=e(S,S^c)/(|S|(n-|S|))$ — the fraction of possible cross pairs that are actually edged. For fixed $S$ there are $m=|S|(n-|S|)$ possible cross pairs, each an independent Bern$(p)$ in $G(n,p)$, so $\mathbb{E}\widehat p_n(S)=p$ and Hoeffding gives $\mathbb{P}(|\widehat p_n(S)-p|\ge\varepsilon)\le 2e^{-2m\varepsilon^2}$.

*Watch the notation.* $S$ must be fixed before seeing the graph; a data-dependent cut would break this argument. $|S|(n-|S|)$ counts possible cross pairs, not existing edges. $\widehat p_n(S)$ estimates the edge probability $p$, not a cut ``score'' of a different scaling. $[n]$ means $\{1,\dots,n\}$, not a real interval.

**In words.** In words: one deterministic cut is easy. Its cross edges are just $m$ independent coin flips of bias $p$, so their average concentrates around $p$ by ordinary Hoeffding. This is the one-cut building block; the rest of the problem lifts it to many cuts at once.

**Warm-up.** If $|S|=n/2$, there are $n^2/4$ possible cross edges. Each is present independently with probability $p$, so the fraction concentrates around $p$.

**Step 1.** There are $m=|S|(n-|S|)$ potential cross edges, each i.i.d.\ Bern$(p)$. Hence $\widehat p_n(S)$ is their average and $\mathbb{E}\widehat p_n(S)=p$.


*Why exactly $p$: unbiasedness of each edge indicator.*

**Step 2.** Hoeffding for $m$ independent $[0,1]$ variables: $\mathbb{P}(|\mathrm{avg}-p|\ge\varepsilon)\le 2e^{-2m\varepsilon^2}=2e^{-2|S|(n-|S|)\varepsilon^2}$.


*Why Hoeffding: same MGF argument as in Problems 1--2; edges are independent by the ER definition.*

**Corner case.** If $S$ were random and dependent on $G_n$, this would fail; here $S$ is fixed before seeing the graph.

**Putting it together.** $\mathbb{E}\widehat p_n(S)=p$ and the Hoeffding tail is $2e^{-2|S|(n-|S|)\varepsilon^2}$.


### (b) Uniform over balanced cuts


**Question.** Show $|\mathcal{S}_n|\le 2^n$ and prove $\mathbb{P}\big(\sup_{S\in\mathcal{S}_n}|\widehat p_n(S)-p|\ge\varepsilon\big)\le 2^{n+1}e^{-4n^2\varepsilon^2/9}$.


*What is being asked.* Lift one-cut concentration to all balanced cuts by a union bound, using $|S|(n-|S|)\ge 2n^2/9$.

**Notation hint.** A cut $S$ is balanced when $n/3\le|S|\le 2n/3$. Let $\mathcal{S}_n$ be the family of all balanced cuts. Trivially $|\mathcal{S}_n|\le 2^n$. For every balanced $S$, the number of possible cross edges satisfies $|S|(n-|S|)\ge(n/3)(2n/3)=2n^2/9$ (the minimum is at the boundary $|S|=n/3$). Therefore each one-cut failure probability is $\le 2e^{-4n^2\varepsilon^2/9}$. Union bound over $\mathcal{S}_n$ multiplies by at most $2^n$, giving $2^{n+1}e^{-4n^2\varepsilon^2/9}$.

*Watch the notation.* Balanced is essential: a cut with $|S|=1$ has only $n-1$ possible edges and the $n^2$ in the exponent disappears. $|\mathcal{S}_n|\le 2^n$ is a crude overcount (many sets are unbalanced); a tighter binomial bound is unnecessary because $e^{O(n)}$ still loses to $e^{-\Omega(n^2\varepsilon^2)}$. The exponent uses $4n^2/9=2\cdot(2n^2/9)$ from Hoeffding's $2m\varepsilon^2$.

**In words.** In words: to control every balanced cut at once, take the worst (smallest) Hoeffding exponent among them and multiply by how many cuts there are. Combinatorics costs only $2^n$, while each cut concentrates with an $e^{-\Omega(n^2)}$ factor. That imbalance of exponents is why all balanced empirical cut densities look alike.

**Warm-up.** Worst balanced cut for concentration is the most unbalanced allowed: $|S|=n/3$, giving $m=(n/3)(2n/3)=2n^2/9$.

**Step 1.** $|\mathcal{S}_n|\le 2^n$ because there are only $2^n$ subsets of $[n]$.


*Why crude cardinality: a tighter binomial count is unnecessary; $2^n$ already loses to $e^{c n^2}$.*

**Step 2.** For balanced $S$, $|S|(n-|S|)\ge (n/3)(2n/3)=2n^2/9$. Hence each one-cut failure probability is $\le 2e^{-2(2n^2/9)\varepsilon^2}=2e^{-4n^2\varepsilon^2/9}$.


*Why minimize $m$: the union bound must use a lower bound on every exponent.*

**Step 3.** Union bound over $\mathcal{S}_n$: $\le 2^n\cdot 2e^{-4n^2\varepsilon^2/9}=2^{n+1}e^{-4n^2\varepsilon^2/9}$.


*Why this works for large $n$: combinatorial $2^n=e^{O(n)}$ vs Gaussian-type $e^{-\Omega(n^2\varepsilon^2)}$.*

**Corner case.** Without the balanced restriction, a cut with $|S|=1$ has only $n-1$ edges and the $n^2$ in the exponent disappears — uniformity over all cuts is harder.

**Putting it together.** $|\mathcal{S}_n|\le 2^n$ and the uniform tail is $\le 2^{n+1}e^{-4n^2\varepsilon^2/9}$.


### (c) High-probability rate


**Question.** Show that with probability at least $1-\delta$, $\sup_{S\in\mathcal{S}_n}|\widehat p_n(S)-p|\le\sqrt{9\big((n+1)\log 2+\log(1/\delta)\big)/(4n^2)}$.


*What is being asked.* Invert the uniform tail from (b) to get an explicit $\varepsilon(n,\delta)$.

**Notation hint.** Invert part (b): require $2^{n+1}e^{-4n^2\varepsilon^2/9}\le\delta$, take logs, and solve for the smallest admissible $\varepsilon$. That value is $\varepsilon^\star=\sqrt{9\big((n+1)\log 2+\log(1/\delta)\big)/(4n^2)}$. Then with probability at least $1-\delta$, $\sup_{S\in\mathcal{S}_n}|\widehat p_n(S)-p|<\varepsilon^\star$. Asymptotically $\varepsilon^\star$ is order $\sqrt{(\log n)/n}$ plus a confidence term $\sqrt{\log(1/\delta)}/n$.

*Watch the notation.* $\delta$ is a failure probability for the uniform statement over all balanced cuts, not a per-cut failure probability. The square root covers the whole fraction; do not forget to divide by $n$ inside. $\log 2$ appears because $2^{n+1}=e^{(n+1)\log 2}$.

**In words.** In words: the same algebra as ``how many samples do I need for confidence $\delta$,'' but here $n$ (graph size) plays the role of sample size and the union bound over cuts contributes the $(n+1)\log 2$ term. The takeaway rate is about $1/\sqrt{n}$: every balanced cut's empirical density hugs the true $p$.

**Warm-up.** Set the right-hand side of (b) $\le\delta$ and solve for $\varepsilon$.

**Step 1.** Require $2^{n+1}e^{-4n^2\varepsilon^2/9}\le\delta$. Take logs: $(n+1)\log 2+\log(1/\delta)\le 4n^2\varepsilon^2/9$.


*Why natural log: any base works; $\log$ here matches the homework's $\log$.*

**Step 2.** Let $\varepsilon^\star=\sqrt{9\big((n+1)\log 2+\log(1/\delta)\big)/(4n^2)}$, the smallest $\varepsilon$ allowed by Step 1. With this choice $2^{n+1}e^{-4n^2(\varepsilon^\star)^2/9}=\delta$, so part (b) gives $\mathbb{P}\bigl(\sup_{S\in\mathcal{S}_n}|\widehat p_n(S)-p|\ge\varepsilon^\star\bigr)\le\delta$. Taking complements, with probability at least $1-\delta$, $\sup_{S\in\mathcal{S}_n}|\widehat p_n(S)-p|<\varepsilon^\star$, which is the claimed bound.


*Why the rate looks like $n^{-1/2}$: $\sqrt{9(n+1)\log 2/(4n^2)}\approx\tfrac32\sqrt{\log 2/n}$, plus a confidence term $\tfrac32\sqrt{\log(1/\delta)}/n$.*

**Corner case.** As $n\to\infty$ with fixed $\delta$, the right-hand side tends to $0$: all balanced empirical cut densities hug $p$.

**Putting it together.** W.p.\ $\ge 1-\delta$, the supremum is at most the displayed square-root expression.


### (d) a.s.\ along nested graphs


**Question.** Suppose all $G_n$ arise by restricting one infinite ER graph to vertices $\{1,\dots,n\}$. Prove $\sup_{S\in\mathcal{S}_n}|\widehat p_n(S)-p|\xrightarrow{a.s.}0$.


*What is being asked.* Use Borel--Cantelli on a vanishing sequence $\varepsilon_n$, now that everything lives on one probability space.

**Notation hint.** Couple all finite graphs by restricting one infinite Erd\H{o}s--R\'enyi graph on vertices $\{1,2,\dots\}$ to the first $n$ vertices; then every $G_n$ lives on the same probability space. Choose a sequence $\varepsilon_n\to 0$ slowly enough that $\sum_n 2^{n+1}\exp(-4n^2\varepsilon_n^2/9)<\infty$ (e.g.\ $\varepsilon_n=n^{-1/4}$). Borel--Cantelli I yields $\sup_{S\in\mathcal{S}_n}|\widehat p_n(S)-p|\xrightarrow{a.s.}0$.

*Watch the notation.* Without the nested coupling, ``almost surely for each $n$'' lives on a different space for each $n$ and you cannot intersect those events. The choice $\varepsilon_n=n^{-1/4}$ is safe because $n^2\varepsilon_n^2=n^{3/2}$ crushes the $2^n$ combinatorial factor. This is uniform over balanced cuts, not over all subsets.

**In words.** In words: this is the cut-density analogue of Glivenko--Cantelli. Put every graph size on one infinite random graph, feed the uniform tail of (b) into Borel--Cantelli along a vanishing $\varepsilon_n$, and conclude that eventually every balanced empirical cut density is arbitrarily close to $p$, almost surely. Nesting is the technical ingredient that makes ``for all large $n$'' a single almost-sure statement.

**Warm-up.** Choose $\varepsilon_n\to 0$ slowly, e.g.\ $\varepsilon_n^2\asymp (\log n)/n$, so that $\sum_n 2^{n}e^{-c n^2\varepsilon_n^2}<\infty$.

**Step 1.** From (b), $\mathbb{P}(\sup|\widehat p_n-p|\ge\varepsilon_n)\le 2^{n+1}\exp(-4n^2\varepsilon_n^2/9)$.


*Why reuse (b): the finite-$n$ uniform inequality is the input to BC.*

**Step 2.** Pick $\varepsilon_n\to 0$ slowly enough that the series converges. A safe explicit choice is $\varepsilon_n=n^{-1/4}$: then $n^2\varepsilon_n^2=n^{3/2}$ dwarfs the $n\log 2$ from $2^n$, so the probabilities are summable.


*Why this works: the exponent is $-\Omega(n^2\varepsilon_n^2)$, which still goes to $-\infty$ faster than any linear term in $n$.*

**Step 3.** Borel--Cantelli I $\Rightarrow$ a.s.\ only finitely many $n$ violate $\sup|\widehat p_n-p|<\varepsilon_n$. Since $\varepsilon_n\to 0$, the supremum tends to $0$ a.s. Nesting into one infinite graph supplies a single sample space for all $n$.


*Why nesting matters: without a coupling, ``a.s.\ for each $n$'' lives on different spaces and cannot be intersected.*

**Corner case.** This is the cut-density analogue of Glivenko--Cantelli: uniform convergence over a growing — but not too rich — class of sets.

**Putting it together.** On the nested infinite ER graph, $\sup_{S\in\mathcal{S}_n}|\widehat p_n(S)-p|\xrightarrow{a.s.}0$.


