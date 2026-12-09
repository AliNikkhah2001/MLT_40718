# MLT 40718 · Machine Learning Theory — Homework 2 · handwriting sheet

*Fall 1405 · Sharif CE*

Handwriting sheet for Homework 2 theory. Every part keeps the full correct derivation and the final statement, but drops study-only prose (notation hints, in-words paraphrases, warm-up examples, why-asides, corner commentary). Use this to copy onto paper; keep the detailed walkthrough open when you want intuition.

## Problem 1. PAC learning: disks, triangles, boxes, interval unions (10)

For each concept class $\mathcal{C}$ we must give a realizable PAC learner and a sample-size bound in $\varepsilon,\delta$. Restriction: \textbf{no VC-dimension arguments}---only finiteness after discretization, the empirical risk bound for finite $\mathcal{H}$, or one-parameter geometric trapping of the error region.

### (a) Origin-centered disks in $\mathbb{R}^2$

**Question.** Show $\mathcal{C}=\{B_r(0):r>0\}$ (closed disks about the origin) is PAC-learnable. Give algorithm and $m(\varepsilon,\delta)$.

**Write.**

1. ERM: $\hat r=\max\{\|x\|:(x,1)\in S\}$; realizable $\Rightarrow\hat r\le R^\star$.

2. Risk $R(h_{\hat r})=\Pr(\hat r<\|X\|\le R^\star)$. If $R>\varepsilon$, annulus mass $>\varepsilon$.

3. Miss all of annulus: $(1-\varepsilon)^m\le e^{-\varepsilon m}$. Set $m\ge\frac1\varepsilon\ln\frac1\delta$. (Or discretize $r$: $|\mathcal{H}|=O(1/\varepsilon)$, finite PAC.)

**Answer.** Consistent ERM; $m=O(\varepsilon^{-1}(\ln\frac1\delta+\ln\frac1\varepsilon))$.

### (b) Right triangles on the positive axes

**Question.** PAC-learn $\mathcal{C}=\{\Delta(a,b):a,b>0\}$ where $\Delta(a,b)$ is the triangle with vertices $(0,0),(a,0),(0,b)$ and legs on the $+$axes.

**Write.**

1. ERM: $\hat a=\max x$ on positives, $\hat b=\max y$; realizable $\Rightarrow\hat a\le a^\star,\hat b\le b^\star$.

2. Error region $\subseteq\Delta(a^\star,b^\star)\setminus\Delta(\hat a,\hat b)$ in first quadrant.

3. Trap or grid: $m\ge\frac1\varepsilon\ln\frac1\delta$ or $|\mathcal{H}|=O(\varepsilon^{-2})$ on a bounded domain.

**Answer.** ERM via coordinate maxima; sample complexity $m=\Omega(\varepsilon^{-1}\ln\frac1\delta)$ (geometric trap) or $O(\varepsilon^{-3}\ln\frac1\delta)$ on a bounded box via discretization.

### (c) Axis-aligned boxes in $\mathbb{R}^n$

**Question.** PAC-learn $\mathcal{C}=\{\prod_{i=1}^n[a_i,b_i]: a_i\le b_i\}$.

**Write.**

1. ERM per axis: $\hat a_i=\min x_i^+$, $\hat b_i=\max x_i^+$.

2. Bad mass in union of $2n$ face slabs; some slab $\ge\varepsilon/(2n)$.

3. $m\ge\frac{2n}{\varepsilon}\ln\frac1\delta$ (or $|\mathcal{H}|\le m^{2n}$ discretization).

**Answer.** $m=O\bigl(\frac n\varepsilon(\ln m+\ln\frac1\delta)\bigr)$.

### (d) Unions of $\le p$ closed intervals on $\mathbb{R}$

**Question.** PAC-learn $\mathcal{C}=\bigcup_{j=1}^p[a_j,b_j]$ with $a_j\le b_j$.

**Write.**

1. Sort sample; endpoints w.l.o.g.\ at $x_{(i)}$ or $\pm\infty$.

