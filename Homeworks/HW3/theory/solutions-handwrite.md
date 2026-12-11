# MLT 40718 · Machine Learning Theory — Homework 3 · handwriting sheet

*Fall 1405 · Sharif CE*

Handwriting sheet for Homework 3 theory. Every part keeps the full correct derivation and the final statement, but drops study-only prose (notation hints, in-words paraphrases, warm-up examples, why-asides, corner commentary). Use this to copy onto paper; keep the detailed walkthrough open when you want intuition.

## Problem 1. SVM warm-up (20)

Training set $S=\{(x_i,y_i)\}_{i=1}^m$ with $y_i\in\{\pm 1\}$ and both signs present. We move from hard-margin geometry $\to$ dual $\to$ soft slacks $\to$ hinge reparametrization.

### (a) Hard margin: feasible $\Leftrightarrow$ separable

**Question.** Show the hard-margin SVM is feasible if and only if the data are linearly separable, and that the optimal separating hyperplane maximizes the geometric margin.

**Write.**

1. Separable $\Rightarrow$ feasible: take a strict separator $(w_0,b_0)$, $\mu=\min_i y_i(\langle w_0,x_i\rangle+b_0)>0$ (finite set); then $(w_0,b_0)/\mu$ satisfies $y_i(\langle w,x_i\rangle+b)\ge1$ (same hyperplane, scores stretched).

2. Feasible $\Rightarrow$ separable: $y_i(\langle w,x_i\rangle+b)\ge1>0$, so each score has the sign of its label.

3. Optimum exists, $w^\star$ unique: feasible set closed, convex, nonempty; on $\{\|w\|\le\rho\}$ the bias is bounded (both labels occur: $b\ge1-\langle w,x_i\rangle$ for $y_i=+1$, $b\le-1-\langle w,x_j\rangle$ for $y_j=-1$), so the set is compact; $\tfrac12\|w\|^2$ is strictly convex, hence $w^\star$ is unique.

4. Any separator $(w,b)$ with margin $\gamma=\min_i y_i(\langle w,x_i\rangle+b)/\|w\|$: $(w,b)/(\gamma\|w\|)$ is feasible with norm $1/\gamma$, so $\|w^\star\|\le 1/\gamma$, i.e. $\gamma\le 1/\|w^\star\|$.

5. For $(w^\star,b^\star)$ all numerators are $\ge1$, so its margin is $\ge 1/\|w^\star\|$; with step 4 applied to itself it equals $1/\|w^\star\|\ge\gamma$ for every separator.

**Answer.** Hard-margin SVM is feasible $\Leftrightarrow$ the data are linearly separable. Its optimum $(w^\star,b^\star)$ ($w^\star$ unique) has geometric margin $1/\|w^\star\|$, which is at least the geometric margin $\min_i y_i(\langle w,x_i\rangle+b)/\|w\|$ of every separating hyperplane.

### (b) Duals, prediction, soft margin

**Question.** Derive the hard-margin dual; explain prediction on a new point; write the soft-margin primal with slacks $\xi_i$ and its dual.

**Write.**

1. $\mathcal L=\tfrac12\|w\|^2-\sum_i\alpha_i[y_i(\langle w,x_i\rangle+b)-1]$, $\alpha_i\ge0$. Stationarity (convex in $(w,b)$): $w=\sum_i\alpha_iy_ix_i$, $\sum_i\alpha_iy_i=0$.

2. Substitute: $\sum\alpha_iy_i\langle w,x_i\rangle=\|w\|^2$, $b$-term $=0$, so $\mathcal L=\sum\alpha_i-\tfrac12\sum_{ij}\alpha_i\alpha_jy_iy_j\langle x_i,x_j\rangle$. Dual: maximize this over $\alpha\ge0$, $\sum\alpha_iy_i=0$ (convex QP, affine constraints, feasible $\Rightarrow$ no duality gap).

3. Predict $\operatorname{sgn}\big(\sum_j\alpha_jy_j\langle x_j,x\rangle+b\big)$. Complementary slackness $\alpha_i[y_i(\langle w,x_i\rangle+b)-1]=0$: for $\alpha_i>0$, $b=y_i-\langle w,x_i\rangle$.

4. Soft primal: $\min\tfrac12\|w\|^2+C\sum\xi_i$ s.t. $y_i(\langle w,x_i\rangle+b)\ge1-\xi_i$, $\xi_i\ge0$. $\xi_i=0$: outside margin; $0<\xi_i\le1$: inside margin, correct side; $\xi_i>1$: misclassified.

5. Soft dual: extra multiplier $\mu_i\ge0$ on $\xi_i\ge0$; $\partial_{\xi_i}$: $C-\alpha_i-\mu_i=0\Rightarrow\alpha_i\le C$; $\xi$-terms cancel, so same dual objective with $0\le\alpha_i\le C$, $\sum\alpha_iy_i=0$. $b$ from any $0<\alpha_i<C$ ($\xi_i=0$ there).

**Answer.** Hard dual: $\max\sum_i\alpha_i-\tfrac12\sum_{i,j}\alpha_i\alpha_jy_iy_j\langle x_i,x_j\rangle$ s.t. $\alpha_i\ge0$, $\sum_i\alpha_iy_i=0$, with $w=\sum\alpha_iy_ix_i$; predict $\operatorname{sgn}(\sum_j\alpha_jy_j\langle x_j,x\rangle+b)$, $b=y_i-\langle w,x_i\rangle$ for any $\alpha_i>0$. Soft primal: $\min\tfrac12\|w\|^2+C\sum\xi_i$, $y_i(\langle w,x_i\rangle+b)\ge1-\xi_i$, $\xi_i\ge0$; its dual is the same objective with $0\le\alpha_i\le C$, $\sum\alpha_iy_i=0$ ($b$ from $0<\alpha_i<C$).

### (c) Hinge form and $\lambda$ vs $C$

