# MLT 40718 · Machine Learning Theory — Homework 1 · handwriting sheet

*Fall 1405 · Sharif CE*

Handwriting sheet for Homework 1 theory. Every part keeps the full correct derivation and the final statement, but drops study-only prose (notation hints, in-words paraphrases, warm-up examples, why-asides, corner commentary). Use this to copy onto paper; keep the detailed walkthrough open when you want intuition.

## Problem 1. A little probability (20)

We build the Glivenko--Cantelli theorem from the ground up: probability space axioms $\to$ continuity of $\mathbb{P}$ $\to$ Borel--Cantelli I $\to$ pointwise empirical CDF $\to$ uniform control via a monotone grid.

### (a) Probability space

**Question.** What is a probability space $(\Omega,\mathcal{F},\mathbb{P})$? Define its components and write the axioms of probability.

**Write.**

1. Sample space: nonempty $\Omega$; outcomes $\omega\in\Omega$.

2. $\sigma$-algebra $\mathcal{F}\subseteq 2^\Omega$: (i) $\Omega\in\mathcal{F}$; (ii) $A\in\mathcal{F}\Rightarrow A^c\in\mathcal{F}$; (iii) $A_n\in\mathcal{F}\Rightarrow\bigcup_n A_n\in\mathcal{F}$.

3. Probability $\mathbb{P}:\mathcal{F}\to[0,1]$ with $\mathbb{P}(\Omega)=1$ and countable additivity: if $A_n$ pairwise disjoint then $\mathbb{P}(\bigcup_n A_n)=\sum_n\mathbb{P}(A_n)$. (Finite additivity alone is not enough for later limit arguments.)

**Answer.** A probability space is $(\Omega,\mathcal{F},\mathbb{P})$ with $\mathcal{F}$ a $\sigma$-algebra and $\mathbb{P}$ a countably additive measure with $\mathbb{P}(\Omega)=1$.

### (b) Continuity from above

**Question.** If $B_1\supseteq B_2\supseteq\cdots$, prove $\mathbb{P}\big(\bigcap_{k=1}^\infty B_k\big)=\lim_{k\to\infty}\mathbb{P}(B_k)$.

**Write.**

1. Let $B_\infty=\bigcap_k B_k$ and $D_k=B_k\setminus B_{k+1}$ (disjoint shells). Every point of $B_n$ either stays forever ($B_\infty$) or leaves at a unique $k\ge n$, so $B_n=B_\infty\,\dot\cup\,\bigsqcup_{k\ge n}D_k$.

2. Countable additivity on that disjoint union: $\mathbb{P}(B_n)=\mathbb{P}(B_\infty)+\sum_{k\ge n}\mathbb{P}(D_k)$.

3. The series $\sum_k\mathbb{P}(D_k)=\mathbb{P}(B_1)-\mathbb{P}(B_\infty)<\infty$, so its tail $\to 0$. Therefore $\mathbb{P}(B_n)\to\mathbb{P}(B_\infty)$ (continuity from above).

**Answer.** Nested decreasing events satisfy $\mathbb{P}(B_n)\downarrow\mathbb{P}(\bigcap_k B_k)$ (continuity from above).

### (c) Borel--Cantelli I

**Question.** Define $\limsup_n A_n=\bigcap_k\bigcup_{n\ge k}A_n$. Using (b), prove $\sum_n\mathbb{P}(A_n)<\infty\Rightarrow\mathbb{P}(\limsup_n A_n)=0$.

**Write.**

1. Write $\limsup_n A_n=\bigcap_k B_k$ with $B_k=\bigcup_{n\ge k}A_n$ nested decreasing ($B_k\downarrow$).

2. Disjointify: $D_k=A_k$, $D_n=A_n\setminus\bigcup_{k\le i<n}A_i$ for $n>k$. Then $D_n\subseteq A_n$, $\bigcup_{n\ge k}D_n=B_k$, so by countable additivity and monotonicity $\mathbb{P}(B_k)=\sum_{n\ge k}\mathbb{P}(D_n)\le\sum_{n\ge k}\mathbb{P}(A_n)$ (union bound; no independence used).

3. If $\sum\mathbb{P}(A_n)<\infty$ then the remainder $\sum_{n\ge k}\mathbb{P}(A_n)\to 0$, hence $\mathbb{P}(B_k)\to 0$. Continuity from above (part b) gives $\mathbb{P}(\limsup A_n)=\lim_k\mathbb{P}(B_k)=0$.

