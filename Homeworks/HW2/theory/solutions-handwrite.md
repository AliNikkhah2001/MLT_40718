# MLT 40718 · Machine Learning Theory — Homework 2 · handwriting sheet

*Fall 1405 · Sharif CE*

Handwriting sheet for Homework 2 theory. Every part keeps the full correct derivation and the final statement, but drops study-only prose (notation hints, in-words paraphrases, warm-up examples, why-asides, corner commentary). Use this to copy onto paper; keep the detailed walkthrough open when you want intuition.

## Problem 1. PAC learning: disks, triangles, boxes, interval unions (10)

For each concept class $\mathcal{C}$ we must give a realizable PAC learner and a sample-size bound in $\varepsilon,\delta$. Restriction: **no VC-dimension arguments**. The tools used are the elementary ones: “a fixed region of mass $\ge\varepsilon$ must be hit” (probability $(1-\varepsilon)^m\le e^{-\varepsilon m}$), a union bound over finitely many fixed regions, and, for (b) and (d), a union bound over which few sample points the learner remembers (sample compression), never over a class that depends on the sample.

### (a) Origin-centered disks in $\mathbb{R}^2$

**Question.** Show $\mathcal{C}=\{B_r(0):r>0\}$ (closed disks about the origin) is PAC-learnable. Give algorithm and $m(\varepsilon,\delta)$.

**Write.**

1. $h_r=\mathbf 1\{\|x\|\le r\}$, target radius $R^\star$. Learner: $\hat r=\max\{\|x\|:(x,1)\in S\}$ ($0$ if no positive). All positives lie in $B_{R^\star}$, so $\hat r\le R^\star$ and $h_{\hat r}$ has no false positives.

2. Only errors are positives in the ring: $R(h_{\hat r})=\mathbb P(\hat r<\|X\|\le R^\star)$.

3. Let $r_\varepsilon$ be the smallest radius with $\mathbb P(r_\varepsilon<\|X\|\le R^\star)\le\varepsilon$ (depends on $D$ only). Then $A=\{r_\varepsilon\le\|x\|\le R^\star\}$ has mass $\ge\varepsilon$ (ring mass $>\varepsilon$ for $r<r_\varepsilon$, let $r\uparrow r_\varepsilon$).

4. If $R(h_{\hat r})>\varepsilon$ then $\hat r<r_\varepsilon$, so no sample point lies in $A$. By independence $\mathbb P(\text{all }m\text{ miss }A)=(1-\mathbb P(A))^m\le(1-\varepsilon)^m\le e^{-\varepsilon m}$.

5. $e^{-\varepsilon m}\le\delta\iff m\ge\frac1\varepsilon\ln\frac1\delta$.

**Answer.** $\hat r=$ max norm of a positive example; $m\ge\frac1\varepsilon\ln\frac1\delta$ gives $\mathbb P(R(h_{\hat r})>\varepsilon)\le\delta$.

### (b) Right triangles on the positive axes

**Question.** PAC-learn $\mathcal{C}=\{\Delta(a,b):a,b>0\}$ where $\Delta(a,b)$ is the triangle with vertices $(0,0),(a,0),(0,b)$ and legs on the $+$axes.

**Write.**

1. $T_\theta=\{x,y\ge0:\ ux+vy\le1\}$, $\theta=(1/a,1/b)$; target $\theta^\star$. Consistent: positives $ux+vy\le1$, negatives *in the quadrant* $ux+vy>1$ (negatives outside the quadrant are negative for every triangle: no constraint). Reason for $(u,v)$: conditions become linear. (Coordinatewise maxima fail: $(1,2),(2,1)$ give $a=b=2$ but $1/2+2/2>1$.)

2. Learner: LP in $z=(\gamma,u,v)$: $\max\gamma$ s.t. $F$: $u\ge\gamma,v\ge\gamma,\gamma\le1$; positives $ux+vy\le1-\gamma$; quadrant negatives $ux+vy\ge1+\gamma$; ties: min $u$, then min $v$ ($=$ lexicographic best point $\hat z(S)$). Feasible with $\gamma>0$ (take $(1-\eta)\theta^\star$, $\eta$ small), so the output is strictly consistent. The best point exists: each of the three stages is a bounded LP on a closed polyhedron.

3. **Claim:** $\exists I$, $|I|\le3$, with $\hat z(S_I)=\hat z(S)$ (so $\hat\theta=\rho(S_I)$, $\rho$ = “solve the LP on these $\le3$ points”). Proof in steps 4–6.

4. **Helly in $\mathbb R^3$** (from Radon, 5(a)): convex $K_0..K_N$, every $4$ meet $\Rightarrow$ all meet. Induction: $p_i\in\bigcap_{j\ne i}K_j$; $N+1\ge5$ points, Radon split $A\sqcup B$, $c\in\mathrm{conv}(p_A)\cap\mathrm{conv}(p_B)$; for any $K_j$ one of $A,B$ avoids $j$, its points all lie in $K_j$, so $c\in K_j$. Use: empty intersection $\Rightarrow$ some $4$ already empty.

5. **Tie-break $=$ tiny objective.** $c_\epsilon\cdot z=-\gamma+\epsilon u+\epsilon^2v$. On a polytope with lexicographic best $\hat z$: for each other vertex $w$, $c_\epsilon\cdot(w-\hat z)$ is a polynomial in $\epsilon$ whose first nonzero coefficient is $>0$ (that is what “lex best” means), so it is $>0$ for small $\epsilon$; a linear function is minimized at a vertex (finitely many), hence $\hat z$ minimizes $c_\epsilon$ for all small $\epsilon$.

6. **Proof of claim.** Intersect everything with a big box $B_R$ (contains $\hat z(S)$ and all $\hat z_J$, $J\subseteq$ sample constraints; optima unchanged; sets are polytopes). Fix small $\epsilon$: $\hat z$ minimizes $c_\epsilon$ on $P(S)$. Convex sets $K_0=\{c_\epsilon\cdot z<c_\epsilon\cdot\hat z\}\cap F\cap B_R$, $K_k=G_k\cap F\cap B_R$: empty intersection, any $4$ without $K_0$ contain $\hat z$, so $K_0$ and $\le3$ sets $K_k$ ($k\in I$) are already empty, i.e. $\hat z$ minimizes $c_\epsilon$ on $P_I$. Finitely many $I$: one $I$ works for $\epsilon_n\downarrow0$. Also $\hat z_I$ minimizes $c_{\epsilon_n}$ on $P_I$, so $c_{\epsilon_n}\cdot(\hat z-\hat z_I)=0$ for infinitely many $\epsilon_n$: a polynomial of degree $\le2$ with infinitely many roots is $0$, so $\hat z=\hat z_I$.

