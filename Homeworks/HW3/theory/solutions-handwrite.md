# MLT 40718 · Machine Learning Theory — Homework 3 · handwriting sheet

*Fall 1405 · Sharif CE*

Handwriting sheet for Homework 3 theory. Every part keeps the full correct derivation and the final statement, but drops study-only prose (notation hints, in-words paraphrases, warm-up examples, why-asides, corner commentary). Use this to copy onto paper; keep the detailed walkthrough open when you want intuition.

## Problem 1. SVM warm-up (20)

Training set $S=\{(x_i,y_i)\}_{i=1}^m$ with $y_i\in\{\pm 1\}$ and both signs present. We move from hard-margin geometry $\to$ dual $\to$ soft slacks $\to$ hinge reparametrization.

### (a) Hard margin: feasible $\Leftrightarrow$ separable

**Question.** Show the hard-margin SVM is feasible if and only if the data are linearly separable, and that the optimal separating hyperplane maximizes the geometric margin.

**Write.**

1. Separable $\Rightarrow$ rescale strict separator to margin $\ge 1$ $\Rightarrow$ hard-margin feasible.

2. Feasible $\Rightarrow$ all constraints have correct sign $\Rightarrow$ separable.

3. Constraints give $\gamma_{\mathrm{geom}}\ge 1/\|w\|$; minimizing $\tfrac12\|w\|^2$ maximizes geometric margin; tight points exist at optimum.

**Answer.** Hard-margin feasible $\Leftrightarrow$ linearly separable; any optimum minimizes $\|w\|$, hence maximizes geometric margin $\min_i y_i(\langle w,x_i\rangle+b)/\|w\|$.

### (b) Duals, prediction, soft margin

**Question.** Derive the hard-margin dual; explain prediction on a new point; write the soft-margin primal with slacks $\xi_i$ and its dual.

**Write.**

1. Lagrangian hard-margin $\Rightarrow$ $w=\sum\alpha_i y_i x_i$, $\sum y_i\alpha_i=0$; dual $\max\sum\alpha_i-\tfrac12\sum_{ij}\alpha_i\alpha_j y_i y_j K_{ij}$, $\alpha\ge 0$.

2. Predict $\mathrm{sgn}(\sum_j\alpha_j y_j K_{xj}+b)$; $b$ from support vector with $0<\alpha_i$.

3. Soft primal: $\min\tfrac12\|w\|^2+C\sum\xi_i$ s.t.\ $y_i(\langle w,x_i\rangle+b)\ge 1-\xi_i$, $\xi\ge 0$.

4. Soft dual: same objective with $0\le\alpha_i\le C$, $\sum y_i\alpha_i=0$.

**Answer.** Hard dual: $\max\sum\alpha_i-\tfrac12\sum_{ij}\alpha_i\alpha_j y_i y_j K_{ij}$ s.t.\ $\alpha\ge 0$, $\sum y_i\alpha_i=0$. Predict $\mathrm{sgn}(\sum_j\alpha_j y_j\langle x_j,x\rangle+b)$. Soft dual adds $0\le\alpha_i\le C$.

### (c) Hinge form and $\lambda$ vs $C$

**Question.** Show $$\min_{w,b}\ \lambda\|w\|^2+\frac1m\sum_{i=1}^m\max\{0,1-y_i(\langle w,x_i\rangle+b)\}$$ is a soft-margin SVM for suitable $\lambda,C$, and relate $\lambda$ and $C$.

**Write.**

1. At optimum $\xi_i=\max\{0,1-y_i(\langle w,x_i\rangle+b)\}$ (hinge).

2. Equate $\lambda\|w\|^2+\frac1m\sum\mathrm{hinge}=k(\tfrac12\|w\|^2+C\sum\mathrm{hinge})$: $\lambda=k/2$, $1/m=kC$.

3. Hence $C=1/(2\lambda m)$ i.e. $\lambda=1/(2Cm)$ (standard sum-penalty SVM).

**Answer.** Soft-margin $\Leftrightarrow$ hinge ERM; $C=1/(2\lambda m)$ against $\tfrac12\|w\|^2+C\sum\xi_i$.