**Answer.** If $\sum\mathbb{P}(A_n)<\infty$, then $\mathbb{P}(A_n\text{ i.o.})=0$ (Borel--Cantelli I; independence not used).

### (d) Empirical CDF moments

**Question.** For i.i.d.\ real $X_i$ with CDF $F$, let $\widehat F_n(t)=\frac1n\sum_{i=1}^n\mathbf{1}\{X_i\le t\}$. For fixed $t\in\mathbb{R}$, compute $\mathbb{E}\widehat F_n(t)$ and $\mathrm{Var}(\widehat F_n(t))$, and show $\widehat F_n(t)\xrightarrow{P}F(t)$.

**Write.**

1. $\xi_i=\mathbf{1}\{X_i\le t\}$ i.i.d.\ Bern$(F(t))$; $\widehat F_n(t)=\frac1n\sum_i\xi_i$.

2. Linearity: $\mathbb{E}\widehat F_n(t)=F(t)$. Independence of the $\xi_i$ kills covariances, so $\mathrm{Var}(\widehat F_n(t))=F(t)(1-F(t))/n\le 1/(4n)$ (since $p(1-p)\le 1/4$).

3. Chebyshev (Markov on $(Y-\mathbb{E}Y)^2$): $\mathbb{P}(|Y-\mathbb{E}Y|\ge\varepsilon)\le\mathrm{Var}(Y)/\varepsilon^2$. With $Y=\widehat F_n(t)$ this is $\le 1/(4n\varepsilon^2)\to 0$, i.e.\ $\widehat F_n(t)\xrightarrow{P}F(t)$.

**Answer.** $\mathbb{E}\widehat F_n(t)=F(t)$, $\mathrm{Var}(\widehat F_n(t))=F(t)(1-F(t))/n\le 1/(4n)$, and $\mathbb{P}(|\widehat F_n(t)-F(t)|\ge\varepsilon)\le 1/(4n\varepsilon^2)\to 0$, so $\widehat F_n(t)\xrightarrow{P}F(t)$.

### (e) McDiarmid + BC at fixed $t$

**Question.** Fix $\varepsilon>0$ and $t$. Let $A_n^{(\varepsilon)}=\{\omega:|\widehat F_n(t)(\omega)-F(t)|\ge\varepsilon\}$. Using a concentration inequality and (c), prove $\mathbb{P}(\limsup_n A_n^{(\varepsilon)})=0$.

**Write.**

1. Bounded differences: replacing one $X_i$ flips at most one indicator, so $|\Delta\widehat F_n(t)|\le 1/n$. McDiarmid: if changing coordinate $i$ moves $g$ by at most $c_i$, then $\mathbb{P}(|g-\mathbb{E}g|\ge\varepsilon)\le 2\exp(-2\varepsilon^2/\sum c_i^2)$. Here $\sum c_i^2=1/n$, so $\mathbb{P}(|\widehat F_n(t)-F(t)|\ge\varepsilon)\le 2e^{-2n\varepsilon^2}$.

2. Let $A_n^{(\varepsilon)}=\{|\widehat F_n(t)-F(t)|\ge\varepsilon\}$. Then $\sum_n\mathbb{P}(A_n^{(\varepsilon)})<\infty$ (geometric). Borel--Cantelli I (part c): $\mathbb{P}(A_n^{(\varepsilon)}\text{ i.o.})=0$.

**Answer.** For fixed $t,\varepsilon>0$: $\mathbb{P}(|\widehat F_n(t)-F(t)|\ge\varepsilon)\le 2e^{-2n\varepsilon^2}$, hence a.s.\ only finitely many $\varepsilon$-deviations.

### (f) a.s.\ pointwise convergence

**Question.** Let $B_t=\{\omega:\widehat F_n(t)(\omega)\not\to F(t)\}$. Show $B_t=\bigcup_{m\ge 1}\limsup_n A_n^{(1/m)}$, and conclude $\widehat F_n(t)\xrightarrow{a.s.}F(t)$ for each fixed $t$.

**Write.**