7. Fix $I$; condition on $S_I$: $h_I$ is a fixed triangle, other $m-3$ points i.i.d. independent of it. If $\mathrm{err}(h_I)>\varepsilon$ they are all correct w.p. $\le(1-\varepsilon)^{m-3}$. Union over $\le(m+1)^3$ sets $I$ (triples over $\{0..m\}$): $\mathbb P(\mathrm{err}(\hat\theta)>\varepsilon)\le(m+1)^3e^{-\varepsilon(m-3)}$ (the output is consistent with every point off $I$).

8. With $\ln(m+1)\le\ln\frac6\varepsilon+\frac{\varepsilon(m+1)}6$ (from $\ln y\le y-1$) this is $\le\delta$ when $m\ge7+\frac6\varepsilon\ln\frac6\varepsilon+\frac2\varepsilon\ln\frac1\delta$.

**Answer.** Max-margin consistent triangle (compression size $3$); $m\ge7+\frac6\varepsilon\ln\frac6\varepsilon+\frac2\varepsilon\ln\frac1\delta$, i.e. $O(\frac1\varepsilon(\ln\frac1\varepsilon+\ln\frac1\delta))$.

### (c) Axis-aligned boxes in $\mathbb{R}^n$

**Question.** PAC-learn $\mathcal{C}=\{\prod_{i=1}^n[a_i,b_i]: a_i\le b_i\}$.

**Write.**

1. Learner: $\hat a_i=\min,\ \hat b_i=\max$ of $x_i$ over positives (tightest box; output $\varnothing$ if no positive sample appears). Positives $\subset B^\star$, so $\hat B\subseteq B^\star$; errors $=B^\star\setminus\hat B$.

2. For each of the $2n$ faces choose the slab $L_j\subseteq B^\star$ at that face, with the smallest cut such that $\mathbb P(L_j)\ge\frac\varepsilon{2n}$; every strictly shorter slab has mass $<\frac\varepsilon{2n}$, so their union has mass $\le\frac\varepsilon{2n}$.

3. If every $L_j$ contains a sample point, $B^\star\setminus\hat B\subseteq\bigcup_j(\text{shorter slab }j)$, mass $\le2n\cdot\frac\varepsilon{2n}=\varepsilon$. So error $>\varepsilon$ $\Rightarrow$ some $L_j$ empty.

4. Union bound: $\mathbb P(\mathrm{err}>\varepsilon)\le2n(1-\frac\varepsilon{2n})^m\le2n\,e^{-\varepsilon m/(2n)}\le\delta\iff m\ge\frac{2n}\varepsilon\ln\frac{2n}\delta$.

**Answer.** Tightest box around positives; $m\ge\frac{2n}\varepsilon\ln\frac{2n}\delta$.

### (d) Unions of $\le p$ closed intervals on $\mathbb{R}$

**Question.** PAC-learn $\mathcal{C}=\bigcup_{j=1}^p[a_j,b_j]$ with $a_j\le b_j$.

**Write.**

1. Learner: among unions of $\le p$ intervals with endpoints at *positive* sample points, output one consistent with all data. One exists: shrink each true component to $[\min,\max]$ of the positives it contains.

2. Sorted endpoints $z_1\le\dots\le z_{2q}$ ($q\le p$) give $[z_1,z_2]\cup[z_3,z_4]\cup\cdots$, so output $=\rho(S_I)$ with $I\in\{0,1,\dots,m\}^{2p}$ an ordered $2p$-tuple allowing repeats (for singletons $[x_k,x_k]$; $0=$ unused) and $\rho$ fixed.

3. Fix $I$, condition on $S_I$: $h_I$ fixed, other $m-2p$ points i.i.d. independent. If $\mathrm{err}(h_I)>\varepsilon$ they are all correct w.p. $\le(1-\varepsilon)^{m-2p}$.

4. Union over $\le(m+1)^{2p}$ lists $I$: $\mathbb P(\mathrm{err}>\varepsilon)\le(m+1)^{2p}e^{-\varepsilon(m-2p)}$.

5. With $\ln(m+1)\le\ln\frac{4p}\varepsilon+\frac{\varepsilon(m+1)}{4p}$ this is $\le\delta$ for $m\ge4p+1+\frac{4p}\varepsilon\ln\frac{4p}\varepsilon+\frac2\varepsilon\ln\frac1\delta$.

**Answer.** Compression size $2p$: $m\ge4p+1+\frac{4p}\varepsilon\ln\frac{4p}\varepsilon+\frac2\varepsilon\ln\frac1\delta$.

## Problem 2. Rademacher complexity: thresholds, monotonicity, intervals (15 (+5 bonus))

Nonempty classes $\mathcal{F},\mathcal{G}$ on $\mathcal{X}$ with finite empirical Rademacher complexities; empirical Rademacher $\hat{\mathfrak{R}}_S(\mathcal{F})=\frac1m\mathbb{E}_\sigma\sup_{f\in\mathcal{F}}\sum_i\sigma_i f(x_i)$. On $\mathcal{X}=[n]$, $S=(1,\ldots,n)$, thresholds $f_t(x)=\mathbf{1}\{x\le t\}$, monotone $\mathcal{M}$, intervals $\mathcal{I},\mathcal{I}_k$.

### (a) Convex hull

**Question.** Prove $\hat{\mathfrak{R}}_S(\mathrm{conv}(\mathcal{F}))=\hat{\mathfrak{R}}_S(\mathcal{F})$.

**Write.**

1. Fix $\sigma$; $\Phi(h)=\sum_i\sigma_ih(x_i)$ is linear in $h$. For $h=\sum_j\alpha_jf_j\in\mathrm{conv}(\mathcal F)$ ($\alpha_j\ge0$, $\sum\alpha_j=1$): $\Phi(h)=\sum_j\alpha_j\Phi(f_j)\le\max_j\Phi(f_j)\le\sup_{\mathcal F}\Phi$ (weights are nonnegative and sum to $1$).

2. So $\sup_{\mathrm{conv}(\mathcal F)}\Phi\le\sup_{\mathcal F}\Phi$; and $\mathcal F\subseteq\mathrm{conv}(\mathcal F)$ gives $\ge$. Equal for every $\sigma$; take $\mathbb E_\sigma$, divide by $m$.

**Answer.** $\hat{\mathfrak{R}}_S(\mathrm{conv}(\mathcal{F}))=\hat{\mathfrak{R}}_S(\mathcal{F})$.

### (b) Minkowski sum $\mathcal{F}+\mathcal{G}$

**Question.** Prove $\hat{\mathfrak{R}}_S(\mathcal{F}+\mathcal{G})=\hat{\mathfrak{R}}_S(\mathcal{F})+\hat{\mathfrak{R}}_S(\mathcal{G})$ and pass to population $\mathfrak{R}$ when expectations exist.

**Write.**