2. $|\mathcal{H}_S|\le(m+2)^{2p}$. Finite PAC: $\mathbb{P}(\exists h:\hat R_S=0,R>\varepsilon)\le|\mathcal{H}|2e^{-\varepsilon m/2}$.

3. Solve $m=O\bigl(\frac p\varepsilon(\ln\frac1\varepsilon+\ln\frac1\delta)\bigr)$.

**Answer.** ERM over breakpoint choices on the sorted sample; $m=O\bigl(\frac p\varepsilon(\ln\frac1\varepsilon+\ln\frac1\delta)\bigr)$ via finite $\mathcal{H}_S$.

## Problem 2. Rademacher complexity: thresholds, monotonicity, intervals (15 (+5 bonus))

Finite classes $\mathcal{F},\mathcal{G}$ on $\mathcal{X}$; empirical Rademacher $\hat{\mathfrak{R}}_S(\mathcal{F})=\frac1m\mathbb{E}_\sigma\sup_{f\in\mathcal{F}}\sum_i\sigma_i f(x_i)$. On $\mathcal{X}=[n]$, $S=(1,\ldots,n)$, thresholds $f_t(x)=\mathbf{1}\{x\le t\}$, monotone $\mathcal{M}$, intervals $\mathcal{I},\mathcal{I}_k$.

### (a) Convex hull

**Question.** Prove $\hat{\mathfrak{R}}_S(\mathrm{conv}(\mathcal{F}))=\hat{\mathfrak{R}}_S(\mathcal{F})$.

**Write.**

1. For fixed $\sigma$, $\Phi(f)=\sum_i\sigma_i f(x_i)$ is linear on $\mathrm{conv}(\mathcal{F})$.

2. Sup of linear functional on convex hull = max at extreme point $\in\mathcal{F}$.

3. Take $\mathbb{E}_\sigma$, divide by $m$.

**Answer.** $\hat{\mathfrak{R}}_S(\mathrm{conv}(\mathcal{F}))=\hat{\mathfrak{R}}_S(\mathcal{F})$.

### (b) Minkowski sum $\mathcal{F}+\mathcal{G}$

**Question.** Prove $\hat{\mathfrak{R}}_S(\mathcal{F}+\mathcal{G})=\hat{\mathfrak{R}}_S(\mathcal{F})+\hat{\mathfrak{R}}_S(\mathcal{G})$ and pass to population $\mathfrak{R}$ when expectations exist.

**Write.**

1. $\sum\sigma_i(f+g)(x_i)=\sum\sigma_i f(x_i)+\sum\sigma_i g(x_i)$.

2. $\sup_{f,g}(\cdot)\le\sup_f\sum\sigma_i f+\sup_g\sum\sigma_i g$; equality at $(f^\star,g^\star)$.

3. $\mathfrak{R}(\mathcal{F}+\mathcal{G})=\mathbb{E}_S\hat{\mathfrak{R}}_S(\mathcal{F}+\mathcal{G})$ same split.

**Answer.** $\hat{\mathfrak{R}}_S(\mathcal{F}+\mathcal{G})=\hat{\mathfrak{R}}_S(\mathcal{F})+\hat{\mathfrak{R}}_S(\mathcal{G})$ and the same for $\mathfrak{R}$.

### (c) Monotone $\mathcal{M}=\mathrm{conv}(\mathcal{F})$

**Question.** On $[n]$, show $\mathcal{M}=\mathrm{conv}(\mathcal{F})$ for thresholds $f_t$, and $\mathfrak{R}_S(\mathcal{M})=\frac1n\mathbb{E}_\sigma[\max_{0\le t\le n}\sum_{i=1}^t\sigma_i]$.

**Write.**

1. Telescoping: $h(i)=\sum_{t=i}^n\alpha_t$, $\alpha_t=h(t)-h(t+1)\ge0$ $\Rightarrow h\in\mathrm{conv}\{f_t\}$.

2. $\mathcal{M}=\mathrm{conv}(\mathcal{F})$.

3. $\hat{\mathfrak{R}}_S(\mathcal{M})=\frac1n\mathbb{E}_\sigma\max_{t\le n}|\sum_{i=1}^t\sigma_i|$.