## Problem 2. Margin theory (20)

We compose Lipschitz losses with hypotheses, bound true $0$--$1$ risk via margin surrogates, specialize to norm-bounded linear classes, then recover a scaled hinge SVM.

### (a) Talagrand (Lipschitz contraction)

**Question.** State and prove Talagrand\'s lemma: composing a class with an $L$-Lipschitz map cannot increase Rademacher complexity by more than $L$.

**Write.**

1. Talagrand: if $\phi$ is $L$-Lipschitz with $\phi(0)=0$, then $\mathfrak{R}_m(\phi\circ\mathcal{F})\le L\,\mathfrak{R}_m(\mathcal{F})$.

2. Per coordinate $|\phi(f(x_i))-\phi(g(x_i))|\le L|f(x_i)-g(x_i)|$; bound $|\sum\sigma_i(\phi(f(x_i))-\phi(g(x_i)))|\le L|\sum\sigma_i(f(x_i)-g(x_i))|$; pass $\sup$ over $f$, divide by $m$.

**Answer.** If $\phi$ is $L$-Lipschitz with $\phi(0)=0$, then $\mathfrak{R}_m(\phi\circ\mathcal{F})\le L\,\mathfrak{R}_m(\mathcal{F})$ (Talagrand contraction).

### (b) Margin loss and uniform bound

**Question.** Define $\Phi_\rho$, compare to $0$--$1$ loss, and prove the simultaneous margin generalization bound; say which term changes if $\rho$ is fixed before data.

**Write.**

1. $\Phi_\rho=\min\{1,\max\{0,1-yh(x)/\rho\}\}$: $0$--$1$ loss $\le \Phi_\rho\le \mathbf{1}\{yh(x)<\rho\}$; penalizes margins below $\rho$.

2. Symmetrization + Talagrand ($1/\rho$ Lipschitz) + union bound over $\rho\le\gamma$ gives $$R(h)\lesssim \widehat{R}_{S,\rho}+\frac{2}{\rho}\mathfrak{R}_m(\mathcal{H})+\sqrt{\frac{\log(2+\log_2(\gamma/\rho))}{m}}+\sqrt{\frac{\log(1/\delta)}{2m}}$$ w.p.\ $\ge 1-\delta$.

3. If $\rho$ fixed before data: drop the $\sqrt{\log(2+\log_2(\gamma/\rho))/m}$ peeling term; $\widehat{R}_{S,\rho}$ stays sample-dependent.

**Answer.** $\Phi_\rho$ upper-bounds the $0$--$1$ indicator with a $1/\rho$-Lipschitz margin surrogate; uniform concentration + peeling gives the stated bound. Fixing $\rho$ a priori removes the $\sqrt{\log(2+\log_2(\gamma/\rho))/m}$ union penalty; $\widehat{R}_{S,\rho}(h)$ remains the sample-dependent term through $\rho$.

### (c) Linear Rademacher bound

**Question.** For $\mathcal{H}=\{x\mapsto\langle w,x\rangle:\|w\|\le\Lambda\}$ and $S\subseteq\{x:\|x\|\le r\}$, prove $\widehat{\mathfrak{R}}_S(\mathcal{H})\le\sqrt{r^2\Lambda^2/m}$.

**Write.**

1. $\widehat{\mathfrak{R}}_S(\mathcal{H})=\Lambda\,\mathbb{E}\|\frac1m\sum\sigma_i x_i\|$ (Cauchy on $w$).

2. $\mathbb{E}\|\sum\sigma_i x_i\|^2=\sum_i\|x_i\|^2\le mr^2$; Jensen $\Rightarrow$ $\mathbb{E}\|\sum\sigma_i x_i\|\le r\sqrt{m}$.

3. Hence $\widehat{\mathfrak{R}}_S(\mathcal{H})\le\sqrt{r^2\Lambda^2/m}$.

**Answer.** $\widehat{\mathfrak{R}}_S(\mathcal{H})\le\sqrt{r^2\Lambda^2/m}$ for $\|w\|\le\Lambda$, $\|x_i\|\le r$.

### (d) From bound to soft-margin SVM (no bias)