**Question.** Show $$\min_{w,b}\ \lambda\|w\|^2+\frac1m\sum_{i=1}^m\max\{0,1-y_i(\langle w,x_i\rangle+b)\}$$ is a soft-margin SVM for suitable $\lambda,C$, and relate $\lambda$ and $C$.

**Write.**

1. Slack QP: for fixed $(w,b)$ the constraints are $\xi_i\ge\ell_i=\max\{0,1-y_i(\langle w,x_i\rangle+b)\}$; cost $C\sum\xi_i$ is increasing, so $\xi_i=\ell_i$ at the optimum. Hence slack QP $=\min_{w,b}\ \tfrac12\|w\|^2+C\sum_i\ell_i$.

2. $\lambda\|w\|^2+\frac1m\sum_i\ell_i=2\lambda\big[\tfrac12\|w\|^2+\tfrac1{2\lambda m}\sum_i\ell_i\big]$; a positive factor does not change the argmin.

3. Hence the problems coincide for $C=\dfrac1{2\lambda m}$, i.e. $\lambda=\dfrac1{2Cm}$ (against the standard sum-of-slacks form).

**Answer.** At the optimum $\xi_i=\max\{0,1-y_i(\langle w,x_i\rangle+b)\}$, so the hinge problem is the soft-margin SVM $\min\tfrac12\|w\|^2+C\sum_i\xi_i$ with $C=\dfrac1{2\lambda m}$ (equivalently $\lambda=\dfrac1{2Cm}$).

## Problem 2. Margin theory (20)

We compose Lipschitz losses with hypotheses, bound true $0$--$1$ risk via margin surrogates, specialize to norm-bounded linear classes, then recover a scaled hinge SVM.

### (a) Talagrand (Lipschitz contraction)

**Question.** State and prove Talagrand's lemma: composing a class with an $L$-Lipschitz map cannot increase Rademacher complexity by more than $L$.

**Write.**

1. Claim: $\phi$ $L$-Lipschitz $\Rightarrow$ $\widehat{\mathfrak R}_S(\phi\circ\mathcal F)\le L\widehat{\mathfrak R}_S(\mathcal F)$, where $\widehat{\mathfrak R}_S(\mathcal G)=\mathbb E_\sigma\sup_g\frac1m\sum\sigma_ig(x_i)$.