**Answer.** $\mathcal{M}=\mathrm{conv}(\mathcal{F})$ and $\mathfrak{R}_S(\mathcal{M})=\frac1n\mathbb{E}_\sigma[\max_{0\le t\le n}\sum_{i=1}^t\sigma_i]$.

### (d) Intervals vs thresholds

**Question.** Prove $\hat{\mathfrak{R}}_S(\mathcal{F})\le\hat{\mathfrak{R}}_S(\mathcal{I})\le2\hat{\mathfrak{R}}_S(\mathcal{F})$.

**Write.**

1. $\mathcal{F}\subseteq\mathcal{I}$ $\Rightarrow$ $\hat{\mathfrak{R}}(\mathcal{F})\le\hat{\mathfrak{R}}(\mathcal{I})$.

2. Interval $(a,b]$: indicator $=f_b-f_a$.

3. $\hat{\mathfrak{R}}(\mathcal{I})\le\hat{\mathfrak{R}}(\mathcal{F}-\mathcal{F})\le2\hat{\mathfrak{R}}(\mathcal{F})$.

**Answer.** $\hat{\mathfrak{R}}_S(\mathcal{F})\le\hat{\mathfrak{R}}_S(\mathcal{I})\le2\hat{\mathfrak{R}}_S(\mathcal{F})$.

### (e) Union of $k$ intervals $\mathcal{I}_k$

**Question.** Prove $\hat{\mathfrak{R}}_S(\mathcal{I}_k)\le2k\,\hat{\mathfrak{R}}_S(\mathcal{F})$.

**Write.**

1. $k$ disjoint intervals $I_j$: $h=\sum_j h_{I_j}$.

2. Triangle inequality on Rademacher sums $\Rightarrow\le k\,\hat{\mathfrak{R}}(\mathcal{I})$.

3. By (d): $\hat{\mathfrak{R}}(\mathcal{I}_k)\le2k\,\hat{\mathfrak{R}}(\mathcal{F})$.

**Answer.** $\hat{\mathfrak{R}}_S(\mathcal{I}_k)\le2k\,\hat{\mathfrak{R}}_S(\mathcal{F})$.

### (f) Bonus: $\Theta(n^{-1/2})$ scale (5 pts)

**Question.** Show $\hat{\mathfrak{R}}_S(\mathcal{F})=\Theta(n^{-1/2})$; same for $\mathcal{M},\mathcal{I}$; conclude $\hat{\mathfrak{R}}_S(\mathcal{I}_k)\le Ck/\sqrt n$.

**Write.**

1. $\hat{\mathfrak{R}}_S(\mathcal{F})=\frac1n\mathbb{E}\max_{t\le n}|W_t|$, $W_t$ random walk.

2. $\mathbb{E}\max|W_t|=\Theta(\sqrt n)$ $\Rightarrow$ $\hat{\mathfrak{R}}_S(\mathcal{F})=\Theta(n^{-1/2})$.

3. $\mathcal{M},\mathcal{I}$ same order; $\mathcal{I}_k\le Ck/\sqrt n$.

**Answer.** $\hat{\mathfrak{R}}_S(\mathcal{F})=\Theta(n^{-1/2})$.

## Problem 3. Boolean combinations and tree cuts (15)

Finite classes $\mathcal{S}_i$ with VC dims $d_i$; Boolean operations build $\mathcal{T}$. Tree $T=(V,E)$ with root $r$, $\ge3$ leaves; classes $\mathcal{F},\mathcal{A}_k,\mathcal{B}_k$ from edge cuts.

### (a) Growth function product

**Question.** Prove $\Pi_{\mathcal{T}}(m)\le\prod_{i=1}^k\Pi_{\mathcal{S}_i}(m)$.

**Write.**

1. Each $T=f(A_1,\ldots,A_k)$ determined by restrictions $(A_i|_S)$.

2. At most $\prod_i\Pi_{\mathcal{S}_i}(m)$ distinct $k$-tuples on $S$.

3. $\Rightarrow\Pi_{\mathcal{T}}(m)\le\prod_i\Pi_{\mathcal{S}_i}(m)$.