1. Real analysis: $a_n\not\to L$ iff $\exists\varepsilon>0$ with $|a_n-L|\ge\varepsilon$ for infinitely many $n$. Restrict to $\varepsilon=1/m$ (countable): $B_t=\{\widehat F_n(t)\not\to F(t)\}=\bigcup_{m\ge 1}\limsup_n A_n^{(1/m)}$.

2. Each $\limsup_n A_n^{(1/m)}$ is null by the exponential tail + BC I in (e). A countable union of null sets is null, so $\mathbb{P}(B_t)=0$.

**Answer.** For each fixed $t$, $\widehat F_n(t)\xrightarrow{a.s.}F(t)$.

### (g) Monotone discretization

**Question.** For $m\ge 2$ set $t_j=\inf\{t:F(t)\ge j/m\}$, $j=1,\dots,m-1$. Prove $\sup_t|\widehat F_n(t)-F(t)|\le \frac1m+\max_{1\le j<m}\big\{|\widehat F_n(t_j)-F(t_j)|,\,|\widehat F_n(t_j^-)-F(t_j^-)|\,\big\}$.

**Write.**

1. Grid. For $m\ge 2$ and $j=1,\dots,m-1$ set $t_j:=\inf\{t:F(t)\ge j/m\}$, and $t_0=-\infty$, $t_m=+\infty$. Right-continuity $\Rightarrow F(t_j)\ge j/m$; for $t<t_j$, $F(t)<j/m$; also $F(t_j^-)\le j/m$.

2. Cell mass. For $j=1,\dots,m$: $F(t_j^-)-F(t_{j-1})\le 1/m$, using $F(t_j^-)\le j/m$ and $F(t_{j-1})\ge(j-1)/m$ (endpoints $F(t_0)=0$, $F(t_m^-)=1$).

3. Sandwich. Let $\Delta=\max_{1\le j<m}\max\{|\widehat F_n(t_j)-F(t_j)|,|\widehat F_n(t_j^-)-F(t_j^-)|\}$ with $\widehat F_n(t_j^-)=\frac1n\sum_i\mathbf{1}\{X_i<t_j\}$. For $t_{j-1}\le t<t_j$, both $\widehat F_n$ and $F$ are monotone, so $|\widehat F_n(t)-F(t)|\le\tfrac1m+\Delta$.

4. Take $\sup_t$: $\sup_t|\widehat F_n-F|\le\tfrac1m+\Delta$ (deterministic).

**Answer.** $\displaystyle\sup_t|\widehat F_n-F|\le\frac1m+\max_{1\le j<m}\max\bigl\{|\widehat F_n(t_j)-F(t_j)|,|\widehat F_n(t_j^-)-F(t_j^-)|\bigr\}$.

### (h) Glivenko--Cantelli

**Question.** Using Hoeffding/McDiarmid and the union bound, prove $\mathbb{P}\big(\sup_t|\widehat F_n-F|>\tfrac1m+\varepsilon\big)\le 4(m-1)e^{-2n\varepsilon^2}$. Then with $m=n$ and Borel--Cantelli I, conclude $\sup_t|\widehat F_n-F|\xrightarrow{a.s.}0$.

**Write.**

1. From (g): if $\sup_t|\widehat F_n-F|>1/m+\varepsilon$, then some grid endpoint (value or left limit) is more than $\varepsilon$ off. At most $2(m-1)$ such endpoints.

2. Each fixed endpoint is an average of i.i.d.\ $[0,1]$ indicators. Bounded differences $c_i=1/n$ as in (e), so McDiarmid/Hoeffding gives $\mathbb{P}(\text{endpoint off by }\ge\varepsilon)\le 2e^{-2n\varepsilon^2}$. Union over $\le 2(m-1)$ endpoints: $\le 4(m-1)e^{-2n\varepsilon^2}$.

3. Choose $m=n$, $\varepsilon_n=n^{-1/4}$: failure prob $\le 4n\,e^{-2\sqrt n}$. Series $e^x\ge x^6/720$ with $x=2\sqrt n$ shows this is $O(1/n^2)$, summable. Borel--Cantelli I $\Rightarrow$ a.s.\ only finitely many failures, so $\sup_t|\widehat F_n-F|\to 0$.

**Answer.** $\sup_t|\widehat F_n(t)-F(t)|\xrightarrow{a.s.}0$ (Glivenko--Cantelli).

## Problem 2. Median of means (15)