1. $\sum\sigma_i(f+g)(x_i)=\sum\sigma_i f(x_i)+\sum\sigma_i g(x_i)$.

2. $\sup_{f,g}(\cdot)\le\sup_f\sum_i\sigma_i f(x_i)+\sup_g\sum_i\sigma_i g(x_i)$. Reverse: for any $\eta>0$, pick $f_\eta\in\mathcal F,g_\eta\in\mathcal G$ within $\eta$ of each sup; then $\sup_{f,g}\sum_i\sigma_i(f+g)(x_i)\ge\sup_f\sum_i\sigma_i f(x_i)+\sup_g\sum_i\sigma_i g(x_i)-2\eta$; let $\eta\to0^+$.

3. $\mathfrak{R}(\mathcal{F}+\mathcal{G})=\mathbb{E}_S\hat{\mathfrak{R}}_S(\mathcal{F}+\mathcal{G})$ same split.

**Answer.** $\hat{\mathfrak{R}}_S(\mathcal{F}+\mathcal{G})=\hat{\mathfrak{R}}_S(\mathcal{F})+\hat{\mathfrak{R}}_S(\mathcal{G})$ and the same for $\mathfrak{R}$.

### (c) Monotone $\mathcal{M}=\mathrm{conv}(\mathcal{F})$

**Question.** On $[n]$, show $\mathcal{M}=\mathrm{conv}(\mathcal{F})$ for thresholds $f_t$, and $\mathfrak{R}_S(\mathcal{M})=\frac1n\mathbb{E}_\sigma[\max_{0\le t\le n}\sum_{i=1}^t\sigma_i]$.

**Write.**

1. Let $h\in\mathcal M$, $h(n+1):=0$, $\alpha_t=h(t)-h(t+1)\ge0$ ($1\le t\le n$), $\alpha_0=1-h(1)\ge0$. Telescoping: $h(i)=\sum_{t\ge i}\alpha_t=\sum_{t=1}^n\alpha_tf_t(i)$, and $\sum_{t=0}^n\alpha_t=1$ with $f_0\equiv0\in\mathcal F$. So $h\in\mathrm{conv}(\mathcal F)$.

2. Conversely each $f_t$ is nonincreasing in $\{0,1\}$ and convex combinations keep both properties: $\mathrm{conv}(\mathcal F)\subseteq\mathcal M$. So $\mathcal M=\mathrm{conv}(\mathcal F)$.

3. $\sum_i\sigma_if_t(i)=\sum_{i\le t}\sigma_i$; by (a) $\hat{\mathfrak R}_S(\mathcal M)=\hat{\mathfrak R}_S(\mathcal F)=\frac1n\mathbb E_\sigma\max_{0\le t\le n}\sum_{i\le t}\sigma_i$ (no absolute value; $S$ fixed).

**Answer.** $\mathcal M=\mathrm{conv}(\mathcal F)$ and $\mathfrak R_S(\mathcal M)=\frac1n\mathbb E_\sigma\bigl[\max_{0\le t\le n}\sum_{i=1}^t\sigma_i\bigr]$.

### (d) Intervals vs thresholds

**Question.** Prove $\hat{\mathfrak{R}}_S(\mathcal{F})\le\hat{\mathfrak{R}}_S(\mathcal{I})\le2\hat{\mathfrak{R}}_S(\mathcal{F})$.

**Write.**

1. $f_t=\mathbf 1_{(0,t]}\in\mathcal I$, so $\mathcal F\subseteq\mathcal I$ and $\hat{\mathfrak R}_S(\mathcal F)\le\hat{\mathfrak R}_S(\mathcal I)$ (sup over a larger set).

2. $\mathbf 1_{(a,b]}=f_b-f_a$ (empty interval: $f_a-f_a$). So $\mathcal I\subseteq\mathcal F+(-\mathcal F)$.

3. By (b): $\hat{\mathfrak R}_S(\mathcal F+(-\mathcal F))=\hat{\mathfrak R}_S(\mathcal F)+\hat{\mathfrak R}_S(-\mathcal F)$, and $\hat{\mathfrak R}_S(-\mathcal F)=\frac1n\mathbb E\sup_f\sum(-\sigma_i)f(x_i)=\hat{\mathfrak R}_S(\mathcal F)$ since $-\sigma\overset d=\sigma$. So $\hat{\mathfrak R}_S(\mathcal I)\le2\hat{\mathfrak R}_S(\mathcal F)$.

**Answer.** $\hat{\mathfrak R}_S(\mathcal F)\le\hat{\mathfrak R}_S(\mathcal I)\le2\hat{\mathfrak R}_S(\mathcal F)$.

### (e) Union of $k$ intervals $\mathcal{I}_k$

**Question.** Prove $\hat{\mathfrak{R}}_S(\mathcal{I}_k)\le2k\,\hat{\mathfrak{R}}_S(\mathcal{F})$.

**Write.**

1. $h\in\mathcal I_k$: indicator of $\le k$ disjoint intervals; for disjoint sets $\mathbf 1_{\cup I_j}=\sum_j\mathbf 1_{I_j}$. Pad with $\mathbf 1_\varnothing=0\in\mathcal I$: $\mathcal I_k\subseteq\mathcal I+\cdots+\mathcal I$ ($k$ times).

2. By (b) iterated: $\hat{\mathfrak R}_S(\mathcal I_k)\le k\,\hat{\mathfrak R}_S(\mathcal I)$; by (d) $\le2k\,\hat{\mathfrak R}_S(\mathcal F)$.

**Answer.** $\hat{\mathfrak R}_S(\mathcal I_k)\le2k\,\hat{\mathfrak R}_S(\mathcal F)$.

### (f) Bonus: $\Theta(n^{-1/2})$ scale (5 pts)

**Question.** Show $\hat{\mathfrak{R}}_S(\mathcal{F})=\Theta(n^{-1/2})$; same for $\mathcal{M},\mathcal{I}$; conclude $\hat{\mathfrak{R}}_S(\mathcal{I}_k)\le Ck/\sqrt n$.

**Write.**

1. By (c): $\hat{\mathfrak R}_S(\mathcal F)=\frac1n\mathbb E M_n$, $M_n=\max_{0\le t\le n}W_t\ge0$, $W_t=\sum_{i\le t}\sigma_i$.

2. Lower: $M_n\ge W_n^+$, so $\mathbb EM_n\ge\frac12\mathbb E|W_n|$ (symmetry). $\mathbb EW_n^2=n$, $\mathbb EW_n^4=3n^2-2n\le3n^2$. For $a\ge0$, $c>0$, $s=ca$: $a-\frac12(3ca^2-c^3a^4)=\frac a2(s-1)^2(s+2)\ge0$. With $a=|W_n|$, $c=1/\sqrt{3n}$ and expectations: $\mathbb E|W_n|\ge\frac12(3cn-3c^3n^2)=\frac12(\sqrt{3n}-\sqrt{n/3})=\sqrt{n/3}$; so $\mathbb EM_n\ge\frac12\sqrt{n/3}$.