**Answer.** $\Pi_{\mathcal{T}}(m)\le\prod_{i=1}^k\Pi_{\mathcal{S}_i}(m)$.

### (b) Sauer bound on $\mathrm{VCdim}(\mathcal{T})$

**Question.** With $s=\sum d_i$, prove $\mathrm{VCdim}(\mathcal{T})\le4s\log_2(4s)$ for $s\ge1$; if $d_i\le d$, bound $O(dk\log(dk))$; discuss $s=0$.

**Write.**

1. Sauer per factor: $\Pi_{\mathcal{S}_i}(m)\le(m+1)^{d_i}$. Product $\le(m+1)^s$.

2. Need $m$ with $(m+1)^s<2^m$; $m\le4s\log_2(4s)$ blocks shattering.

3. $s=0$: singleton classes $\Rightarrow\mathrm{VCdim}=0$. If $d_i\le d$: $O(dk\log(dk))$.

**Answer.** $\mathrm{VCdim}(\mathcal{T})\le4s\log_2(4s)$.

### (c) Single-edge cut class $\mathcal{F}$

**Question.** $\mathcal{F}=\{\varnothing,V\}\cup\{\text{vertex set of each component after deleting one edge}\}$. Find $\mathrm{VCdim}(\mathcal{F})$.

**Write.**

1. Nontrivial $h\in\mathcal{F}$ = one side of single edge cut (connected).

2. Path $a$--$b$--$c$: label $(1,0,1)$ impossible for one cut. $\Rightarrow\mathrm{VCdim}\le2$.

3. Any edge endpoints shatter two vertices $\Rightarrow\mathrm{VCdim}\ge2$.

**Answer.** $\mathrm{VCdim}(\mathcal{F})=2$.

### (d) Root component class $\mathcal{A}_k$

**Question.** $\mathcal{A}_k$: unions of components that contain $r$ after removing $\le k$ edges. Prove $\mathrm{VCdim}(\mathcal{A}_k)=O(k\log k)$.

**Write.**

1. $\mathcal{A}_k$ = Boolean function of $\le k$ edge-cut bits toward $r$.

2. $s=O(k)$ sum of VC dims of elementary classes.

3. Problem 3(b): $\mathrm{VCdim}(\mathcal{A}_k)=O(k\log k)$.

**Answer.** $\mathrm{VCdim}(\mathcal{A}_k)=O(k\log k)$.

### (e) Class $\mathcal{B}_k$ (reconnect after cut)

**Question.** Delete $\le k$ edges, then add back any subset of them; $\mathcal{B}_k$ collects vertex sets connected to $r$ \emph{after} re-adding but not directly connected before deletion on the witnessing move. Prove $\mathrm{VCdim}(\mathcal{B}_k)=O(k\log k)$.

**Write.**

1. Encode delete/re-add of $\le k$ edges ($O(k)$ binary inputs).

2. Boolean composition of $O(k)$ classes each $O(1)$ VC on tree nodes.

3. $\mathrm{VCdim}(\mathcal{B}_k)=O(k\log k)$.

**Answer.** $\mathrm{VCdim}(\mathcal{B}_k)=O(k\log k)$.

## Problem 4. Geometric VC dimensions (15)

Regions include boundary; polygons are simple unless noted. Problem~3 may be reused for Boolean bounds.

### (a) Triangles in $\mathbb{R}^2$

**Question.** Find $\mathrm{VCdim}$ of all triangles in the plane.

**Write.**

1. Lower ($\ge 7$): same $7$-point construction as convex $\le 3$-gons in (b); every convex $3$-gon is a triangle.

2. Upper ($\le 7$): triangle $=$ convex $3$-gon (three halfplanes, $6$ parameters); shattered $m$ forces $2^m\le m^{O(1)}$ (Warren / same bound $2d+1$ with $d=3$ as part (b)).

**Answer.** $\mathrm{VCdim}(\text{triangles})=7$.

### (b) Convex $\le d$-gons

**Question.** For $d\ge3$, VC dimension of convex polygons with at most $d$ vertices in $\mathbb{R}^2$.