Let $X_1,\dots,X_N$ be i.i.d.\ with mean $\mu$ and variance $\sigma^2\in(0,\infty)$. For (a)--(d) assume $N=km$ with $k$ odd. Split into $k$ blocks of size $m$, let $Y_j$ be the $j$-th block mean, and set $\hat\mu=\mathrm{median}(Y_1,\dots,Y_k)$.

### (a) Block moments

**Question.** Compute $\mathbb{E}Y_j$ and $\mathrm{Var}(Y_j)$, and show $\mathbb{P}(|Y_j-\mu|\ge 2\sigma/\sqrt{m})\le 1/4$.

**Write.**

1. Block means $Y_j=\frac1m\sum_{i\in\text{block }j}X_i$: $\mathbb{E}Y_j=\mu$, $\mathrm{Var}(Y_j)=\sigma^2/m$ (i.i.d.\ finite variance).

2. Chebyshev: $\mathbb{P}(|Y-\mathbb{E}Y|\ge t)\le\mathrm{Var}(Y)/t^2$. With $t=2\sigma/\sqrt{m}$: $\mathbb{P}(|Y_j-\mu|\ge 2\sigma/\sqrt{m})\le(\sigma^2/m)/(4\sigma^2/m)=1/4$.

**Answer.** $\mathbb{E}Y_j=\mu$, $\mathrm{Var}(Y_j)=\sigma^2/m$, and each block is ``bad'' with probability $\le 1/4$.

### (b) Bad-block indicators

**Question.** Let $Z_j=\mathbf{1}\{|Y_j-\mu|\ge 2\sigma/\sqrt{m}\}$. Prove the $Z_j$ are independent with $\mathbb{E}Z_j\le 1/4$.

**Write.**

1. $Z_j=\mathbf{1}\{|Y_j-\mu|\ge 2\sigma/\sqrt{m}\}$: $\mathbb{E}Z_j=\mathbb{P}(Z_j=1)\le 1/4$ by (a).

2. Blocks use disjoint index sets of independent $X_i$, so functions of different blocks are independent: $(Z_1,\dots,Z_k)$ independent.

**Answer.** The $Z_j$ are independent Bernoullis with mean $\le 1/4$.

### (c) Median implies majority bad

**Question.** Prove $|\hat\mu-\mu|\ge 2\sigma/\sqrt{m}\ \Rightarrow\ \sum_{j=1}^k Z_j\ge (k+1)/2$.

**Write.**

1. $\hat\mu=\mathrm{median}(Y_1,\dots,Y_k)=Y_{((k+1)/2)}$ ($k$ odd).

2. If $\hat\mu\ge\mu+2\sigma/\sqrt{m}$, then every $Y_{(r)}$ for $r\ge(k+1)/2$ is at least that far right, so at least $(k+1)/2$ blocks are bad: $\sum Z_j\ge(k+1)/2$. Same argument on the left.

3. Hence $|\hat\mu-\mu|\ge 2\sigma/\sqrt{m}\Rightarrow\sum_{j=1}^k Z_j\ge(k+1)/2$.

**Answer.** Median outside the $\varepsilon$-neighborhood $\Rightarrow$ at least $(k+1)/2$ bad blocks.

### (d) Exponential MoM tail

**Question.** Using Hoeffding, conclude $\mathbb{P}\big(|\hat\mu-\mu|\ge 2\sigma/\sqrt{m}\big)\le e^{-k/8}$.

**Write.**

1. Hoeffding for independent $[0,1]$-bounded summands: $\mathbb{P}(\sum Z_j-\mathbb{E}\sum Z_j\ge t)\le\exp(-2t^2/k)$. (Applies because the $Z_j$ are independent in $[0,1]$ by (b).)

2. $\mathbb{E}\sum Z_j\le k/4$ and majority threshold $(k+1)/2$ give gap $t\ge k/4$. Plug in: $\exp(-2(k/4)^2/k)=\exp(-k/8)$. With (c): $\mathbb{P}(|\hat\mu-\mu|\ge 2\sigma/\sqrt{m})\le e^{-k/8}$.

**Answer.** $\mathbb{P}(|\hat\mu-\mu|\ge 2\sigma/\sqrt{m})\le e^{-k/8}$.

### (e) Finite-sample rate