**Question.** Derive a generalization bound for hyperplanes, pass through hinge + change $v=w/\rho$, and show KKT with a positive multiplier recovers soft-margin SVM without bias.

**Write.**

1. Bound (b)+(c): $R(h)\lesssim \widehat{R}_{S,\rho}+O(\Lambda r/(\rho\sqrt{m}))$ for $\|w\|\le\Lambda$, $\|x\|\le r$.

2. Hinge upper bound $\Rightarrow$ minimize $\frac1m\sum\max\{0,1-y_i\langle w,x_i\rangle/\rho\}$; set $v=w/\rho$, $\|v\|\le\Lambda/\rho$.

3. Lagrangian on $\|v\|^2\le(\Lambda/\rho)^2$ with $\mu^\star>0$ gives soft-margin SVM (no bias): $\min\frac{\mu^\star}{2}\|v\|^2+\frac1m\sum\xi_i$ s.t.\ margin constraints, $C\sim 1/\mu^\star$.

**Answer.** Margin bound + linear Rademacher $\Rightarrow$ minimize $\frac1m\sum\max\{0,1-y_i\langle v,x_i\rangle\}$ under $\|v\|\le\Lambda/\rho$. With active norm multiplier, this is soft-margin SVM (no bias) for suitable $C$ (e.g.\ $C=1/\mu^\star$ under the $\tfrac12\|v\|^2$ convention).

## Problem 3. VC dimension of canonical hyperplanes (20)

Work in a bounded ball: $S\subseteq\{x:\|x\|\le r\}$. Canonical hyperplanes have $\|w\|\le\Lambda$ and $\min_{x\in S}|w\cdot x|=1$; labels are $\mathrm{sgn}(w\cdot x)$. If $d$ points are shattered, we bound $d$ without feature dimension.

### (a) Combinatorial margin identity

**Question.** If $x_1,\dots,x_d\in S$ are shattered with labels $y\in\{\pm 1\}^d$, prove $d\le\Lambda\|\sum_{i=1}^d y_i x_i\|$.

**Write.**

1. Shattering $\Rightarrow$ exists $\|w\|\le\Lambda$, $|w\cdot x_i|\ge 1$ on $S$, with $y_i(w\cdot x_i)\ge 1$.

2. $d\le w\cdot(\sum y_i x_i)\le\Lambda\|\sum y_i x_i\|$ (Cauchy).

**Answer.** Any shattered labeling satisfies $d\le\Lambda\|\sum_{i=1}^d y_i x_i\|$.

### (b) Random signs + Jensen

**Question.** Take independent Rademacher $Y_i$ and use Jensen to show $d\le\Lambda\sqrt{\sum_i\|x_i\|^2}$.

**Write.**

1. Apply (a) to random Rademacher labels $Y_i$; square and take expectation.

2. $\mathbb{E}\|\sum Y_i x_i\|^2=\sum_i\|x_i\|^2$; Jensen $\Rightarrow$ $d\le\Lambda\sqrt{\sum\|x_i\|^2}$.

**Answer.** Independence + Jensen give $d\le\Lambda\sqrt{\sum_{i=1}^d\|x_i\|^2}$.

### (c) Ball bound on VC dimension

**Question.** Conclude $d\le r^2\Lambda^2$.

**Write.**

1. $\sum\|x_i\|^2\le dr^2$ $\Rightarrow$ $d\le\Lambda r\sqrt{d}$.

2. For $d>0$: $\sqrt{d}\le\Lambda r$ hence $d\le r^2\Lambda^2$.

**Answer.** On $S\subseteq\{\|x\|\le r\}$ with canonical margin, any shattered set has size $d\le r^2\Lambda^2$.

## Problem 4. Sparse SVM (20)

Parametrize $w=\sum_{j=1}^m\alpha_j y_j x_j$ and penalize $\alpha$ instead of $w$ directly. Compare $\ell_2$ vs $\ell_1$ regularization on coefficients.

### (a) Signed $\alpha$ as primal SVM

**Question.** If $\alpha_i\ge 0$ is dropped, show the problem is a primal SVM; identify the feature map and coefficients.