**Write.**

1. Upper: convex $\le d$-gon $\subseteq$ intersection of $\le d$ halfplanes $\Rightarrow\mathrm{VCdim}\le2d+1$.

2. Lower: construction on $2d+1$ points (ellipse arc).

**Answer.** $\mathrm{VCdim}=2d+1$.

### (c) Simple polygons $\mathcal{P}_d$

**Question.** Prove $\mathrm{VCdim}(\mathcal{P}_d)=O(d\log d)$ using triangulation and Problem~3.

**Write.**

1. Triangulate simple $d$-gon into $\le d-2$ triangles.

2. Indicator $h_P=\bigvee h_{\text{triangle}}$; $T\le d-2$ factors VC $7$.

3. Problem 3(b): $\mathrm{VCdim}(\mathcal{P}_d)=O(d\log d)$.

**Answer.** $\mathrm{VCdim}(\mathcal{P}_d)=O(d\log d)$.

### (d) Axis-aligned boxes $\mathcal{B}_n$

**Question.** VC dimension of $\mathcal{B}_n=\{\prod_{i=1}^n[a_i,b_i]\}$ in $\mathbb{R}^n$.

**Write.**

1. Lower: points $\pm e_i$ shattered independently per axis ($2n$ points).

2. Upper: $2n$ parameters $(a_i,b_i)$ $\Rightarrow$ cannot shatter $>2n$.

**Answer.** $\mathrm{VCdim}(\mathcal{B}_n)=2n$.

### (e) Sine thresholds $\mathcal{H}_{\mathrm{sin}}$

**Question.** Prove $\mathcal{H}_{\mathrm{sin}}=\{x\mapsto\mathbf{1}\{\sin(\omega x)>0\}:\omega\in\mathbb{R}\}$ has infinite VC dimension.

**Write.**

1. Given $m$ points $x_1<\cdots<x_m$, choose $\omega$ so signs $\mathrm{sign}(\sin(\omega x_i))$ realize any labeling (IVT in $\omega$).

2. No uniform bound on $m$ $\Rightarrow$ $\mathrm{VCdim}=\infty$.

**Answer.** $\mathrm{VCdim}(\mathcal{H}_{\mathrm{sin}})=\infty$.

## Problem 5. Radon and halfspace VC (15)

Affine geometry in $\mathbb{R}^n$; rotated boxes $\mathcal{B}_n^{\mathrm{rot}}$.

### (a) Radon's theorem

**Question.** Any $n+2$ points in $\mathbb{R}^n$ split into disjoint $A,B$ with $\mathrm{conv}(A)\cap\mathrm{conv}(B)\neq\varnothing$.

**Write.**

1. Induction on $n$; base $n=1$ (3 collinear points).

2. Affine dependence of $n+2$ points in $\mathbb{R}^n$ $\Rightarrow$ split weights $+$ / $-$ into hull intersection.

**Answer.** Radon: $n+2$ points, disjoint partition, intersecting convex hulls.

### (b) VCdim of affine halfspaces $\mathcal{H}_n$

**Question.** Using Radon, find $\mathrm{VCdim}(\mathcal{H}_n)$ in $\mathbb{R}^n$.

**Write.**

1. Lower: $n+1$ affine independent points shattered by hyperplanes.

2. Upper: Radon on any $n+2$ labeled set forbids strict linear separation of two nonempty parts.

**Answer.** $\mathrm{VCdim}(\mathcal{H}_n)=n+1$.

### (c) Rotated boxes $\mathcal{B}_n^{\mathrm{rot}}$

**Question.** Prove $\mathrm{VCdim}(\mathcal{B}_n^{\mathrm{rot}})=O(n^2\log n)$.

**Write.**

1. Rotated box $=\bigcap_{j=1}^{2n}$ halfspace; each class VC $n+1$.

2. $s=O(n^2)$ in Problem 3(b) $\Rightarrow$ $O(n^2\log n)$.

**Answer.** $\mathrm{VCdim}(\mathcal{B}_n^{\mathrm{rot}})=O(n^2\log n)$.

## Problem 6. Weighted Rademacher generalization (15)