**Question.** Now allow general $N$ and $\delta\in(0,1)$ with $N\ge 16\log(2/\delta)+4$. Choose the smallest odd $k\ge 8\log(2/\delta)$, set $m=\lfloor N/k\rfloor$, discard fewer than $k$ leftover samples. Prove that with probability at least $1-\delta$, $|\hat\mu-\mu|\le 10\sigma\sqrt{\log(2/\delta)/N}$. State the error rate in $N,\delta$.

**Write.**

1. Need $e^{-k/8}\le\delta$ roughly: take smallest odd $k\ge 8\log(2/\delta)$, set $m=\lfloor N/k\rfloor$, discard $<k$ leftovers so blocks are equal size.

2. Then the MoM failure probability from (d) is $\le\delta$, and the accuracy scale is $2\sigma/\sqrt{m}=O\bigl(\sigma\sqrt{\log(1/\delta)/N}\bigr)$.

3. Collecting constants as in the handout: w.p.\ $\ge 1-\delta$, $|\hat\mu-\mu|\le 10\sigma\sqrt{\log(2/\delta)/N}$.

**Answer.** With prob.\ $\ge 1-\delta$, $|\hat\mu-\mu|\le 10\sigma\sqrt{\log(2/\delta)/N}$; rate $O\big(\sigma\sqrt{\log(1/\delta)/N}\big)$.

## Problem 3. Infinitely many coins (15)

Infinitely many fair coins. At stage $i=1,2,\dots$ toss all coins independently; $X_{i,j}\in\{0,1\}$ is the $i$-th toss of coin $j$, with $\mathbb{P}(X_{i,j}=1)=1/2$. Write $\widehat p_n(j)=\frac1n\sum_{i=1}^n X_{i,j}$.

### (a) Simultaneous LLN

**Question.** Using Hoeffding and Borel--Cantelli I, show that almost surely, for every $j\ge 1$, $\widehat p_n(j)\to 1/2$.

**Write.**

1. Fix coin $j$. $\widehat p_n(j)$ is an average of i.i.d.\ Bern$(1/2)$, so Hoeffding gives $\mathbb{P}(|\widehat p_n(j)-1/2|\ge\varepsilon)\le 2e^{-2n\varepsilon^2}$. Summable in $n$ $\Rightarrow$ Borel--Cantelli I $\Rightarrow\widehat p_n(j)\xrightarrow{a.s.}1/2$. Let $N_j$ be that null failure set.

2. $\bigcup_{j=1}^\infty N_j$ is null (countable union of null sets). Outside it, every coin converges: simultaneous SLLN.

**Answer.** a.s., for all $j$, $\widehat p_n(j)\to 1/2$ (simultaneous pointwise LLN).

### (b) All-heads coin

**Question.** Prove that for every $n\ge 1$, almost surely there exists a coin that landed heads in all of the first $n$ rounds.

**Write.**

1. Fix streak length $n$. One coin is all-heads with probability $2^{-n}$. Independence across coins: $\mathbb{P}(\text{none of first $m$})=\bigl(1-2^{-n}\bigr)^m$.

2. As $m\to\infty$, $(1-2^{-n})^m\to 0$ (base in $[0,1)$). So $\mathbb{P}(\exists j\text{ all-heads in $n$ rounds})=1$.

**Answer.** For each $n$, a.s.\ some coin has $n$ initial heads.

### (c) Uniform failure vs pointwise success

**Question.** Conclude that a.s., for every $n\ge 1$, $\sup_{j\ge 1}|\widehat p_n(j)-1/2|=1/2$. Explain why this does not contradict (a), and what differs between simultaneous pointwise and uniform convergence.

**Write.**

1. On the a.s.\ event of (b), some $j$ has $\widehat p_n(j)=1$, hence $\sup_j|\widehat p_n(j)-1/2|\ge 1/2$.

2. Always $|\widehat p_n(j)-1/2|\le 1/2$, so the sup equals $1/2$. Intersect over all $n$: a.s.\ this holds for every $n$ (pointwise LLN from (a) does not give uniform control).

**Answer.** A.s., $\sup_j|\widehat p_n(j)-1/2|=1/2$ for every $n$.

## Problem 4. Coloring a random graph (15)

Let $G\sim G(n,p)$ be an Erd\H{o}s--R\'enyi graph and $\chi(G)$ its chromatic number.

### (a) $\chi$ Lipschitz in a vertex