**Write.**

1. $\phi(x)_j=y_j\langle x_j,x\rangle$; $\langle\alpha,\phi(x)\rangle=\sum_j\alpha_j y_j\langle x_j,x\rangle=w\cdot x$.

2. Drop $\alpha\ge 0$: primal SVM in $\mathbb{R}^m$ with kernel $K_{ij}=y_i y_j\langle x_i,x_j\rangle$.

**Answer.** Removing $\alpha\ge 0$ yields primal SVM with $\phi(x)_j=y_j\langle x_j,x\rangle$ and coefficient vector $\alpha\in\mathbb{R}^m$ (kernel $K_{ij}=y_i y_j\langle x_i,x_j\rangle$).

### (b) Dual with $\alpha_i\ge 0$

**Question.** Write the dual while keeping $\alpha_i\ge 0$.

**Write.**

1. Dual (kernel soft-margin): $\max\sum\gamma_i-\tfrac12\sum_{ij}\gamma_i\gamma_j y_i y_j K_{ij}$ s.t.\ $0\le\gamma_i\le C$, $\sum\gamma_i y_i=0$.

2. Primal $\alpha\ge 0$ enforces conic expansion $w=\sum\alpha_j y_j x_j$ with KKT linkage between $\alpha_j$ and dual multipliers.

**Answer.** With $\alpha_i\ge 0$, dual is kernel soft-margin SVM on $K_{ij}=y_i y_j\langle x_i,x_j\rangle$: $\max\sum\gamma_i-\tfrac12\sum_{ij}\gamma_i\gamma_j y_i y_j K_{ij}$ s.t.\ $0\le\gamma_i\le C$, $\sum\gamma_i y_i=0$, linked to primal $\alpha\ge 0$ via KKT.

### (c) $\ell_1$ on $\alpha$ and dual constraints

**Question.** Replace $\tfrac12\|\alpha\|_2^2$ by $\|\alpha\|_1$; derive the dual with nonnegativity and explain how dual constraints differ from the $\ell_2$ case.

**Write.**

1. $\ell_1$ primal: $\min\|\alpha\|_1+C\sum\xi_i$ with same margin constraints, $\alpha\ge 0$.

2. Dual: linear objective $\sum\lambda_i$ with $0\le\lambda_i\le C$, $\sum\lambda_i y_i=0$, and $|\sum_i\lambda_i y_i K_{ij}|\le 1$ for all $j$ (infinity-norm coupling) — differs from quadratic $\ell_2$ dual.

**Answer.** $\ell_1$ primal (with $\alpha\ge 0$) dualizes to a **linear** program with box $0\le\lambda_i\le C$, label balance $\sum\lambda_i y_i=0$, and **row/column infinity constraints** $|\sum_i\lambda_i y_i K_{ij}|\le 1$ — unlike the $\ell_2$ case, which has a quadratic kernel objective $\sum\lambda_i-\tfrac12\sum_{ij}\lambda_i\lambda_j y_i y_j K_{ij}$.

## Problem 5. Stability of linear SVM (20)

Training sample $S=(z_1,\dots,z_m)$, $z_i=(x_i,y_i)$, $\|x\|\le R$ a.s., labels $\pm1$. Predictor $f_w(x)=\langle w,x\rangle$ (no bias). Hinge $\ell(w,z)=\max\{0,1-y\langle w,x\rangle\}$. Regularized ERM: $$w_S=\arg\min_w\ \frac{\lambda}{2}\|w\|^2+\frac1m\sum_{j=1}^m\ell(w,z_j).$$ Replace $z_i$ by independent $z_i'$ to form $S^{(i)}$.

### (a) Lipschitz hinge + strong convexity

**Question.** Show $|\ell(u,z)-\ell(v,z)|\le R\|u-v\|$ for $\|x\|\le R$, and that the objective is $\lambda$-strongly convex in $w$.

**Write.**

1. Hinge = $1$-Lipschitz $\phi$ composed with score; Cauchy $\Rightarrow$ $|\ell(u,z)-\ell(v,z)|\le R\|u-v\|$.