Recall Theorem~3.3 (Mohri-style): for $\mathcal{G}$ mapping to $[0,1]$, with weights $w_i\ge0$, $\sum w_i=1$, define $\hat{\mathfrak{R}}_{S,w}(\mathcal{G})=\mathbb{E}_\sigma\sup_{g\in\mathcal{G}}\sum_i w_i\sigma_i g(Z_i)$ and $\mathfrak{R}_{m,w}(\mathcal{G})=\mathbb{E}_S\hat{\mathfrak{R}}_{S,w}$.

### (a) Population weighted bound

**Question.** With prob.\ $\ge1-\delta$, for all $g\in\mathcal{G}$: $$\mathbb{E}[g(Z)]\le\sum_i w_i g(Z_i)+2\mathfrak{R}_{m,w}(\mathcal{G})+\sqrt{\frac{\log(1/\delta)}{2}\sum_i w_i^2}.$$

**Write.**

1. $\Phi(S)=\sup_g(\mathbb{E}g-\sum w_i g(Z_i))$; change one $Z_j$ $\Rightarrow|\Delta\Phi|\le w_j$.

2. McDiarmid: tail $\sqrt{\frac{\log(1/\delta)}{2}\sum w_i^2}$.

3. Symmetrization: $\mathbb{E}\Phi\le2\mathfrak{R}_{m,w}(\mathcal{G})$.

**Answer.** Weighted generalization bound with tail $\sqrt{\frac{\log(1/\delta)}{2}\sum w_i^2}$ and complexity $2\mathfrak{R}_{m,w}(\mathcal{G})$.

### (b) Empirical weighted bound

**Question.** With prob.\ $\ge1-\delta$: $$\mathbb{E}[g(Z)]\le\sum_i w_i g(Z_i)+2\hat{\mathfrak{R}}_{S,w}(\mathcal{G})+3\sqrt{\frac{\log(2/\delta)}{2}\sum_i w_i^2}.$$

**Write.**

1. Population bound (a) + concentration $\mathfrak{R}_{m,w}\le\hat{\mathfrak{R}}_{S,w}+$ slack.

2. Union bound $\delta/2+\delta/2$ $\Rightarrow$ factor $3$ on variance term.

**Answer.** $\mathbb{E}g\le\sum w_i g(Z_i)+2\hat{\mathfrak{R}}_{S,w}+3\sqrt{\frac{\log(2/\delta)}{2}\sum w_i^2}$ w.h.p.

## Problem 7. PAC with one training mistake (15)

Binary $\mathcal{H}$; allow $\hat R_S(h)\le1/m$ (at most one mistake on $m$ samples). Ghost sample $S'\sim\mathcal{D}^m$ independent of $S$.

### (a) Ghost sample inequality