**Question.** Prove that for every vertex $v$, $\chi(G-v)\le\chi(G)\le\chi(G-v)+1$. Deduce that changing the edges incident to one vertex changes $\chi$ by at most $1$.

**Write.**

1. $\chi(G-v)\le\chi(G)$: any proper coloring of $G$ remains proper on $G-v$. $\chi(G)\le\chi(G-v)+1$: take an optimal coloring of $G-v$ and give $v$ a brand-new color.

2. Therefore if two graphs differ only in edges incident to one vertex, their chromatic numbers differ by at most $1$.

**Answer.** $\chi(G-v)\le\chi(G)\le\chi(G-v)+1$; edits at one vertex change $\chi$ by $\le 1$.

### (b) Vertex exposure martingale

**Question.** For $1\le i\le n$, let $Z_i$ encode all edges between vertex $i$ and vertices $\{1,\dots,i-1\}$. Show the $Z_i$ are independent, $\chi(G)=g(Z_1,\dots,Z_n)$, and the McDiarmid constants satisfy $c_i\le 1$.

**Write.**

1. Vertex exposure: $Z_i=$ edges from $i$ to $\{1,\dots,i-1\}$. Disjoint edge supports $\Rightarrow$ the $Z_i$ are independent, and $\chi(G)=g(Z_1,\dots,Z_n)$.

2. Changing $Z_i$ only rewires edges at vertex $i$, so by the Lipschitz property in (a), $|\Delta\chi|\le 1$ (McDiarmid constants $c_i\le 1$).

**Answer.** Independent vertex-exposure coordinates with $c_i\le 1$ and $\chi=g(Z)$.

### (c) Concentration of $\chi$

**Question.** Prove $\mathbb{P}(|\chi(G)-\mathbb{E}\chi(G)|\ge t)\le 2e^{-2t^2/n}$.

**Write.**

1. McDiarmid: $\mathbb{P}(|g-\mathbb{E}g|\ge t)\le 2\exp(-2t^2/\sum_i c_i^2)$. With $c_i\le 1$ we have $\sum c_i^2\le n$, hence $\mathbb{P}(|\chi-\mathbb{E}\chi|\ge t)\le 2e^{-2t^2/n}$.

**Answer.** $\mathbb{P}(|\chi-\mathbb{E}\chi|\ge t)\le 2e^{-2t^2/n}$.

## Problem 5. How many peaks in a random sequence? (20 · bonus)

Let $n\ge 3$ and $X_1,\dots,X_n$ i.i.d.\ Uniform$[0,1]$. Index $i\in\{2,\dots,n-1\}$ is a peak if $X_{i-1}<X_i>X_{i+1}$. Let $P_n$ be the number of peaks.

### (a) Expectation

**Question.** Compute the probability that index $i$ is a peak, and conclude $\mathbb{E}P_n=(n-2)/3$.

**Write.**

1. For interior $i$, the triple $(X_{i-1},X_i,X_{i+1})$ is i.i.d.\ continuous, so all $3!$ orderings are equally likely; exactly $2$ put the largest in the middle $\Rightarrow\mathbb{P}(\text{peak at }i)=1/3$.

2. $P_n=\sum_{i=2}^{n-1}I_i$ with $\mathbb{E}I_i=1/3$. Linearity of expectation (no independence needed) gives $\mathbb{E}P_n=(n-2)/3$.

**Answer.** $\mathbb{P}(\text{peak at }i)=1/3$ and $\mathbb{E}P_n=(n-2)/3$.

### (b) Local Lipschitz

**Question.** Show that changing one observation $X_i$ alters the peak status of at most three indices.

**Write.**

1. Peak at site $j$ depends only on $(X_{j-1},X_j,X_{j+1})$. Coordinate $X_i$ appears in at most the three windows centered at $i-1,i,i+1$, so changing $X_i$ flips at most three indicators: $|\Delta P_n|\le 3$ ($c_i=3$).

**Answer.** Changing one $X_i$ changes $P_n$ by at most $3$.

### (c) Concentration

**Question.** Prove $\mathbb{P}\big(|P_n-(n-2)/3|\ge t\big)\le 2\exp\big(-2t^2/(9n)\big)$.

**Write.**

1. McDiarmid with $c_i=3$: $\sum c_i^2=9n$, so $\mathbb{P}(|P_n-\mathbb{E}P_n|\ge t)\le 2\exp(-2t^2/(9n))$.