2. $\frac{\lambda}{2}\|w\|^2$ is $\lambda$-strongly convex; adding convex hinge preserves modulus $\lambda$.

**Answer.** $|\ell(u,z)-\ell(v,z)|\le R\|u-v\|$ and $F_S$ is $\lambda$-strongly convex.

### (b) Bound $\|w_S-w_{S^{(i)}}\|$

**Question.** Prove $\|w_S-w_{S^{(i)}}\|\le 2R/(\lambda m)$.

**Write.**

1. Cross-optimality: $F_S(w_S)\le F_S(w_{S^{(i)}})$ and $F_{S^{(i)}}(w_{S^{(i)}})\le F_{S^{(i)}}(w_S)$; only hinge $i$ differs by $\frac1m(\ell(u,z_i')-\ell(u,z_i))$.

2. Add inequalities + hinge Lipschitz (a) $\Rightarrow$ objective gap $\le\frac{2R}{m}\|w_S-w_{S^{(i)}}\|$; $\lambda$-strong convexity $\Rightarrow$ $\|w_S-w_{S^{(i)}}\|\le 2R/(\lambda m)$.

**Answer.** $\|w_S-w_{S^{(i)}}\|\le 2R/(\lambda m)$.

### (c) Uniform stability of hinge loss

**Question.** Deduce $|\ell(w_S,z)-\ell(w_{S^{(i)}},z)|\le 2R^2/(\lambda m)$ and explain the name uniform stability.

**Write.**

1. $|\ell(w_S,z)-\ell(w_{S^{(i)}},z)|\le R\|w_S-w_{S^{(i)}}\|\le 2R^2/(\lambda m)$.

2. Same $\beta$ for all $z,i$: uniform stability of the hinge loss.

**Answer.** $|\ell(w_S,z)-\ell(w_{S^{(i)}},z)|\le 2R^2/(\lambda m)$ for all $\|x\|\le R$; this is $\beta$-uniform stability with $\beta=2R^2/(\lambda m)$.

### (d) Generalization gap via stability

**Question.** Show $| \mathbb{E}_S[L(w_S)-\widehat{L}_S(w_S)] |\le 2R^2/(\lambda m)$ and discuss larger $\lambda$.

**Write.**

1. Uniform stability $\Rightarrow$ $|\mathbb{E}_S[L(w_S)-\widehat{L}_S(w_S)]|\le 2R^2/(\lambda m)$.

2. Larger $\lambda$: smaller stability bound but stronger shrinkage of $w$ (bias--variance tradeoff).

**Answer.** $|\mathbb{E}_S[L(w_S)-\widehat{L}_S(w_S)]|\le 2R^2/(\lambda m)$. Increasing $\lambda$ tightens stability (and this gap bound) but strengthens the $\|w\|^2$ penalty, which can hurt fit.

## Problem 6. SMO (bonus) (20)

Soft-margin dual: maximize $\sum_i\alpha_i-\tfrac12\sum_{i,j}\alpha_i\alpha_j y_i y_j G_{ij}$ with $0\le\alpha_i\le C$ and $\sum_i y_i\alpha_i=0$, $G_{ij}=\langle x_i,x_j\rangle$. Each SMO step optimizes only $(\alpha_1,\alpha_2)$ holding others fixed.

### (a) Two-variable subproblem $\Psi_1$

**Question.** Show the restricted objective equals $\Psi_1$ in the handout with constraint $\alpha_1+s\alpha_2=\gamma$, $s=y_1y_2$.

**Write.**

1. Freeze $\alpha_{3:m}$; define $v_i=\sum_{j\ge3}\alpha_j y_j G_{ij}$, $\gamma=-y_1\sum_{j\ge3}y_j\alpha_j$, $s=y_1y_2$.

2. Pair objective $\Psi_1=\alpha_1+\alpha_2-\tfrac12G_{11}\alpha_1^2-\tfrac12G_{22}\alpha_2^2-sG_{12}\alpha_1\alpha_2-y_1\alpha_1 v_1-y_2\alpha_2 v_2$ with $\alpha_1+s\alpha_2=\gamma$, box constraints.

**Answer.** Fixing $\alpha_{3:m}$, the SMO pair problem is $\max\Psi_1$ on the box with $\alpha_1+s\alpha_2=\gamma$, $s=y_1y_2$.

### (b) Unconstrained $\alpha_2$ maximizer

**Question.** Substitute $\alpha_1=\gamma-s\alpha_2$ into $\Psi_1$ and show the unconstrained maximizer is $\alpha_2=[s(G_{11}-G_{12})\gamma+y_2(v_1-v_2)-s+1]/\eta$ with $\eta=G_{11}+G_{22}-2G_{12}>0$.

**Write.**

1. Substitute $\alpha_1=\gamma-s\alpha_2$ $\Rightarrow$ $\Psi_2(\alpha_2)=a+b\alpha_2-\tfrac12\eta\alpha_2^2$, $\eta=G_{11}+G_{22}-2G_{12}>0$.

2. $\Psi_2'=0$ $\Rightarrow$ $\alpha_2=[s(G_{11}-G_{12})\gamma+y_2(v_1-v_2)-s+1]/\eta$.

**Answer.** Unconstrained optimum: $\alpha_2=[s(G_{11}-G_{12})\gamma+y_2(v_1-v_2)-s+1]/\eta$.

### (c) Identity for $v_1-v_2$

**Question.** With pre-update values $\alpha_1^\star,\alpha_2^\star,b^\star$ and $f(x)=\sum_j\alpha_j^\star y_j\langle x_j,x\rangle+b^\star$, prove $$v_1-v_2=f(x_1)-f(x_2)+\alpha_2^\star y_2\eta-s y_2\gamma(G_{11}-G_{12}).$$

**Write.**

1. Split $f(x)=\sum_{j=1}^m\alpha_j^\star y_j G_{xj}+b^\star$ into pair $(1,2)$ and tail $v_i$.

2. Eliminate $\alpha_1^\star$ via $\alpha_1^\star+s\alpha_2^\star=\gamma$ to obtain $v_1-v_2=f(x_1)-f(x_2)+\alpha_2^\star y_2\eta-s y_2\gamma(G_{11}-G_{12})$.

**Answer.** $v_1-v_2=f(x_1)-f(x_2)+\alpha_2^\star y_2\eta-s y_2\gamma(G_{11}-G_{12})$.

### (d) Platt-style $\alpha_2$ update

**Question.** Conclude $\alpha_2=\alpha_2^\star+y_2[(y_2-f(x_2))-(y_1-f(x_1))]/\eta$.

**Write.**

1. Substitute $v_1-v_2$ from (c) into (b).

2. $\alpha_2=\alpha_2^\star+y_2[(y_2-f(x_2))-(y_1-f(x_1))]/\eta$ (unclipped).

**Answer.** $\alpha_2=\alpha_2^\star+y_2[(y_2-f(x_2))-(y_1-f(x_1))]/\eta$ (before clipping).

### (e) Clipping and $\alpha_1$ sync

**Question.** State $L,H$ for $s=\pm1$, clip $\alpha_2$, update $\alpha_1$, explain why clipping is needed, and derive $L,H$ for $s=+1$ from primal constraints.

**Write.**

1. Clip $\alpha_2$ to $[L,H]$: $s=+1$: $L=\max\{0,\gamma-C\}$, $H=\min\{C,\gamma\}$; $s=-1$: $L=\max\{0,-\gamma\}$, $H=\min\{C,C-\gamma\}$.

2. $\alpha_1=\alpha_1^\star+s(\alpha_2^\star-\alpha_2^{\mathrm{clip}})$ preserves $\sum y_i\alpha_i=0$. Clipping needed because unconstrained step may violate $0\le\alpha_i\le C$.

3. For $s=+1$, $\alpha_1=\gamma-\alpha_2$ and box bounds give $L,H$ as above.

**Answer.** Clip $\alpha_2$ to $[L,H]$ ($s=+1$: $L=\max\{0,\gamma-C\}$, $H=\min\{C,\gamma\}$), set $\alpha_1=\alpha_1^\star+s(\alpha_2^\star-\alpha_2^{\mathrm{clip}})$; clipping enforces box constraints while staying on the equality line.