3. Upper (reflection): $\tau$ = first hit of integer $a\ge1$; flipping $\sigma_{\tau+1..n}$ maps $\{M_n\ge a,W_n<a\}$ onto $\{W_n>a\}$. So $\mathbb P(M_n\ge a)=\mathbb P(W_n\ge a)+\mathbb P(W_n>a)\le2\mathbb P(W_n\ge a)$; sum over $a\ge1$: $\mathbb EM_n\le2\mathbb EW_n^+=\mathbb E|W_n|\le\sqrt n$ (as $0\le\mathrm{Var}|W_n|=n-(\mathbb E|W_n|)^2$).

4. So $\hat{\mathfrak R}_S(\mathcal F)=\Theta(n^{-1/2})$. $\mathcal M$: equal by (c). $\mathcal I$: between $\hat{\mathfrak R}(\mathcal F)$ and $2\hat{\mathfrak R}(\mathcal F)$ by (d). $\mathcal I_k$: by (e) $\le2k\,\hat{\mathfrak R}(\mathcal F)\le2k/\sqrt n$.

**Answer.** $\hat{\mathfrak R}_S(\mathcal F)=\Theta(n^{-1/2})$; same for $\mathcal M,\mathcal I$; $\hat{\mathfrak R}_S(\mathcal I_k)\le Ck/\sqrt n$ with $C=2$.

## Problem 3. Boolean combinations and tree cuts (15)

Nonempty classes $\mathcal{S}_i$ with finite VC dims $d_i$; Boolean operations build $\mathcal{T}$. Tree $T=(V,E)$ with root $r$, $\ge3$ leaves; classes $\mathcal{F},\mathcal{A}_k,\mathcal{B}_k$ from edge cuts.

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

1. Sauer (each $d_i<\infty$): $\Pi_{\mathcal S_i}(m)\le\sum_{j\le d_i}\binom mj\le(m+1)^{d_i}$ (a subset of $[m]$ of size $\le d_i$ is a $d_i$-tuple over $\{0,\dots,m\}$). Proof of Sauer: induct on $m+d$; labelings $H$ on $x_1..x_m$ split as $|H|=|H'|+|H''|$ ($H'$: forget $x_m$; $H''$: those occurring with both values at $x_m$); $H'$ has VC $\le d$, $H''$ has VC $\le d-1$ (a set it shatters plus $x_m$ is shattered by $H$); Pascal gives $\Phi_d(m-1)+\Phi_{d-1}(m-1)=\Phi_d(m)$.

2. By (a): $\Pi_{\mathcal T}(m)\le(m+1)^s$. If $m$ points are shattered, $2^m\le(m+1)^s$, so $m\le s\log_2(m+1)\le s\log_2(2m)$.

3. $u=m/(2s)$: $2u\le\log_2(4s)+\log_2u$. If $u\ge4$, $\log_2u\le u/2$ gives $u\le\frac23\log_2(4s)$, so $m\le\frac43s\log_2(4s)$. If $u<4$, $m<8s\le4s\log_2(4s)$ ($s\ge1$). So $m\le4s\log_2(4s)$.

4. $d_i\le d\Rightarrow s\le dk$ and $x\log x$ increasing: $O(dk\log(dk))$.

5. $s=0$: all $d_i=0$, so each $\mathcal S_i$ is one set (two different members differ at some $x$ and would shatter $\{x\}$), so $\mathcal T$ is one set: $\mathrm{VCdim}=0$.

**Answer.** $\mathrm{VCdim}(\mathcal T)\le4s\log_2(4s)$ ($s\ge1$); $O(dk\log(dk))$ if $d_i\le d$; $0$ if $s=0$.

### (c) Single-edge cut class $\mathcal{F}$

**Question.** $\mathcal{F}=\{\varnothing,V\}\cup\{\text{vertex set of each component after deleting one edge}\}$. Find $\mathrm{VCdim}(\mathcal{F})$.

**Write.**

1. Lower: leaves $\ell_1,\ell_2,\ell_3$. Pendant-edge cut gives $\{\ell_i\}$ and $V\setminus\{\ell_i\}\in\mathcal F$. With $\varnothing,V$: patterns $000,111$, three with one $1$, three with one $0$: all $8$. So $\mathrm{VCdim}\ge3$.

2. Upper: suppose $a,b,c,d$ shattered. $\{a,b\}$ vs $\{c,d\}$ must come from a side $X$ of an edge $e$; $\{a,c\}$ vs $\{b,d\}$ from a side $Y$ of an edge $f\ne e$.

3. Deleting $e,f$ leaves components $C_1-C_2-C_3$ in a row; sides of $e$ are $C_1$ and $C_2\cup C_3$, sides of $f$ are $C_1\cup C_2$ and $C_3$ (up to naming), and $C_1\cap C_3=\varnothing$: one of the four sets $X\cap Y,X\cap Y^c,X^c\cap Y,X^c\cap Y^c$ is empty.

4. But they contain $a,b,c,d$ respectively — contradiction. So $\mathrm{VCdim}(\mathcal F)=3$.

**Answer.** $\mathrm{VCdim}(\mathcal F)=3$.

### (d) Root component class $\mathcal{A}_k$

**Question.** $\mathcal{A}_k$: for every choice of at most $k$ edges, the vertex set of the component that contains the root $r$ after deleting those edges. Prove $\mathrm{VCdim}(\mathcal{A}_k)=O(k\log k)$.

**Write.**

1. $D_e$ = vertices whose path to $r$ contains $e$. $v$ stays connected to $r$ after deleting $e_1..e_\ell$ iff its path contains none of them. So $\mathcal A_k\subseteq\{V\setminus(D_1\cup\dots\cup D_k):D_j\in\mathcal D\}$, $\mathcal D=\{\varnothing\}\cup\{D_e\}$.

2. $\mathcal D$ is laminar: if $x\in D_e\cap D_f$, $e$ before $f$ on $x$'s path, then every $y\in D_e$ also reaches $f$ after $e$: $D_e\subseteq D_f$. Hence $\mathrm{VCdim}(\mathcal D)\le2$: traces $\{a,b\},\{a,c\}$ on three points would share $a$ but not be nested.

3. Fixed Boolean recipe $V\setminus\bigcup_j D_j$ on $k$ classes with $d_i\le2$: $s\le2k$; 3(b) gives $\mathrm{VCdim}(\mathcal A_k)\le8k\log_2(8k)$.

**Answer.** $\mathrm{VCdim}(\mathcal A_k)=O(k\log k)$.

### (e) Class $\mathcal{B}_k$ (reconnect after cut)