**Answer.** McDiarmid gives $2\exp(-2t^2/(9n))$.

### (d) a.s.\ law of large numbers

**Question.** Using Borel--Cantelli, prove $P_n/n\xrightarrow{a.s.}1/3$.

**Write.**

1. Choose $t_n=n^{2/3}$. Part (c) gives $\mathbb{P}(|P_n-\mathbb{E}P_n|\ge t_n)\le 2\exp(-2n^{1/3}/9)$, which is summable in $n$.

2. Borel--Cantelli I $\Rightarrow|P_n-\mathbb{E}P_n|/n\to 0$ a.s. Combined with $\mathbb{E}P_n/n\to 1/3$ from (a): $P_n/n\to 1/3$ a.s.

**Answer.** $P_n/n\xrightarrow{a.s.}1/3$.

## Problem 6. Amplifying randomized algorithms (15)

A randomized algorithm for a YES/NO decision problem is correct with probability at least $1/2+\gamma$ for some $\gamma\in(0,1/2)$. Run it independently $N$ times ($N$ odd) and take majority.

### (a) Majority vs $S_N$

**Question.** Let $X_i$ indicate correctness of the $i$-th run and $S_N=\sum_{i=1}^N X_i$. Show $\mathbb{E}S_N\ge N(1/2+\gamma)$, and that majority errs iff $S_N<N/2$.

**Write.**

1. $X_i=\mathbf{1}\{\text{run $i$ correct}\}$, $\mathbb{E}X_i=\tfrac12+\gamma$, $S_N=\sum_{i=1}^N X_i$. For odd $N$ there is no $S_N=N/2$ tie, so majority fails iff $S_N<N/2$.

**Answer.** $\mathbb{E}S_N\ge N(1/2+\gamma)$; majority errs iff $S_N<N/2$.

### (b) Hoeffding tail

**Question.** Prove $\mathbb{P}(\text{majority error})\le e^{-2N\gamma^2}$.

**Write.**

1. $\mathbb{E}S_N=N(\tfrac12+\gamma)$. Error $\Leftrightarrow S_N-\mathbb{E}S_N\le -N\gamma$.

2. One-sided Hoeffding for independent $[0,1]$ summands: $\mathbb{P}(S_N-\mathbb{E}S_N\le -t)\le\exp(-2t^2/N)$. With $t=N\gamma$: $\mathbb{P}(\text{error})\le e^{-2N\gamma^2}$. (Independence of runs is used for the MGF product.)

**Answer.** Majority error probability $\le e^{-2N\gamma^2}$.

### (c) Sample complexity

**Question.** Conclude that any odd $N\ge\frac1{2\gamma^2}\log\frac1\varepsilon$ yields success probability at least $1-\varepsilon$.

**Write.**

1. Need $e^{-2N\gamma^2}\le\varepsilon$, i.e.\ $N\ge\log(1/\varepsilon)/(2\gamma^2)$. Take the smallest odd integer meeting this bound.

**Answer.** Odd $N\ge\frac1{2\gamma^2}\log(1/\varepsilon)$ suffices for success probability $\ge 1-\varepsilon$.

### (d) Why independence?

**Question.** Why is independence of the runs necessary for this argument?

**Write.**

1. Where independence enters: Hoeffding's proof bounds $\mathbb{E}e^{\lambda(S_N-\mathbb{E}S_N)}$ and factors it as $\prod_i\mathbb{E}e^{\lambda(X_i-\mathbb{E}X_i)}$, which needs mutual independence of the $X_i$.

2. Same-seed counterexample: $X_1=\cdots=X_N$ gives $S_N\in\{0,N\}$ and $\mathbb{P}(\text{error})=\tfrac12-\gamma$ for every odd $N$ (no amplification).

3. Pairwise independence only: covariances vanish so $\mathrm{Var}(S_N)\le N/4$. Chebyshev then gives $\mathbb{P}(|S_N-\mathbb{E}S_N|\ge N\gamma)\le(N/4)/(N^2\gamma^2)=1/(4N\gamma^2)$ — only polynomial decay, not the exponential Hoeffding rate.

**Answer.** Hoeffding needs mutual independence to factor the moment generating function. With fully correlated runs the majority error stays $\tfrac12-\gamma$ for every $N$; with pairwise independent runs Chebyshev gives only $1/(4N\gamma^2)$.