2. One coordinate $k$, any $u(f)$ (rest of the sum): $\mathbb E_{\sigma_k}\sup_f[u(f)+\sigma_k\phi(f(x_k))]=\tfrac12\sup_{f,f'}[u(f)+u(f')+\phi(f(x_k))-\phi(f'(x_k))]$ (two independent sups = one sup over pairs).

3. Lipschitz: $\le\tfrac12\sup_{f,f'}[u(f)+u(f')+L|f(x_k)-f'(x_k)|]$. The bracket is symmetric in $(f,f')$, so the absolute value can be dropped (rename the pair so $f(x_k)\ge f'(x_k)$): $=\tfrac12\sup_f[u(f)+Lf(x_k)]+\tfrac12\sup_{f'}[u(f')-Lf'(x_k)]=\mathbb E_{\sigma_k}\sup_f[u(f)+\sigma_kLf(x_k)]$.

4. Apply this for $k=1,\dots,m$ in turn (conditioning on the other independent signs; the step holds for every $u$): $\mathbb E_\sigma\sup_f\sum\sigma_i\phi(f(x_i))\le L\,\mathbb E_\sigma\sup_f\sum\sigma_if(x_i)$. Divide by $m$, then average over $S$ for $\mathfrak R_m$.

**Answer.** If $\phi$ is $L$-Lipschitz then $\widehat{\mathfrak R}_S(\phi\circ\mathcal F)\le L\,\widehat{\mathfrak R}_S(\mathcal F)$ and $\mathfrak R_m(\phi\circ\mathcal F)\le L\,\mathfrak R_m(\mathcal F)$ (no $\phi(0)=0$ needed for the sup-without-absolute-value definition).

### (b) Margin loss and uniform bound

**Question.** Define $\Phi_\rho$, compare to $0$--$1$ loss, and prove the simultaneous margin generalization bound; say which term changes if $\rho$ is fixed before data.

**Write.**

1. $\Phi_\rho=\phi_\rho(yh(x))$, $\phi_\rho(t)=\min\{1,\max\{0,1-t/\rho\}\}$: $\mathbf 1\{yh\le0\}\le\Phi_\rho\le\mathbf 1\{yh<\rho\}$; $\tfrac1\rho$-Lipschitz, values in $[0,1]$, nondecreasing in $\rho$. So $R(h)\le\mathbb E\Phi_\rho$.

2. Fixed $\rho$. $\Psi(S)=\sup_h(\mathbb E\Phi_\rho-\widehat R_{S,\rho}(h))$ has bounded differences $1/m$; McDiarmid ($\mathbb P(\Psi-\mathbb E\Psi\ge t)\le e^{-2mt^2}$) $\Rightarrow$ w.p. $\ge1-\delta$: $\Psi\le\mathbb E\Psi+\sqrt{\log(1/\delta)/(2m)}$.

3. Symmetrization (ghost sample $S'$, $\sup\mathbb E\le\mathbb E\sup$, swap $z_i\leftrightarrow z_i'$ to insert signs): $\mathbb E\Psi\le2\mathfrak R_m(\mathcal G_\rho)$, $\mathcal G_\rho=\{\Phi_\rho(\cdot;h)\}$.

4. Talagrand (a) with $L=1/\rho$; $(\sigma_iy_i)\overset d=(\sigma_i)$: $\mathfrak R_m(\mathcal G_\rho)\le\frac1\rho\mathfrak R_m(\mathcal H)$. So for fixed $\rho$, w.p. $\ge1-\delta$, $\forall h$: $R(h)\le\widehat R_{S,\rho}(h)+\frac2\rho\mathfrak R_m(\mathcal H)+\sqrt{\log(1/\delta)/(2m)}$.

5. All $\rho\le\gamma$: $\rho_k=\gamma2^{-k}$, $\delta_k=\delta/((k+1)(k+2))$ ($\sum\delta_k=\delta$), union bound. For given $\rho$ take $k=\lceil\log_2(\gamma/\rho)\rceil$: $\rho/2<\rho_k\le\rho$, so $\widehat R_{S,\rho_k}\le\widehat R_{S,\rho}$ ($\Phi$ nondecreasing in $\rho$) and $2/\rho_k<4/\rho$.

6. $\log(1/\delta_k)\le\log(1/\delta)+\log\tfrac32+2\log(2+\ell)$, $\ell=\log_2(\gamma/\rho)$, and $\sqrt{a+b+c}\le\sqrt a+\sqrt b+\sqrt c$ (the constant $\log\tfrac32\le2\log2\le2\log(2+\ell)$ is no larger than the last term, so it doubles it) $\Rightarrow$ $\sqrt{\log(1/\delta_k)/(2m)}\le\sqrt{\log(1/\delta)/(2m)}+2\sqrt{\log(2+\ell)/m}$. Hence $R(h)\le\widehat R_{S,\rho}+\frac4\rho\mathfrak R_m(\mathcal H)+2\sqrt{\log(2+\log_2\frac\gamma\rho)/m}+\sqrt{\log(1/\delta)/(2m)}$, i.e. the handout bound up to constants ($\lesssim$).

7. If $\rho$ is fixed before seeing $S$: use step 4 only; the term $\sqrt{\log(2+\log_2(\gamma/\rho))/m}$ disappears.

**Answer.** $\mathbf 1\{yh\le0\}\le\Phi_\rho\le\mathbf 1\{yh<\rho\}$ ($\Phi_\rho$ is a $\tfrac1\rho$-Lipschitz surrogate). With probability $\ge1-\delta$, for all $h\in\mathcal H$ and all $0<\rho\le\gamma$: $R(h)\lesssim\widehat R_{S,\rho}(h)+\frac2\rho\mathfrak R_m(\mathcal H)+\sqrt{\frac{\log(2+\log_2(\gamma/\rho))}{m}}+\sqrt{\frac{\log(1/\delta)}{2m}}$ (explicit constants $4$, $2$, $1$ from the derivation). If $\rho$ is fixed in advance, the term $\sqrt{\log(2+\log_2(\gamma/\rho))/m}$ drops and the constant in front of $\mathfrak R_m(\mathcal H)/\rho$ is $2$.

### (c) Linear Rademacher bound

**Question.** For $\mathcal{H}=\{x\mapsto\langle w,x\rangle:\|w\|\le\Lambda\}$ and $S\subseteq\{x:\|x\|\le r\}$, prove $\widehat{\mathfrak{R}}_S(\mathcal{H})\le\sqrt{r^2\Lambda^2/m}$.

**Write.**

1. $\widehat{\mathfrak R}_S(\mathcal H)=\mathbb E_\sigma\sup_{\|w\|\le\Lambda}\langle w,\frac1m\sum\sigma_ix_i\rangle=\frac\Lambda m\mathbb E_\sigma\|\sum_i\sigma_ix_i\|$ (Cauchy--Schwarz, equality at $w=\Lambda v/\|v\|$).

2. $\mathbb E\|\sum\sigma_ix_i\|^2=\sum_i\|x_i\|^2+\sum_{i\ne j}\mathbb E[\sigma_i\sigma_j]\langle x_i,x_j\rangle=\sum_i\|x_i\|^2\le mr^2$ (cross terms $0$ by independence, mean $0$).

3. Jensen ($\sqrt\cdot$ concave: $\mathbb E\sqrt Z\le\sqrt{\mathbb EZ}$): $\mathbb E\|\sum\sigma_ix_i\|\le r\sqrt m$.

4. Hence $\widehat{\mathfrak R}_S(\mathcal H)\le\frac\Lambda m r\sqrt m=\sqrt{r^2\Lambda^2/m}$ (so also $\mathfrak R_m(\mathcal H)\le r\Lambda/\sqrt m$).

**Answer.** $\widehat{\mathfrak{R}}_S(\mathcal{H})\le\sqrt{r^2\Lambda^2/m}$ for $\|w\|\le\Lambda$, $\|x_i\|\le r$.

### (d) From bound to soft-margin SVM (no bias)

**Question.** Derive a generalization bound for hyperplanes, pass through hinge + change $v=w/\rho$, and show KKT with a positive multiplier recovers soft-margin SVM without bias.

**Write.**

1. (b)+(c), $\|w\|\le\Lambda$, $\|x\|\le r$, no bias, fixed $\rho$: w.p. $\ge1-\delta$, $R(h)\le\widehat R_{S,\rho}(h)+\frac{2r\Lambda}{\rho\sqrt m}+\sqrt{\log(1/\delta)/(2m)}$. Only $\widehat R_{S,\rho}(h)$ is under our control.

2. $\Phi_\rho=\min\{1,u\}\le u=\max\{0,1-y\langle w,x\rangle/\rho\}$ (hinge, convex).

3. $v=w/\rho$: $y\langle w,x\rangle/\rho=y\langle v,x\rangle$, $\|v\|\le B=\Lambda/\rho$. Minimize $\frac1m\sum\max\{0,1-y_i\langle v,x_i\rangle\}$ over $\|v\|\le B$.

4. Convex, $g(v)=\|v\|^2-B^2$ with $g(0)<0$ (Slater) $\Rightarrow$ KKT: $\exists\mu^\star\ge0$, $v^\star$ minimizes $\frac1m\sum\mathrm{hinge}+\mu^\star(\|v\|^2-B^2)$, $\mu^\star g(v^\star)=0$.

5. If $\mu^\star>0$: $v^\star$ minimizes $\frac1m\sum\mathrm{hinge}+\mu^\star\|v\|^2$; multiply by $\frac1{2\mu^\star}$: $\frac12\|v\|^2+C\sum\xi_i$, $\xi_i\ge\max\{0,1-y_i\langle v,x_i\rangle\}$, with $C=\frac1{2\mu^\star m}$ = soft-margin SVM without bias.

6. Converse: a soft-margin solution $v_C$ minimizes the hinge sum on the ball of radius $\|v_C\|$ ($\mathrm{hinge}(v_C)+\mu\|v_C\|^2\le\mathrm{hinge}(v)+\mu\|v\|^2\le\mathrm{hinge}(v)+\mu\|v_C\|^2$), so the two families coincide.

**Answer.** $R(h)\le\widehat R_{S,\rho}(h)+\frac{2r\Lambda}{\rho\sqrt m}+\sqrt{\log(1/\delta)/(2m)}$; since $\Phi_\rho\le$ hinge$(\cdot/\rho)$, with $v=w/\rho$ we minimize $\frac1m\sum_i\max\{0,1-y_i\langle v,x_i\rangle\}$ over $\|v\|\le\Lambda/\rho$. If the optimal multiplier $\mu^\star>0$, this is the soft-margin SVM without bias $\min\frac12\|v\|^2+C\sum\xi_i$ with $C=\dfrac1{2\mu^\star m}$.

## Problem 3. VC dimension of canonical hyperplanes (20)

Work in a bounded ball: $S\subseteq\{x:\|x\|\le r\}$. Canonical hyperplanes have $\|w\|\le\Lambda$ and $\min_{x\in S}|w\cdot x|=1$; labels are $\mathrm{sgn}(w\cdot x)$. If $d$ points are shattered, we bound $d$ without feature dimension.

### (a) Combinatorial margin identity

**Question.** If $x_1,\dots,x_d\in S$ are shattered with labels $y\in\{\pm 1\}^d$, prove $d\le\Lambda\|\sum_{i=1}^d y_i x_i\|$.

**Write.**

1. Fix $y\in\{\pm1\}^d$. Shattering gives $w$ with $\|w\|\le\Lambda$, $\min_{x\in S}|\langle w,x\rangle|=1$, $\operatorname{sgn}\langle w,x_i\rangle=y_i$. As $x_i\in S$: $y_i\langle w,x_i\rangle=|\langle w,x_i\rangle|\ge1$.

2. Sum: $\langle w,\sum_iy_ix_i\rangle=\sum_iy_i\langle w,x_i\rangle\ge d$.

3. Cauchy--Schwarz: $d\le\|w\|\,\|\sum_iy_ix_i\|\le\Lambda\|\sum_iy_ix_i\|$.

**Answer.** For every labeling $y\in\{\pm1\}^d$ of shattered points $x_1,\dots,x_d\in S$: $d\le\Lambda\big\|\sum_{i=1}^dy_ix_i\big\|$.

### (b) Random signs + Jensen

**Question.** Take independent Rademacher $Y_i$ and use Jensen to show $d\le\Lambda\sqrt{\sum_i\|x_i\|^2}$.

**Write.**

1. Shattering $\Rightarrow$ (a) holds for every $y\in\{\pm1\}^d$; take $Y_i$ i.i.d. uniform signs: $d\le\Lambda\|\sum_iY_ix_i\|$ for every outcome.

2. Expectation over $Y$ (left side constant): $d\le\Lambda\,\mathbb E\|\sum_iY_ix_i\|$.

3. Jensen ($\sqrt\cdot$ concave, $\mathbb E\sqrt Z\le\sqrt{\mathbb EZ}$, $Z=\|\sum Y_ix_i\|^2\ge0$): $\mathbb E\|\sum Y_ix_i\|\le\sqrt{\mathbb E\|\sum Y_ix_i\|^2}$.

4. $\mathbb E\|\sum Y_ix_i\|^2=\sum_i\|x_i\|^2+\sum_{i\ne j}\mathbb E[Y_iY_j]\langle x_i,x_j\rangle=\sum_i\|x_i\|^2$ ($Y_i^2=1$; $\mathbb E[Y_iY_j]=0$ by independence and mean $0$). Hence $d\le\Lambda\sqrt{\sum_i\|x_i\|^2}$.

**Answer.** Using (a) for random independent signs, then Jensen and $\mathbb E[Y_iY_j]=0$ ($i\ne j$): $d\le\Lambda\,\mathbb E\|\sum_iY_ix_i\|\le\Lambda\sqrt{\sum_{i=1}^d\|x_i\|^2}$.

### (c) Ball bound on VC dimension

**Question.** Conclude $d\le r^2\Lambda^2$.

**Write.**

1. From (b) with $\|x_i\|\le r$: $\sum_i\|x_i\|^2\le dr^2$, so $d\le\Lambda\sqrt{dr^2}=\Lambda r\sqrt d$.

2. Divide by $\sqrt d$ ($d\ge1$): $\sqrt d\le\Lambda r$, hence $d\le r^2\Lambda^2$.

3. (Tight: $x_i=re_i$, $w=\frac1r\sum y_ie_i$ has $\langle w,x_i\rangle=y_i$, $\|w\|=\sqrt d/r$.)

**Answer.** On $S\subseteq\{\|x\|\le r\}$, any set of canonical hyperplanes with $\|w\|\le\Lambda$ can shatter at most $d\le r^2\Lambda^2$ points; the bound is attained by orthogonal points $re_i$ when $r^2\Lambda^2=d$.

## Problem 4. Sparse SVM (20)

Parametrize $w=\sum_{j=1}^m\alpha_j y_j x_j$ and penalize $\alpha$ instead of $w$ directly. Compare $\ell_2$ vs $\ell_1$ regularization on coefficients.

### (a) Signed $\alpha$ as primal SVM

**Question.** If $\alpha_i\ge 0$ is dropped, show the problem is a primal SVM; identify the feature map and coefficients.

**Write.**

1. Problem: $\min\tfrac12\|\alpha\|^2+C\sum\xi_i$ s.t. $y_i(\sum_j\alpha_jy_j\langle x_j,x_i\rangle+b)\ge1-\xi_i$, $\xi_i\ge0$, $\alpha_i\ge0$.

2. Feature map $\psi(x)\in\mathbb R^m$, $\psi(x)_j=y_j\langle x_j,x\rangle$. Then $\langle\alpha,\psi(x)\rangle=\sum_j\alpha_jy_j\langle x_j,x\rangle=\langle w,x\rangle$ with $w=\sum\alpha_jy_jx_j$.

3. With $u=\alpha$: $\min\tfrac12\|u\|^2+C\sum\xi_i$ s.t. $y_i(\langle u,\psi(x_i)\rangle+b)\ge1-\xi_i$, $\xi\ge0$ — the standard soft-margin SVM in $\mathbb R^m$ once $\alpha\ge0$ is dropped. $\alpha_j$ = weight of training point $j$; Gram matrix $\langle\psi(x_i),\psi(x_k)\rangle=\sum_j G_{ij}G_{jk}=(G^2)_{ik}$.

**Answer.** Without $\alpha_i\ge0$ the problem is the standard soft-margin primal $\min\tfrac12\|u\|^2+C\sum\xi_i$ s.t. $y_i(\langle u,\psi(x_i)\rangle+b)\ge1-\xi_i$, $\xi\ge0$, with feature map $\psi(x)_j=y_j\langle x_j,x\rangle\in\mathbb R^m$ and weights $u=\alpha$ (weight on training point $j$); its Gram matrix is $\tilde K=G^2$.

### (b) Dual with $\alpha_i\ge 0$

**Question.** Write the dual while keeping $\alpha_i\ge 0$.

**Write.**

1. $\mathcal L=\tfrac12\|\alpha\|^2+C\sum\xi_i-\sum\beta_i[y_i(\sum_j\alpha_jy_jG_{ij}+b)-1+\xi_i]-\sum\mu_i\xi_i-\sum\delta_j\alpha_j$, multipliers $\ge0$.

2. Stationarity: $\xi_i$: $C-\beta_i-\mu_i=0\Rightarrow0\le\beta_i\le C$; $b$: $\sum\beta_iy_i=0$; $\alpha_j$: $\alpha_j=(Q\beta)_j+\delta_j$, $Q_{ij}=y_iy_jG_{ij}$.

3. Substitute: $\xi$, $b$ terms vanish; $\tfrac12\|\alpha\|^2-\langle\alpha,Q\beta+\delta\rangle+\sum\beta=\sum\beta-\tfrac12\|Q\beta+\delta\|^2$.

4. Maximize over $\delta\ge0$: $\delta_j=\max\{0,-(Q\beta)_j\}$, so $Q\beta+\delta=(Q\beta)_+$.

5. Dual: $\max_\beta\sum_i\beta_i-\tfrac12\|(Q\beta)_+\|^2$ s.t. $0\le\beta_i\le C$, $\sum\beta_iy_i=0$; $\alpha_j=\max\{(Q\beta)_j,0\}$. (Free $\alpha$: $\delta=0$, quadratic term $\tfrac12\beta^\top Q^2\beta$.)

**Answer.** $\displaystyle\max_{\beta}\ \sum_i\beta_i-\tfrac12\|(Q\beta)_+\|^2$ s.t. $0\le\beta_i\le C$, $\sum_i\beta_iy_i=0$, $Q_{ij}=y_iy_j\langle x_i,x_j\rangle$, with $\alpha_j=\max\{(Q\beta)_j,0\}$. Equivalently $\max_{\beta,\delta\ge0}\sum\beta_i-\tfrac12\|Q\beta+\delta\|^2$; without $\alpha\ge0$ it is $\sum\beta_i-\tfrac12\|Q\beta\|^2$.

### (c) $\ell_1$ on $\alpha$ and dual constraints

**Question.** Replace $\tfrac12\|\alpha\|_2^2$ by $\|\alpha\|_1$; derive the dual with nonnegativity and explain how dual constraints differ from the $\ell_2$ case.

**Write.**

1. Primal: $\min\sum_j\alpha_j+C\sum\xi_i$ s.t. $y_i(\sum_j\alpha_jy_jG_{ij}+b)\ge1-\xi_i$, $\xi\ge0$, $\alpha\ge0$ ($\|\alpha\|_1=\sum\alpha_j$ for $\alpha\ge0$).

2. $\mathcal L=\sum\alpha_j+C\sum\xi_i-\sum\beta_i[\cdots]-\sum\mu_i\xi_i-\sum\delta_j\alpha_j$. Stationarity: $\xi_i$: $0\le\beta_i\le C$; $b$: $\sum\beta_iy_i=0$; $\alpha_j$: $1-(Q\beta)_j-\delta_j=0\Rightarrow(Q\beta)_j\le1$.

3. All $\alpha,\xi,b$ terms cancel; dual: $\max\sum_i\beta_i$ s.t. $0\le\beta_i\le C$, $\sum_i\beta_iy_i=0$, $\sum_i\beta_iy_iy_jG_{ij}\le1$ $\forall j$ (LP).

4. Versus $\ell_2$: linear objective (no $\beta^\top Q\beta$ term), $m$ extra inequalities $(Q\beta)_j\le1$; $\delta_j\alpha_j=0\Rightarrow\alpha_j>0$ only if $(Q\beta)_j=1$ (sparse). Free-sign $\alpha$ would give $|(Q\beta)_j|\le1$.

**Answer.** With $\alpha\ge0$, $\|\alpha\|_1=\sum\alpha_j$ and the dual is the LP $\max\sum_i\beta_i$ s.t. $0\le\beta_i\le C$, $\sum\beta_iy_i=0$, $\sum_i\beta_iy_iy_j\langle x_i,x_j\rangle\le1$ for all $j$. Versus the $\ell_2$ case: linear (not quadratic) objective, plus one extra inequality per coefficient ($(Q\beta)_j\le1$); tight constraints $\Leftrightarrow\alpha_j>0$ (sparsity). (Free $\alpha$ would give $|(Q\beta)_j|\le1$.)

## Problem 5. Stability of linear SVM (20)

Training sample $S=(z_1,\dots,z_m)$, $z_i=(x_i,y_i)$, $\|x\|\le R$ a.s., labels $\pm1$. Predictor $f_w(x)=\langle w,x\rangle$ (no bias). Hinge $\ell(w,z)=\max\{0,1-y\langle w,x\rangle\}$. Regularized ERM: $$w_S=\arg\min_w\ \frac{\lambda}{2}\|w\|^2+\frac1m\sum_{j=1}^m\ell(w,z_j).$$ Replace $z_i$ by independent $z_i'$ to form $S^{(i)}$.

### (a) Lipschitz hinge + strong convexity

**Question.** Show $|\ell(u,z)-\ell(v,z)|\le R\|u-v\|$ for $\|x\|\le R$, and that the objective is $\lambda$-strongly convex in $w$.

**Write.**

1. $\ell(w,z)=\phi(1-y\langle w,x\rangle)$, $\phi(t)=\max\{0,t\}$ is $1$-Lipschitz; $|y\langle u-v,x\rangle|\le\|x\|\|u-v\|\le R\|u-v\|$ (Cauchy--Schwarz). So $|\ell(u,z)-\ell(v,z)|\le R\|u-v\|$.

2. $\frac\lambda2\|w\|^2$ is $\lambda$-strongly convex: $t\|u\|^2+(1-t)\|v\|^2-\|tu+(1-t)v\|^2=t(1-t)\|u-v\|^2$. Hinge terms are convex. Hence $F_S$ is $\lambda$-strongly convex.

3. At the minimizer $w_S$: $F_S(w_S)\le F_S(tw+(1-t)w_S)\le tF_S(w)+(1-t)F_S(w_S)-\frac\lambda2t(1-t)\|w-w_S\|^2$; divide by $t$, $t\to0$: $F_S(w)\ge F_S(w_S)+\frac\lambda2\|w-w_S\|^2$.

**Answer.** $|\ell(u,z)-\ell(v,z)|\le R\|u-v\|$ for $\|x\|\le R$; $F_S$ is $\lambda$-strongly convex, hence has a unique minimizer $w_S$ with $F_S(w)\ge F_S(w_S)+\frac\lambda2\|w-w_S\|^2$ for all $w$.

### (b) Bound $\|w_S-w_{S^{(i)}}\|$

**Question.** Prove $\|w_S-w_{S^{(i)}}\|\le 2R/(\lambda m)$.

**Write.**

1. $F=F_S$, $F'=F_{S^{(i)}}$, $w=w_S$, $w'=w_{S^{(i)}}$, $\Delta=w-w'$. Only the $i$-th hinge differs: $F(u)-F'(u)=\frac1m[\ell(u,z_i)-\ell(u,z_i')]$.

2. Quadratic growth (a) at each minimizer: $F(w')\ge F(w)+\frac\lambda2\|\Delta\|^2$, $F'(w)\ge F'(w')+\frac\lambda2\|\Delta\|^2$. Add: $[F(w')-F'(w')]+[F'(w)-F(w)]\ge\lambda\|\Delta\|^2$.

3. Left side $=\frac1m[\ell(w',z_i)-\ell(w,z_i)]+\frac1m[\ell(w,z_i')-\ell(w',z_i')]\le\frac{2R}m\|\Delta\|$ (part (a), $\|x_i\|,\|x_i'\|\le R$).

4. So $\lambda\|\Delta\|^2\le\frac{2R}m\|\Delta\|$; divide by $\|\Delta\|$ (trivial if $0$): $\|w_S-w_{S^{(i)}}\|\le\frac{2R}{\lambda m}$.

**Answer.** $F_S(w_{S^{(i)}})-F_{S^{(i)}}(w_{S^{(i)}})+F_{S^{(i)}}(w_S)-F_S(w_S)\ge\lambda\|w_S-w_{S^{(i)}}\|^2$ and the left side is $\le\frac{2R}m\|w_S-w_{S^{(i)}}\|$, hence $\|w_S-w_{S^{(i)}}\|\le\dfrac{2R}{\lambda m}$.

### (c) Uniform stability of hinge loss

**Question.** Deduce $|\ell(w_S,z)-\ell(w_{S^{(i)}},z)|\le 2R^2/(\lambda m)$ and explain the name uniform stability.

**Write.**

1. For any $z=(x,y)$ with $\|x\|\le R$: $|\ell(w_S,z)-\ell(w_{S^{(i)}},z)|\le R\|w_S-w_{S^{(i)}}\|$ (Lipschitz, (a)).

2. By (b): $\le R\cdot\frac{2R}{\lambda m}=\frac{2R^2}{\lambda m}$.

3. The constant does not depend on $S$, on the replaced index $i$, on $z_i'$, or on the test point $z$ (worst case over all of them): this is why it is called uniform stability, $\beta=2R^2/(\lambda m)$.

**Answer.** $|\ell(w_S,z)-\ell(w_{S^{(i)}},z)|\le 2R^2/(\lambda m)$ for all $\|x\|\le R$; this is $\beta$-uniform stability with $\beta=2R^2/(\lambda m)$.

### (d) Generalization gap via stability

**Question.** Show $| \mathbb{E}_S[L(w_S)-\widehat{L}_S(w_S)] |\le 2R^2/(\lambda m)$ and discuss larger $\lambda$.

**Write.**

1. $L(w_S)=\mathbb E_{z_i'}\ell(w_S,z_i')$ for a fresh $z_i'$ independent of $S$; so $\mathbb E L(w_S)=\mathbb E\,\ell(w_S,z_i')$ for each $i$. Also $\mathbb E\widehat L_S(w_S)=\frac1m\sum_i\mathbb E\,\ell(w_S,z_i)$.

2. All of $z_1,\dots,z_m,z_i'$ are i.i.d.: swapping $z_i\leftrightarrow z_i'$ maps $(S,z_i')$ to $(S^{(i)},z_i)$ without changing the law, so $\mathbb E\,\ell(w_S,z_i')=\mathbb E\,\ell(w_{S^{(i)}},z_i)$.

3. Thus $\mathbb E[L(w_S)-\widehat L_S(w_S)]=\frac1m\sum_i\mathbb E[\ell(w_{S^{(i)}},z_i)-\ell(w_S,z_i)]$.

4. By (c) at $z=z_i$ each integrand is $\le\frac{2R^2}{\lambda m}$ in absolute value, so $|\mathbb E_S[L(w_S)-\widehat L_S(w_S)]|\le\frac{2R^2}{\lambda m}$.

5. Larger $\lambda$: bound $\propto1/\lambda$ (more stable), but $\frac\lambda2\|w_S\|^2\le F_S(0)=1$ forces $\|w_S\|\le\sqrt{2/\lambda}$, so $w_S\to0$, training hinge $\to1$: stability is bought with a worse fit (bias).

**Answer.** By the swap $z_i\leftrightarrow z_i'$, $\mathbb E[L(w_S)-\widehat L_S(w_S)]=\frac1m\sum_i\mathbb E[\ell(w_{S^{(i)}},z_i)-\ell(w_S,z_i)]$, each term $\le\frac{2R^2}{\lambda m}$ in absolute value by (c), so $|\mathbb E_S[L(w_S)-\widehat L_S(w_S)]|\le\frac{2R^2}{\lambda m}$. A larger $\lambda$ shrinks this bound like $1/\lambda$ but also shrinks $\|w_S\|\le\sqrt{2/\lambda}$ and raises the training hinge loss.

## Problem 6. SMO (bonus) (20)

Soft-margin dual: maximize $\sum_i\alpha_i-\tfrac12\sum_{i,j}\alpha_i\alpha_j y_i y_j G_{ij}$ with $0\le\alpha_i\le C$ and $\sum_i y_i\alpha_i=0$, $G_{ij}=\langle x_i,x_j\rangle$. Each SMO step optimizes only $(\alpha_1,\alpha_2)$ holding others fixed.

### (a) Two-variable subproblem $\Psi_1$

**Question.** Show the restricted objective equals $\Psi_1$ in the handout with constraint $\alpha_1+s\alpha_2=\gamma$, $s=y_1y_2$.

**Write.**

1. $W(\alpha)=\sum\alpha_i-\frac12\sum_{ij}\alpha_i\alpha_jy_iy_jG_{ij}$. Split indices $\{1,2\}$ / $\ge3$; mixed terms occur twice ($G$ symmetric). Keeping terms with $\alpha_1,\alpha_2$: $W=\alpha_1+\alpha_2-\frac12G_{11}\alpha_1^2-\frac12G_{22}\alpha_2^2-y_1y_2G_{12}\alpha_1\alpha_2-\alpha_1y_1v_1-\alpha_2y_2v_2+\text{const}$, $v_i=\sum_{j\ge3}\alpha_jy_jG_{ij}$. This is $\Psi_1$ ($s=y_1y_2$).

2. Constraint: $y_1\alpha_1+y_2\alpha_2=-\sum_{j\ge3}y_j\alpha_j$; multiply by $y_1$ ($y_1^2=1$): $\alpha_1+s\alpha_2=\gamma$, $\gamma=-y_1\sum_{j\ge3}y_j\alpha_j$; box $0\le\alpha_1,\alpha_2\le C$.

**Answer.** Fixing $\alpha_{3:m}$, the dual restricted to $(\alpha_1,\alpha_2)$ equals $\Psi_1(\alpha_1,\alpha_2)=\alpha_1+\alpha_2-\frac12G_{11}\alpha_1^2-\frac12G_{22}\alpha_2^2-sG_{12}\alpha_1\alpha_2-y_1\alpha_1v_1-y_2\alpha_2v_2$ up to a constant, subject to $0\le\alpha_1,\alpha_2\le C$ and $\alpha_1+s\alpha_2=\gamma$, $s=y_1y_2$, $\gamma=-y_1\sum_{j\ge3}y_j\alpha_j$.

### (b) Unconstrained $\alpha_2$ maximizer

**Question.** Substitute $\alpha_1=\gamma-s\alpha_2$ into $\Psi_1$ and show the unconstrained maximizer is $\alpha_2=[s(G_{11}-G_{12})\gamma+y_2(v_1-v_2)-s+1]/\eta$ with $\eta=G_{11}+G_{22}-2G_{12}>0$.

**Write.**

1. Facts: $s^2=1$, $y_1s=y_2$. $\Psi_2(\alpha_2)=\Psi_1(\gamma-s\alpha_2,\alpha_2)=(\gamma-s\alpha_2)+\alpha_2-\frac12G_{11}(\gamma-s\alpha_2)^2-\frac12G_{22}\alpha_2^2-sG_{12}(\gamma-s\alpha_2)\alpha_2-y_1(\gamma-s\alpha_2)v_1-y_2\alpha_2v_2$.

2. Derivative term by term: $-s$; $1$; $sG_{11}\gamma-G_{11}\alpha_2$; $-G_{22}\alpha_2$; $-sG_{12}\gamma+2G_{12}\alpha_2$; $+y_2v_1$; $-y_2v_2$. So $\Psi_2'=1-s+s(G_{11}-G_{12})\gamma+y_2(v_1-v_2)-\eta\alpha_2$, $\eta=G_{11}+G_{22}-2G_{12}$.

3. $\Psi_2''=-\eta<0$ ($\eta=\|x_1-x_2\|^2>0$ by assumption), so $\Psi_2$ is a concave parabola and $\Psi_2'=0$ gives the global maximizer on the line: $\alpha_2=[s(G_{11}-G_{12})\gamma+y_2(v_1-v_2)-s+1]/\eta$.

**Answer.** $\Psi_2(\alpha_2)$ is a concave parabola with $\Psi_2''=-\eta$, $\eta=G_{11}+G_{22}-2G_{12}=\|x_1-x_2\|^2>0$, and $\Psi_2'(\alpha_2)=1-s+s(G_{11}-G_{12})\gamma+y_2(v_1-v_2)-\eta\alpha_2$; hence the unconstrained maximizer is $\alpha_2=\dfrac{s(G_{11}-G_{12})\gamma+y_2(v_1-v_2)-s+1}{\eta}$.

### (c) Identity for $v_1-v_2$

**Question.** With pre-update values $\alpha_1^\star,\alpha_2^\star,b^\star$ and $f(x)=\sum_j\alpha_j^\star y_j\langle x_j,x\rangle+b^\star$, prove $$v_1-v_2=f(x_1)-f(x_2)+\alpha_2^\star y_2\eta-s y_2\gamma(G_{11}-G_{12}).$$

**Write.**

1. Old point: $f(x_i)=v_i+\alpha_1^\star y_1G_{i1}+\alpha_2^\star y_2G_{i2}+b^\star$ ($i=1,2$), the $j\ge3$ terms being the tail $v_i$.

2. Subtract ($b^\star$ cancels, $G_{21}=G_{12}$): $v_1-v_2=f(x_1)-f(x_2)-\alpha_1^\star y_1(G_{11}-G_{12})-\alpha_2^\star y_2(G_{12}-G_{22})$.

3. Old point is on the line: $\alpha_1^\star=\gamma-s\alpha_2^\star$; with $y_1s=y_2$, $y_1=sy_2$: $y_1\alpha_1^\star=sy_2\gamma-y_2\alpha_2^\star$. So $-\alpha_1^\star y_1(G_{11}-G_{12})=-sy_2\gamma(G_{11}-G_{12})+y_2\alpha_2^\star(G_{11}-G_{12})$.

4. Coefficient of $\alpha_2^\star y_2$: $(G_{11}-G_{12})-(G_{12}-G_{22})=\eta$. Hence $v_1-v_2=f(x_1)-f(x_2)+\alpha_2^\star y_2\eta-sy_2\gamma(G_{11}-G_{12})$.

**Answer.** $v_1-v_2=f(x_1)-f(x_2)+\alpha_2^\star y_2\eta-sy_2\gamma(G_{11}-G_{12})$, from splitting $f$ into the pair and the tail, cancelling $b^\star$, and using $\alpha_1^\star+s\alpha_2^\star=\gamma$, $y_1s=y_2$.

### (d) Platt-style $\alpha_2$ update

**Question.** Conclude $\alpha_2=\alpha_2^\star+y_2[(y_2-f(x_2))-(y_1-f(x_1))]/\eta$.

**Write.**

1. (c)$\times y_2$ ($y_2^2=1$): $y_2(v_1-v_2)=y_2(f(x_1)-f(x_2))+\alpha_2^\star\eta-s\gamma(G_{11}-G_{12})$.

2. Insert in (b): $\eta\alpha_2=s\gamma(G_{11}-G_{12})+y_2(f(x_1)-f(x_2))+\alpha_2^\star\eta-s\gamma(G_{11}-G_{12})-s+1=\eta\alpha_2^\star+y_2(f(x_1)-f(x_2))+1-s$ (the $\gamma$-terms cancel).

3. $y_2[(y_2-f(x_2))-(y_1-f(x_1))]=1-y_2f(x_2)-y_2y_1+y_2f(x_1)=1-s+y_2(f(x_1)-f(x_2))$ ($y_2^2=1$, $y_1y_2=s$).

4. Hence $\alpha_2=\alpha_2^\star+y_2[(y_2-f(x_2))-(y_1-f(x_1))]/\eta$.

**Answer.** Substituting (c) into (b), the $\gamma$-terms cancel and $\alpha_2=\alpha_2^\star+\dfrac{y_2\big[(y_2-f(x_2))-(y_1-f(x_1))\big]}{\eta}$ (unclipped).

### (e) Clipping and $\alpha_1$ sync

**Question.** State $L,H$ for $s=\pm1$, clip $\alpha_2$, update $\alpha_1$, explain why clipping is needed, and derive $L,H$ for $s=+1$ from primal constraints.

**Write.**

1. Constraints: $0\le\alpha_2\le C$ and $0\le\alpha_1=\gamma-s\alpha_2\le C$.

2. $s=+1$: $\alpha_1=\gamma-\alpha_2\in[0,C]\iff\gamma-C\le\alpha_2\le\gamma$; so $L=\max\{0,\gamma-C\}$, $H=\min\{C,\gamma\}$.

3. $s=-1$: $\alpha_1=\gamma+\alpha_2\in[0,C]\iff-\gamma\le\alpha_2\le C-\gamma$; so $L=\max\{0,-\gamma\}$, $H=\min\{C,C-\gamma\}$.

4. Clipping needed: the (d) value maximizes the concave parabola $\Psi_2$ on the whole line, but may leave $[L,H]$ (then $\alpha_1$ or $\alpha_2\notin[0,C]$). On $[L,H]$ the best point of a concave parabola is the nearest to its vertex: $\alpha_2^{\rm clip}=L,\ \alpha_2,\ H$ for $\alpha_2\le L$, $L<\alpha_2<H$, $\alpha_2\ge H$.

5. Keep the line: $\alpha_1+s\alpha_2=\gamma=\alpha_1^\star+s\alpha_2^\star\Rightarrow\alpha_1=\alpha_1^\star+s(\alpha_2^\star-\alpha_2^{\rm clip})\in[0,C]$; $\sum y_i\alpha_i=0$ preserved.

**Answer.** $s=+1$: $L=\max\{0,\gamma-C\}$, $H=\min\{C,\gamma\}$; $s=-1$: $L=\max\{0,-\gamma\}$, $H=\min\{C,C-\gamma\}$ (from $0\le\alpha_2\le C$ and $0\le\alpha_1=\gamma-s\alpha_2\le C$). Clipping is needed because the line-maximizer of (d) may leave the box; $\alpha_2^{\rm clip}=\min\{H,\max\{L,\alpha_2\}\}$ is the best feasible point of the concave parabola, and $\alpha_1=\alpha_1^\star+s(\alpha_2^\star-\alpha_2^{\rm clip})$ keeps $\alpha_1+s\alpha_2=\gamma$.