**Question.** Prove $$\mathbb{P}(\exists h:\hat R_S(h)\le1/m,\ R(h)>\varepsilon)\le2\,\mathbb{P}(\exists h:\hat R_S(h)\le1/m,\ \hat R_{S'}(h)>\varepsilon/2).$$

**Write.**

1. Bad $h$: $\hat R_S\le1/m$, $R>\varepsilon$. Ghost $S'$: $\hat R_{S'}$ binomial mean $R$.

2. Chebyshev: $\mathbb{P}(\hat R_{S'}>\varepsilon/2)$ large when $R>\varepsilon$, $m\varepsilon\ge2$.

3. Swap expectations $\Rightarrow$ factor $2$ (ghost symmetrization).

**Answer.** Ghost-sample factor: $\mathbb{P}(\exists\text{ bad }h)\le2\,\mathbb{P}(\exists h:\hat R_S(h)\le1/m,\ \hat R_{S'}(h)>\varepsilon/2)$.

### (b) Hypergeometric mistake split

**Question.** Pool $T$ of $2m$ distinct points splits into $S,S'$ of size $m$. If $h$ has exactly $\ell\ge1$ errors on $T$, show $\mathbb{P}(\hat R_S(h)\le1/m)\le\ell\cdot2^{-(\ell-1)}$.

**Write.**

1. $\hat R_S\le1/m$ iff $\le1$ error of $h$ on $T$ lies in $S$.

2. Split: $0$ errors in $S$ (prob.\ $2^{-\ell}$) or unique error $j$ in $S$ (events $E_j$, disjoint).

3. $\mathbb{P}(\hat R_S\le1/m)\le 2^{-\ell}+\ell\cdot2^{-\ell}=(\ell+1)2^{-\ell}\le\ell\cdot2^{-(\ell-1)}$ for $\ell\ge1$.

**Answer.** $\mathbb{P}(\hat R_S(h)\le1/m\mid \ell\text{ errors on }T)\le\ell\cdot2^{-(\ell-1)}$.

### (c) Combinatorial PAC bound

**Question.** Combine (a--b) and growth function: $$\mathbb{P}(\exists h:\hat R_S(h)\le1/m,\ R(h)>\varepsilon)\le8m\,\Pi_{\mathcal{H}}(2m)\,2^{-m\varepsilon/2}.$$

**Write.**

1. $2m$ pool $T$; split $(S,S')$. Bad $\Rightarrow\ell>m\varepsilon/2$.

2. (b) per labeling: $\le2m\cdot2^{-m\varepsilon/2}$.

3. Union $\Pi_{\mathcal{H}}(2m)$ and symmetrization: $\le8m\,\Pi_{\mathcal{H}}(2m)2^{-m\varepsilon/2}$.

**Answer.** $\mathbb{P}(\exists h:\hat R_S(h)\le1/m,R(h)>\varepsilon)\le8m\,\Pi_{\mathcal{H}}(2m)2^{-m\varepsilon/2}$.

### (d) Sauer rate with one mistake

**Question.** If $d=\mathrm{VCdim}(\mathcal{H})\le m$, with prob.\ $\ge1-\delta$ every $h$ with $\hat R_S(h)\le1/m$ has $$R(h)\le C\frac{d\log(em/d)+\log(1/\delta)}{m}.$$

**Write.**

1. Sauer: $\Pi_{\mathcal{H}}(2m)\le(2em/d)^d$.

2. Set (c) $\le\delta$; solve $\varepsilon=\Theta\bigl(\frac{d\log(em/d)+\log(1/\delta)}{m}\bigr)$.

**Answer.** $R(h)=O\bigl(\frac{d\log(em/d)+\log(1/\delta)}{m}\bigr)$ for $\hat R_S\le1/m$.

## Problem 8. No free lunch (bonus) (20 bonus)

Finite $\mathcal{X}$, learner $A(S)$, $|S|=m\le|\mathcal{X}|/2$, loss $\ell_D(h)=\mathbb{P}_{(x,y)\sim D}[h(x)\ne y]$.

### (a) Finite NFL construction

**Question.** Show $\exists D$ and target $f$ with $\ell_D(f)=0$ but $\mathbb{P}_S[\ell_D(A(S))\ge1/8]\ge1/7$.

**Write.**

1. $\mathcal{X}_0$, $|\mathcal{X}_0|=2m$; uniform $D$; random $f$ on $\mathcal{X}_0$.

2. Learner sees $m$ labels; expected error on unseen half $\ge1/4$ under random $f$.

3. Exist $f$ with $\mathbb{P}_S[\ell_D(A(S))\ge1/8]\ge1/7$.

**Answer.** Some realizable $D$ makes every learner fail with constant probability on unseen half of $\mathcal{X}_0$.

### (b) Infinite $\mathcal{X}$ and practice

**Question.** If $\mathcal{X}$ is infinite, show $\mathcal{H}=\{0,1\}^{\mathcal{X}}$ is not PAC-learnable. Discuss large modern models vs NFL.

**Write.**

1. Embed finite NFL on size-$2m$ subset for each $m$ $\Rightarrow$ $\{0,1\}^{\mathcal{X}}$ not PAC.

2. Practice: structural assumptions (manifold, margin, low norm) restrict targets; not contradicting worst-case NFL.

**Answer.** All functions class not PAC-learnable on infinite $\mathcal{X}$; modern ML relies on assumptions NFL removes.