## Problem 7. All balanced cuts look alike (20)

Let $n\ge 3$, $p\in(0,1)$, and $G_n\sim G(n,p)$. For $S\subseteq[n]$, write $e(S,S^c)$ for the number of cross edges and $\widehat p_n(S)=e(S,S^c)/(|S|(n-|S|))$. A cut is balanced if $n/3\le|S|\le 2n/3$; let $\mathcal{S}_n$ be that family.

### (a) One-cut concentration

**Question.** For fixed $S\in\mathcal{S}_n$, find $\mathbb{E}\widehat p_n(S)$ and prove $\mathbb{P}(|\widehat p_n(S)-p|\ge\varepsilon)\le 2e^{-2|S|(n-|S|)\varepsilon^2}$.

**Write.**

1. Fix $S\subseteq[n]$. Cross edges are i.i.d.\ Bern$(p)$, so $\widehat p_n(S)=\frac{1}{|S|(n-|S|)}\sum_{i\in S,j\notin S}A_{ij}$ has $\mathbb{E}\widehat p_n(S)=p$ (unbiased).

**Answer.** $\mathbb{E}\widehat p_n(S)=p$ and the Hoeffding tail is $2e^{-2|S|(n-|S|)\varepsilon^2}$.

### (b) Uniform over balanced cuts

**Question.** Show $|\mathcal{S}_n|\le 2^n$ and prove $\mathbb{P}\big(\sup_{S\in\mathcal{S}_n}|\widehat p_n(S)-p|\ge\varepsilon\big)\le 2^{n+1}e^{-4n^2\varepsilon^2/9}$.

**Write.**

1. Balanced cuts: $|S|\in[n/3,2n/3]$ forces $|S|(n-|S|)\ge 2n^2/9$. Hoeffding on that many $[0,1]$ edge indicators: $\mathbb{P}(|\widehat p_n(S)-p|>\varepsilon)\le 2\exp(-2\cdot(2n^2/9)\varepsilon^2)=2e^{-4n^2\varepsilon^2/9}$.

2. At most $2^n$ subsets. Union bound: $\mathbb{P}(\exists\text{ balanced }S:|\widehat p_n(S)-p|>\varepsilon)\le 2^{n+1}e^{-4n^2\varepsilon^2/9}$.

**Answer.** $|\mathcal{S}_n|\le 2^n$ and the uniform tail is $\le 2^{n+1}e^{-4n^2\varepsilon^2/9}$.

### (c) High-probability rate

**Question.** Show that with probability at least $1-\delta$, $\sup_{S\in\mathcal{S}_n}|\widehat p_n(S)-p|\le\sqrt{9\big((n+1)\log 2+\log(1/\delta)\big)/(4n^2)}$.

**Write.**

1. Set the union bound from (b) $\le\delta$ and solve for $\varepsilon$: need $4n^2\varepsilon^2/9\ge\log(2^{n+1}/\delta)$, i.e.\ $\varepsilon\ge\frac{3}{2n}\sqrt{\log(2^{n+1}/\delta)}$. Then w.p.\ $\ge 1-\delta$, every balanced cut satisfies $|\widehat p_n(S)-p|\le\varepsilon$.

**Answer.** W.p.\ $\ge 1-\delta$, the supremum is at most the displayed square-root expression.

### (d) a.s.\ along nested graphs

**Question.** Suppose all $G_n$ arise by restricting one infinite ER graph to vertices $\{1,\dots,n\}$. Prove $\sup_{S\in\mathcal{S}_n}|\widehat p_n(S)-p|\xrightarrow{a.s.}0$.

**Write.**

1. Couple nested graphs $G_n\subseteq G_{n+1}$ on one probability space so the estimators are jointly defined. Choose $\varepsilon_n=n^{-1/4}$: the (b)-style failure probability is $\le 2^{n+1}\exp(-4n^{3/2}/9)$, summable because $n^{3/2}$ beats $n\log 2$.

2. Borel--Cantelli I on that coupled space: a.s., for all large $n$, $\sup_{\text{balanced }S}|\widehat p_n(S)-p|\le\varepsilon_n\to 0$.

**Answer.** On the nested infinite ER graph, $\sup_{S\in\mathcal{S}_n}|\widehat p_n(S)-p|\xrightarrow{a.s.}0$.