**Question.** $\mathcal{B}_k$: delete at most $k$ edges, then put back any subset of the deleted edges; $\mathcal B_k$ is the set of vertices that are connected to $r$ after the edges are put back but were *not* connected to $r$ immediately before (i.e. right after the deletion). Prove $\mathrm{VCdim}(\mathcal{B}_k)=O(k\log k)$.

**Write.**

1. $C(E')=V\setminus\bigcup_{e\in E'}D_e$ (root component after deleting $E'$). Before restoring: $C(E_{\rm del})$; after: $C(E_{\rm del}\setminus R)\supseteq C(E_{\rm del})$.

2. $B=C(E_{\rm del}\setminus R)\setminus C(E_{\rm del})=\neg(X_1\cup\cdots\cup X_k)\cap(Y_1\cup\cdots\cup Y_k)$, $X_j\in\mathcal D$ from $E_{\rm del}\setminus R$, $Y_j\in\mathcal D$ from $E_{\rm del}$ (pad $\varnothing$).

3. Fixed Boolean recipe in $2k$ sets with $\mathrm{VCdim}(\mathcal D)\le2$: $s\le4k$. 3(b): $\mathrm{VCdim}(\mathcal B_k)\le16k\log_2(16k)=O(k\log k)$.

**Answer.** $\mathrm{VCdim}(\mathcal B_k)=O(k\log k)$.

## Problem 4. Geometric VC dimensions (15)

Regions include boundary; polygons are simple unless noted. Problem 3 may be reused for Boolean bounds.

### (a) Triangles in $\mathbb{R}^2$

**Question.** Find $\mathrm{VCdim}$ of all triangles in the plane.

**Write.**

1. Lower: $N=7$ points on a circle (strictly convex position). $Q=\varnothing$ or $\mathcal N=\varnothing$: tiny / huge triangle. $1\le|Q|\le 3$: $\mathrm{conv}(Q)$ (thin triangle if $\le2$), no other point inside. $|Q|\ge 4$: $\rho\le|\mathcal N|\le 3$ runs of negatives; one line per run (chord through its positive neighbours pushed toward the run, tilted so no two are parallel); intersect the $\rho$ half-planes containing $Q$: contains $Q$, no negative.

2. Make it a polygon with $\le 3$ sides. Bounded if normals are not in a closed half-plane (a ray $r$ would force $\langle n_j,r\rangle\le0$ for all $j$). $\rho=3$: single negatives, $\le3$ steps apart, $3\cdot\frac{2\pi}{7}<\pi$ (as $7>6$), so bounded. $\rho=2$ and unbounded: escape directions lie in a wedge of angle $<\pi$ (two non-parallel lines); one far half-plane with normal along its bisector bounds it ($\le\rho+1\le 3$ sides). $\rho=1$: add two far half-planes at $\pm120^\circ$ (triangle, $3\le 3$). All $2^{7}$ labelings occur.

3. Upper: $8$ shattered points are in strictly convex position (if $p\in\mathrm{conv}$ of the others, label $p$ negative, rest positive: impossible for convex regions). Label alternately: $4$ positives, $4$ negatives.

4. $P=\bigcap_eH_e$ over its $\le 3$ edges ($P$ has interior: it contains $\ge4$ points in convex position). Each negative lies in some open $U_e=H_e^c$. If $U_e$ held negatives $v_a,v_b$, the positives $q,q'$ on the two arcs between them give crossing segments $v_av_b$, $qq'$ (alternating on a convex polygon); the crossing point is in the convex set $U_e$ (from $v_a,v_b$) and in $H_e$ (from $q,q'$): contradiction. So each edge excludes $\le1$ negative: $\le 3<4$. Contradiction.

**Answer.** $\mathrm{VCdim}(\text{triangles})=7$.

### (b) Convex $\le d$-gons

**Question.** For $d\ge3$, VC dimension of convex polygons with at most $d$ vertices in $\mathbb{R}^2$.

**Write.**

1. Lower: $N=2d+1$ points on a circle (strictly convex position). $Q=\varnothing$ or $\mathcal N=\varnothing$: tiny / huge triangle. $1\le|Q|\le d$: $\mathrm{conv}(Q)$ (thin triangle if $\le2$), no other point inside. $|Q|\ge d+1$: $\rho\le|\mathcal N|\le d$ runs of negatives; one line per run (chord through its positive neighbours pushed toward the run, tilted so no two are parallel); intersect the $\rho$ half-planes containing $Q$: contains $Q$, no negative.

2. Make it a polygon with $\le d$ sides. Bounded if normals are not in a closed half-plane (a ray $r$ would force $\langle n_j,r\rangle\le0$ for all $j$). $\rho=d$: single negatives, $\le3$ steps apart, $3\cdot\frac{2\pi}{2d+1}<\pi$ (as $2d+1>6$), so bounded. $2\le\rho\le d-1$ and unbounded: escape directions lie in a wedge of angle $<\pi$ (two non-parallel lines); one far half-plane with normal along its bisector bounds it ($\le\rho+1\le d$ sides). $\rho=1$: add two far half-planes at $\pm120^\circ$ (triangle, $3\le d$). All $2^{2d+1}$ labelings occur.

3. Upper: $2d+2$ shattered points are in strictly convex position (if $p\in\mathrm{conv}$ of the others, label $p$ negative, rest positive: impossible for convex regions). Label alternately: $d+1$ positives, $d+1$ negatives.

4. $P=\bigcap_eH_e$ over its $\le d$ edges ($P$ has interior: it contains $\ge4$ points in convex position). Each negative lies in some open $U_e=H_e^c$. If $U_e$ held negatives $v_a,v_b$, the positives $q,q'$ on the two arcs between them give crossing segments $v_av_b$, $qq'$ (alternating on a convex polygon); the crossing point is in the convex set $U_e$ (from $v_a,v_b$) and in $H_e$ (from $q,q'$): contradiction. So each edge excludes $\le1$ negative: $\le d<d+1$. Contradiction.

**Answer.** $\mathrm{VCdim}=2d+1$.

### (c) Simple polygons $\mathcal{P}_d$

**Question.** Prove $\mathrm{VCdim}(\mathcal{P}_d)=O(d\log d)$ using triangulation and Problem 3.

**Write.**

1. Triangulate: a simple $\le d$-gon is the union of $\le d-2$ closed triangles (pad with repeats). So $\mathcal P_d\subseteq\{t_1\cup\cdots\cup t_{d-2}:t_j\in\mathcal T\}$.

2. $\mathrm{VCdim}(\mathcal T)=7$ by (a), so $s=7(d-2)$ and 3(b) gives $\mathrm{VCdim}(\mathcal P_d)\le4s\log_2(4s)=O(d\log d)$.

**Answer.** $\mathrm{VCdim}(\mathcal P_d)=O(d\log d)$.

### (d) Axis-aligned boxes $\mathcal{B}_n$

**Question.** VC dimension of $\mathcal{B}_n=\{\prod_{i=1}^n[a_i,b_i]\}$ in $\mathbb{R}^n$.

**Write.**

1. Lower: points $\pm e_i$. For a labeling put $b_i=1$ if $+e_i$ positive else $\tfrac12$; $a_i=-1$ if $-e_i$ positive else $-\tfrac12$. All intervals contain $0$; $\pm e_i$ is in the box iff its sign-endpoint reaches $\pm1$. So $2n$ points shattered.

2. Upper: $S$ with $2n+1$ points. For each coordinate take a min point and a max point of $S$: $\le2n$ points. Some $p$ is not chosen. A box containing the chosen points contains $[\min x_i,\max x_i]$ in every coordinate, so contains $p$: labeling ($p$ negative, rest positive) impossible.

**Answer.** $\mathrm{VCdim}(\mathcal B_n)=2n$.

### (e) Sine thresholds $\mathcal{H}_{\mathrm{sin}}$

**Question.** Prove $\mathcal{H}_{\mathrm{sin}}=\{x\mapsto\mathbf{1}\{\sin(\omega x)>0\}:\omega\in\mathbb{R}\}$ has infinite VC dimension.

**Write.**

1. $x_j=10^{-j}$ ($j\le m$); for $b\in\{0,1\}^m$ let $\omega=\pi(1+\sum_i(1-b_i)10^i)$.

2. $\omega x_j=\theta_j+\pi(1-b_j)+\pi\sum_{i>j}(1-b_i)10^{i-j}$ with $\theta_j=\pi(10^{-j}+\sum_{i<j}(1-b_i)10^{i-j})\in(0,\pi)$ (since $10^{-j}+\sum_{i=1}^{j-1}10^{i-j}=\sum_{r=1}^j10^{-r}<\tfrac19$); the last sum is a multiple of $2\pi$ ($10^{i-j}$ is a multiple of $10$).

3. So $\omega x_j\equiv\theta_j\in(0,\pi)$ ($\sin>0$) if $b_j=1$ and $\equiv\theta_j+\pi\in(\pi,2\pi)$ ($\sin<0$) if $b_j=0$. All labelings, any $m$.

**Answer.** $\mathrm{VCdim}(\mathcal H_{\sin})=\infty$.

## Problem 5. Radon and halfspace VC (15)

Affine geometry in $\mathbb{R}^n$; rotated boxes $\mathcal{B}_n^{\mathrm{rot}}$.

### (a) Radon's theorem

**Question.** Any $n+2$ points in $\mathbb{R}^n$ split into disjoint $A,B$ with $\mathrm{conv}(A)\cap\mathrm{conv}(B)\neq\varnothing$.

**Write.**

1. $n+2$ vectors $(x_i,1)\in\mathbb R^{n+1}$ are linearly dependent: $\alpha\ne0$, $\sum\alpha_ix_i=0$, $\sum\alpha_i=0$.

2. $A=\{\alpha_i>0\}\ne\varnothing$, $B$ = rest; $s=\sum_A\alpha_i=\sum_B(-\alpha_i)>0$.

3. $c=\sum_A\frac{\alpha_i}sx_i=\sum_B\frac{-\alpha_i}sx_i$ is a convex combination on both sides: $c\in\mathrm{conv}A\cap\mathrm{conv}B$.

**Answer.** Radon partition $A,B$ with $\mathrm{conv}A\cap\mathrm{conv}B\ne\varnothing$.

### (b) VCdim of affine halfspaces $\mathcal{H}_n$

**Question.** Using Radon, find $\mathrm{VCdim}(\mathcal{H}_n)$ in $\mathbb{R}^n$.

**Write.**

1. Lower: $x_0,\dots,x_n$ affinely independent $\Rightarrow$ the matrix with rows $(x_i,1)$ is invertible, so for any $y\in\{\pm1\}^{n+1}$ there is $(w,b)$ with $f(x_i)=y_i$; $\{f\ge0\}$ realizes the labeling.

2. Upper: $n+2$ points, Radon $A,B$, $c\in\mathrm{conv}A\cap\mathrm{conv}B$. If $\{f\ge0\}$ had $A$ positive, $B$ negative: $f(c)\ge0$ (affine, $c\in\mathrm{conv}A$) and $f(c)<0$ ($c\in\mathrm{conv}B$). Contradiction.

**Answer.** $\mathrm{VCdim}(\mathcal H_n)=n+1$.

### (c) Rotated boxes $\mathcal{B}_n^{\mathrm{rot}}$

**Question.** Prove $\mathrm{VCdim}(\mathcal{B}_n^{\mathrm{rot}})=O(n^2\log n)$.

**Write.**

1. Box $=\{x:|\langle u_j,x-c\rangle|\le r_j\ \forall j\le n\}=\bigcap_{l=1}^{2n}H_l$, $H_l\in\mathcal H_n$ (two halfspaces per axis).

2. $\mathrm{VCdim}(\mathcal H_n)=n+1$ (5b), $s=2n(n+1)$; 3(b): $\mathrm{VCdim}(\mathcal B_n^{\rm rot})\le4s\log_2(4s)=O(n^2\log n)$.

**Answer.** $\mathrm{VCdim}(\mathcal B_n^{\rm rot})=O(n^2\log n)$.

## Problem 6. Weighted Rademacher generalization (15)

Recall Theorem 3.3 (Mohri-style): for $\mathcal{G}$ mapping to $[0,1]$, with weights $w_i\ge0$, $\sum w_i=1$, define $\hat{\mathfrak{R}}_{S,w}(\mathcal{G})=\mathbb{E}_\sigma\sup_{g\in\mathcal{G}}\sum_i w_i\sigma_i g(Z_i)$ and $\mathfrak{R}_{m,w}(\mathcal{G})=\mathbb{E}_S\hat{\mathfrak{R}}_{S,w}$.

### (a) Population weighted bound

**Question.** With prob. $\ge1-\delta$, for all $g\in\mathcal{G}$: $$\mathbb{E}[g(Z)]\le\sum_i w_i g(Z_i)+2\mathfrak{R}_{m,w}(\mathcal{G})+\sqrt{\frac{\log(1/\delta)}{2}\sum_i w_i^2}.$$

**Write.**

1. $\Phi(S)=\sup_g(\mathbb Eg-\sum_iw_ig(Z_i))$. Changing $Z_j$ moves each bracket by $\le w_j$ ($g\in[0,1]$), so $\Phi$ by $\le w_j$.

2. McDiarmid, $c_j=w_j$: $\mathbb P(\Phi-\mathbb E\Phi\ge t)\le e^{-2t^2/\sum w_i^2}$. Set $=\delta$: $t=\sqrt{\frac{\log(1/\delta)}2\sum w_i^2}$.

3. Ghost $S'$: $\mathbb Eg=\mathbb E_{S'}\sum w_ig(Z_i')$ ($\sum w_i=1$). $\mathbb E\Phi\le\mathbb E\sup_g\sum w_i(g(Z_i')-g(Z_i))$ (sup of $\mathbb E\le\mathbb E$ of sup).

4. Swapping $Z_i\leftrightarrow Z_i'$ keeps the law and flips term $i$: insert $\sigma_i$. $\sup(a+b)\le\sup a+\sup b$ and $-\sigma\overset d=\sigma$ give $\mathbb E\Phi\le2\mathfrak R_{m,w}(\mathcal G)$.

**Answer.** $\mathbb Eg\le\sum w_ig(Z_i)+2\mathfrak R_{m,w}(\mathcal G)+\sqrt{\frac{\log(1/\delta)}2\sum w_i^2}$ for all $g$, w.p. $\ge1-\delta$.

### (b) Empirical weighted bound

**Question.** With prob. $\ge1-\delta$: $$\mathbb{E}[g(Z)]\le\sum_i w_i g(Z_i)+2\hat{\mathfrak{R}}_{S,w}(\mathcal{G})+3\sqrt{\frac{\log(2/\delta)}{2}\sum_i w_i^2}.$$

**Write.**

1. (a) with $\delta/2$: $\mathbb Eg\le\sum w_ig(Z_i)+2\mathfrak R_{m,w}+\sqrt{\frac{\log(2/\delta)}2\sum w_i^2}$, prob. $\ge1-\delta/2$.

2. $\hat{\mathfrak R}_{S,w}$ moves by $\le w_j$ when $Z_j$ changes; McDiarmid (prob. $\ge1-\delta/2$): $\mathfrak R_{m,w}\le\hat{\mathfrak R}_{S,w}+\sqrt{\frac{\log(2/\delta)}2\sum w_i^2}$.

3. Union bound ($1-\delta$) and substitute: $2\mathfrak R_{m,w}\le2\hat{\mathfrak R}_{S,w}+2\sqrt\cdot$, total tail $2+1=3$ times $\sqrt{\frac{\log(2/\delta)}2\sum w_i^2}$.

**Answer.** $\mathbb Eg\le\sum w_ig(Z_i)+2\hat{\mathfrak R}_{S,w}(\mathcal G)+3\sqrt{\frac{\log(2/\delta)}2\sum w_i^2}$ w.p. $\ge1-\delta$.

## Problem 7. PAC with one training mistake (15)

Binary $\mathcal{H}$; allow $\hat R_S(h)\le1/m$ (at most one mistake on $m$ samples). Ghost sample $S'\sim\mathcal{D}^m$ independent of $S$.

### (a) Ghost sample inequality

**Question.** Prove $$\mathbb{P}(\exists h:\hat R_S(h)\le1/m,\ R(h)>\varepsilon)\le2\,\mathbb{P}(\exists h:\hat R_S(h)\le1/m,\ \hat R_{S'}(h)>\varepsilon/2).$$

**Write.**

1. $A=\{\exists h:\hat R_S\le\frac1m,R>\varepsilon\}$, $B=\{\exists h:\hat R_S\le\frac1m,\hat R_{S'}>\frac\varepsilon2\}$. On $A$ fix $h_S$ from $S$ alone; given $S$, $X=m\hat R_{S'}(h_S)\sim\mathrm{Bin}(m,p)$, $p>\varepsilon$.

2. $\mu=mp>m\varepsilon$, $\mathrm{Var}X\le\mu$. $X\le m\varepsilon/2\Rightarrow X\le\mu/2\Rightarrow|X-\mu|\ge\mu/2$. Chebyshev: $\mathbb P\le\frac\mu{(\mu/2)^2}=\frac4\mu<\frac4{m\varepsilon}\le\frac12$ ($m\varepsilon\ge8$).

3. So $\mathbb P(B\mid S)\ge\frac12$ on $A$: $\mathbb P(B)\ge\frac12\mathbb P(A)$.

**Answer.** $\mathbb P(A)\le2\mathbb P(B)$ for $m\varepsilon\ge8$.

### (b) Hypergeometric mistake split

**Question.** A pool $T$ of $2m$ examples is split uniformly at random into $S,S'$ of size $m$ each. Fix $h$ with exactly $\ell\ge1$ errors on $T$. Show $\mathbb P(h\text{ has at most one error on }S)\le\ell\,2^{-(\ell-1)}$.

**Write.**

1. $E=\{\le1$ error slot in $S\}\subseteq\bigcup_{j=1}^\ell F_j$, $F_j=\{$all error slots except $e_j$ lie in $S'\}$. Union bound: $\mathbb P(E)\le\sum_j\mathbb P(F_j)$.

2. If $\ell>m+1$, at least $\ell-m\ge2$ errors fall in $S$, so $\mathbb P(E)=0\le\ell\,2^{-(\ell-1)}$. Otherwise $1\le\ell\le m+1$: placing the $\ell-1$ slots into $S'$ one by one gives $\mathbb P(F_j)=\prod_{i=0}^{\ell-2}\frac{m-i}{2m-i}\le2^{-(\ell-1)}$ (each factor $\in[0,\tfrac12]$).

3. $\mathbb P(E)\le\ell\,2^{-(\ell-1)}$.

**Answer.** $\mathbb P(\le1\text{ error on }S)\le\ell\,2^{-(\ell-1)}$.

### (c) Combinatorial PAC bound

**Question.** Combine (a–b) and growth function: $$\mathbb{P}(\exists h:\hat R_S(h)\le1/m,\ R(h)>\varepsilon)\le8m\,\Pi_{\mathcal{H}}(2m)\,2^{-m\varepsilon/2}.$$

**Write.**

1. (a): $\mathbb P(\text{bad})\le2\mathbb P(B)$. $(S,S')$ has the law of a uniform split of a pooled $T$ ($2m$ i.i.d. points), so $\mathbb P(B)=\mathbb E_T\mathbb P_{\rm split}(B\mid T)$.

2. Fix $T$: $\le\Pi(2m)$ patterns. Under $B$, a pattern has $\ell>m\varepsilon/2\ge4$ errors on $T$ ($>\varepsilon m/2$ on $S'$) and $\le1$ on $S$. By (b): $\le\ell2^{-(\ell-1)}$.

3. $x2^{-(x-1)}$ decreasing for $x\ge2$: $\ell2^{-(\ell-1)}\le\frac{m\varepsilon}22^{-(m\varepsilon/2-1)}=m\varepsilon2^{-m\varepsilon/2}\le m2^{-m\varepsilon/2}$.

4. Union over patterns and factor $2$: $\le2m\Pi(2m)2^{-m\varepsilon/2}\le8m\Pi(2m)2^{-m\varepsilon/2}$.

**Answer.** $\mathbb P(\exists h:\hat R_S\le\frac1m,R>\varepsilon)\le8m\Pi_{\mathcal H}(2m)2^{-m\varepsilon/2}$.

### (d) Sauer rate with one mistake

**Question.** If $d=\mathrm{VCdim}(\mathcal{H})\le m$, with prob. $\ge1-\delta$ every $h$ with $\hat R_S(h)\le1/m$ has $$R(h)\le C\frac{d\log(em/d)+\log(1/\delta)}{m}.$$

**Write.**

1. Sauer: $\Pi(2m)\le\sum_{j\le d}\binom{2m}j$, and for $n=2m\ge d$: $(\frac dn)^d\sum_{j\le d}\binom nj\le\sum_j\binom nj(\frac dn)^j\le(1+\frac dn)^n\le e^d$, so $\Pi(2m)\le(2em/d)^d$ ($d\ge1$).

2. Let $\varepsilon_0=\frac2m\bigl(d\log_2\frac{2em}d+\log_2\frac{8m}\delta\bigr)$. Then $8m\,\Pi(2m)\,2^{-m\varepsilon_0/2}\le\delta$.

3. If $\varepsilon_0\ge1$ the claim $R\le1\le\varepsilon_0$ is trivial; else $m\varepsilon_0\ge2(2.4+3)\ge8$ and (c) gives: w.p. $\ge1-\delta$ all $h$ with $\hat R_S\le\frac1m$ have $R(h)\le\varepsilon_0$.

4. $\log_2\frac{2em}d\le2\log_2\frac{em}d$; $d\ln\frac{em}d\ge\ln(em)$ ($f'=\ln\frac md\ge0$) gives $\log_2(8m)\le3d\log_2\frac{em}d$.

5. So $\varepsilon_0\le\frac{10\,d\log_2(em/d)+2\log_2(1/\delta)}m\le C\,\frac{d\log(em/d)+\log(1/\delta)}m$ with $C=10/\ln2$.

**Answer.** $R(h)\le C\,\frac{d\log(em/d)+\log(1/\delta)}m$ for all $h$ with $\hat R_S(h)\le\frac1m$, w.p. $\ge1-\delta$.

## Problem 8. No free lunch (bonus) (20 bonus)

Finite $\mathcal{X}$, learner $A(S)$, $|S|=m\le|\mathcal{X}|/2$, loss $\ell_D(h)=\mathbb{P}_{(x,y)\sim D}[h(x)\ne y]$.

### (a) Finite NFL construction

**Question.** $A$ is any learner (deterministic map from training sets to $\{0,1\}^{\mathcal X}$), $|\mathcal X|\ge2m$, $\ell_D(h)=\mathbb P_{(x,y)\sim D}[h(x)\ne y]$. Show there is a distribution $D$ over $\mathcal X\times\{0,1\}$ such that (1) some $f$ has $\ell_D(f)=0$, and (2) $\mathbb P_{S\sim D^m}[\ell_D(A(S))\ge1/8]\ge1/7$.

**Write.**

1. $C\subseteq\mathcal X$, $|C|=2m$; $f_1..f_T$ all labelings of $C$, $T=2^{2m}$; $D_i$ uniform on $\{(x,f_i(x))\}$: $\ell_{D_i}(f_i)=0$ (1).

2. Sequences $S_1,\dots,S_k$ of $m$ points of $C$, $k=(2m)^m$, $S_j^i$ = $S_j$ labeled by $f_i$. Then $$\max_i\mathbb E_S\ell_{D_i}(A(S))\ge\frac1T\sum_i\frac1k\sum_j\ell_{D_i}(A(S_j^i))\ge\min_j\frac1T\sum_i\ell_{D_i}(A(S_j^i)).$$

3. Fix $j$: unseen points $v_1..v_p$, $p\ge m$. $\ell_{D_i}(h)\ge\frac1{2m}\sum_{r\le p}\mathbf 1[h(v_r)\ne f_i(v_r)]\ge\frac1{2p}\sum_r\mathbf 1[\cdot]$.

4. Worlds $f_i,f_{i'}$ differing only at $v_r$ give the same $S_j$ and the same output, so it errs at $v_r$ in exactly one of the two: average over $i$ of the error at $v_r$ is $\frac12$. So $\frac1T\sum_i\ell_{D_i}(A(S_j^i))\ge\frac1{2p}\cdot p\cdot\frac12=\frac14$.

5. Take $D=D_i$ with $\mathbb E\,Z\ge\frac14$, $Z=\ell_D(A(S))\in[0,1]$: $\mathbb EZ\le\mathbb P(Z\ge\frac18)+\frac18(1-\mathbb P(Z\ge\frac18))$, so $\mathbb P(Z\ge\frac18)\ge\frac{1/4-1/8}{7/8}=\frac17$.

**Answer.** $\exists D$ realizable with $\mathbb P_S[\ell_D(A(S))\ge1/8]\ge1/7$.

### (b) Infinite $\mathcal{X}$ and practice

**Question.** $\mathcal X$ infinite. Use (a) to show $\mathcal H=\{0,1\}^{\mathcal X}$ is not PAC-learnable. Then explain why very large, flexible models (neural networks, with a huge capacity that approximates almost any function) still work well in practice, and whether this contradicts the no-free-lunch theorem.

**Write.**

1. Suppose $A$ PAC-learns $\{0,1\}^{\mathcal X}$: for $\varepsilon=\frac1{10}$, $\delta=\frac1{10}$ it uses $m_0$ samples ($\mathbb P[\ell_D>\varepsilon]\le\delta$ for all realizable $D$). $\mathcal X$ infinite $\Rightarrow$ pick finite $C\subseteq\mathcal X$ with $|C|=2m_0$ (zero probability outside $C$, extend $f$ arbitrarily to $\mathcal X$).

2. By (a) $\exists D$ realizable with $\mathbb P[\ell_D(A(S))\ge\frac18]\ge\frac17$. As $\frac18>\varepsilon$, $\{\ell_D\ge\frac18\}\subseteq\{\ell_D>\varepsilon\}$, so $\frac17\le\delta=\frac1{10}$: contradiction. So not PAC-learnable (same for any $\varepsilon<\frac18,\delta<\frac17$).

3. No contradiction with practice: NFL is worst case over all $(D,f)$; networks use inductive bias (architecture, SGD implicit regularization), real data are structured, and capacity-based bounds are not what explains generalization (norm/margin/PAC-Bayes/stability are).

**Answer.** $\{0,1\}^{\mathcal X}$ is not PAC-learnable on infinite $\mathcal X$; large models do not contradict NFL (bias and structure).
