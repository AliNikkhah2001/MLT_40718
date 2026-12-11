# -*- coding: utf-8 -*-
"""TA-audit 2026-12-11 replacement content for HW3 Problems 3-4 (see _ta_fix_p1p2.py)."""

FIX = {}

# ----------------------------------------------------------------------------- P3a
FIX[(3, 'a')] = dict(
    steps=[
        dict(text=r'''Fix a labeling $y\in\{\pm1\}^d$. Shattering says some canonical hyperplane realizes it: there is $w$ with $\|w\|\le\Lambda$, $\min_{x\in S}|\langle w,x\rangle|=1$ and $\operatorname{sgn}\langle w,x_i\rangle=y_i$ for all $i\le d$. Since $x_i\in S$ we have $|\langle w,x_i\rangle|\ge1$, and the sign is $y_i$, so $y_i\langle w,x_i\rangle=|\langle w,x_i\rangle|\ge1$.''',
             why=r'''The canonical normalization is on all of $S$, so in particular on the $d$ shattered points: no shattered point may be closer than $1$ in score.'''),
        dict(text=r'''Sum over $i$ and use linearity of the inner product: $\langle w,\sum_iy_ix_i\rangle=\sum_iy_i\langle w,x_i\rangle\ge d$.''',
             why=r'''Linearity turns $d$ separate margin inequalities into one inner product with the single vector $\sum_iy_ix_i$.'''),
        dict(text=r'''Cauchy--Schwarz ($\langle a,b\rangle\le\|a\|\|b\|$): $d\le\langle w,\sum_iy_ix_i\rangle\le\|w\|\,\|\sum_iy_ix_i\|\le\Lambda\|\sum_iy_ix_i\|$.''',
             why=r'''We only need an upper bound, so the direction of $w$ does not matter, just $\|w\|\le\Lambda$.'''),
    ],
    final=r'''For every labeling $y\in\{\pm1\}^d$ of shattered points $x_1,\dots,x_d\in S$: $d\le\Lambda\big\|\sum_{i=1}^dy_ix_i\big\|$.''',
    further=r'''(b) averages this over random $y$; the bound has the form "number of points $\le$ norm bound $\times$ length of a random signed sum".''',
    hw=dict(steps=[
        r'''Fix $y\in\{\pm1\}^d$. Shattering gives $w$ with $\|w\|\le\Lambda$, $\min_{x\in S}|\langle w,x\rangle|=1$, $\operatorname{sgn}\langle w,x_i\rangle=y_i$. As $x_i\in S$: $y_i\langle w,x_i\rangle=|\langle w,x_i\rangle|\ge1$.''',
        r'''Sum: $\langle w,\sum_iy_ix_i\rangle=\sum_iy_i\langle w,x_i\rangle\ge d$.''',
        r'''Cauchy--Schwarz: $d\le\|w\|\,\|\sum_iy_ix_i\|\le\Lambda\|\sum_iy_ix_i\|$.''',
    ]),
)

# ----------------------------------------------------------------------------- P3b
FIX[(3, 'b')] = dict(
    asking=r'''(a) is true for every labeling, so it is true for a random one. Averaging over random signs turns the norm of a signed sum into something computable (the squared norm has no cross terms), and Jensen moves the expectation inside the square root.''',
    example=r'''Orthogonal points $x_i=re_i$, $i\le d$. For every sign vector $\|\sum_iy_ix_i\|^2=dr^2$, so $\mathbb E\|\cdot\|=r\sqrt d$ exactly, Jensen is an equality, and (b) reads $d\le\Lambda r\sqrt d$.''',
    steps=[
        dict(text=r'''Let $Y_1,\dots,Y_d$ be i.i.d. uniform on $\{\pm1\}$. Every pattern in $\{\pm1\}^d$ is realized by the class (shattering), so (a) applies to each realization: $d\le\Lambda\|\sum_iY_ix_i\|$ for every outcome of $Y$.''',
             why=r'''Shattering means all $2^d$ labelings, so a random labeling is a legal input to (a); the points $x_i$ are fixed, only $Y$ is random.'''),
        dict(text=r'''Take expectation over $Y$. The left side is a constant, so $d\le\Lambda\,\mathbb E\big\|\sum_iY_ix_i\big\|$.''',
             why=r'''An inequality that holds for every outcome holds on average.'''),
        dict(text=r'''Jensen's inequality for the concave function $\sqrt\cdot$: $\mathbb E\sqrt Z\le\sqrt{\mathbb EZ}$ for $Z\ge0$. Apply it with $Z=\|\sum_iY_ix_i\|^2$: $$\mathbb E\Big\|\sum_iY_ix_i\Big\|\le\sqrt{\mathbb E\Big\|\sum_iY_ix_i\Big\|^2}.$$''',
             why=r'''Concavity: the chord lies below the curve, so the mean of $\sqrt Z$ is at most the square root of the mean.'''),
        dict(text=r'''Compute the second moment: $\mathbb E\|\sum_iY_ix_i\|^2=\sum_i\|x_i\|^2+\sum_{i\ne j}\mathbb E[Y_iY_j]\langle x_i,x_j\rangle=\sum_i\|x_i\|^2$, because $Y_i^2=1$ and, by independence and mean $0$, $\mathbb E[Y_iY_j]=\mathbb E Y_i\,\mathbb E Y_j=0$ for $i\ne j$. Combine: $d\le\Lambda\sqrt{\sum_{i=1}^d\|x_i\|^2}$.''',
             why=r'''Cross terms vanish because independent signs are uncorrelated.'''),
    ],
    corner=r'''Squaring (a) first and averaging gives $d^2\le\Lambda^2\sum\|x_i\|^2$ directly, the same bound without Jensen; the handout asks for the Jensen route. Jensen loses nothing when $\|\sum Y_ix_i\|$ does not depend on $Y$ (orthogonal points of equal norm, as in the warm-up). The argument needs $Y$ independent of the points, which holds because the $x_i$ are fixed.''',
    final=r'''Using (a) for random independent signs, then Jensen and $\mathbb E[Y_iY_j]=0$ ($i\ne j$): $d\le\Lambda\,\mathbb E\|\sum_iY_ix_i\|\le\Lambda\sqrt{\sum_{i=1}^d\|x_i\|^2}$.''',
    further=r'''Same trick as the Rademacher complexity of linear classes in P2(c): signs make the squared norm of a sum additive.''',
    hint=dict(
        notation=r'''$Y_i$ i.i.d. uniform on $\{\pm1\}$ (Rademacher), so $\mathbb E Y_i=0$, $Y_i^2=1$, $\mathbb E[Y_iY_j]=0$ for $i\ne j$. Jensen for the concave $\sqrt\cdot$: $\mathbb E\sqrt Z\le\sqrt{\mathbb EZ}$.''',
        watch=r'''Expectation is over the random labels $Y$ only; the points $x_i$ are the fixed shattered points. Take the expectation of the unsquared inequality first, then use Jensen.''',
    ),
    hw=dict(steps=[
        r'''Shattering $\Rightarrow$ (a) holds for every $y\in\{\pm1\}^d$; take $Y_i$ i.i.d. uniform signs: $d\le\Lambda\|\sum_iY_ix_i\|$ for every outcome.''',
        r'''Expectation over $Y$ (left side constant): $d\le\Lambda\,\mathbb E\|\sum_iY_ix_i\|$.''',
        r'''Jensen ($\sqrt\cdot$ concave, $\mathbb E\sqrt Z\le\sqrt{\mathbb EZ}$, $Z=\|\sum Y_ix_i\|^2\ge0$): $\mathbb E\|\sum Y_ix_i\|\le\sqrt{\mathbb E\|\sum Y_ix_i\|^2}$.''',
        r'''$\mathbb E\|\sum Y_ix_i\|^2=\sum_i\|x_i\|^2+\sum_{i\ne j}\mathbb E[Y_iY_j]\langle x_i,x_j\rangle=\sum_i\|x_i\|^2$ ($Y_i^2=1$; $\mathbb E[Y_iY_j]=0$ by independence and mean $0$). Hence $d\le\Lambda\sqrt{\sum_i\|x_i\|^2}$.''',
    ]),
)

# ----------------------------------------------------------------------------- P3c
FIX[(3, 'c')] = dict(
    corner=r'''Tightness: take $x_i=re_i$ for $i\le d$ (orthogonal, $S=\{x_i\}$). For any labeling $y$ the vector $w=\frac1r\sum_iy_ie_i$ has $\langle w,x_i\rangle=y_i$, so $\min_S|\langle w,x\rangle|=1$, and $\|w\|=\sqrt d/r\le\Lambda$ iff $d\le r^2\Lambda^2$. So when $r^2\Lambda^2\ge d$ the class does shatter these $d$ points and the bound $d\le r^2\Lambda^2$ cannot be improved in general. If $r\Lambda<1$ no point can be shattered at all (the canonical conditions are infeasible). The bound is dimension-free: the ambient dimension never entered.''',
    final=r'''On $S\subseteq\{\|x\|\le r\}$, any set of canonical hyperplanes with $\|w\|\le\Lambda$ can shatter at most $d\le r^2\Lambda^2$ points; the bound is attained by orthogonal points $re_i$ when $r^2\Lambda^2=d$.''',
    further=r'''This is the "margin $\Rightarrow$ small VC dimension" fact behind large-margin generalization: with $\Lambda\sim1/\text{margin}$, $d\le(r/\text{margin})^2$.''',
    hint=dict(
        watch=r'''Upper bound on cardinality. The orthogonal example $x_i=re_i$ shows it is attained, so it cannot be improved without more assumptions.''',
    ),
    hw=dict(steps=[
        r'''From (b) with $\|x_i\|\le r$: $\sum_i\|x_i\|^2\le dr^2$, so $d\le\Lambda\sqrt{dr^2}=\Lambda r\sqrt d$.''',
        r'''Divide by $\sqrt d$ ($d\ge1$): $\sqrt d\le\Lambda r$, hence $d\le r^2\Lambda^2$.''',
        r'''(Tight: $x_i=re_i$, $w=\frac1r\sum y_ie_i$ has $\langle w,x_i\rangle=y_i$, $\|w\|=\sqrt d/r$.)''',
    ]),
)

# ----------------------------------------------------------------------------- P4a
FIX[(4, 'a')] = dict(
    asking=r'''Write the $\alpha$-parametrized problem out and see it is just the ordinary soft-margin primal $\min\frac12\|u\|^2+C\sum\xi_i$ s.t. $y_i(\langle u,\psi(x_i)\rangle+b)\ge1-\xi_i$ for some explicit feature map $\psi$ and weight vector $u$, once the sign constraint $\alpha_i\ge0$ is dropped. I also have to say what the new coefficients mean.''',
    example=r'''$m=2$, $x_1=1$ ($y_1=+1$), $x_2=-1$ ($y_2=-1$), $G_{ij}=x_ix_j$. The score is $\sum_j\alpha_jy_jG_{ij}+b$ at $x_i$. Feature map $\psi(x)=(y_1x_1x,\;y_2x_2x)=(x,\;x)$, weights $u=\alpha=(\alpha_1,\alpha_2)$: $\langle\alpha,\psi(x)\rangle=(\alpha_1+\alpha_2)x$, the same as $\sum_j\alpha_jy_jG_{xj}$. $\checkmark$''',
    steps=[
        dict(text=r'''The handout problem with $G_{ij}=\langle x_i,x_j\rangle$: $$\min_{\alpha,b,\xi}\ \tfrac12\sum_{i=1}^m\alpha_i^2+C\sum_i\xi_i\quad\text{s.t.}\quad y_i\Big(\sum_{j=1}^m\alpha_jy_jG_{ij}+b\Big)\ge1-\xi_i,\ \ \xi_i\ge0,\ \ \alpha_i\ge0.$$''',
             why=r'''Here $w=\sum_j\alpha_jy_jx_j$, so $\sum_j\alpha_jy_jG_{ij}=\langle w,x_i\rangle$, but the regularizer is on $\alpha$, not on $w$.'''),
        dict(text=r'''Define the feature map $\psi:\mathcal X\to\mathbb R^m$, $\psi(x)_j=y_j\langle x_j,x\rangle$ (label times similarity to training point $j$). Then $\langle\alpha,\psi(x)\rangle=\sum_j\alpha_jy_j\langle x_j,x\rangle=\langle w,x\rangle$. With $u=\alpha\in\mathbb R^m$ the constraints read $y_i(\langle u,\psi(x_i)\rangle+b)\ge1-\xi_i$ and the objective is $\tfrac12\|u\|^2+C\sum\xi_i$. Dropping $\alpha_i\ge0$, this is exactly the standard soft-margin SVM primal in the feature space $\mathbb R^m$ (data $\psi(x_i)$, weights $u=\alpha$).''',
             why=r'''Everything that used to be "kernel $\times$ coefficient" is now an ordinary inner product in a data-dependent $m$-dimensional space.'''),
        dict(text=r'''Role of the new coefficients: $\alpha_j$ is the weight given to training point $j$ (its signed similarity to the new point), so the classifier is a weighted vote of the training points; the feature $\psi$ is the "empirical kernel map". Note: the induced kernel of this lifted SVM is $\tilde K(x,x')=\langle\psi(x),\psi(x')\rangle=\sum_j\langle x,x_j\rangle\langle x_j,x'\rangle$ (labels cancel), i.e. $\tilde K=G^2$ on the training set, not $G$. With $\alpha_j\ge0$ kept, we get an SVM whose weight vector is sign-constrained, so it is not covered by the plain SVM.''',
             why=r'''A common slip is to say the kernel is $y_iy_jG_{ij}$; that is the matrix in the dual objective of the original SVM, not the Gram matrix of $\psi$.'''),
    ],
    corner=r'''$\psi$ depends on the training set (and labels), and its dimension is $m$ regardless of the input dimension. Without $\alpha\ge0$ the minimizer need not satisfy $\alpha\ge0$, so the free problem is a relaxation of the original. The regularizer $\tfrac12\|\alpha\|^2$ is not $\tfrac12\|w\|^2$: $\|w\|^2=\alpha^\top Q\alpha$ with $Q_{ij}=y_iy_jG_{ij}$.''',
    final=r'''Without $\alpha_i\ge0$ the problem is the standard soft-margin primal $\min\tfrac12\|u\|^2+C\sum\xi_i$ s.t. $y_i(\langle u,\psi(x_i)\rangle+b)\ge1-\xi_i$, $\xi\ge0$, with feature map $\psi(x)_j=y_j\langle x_j,x\rangle\in\mathbb R^m$ and weights $u=\alpha$ (weight on training point $j$); its Gram matrix is $\tilde K=G^2$.''',
    further=r'''(b) dualizes this with $\alpha\ge0$ kept; (c) swaps $\tfrac12\|\alpha\|_2^2$ for $\|\alpha\|_1$.''',
    hint=dict(
        notation=r'''$G_{ij}=\langle x_i,x_j\rangle$, $Q_{ij}=y_iy_jG_{ij}$, $w=\sum_j\alpha_jy_jx_j$. Feature map $\psi(x)_j=y_j\langle x_j,x\rangle$, weights $u=\alpha\in\mathbb R^m$.''',
        watch=r'''The regularizer is on $\alpha$, not on $w$. The Gram matrix of $\psi$ is $G^2$, not $Q$ or $G$. The $\alpha_j$ here are primal coefficients, not dual multipliers.''',
        in_words=r'''Instead of penalizing the hyperplane's length, we penalize the sizes of the coefficients on training points. That is the same as an ordinary SVM whose features are "how similar is $x$ to each training point (signed by its label)".''',
    ),
    hw=dict(steps=[
        r'''Problem: $\min\tfrac12\|\alpha\|^2+C\sum\xi_i$ s.t. $y_i(\sum_j\alpha_jy_j\langle x_j,x_i\rangle+b)\ge1-\xi_i$, $\xi_i\ge0$, $\alpha_i\ge0$.''',
        r'''Feature map $\psi(x)\in\mathbb R^m$, $\psi(x)_j=y_j\langle x_j,x\rangle$. Then $\langle\alpha,\psi(x)\rangle=\sum_j\alpha_jy_j\langle x_j,x\rangle=\langle w,x\rangle$ with $w=\sum\alpha_jy_jx_j$.''',
        r'''With $u=\alpha$: $\min\tfrac12\|u\|^2+C\sum\xi_i$ s.t. $y_i(\langle u,\psi(x_i)\rangle+b)\ge1-\xi_i$, $\xi\ge0$ — the standard soft-margin SVM in $\mathbb R^m$ once $\alpha\ge0$ is dropped. $\alpha_j$ = weight of training point $j$; Gram matrix $\langle\psi(x_i),\psi(x_k)\rangle=\sum_j G_{ij}G_{jk}=(G^2)_{ik}$.''',
    ]),
)

# ----------------------------------------------------------------------------- P4b
FIX[(4, 'b')] = dict(
    asking=r'''Dualize the $\alpha$-parametrized problem, this time keeping $\alpha_i\ge0$. Each constraint ($y_i(\cdot)\ge1-\xi_i$, $\xi_i\ge0$, $\alpha_j\ge0$) gets a multiplier, eliminate $\alpha,b,\xi$, and see what the dual looks like compared with the usual kernel SVM dual.''',
    example=r'''Same two points as in (a): $G=\begin{pmatrix}1&-1\\-1&1\end{pmatrix}$, $Q=\begin{pmatrix}1&1\\1&1\end{pmatrix}$. $\sum\beta_iy_i=0$ forces $\beta_1=\beta_2=\beta$ and $Q\beta=2\beta(1,1)\ge0$, so $(Q\beta)_+=Q\beta$. Dual: $2\beta-\tfrac12\cdot8\beta^2=2\beta-4\beta^2$, maximized at $\beta=\tfrac14$ (needs $C\ge\tfrac14$), value $\tfrac14$, and $\alpha=Q\beta=(\tfrac12,\tfrac12)$. Primal check: with $b=0$ the constraints are $\alpha_1+\alpha_2\ge1$ and the cheapest is $\alpha=(\tfrac12,\tfrac12)$ with cost $\tfrac12(\tfrac14+\tfrac14)=\tfrac14$. $\checkmark$ (duality gap $0$).''',
    steps=[
        dict(text=r'''Lagrangian, with $\beta_i\ge0$ for the margin constraints, $\mu_i\ge0$ for $\xi_i\ge0$ and $\delta_j\ge0$ for $\alpha_j\ge0$: $$\mathcal L=\tfrac12\|\alpha\|^2+C\sum_i\xi_i-\sum_i\beta_i\Big[y_i\Big(\sum_j\alpha_jy_jG_{ij}+b\Big)-1+\xi_i\Big]-\sum_i\mu_i\xi_i-\sum_j\delta_j\alpha_j.$$ Stationarity: $\partial_{\xi_i}$: $C-\beta_i-\mu_i=0$, so $0\le\beta_i\le C$. $\partial_b$: $\sum_i\beta_iy_i=0$. $\partial_{\alpha_j}$: $\alpha_j-\sum_i\beta_iy_iy_jG_{ij}-\delta_j=0$, i.e. $$\alpha=Q\beta+\delta,\qquad Q_{ij}=y_iy_jG_{ij}\ \ (Q\text{ symmetric}).$$''',
             why=r'''Each condition is "derivative of a convex function of that variable $=0$"; the $\xi$ and $b$ conditions are the same as for the plain SVM. The new one is the $\alpha$-condition, which is where the old dual went wrong.'''),
        dict(text=r'''Substitute. The $\xi$ terms cancel by the $\xi$-condition, the $b$ term vanishes, and the remaining terms are $\tfrac12\|\alpha\|^2-\sum_j\alpha_j(Q\beta)_j-\sum_j\delta_j\alpha_j+\sum_i\beta_i=\tfrac12\|\alpha\|^2-\langle\alpha,Q\beta+\delta\rangle+\sum\beta_i$. With $\alpha=Q\beta+\delta$ this is $$g(\beta,\delta)=\sum_i\beta_i-\tfrac12\|Q\beta+\delta\|^2.$$ So the dual is $\max\ \sum_i\beta_i-\tfrac12\|Q\beta+\delta\|^2$ over $0\le\beta\le C$, $\sum\beta_iy_i=0$, $\delta\ge0$.''',
             why=r'''Same bookkeeping as in P1(b): plug the stationary point back in, so the Lagrangian collapses to a function of the multipliers only.'''),
        dict(text=r'''Eliminate $\delta$. For fixed $\beta$ maximizing $g$ over $\delta\ge0$ means minimizing $\|Q\beta+\delta\|^2$; this is coordinatewise, $\delta_j=\max\{0,-(Q\beta)_j\}$, which gives $Q\beta+\delta=(Q\beta)_+$ (positive part, entrywise). Dual: $$\max_{\beta}\ \sum_i\beta_i-\tfrac12\big\|(Q\beta)_+\big\|^2\quad\text{s.t.}\quad0\le\beta_i\le C,\ \ \sum_i\beta_iy_i=0,$$ and the primal coefficients are $\alpha_j=\max\{(Q\beta)_j,0\}$. Strong duality holds (convex QP, linear constraints, feasible).''',
             why=r'''Compare: without $\alpha_j\ge0$, $\delta=0$ and the dual is $\sum\beta_i-\tfrac12\beta^\top Q^2\beta$, the plain SVM dual in feature space with Gram matrix $G^2$ (consistent with (a)). The sign constraint on $\alpha$ replaces $Q\beta$ by its positive part.'''),
        dict(text=r'''Why this is not the usual kernel dual $\sum\beta_i-\tfrac12\beta^\top Q\beta$: that dual belongs to the penalty $\tfrac12\|w\|^2=\tfrac12\alpha^\top Q\alpha$ and would put $Q$, not $Q^2$ or $(Q\beta)_+$, in the quadratic term. Here the penalty is $\tfrac12\|\alpha\|^2$. KKT linkage: $\delta_j\alpha_j=0$, so $\alpha_j>0$ only when $(Q\beta)_j>0$; $\beta_i>0$ marks the support vectors (margin constraints that are active), and $0<\beta_i<C$ gives $b$ from $y_i(\sum_j\alpha_jy_jG_{ij}+b)=1$.''',
             why=r'''I checked numerically on random small instances that the optimal value of this dual equals the optimal value of the primal, and that the plain kernel dual has a different value.'''),
    ],
    corner=r'''If $Q\beta\ge0$ at the optimum the constraint $\alpha\ge0$ is inactive and the answer coincides with the free-$\alpha$ dual $\sum\beta-\tfrac12\|Q\beta\|^2$. If some $(Q\beta)_j<0$ that coefficient is clamped to $\alpha_j=0$. The dual objective is no longer a plain quadratic form: it is a piecewise-quadratic concave function of $\beta$.''',
    final=r'''$\displaystyle\max_{\beta}\ \sum_i\beta_i-\tfrac12\|(Q\beta)_+\|^2$ s.t. $0\le\beta_i\le C$, $\sum_i\beta_iy_i=0$, $Q_{ij}=y_iy_j\langle x_i,x_j\rangle$, with $\alpha_j=\max\{(Q\beta)_j,0\}$. Equivalently $\max_{\beta,\delta\ge0}\sum\beta_i-\tfrac12\|Q\beta+\delta\|^2$; without $\alpha\ge0$ it is $\sum\beta_i-\tfrac12\|Q\beta\|^2$.''',
    further=r'''Contrast with (c): with $\|\alpha\|_1$ the quadratic term disappears altogether.''',
    hint=dict(
        notation=r'''Multipliers: $\beta_i\ge0$ (margin), $\mu_i\ge0$ ($\xi\ge0$), $\delta_j\ge0$ ($\alpha\ge0$). $Q_{ij}=y_iy_jG_{ij}$, $G=XX^\top$. $(\cdot)_+$ = entrywise positive part. $\alpha=Q\beta+\delta$.''',
        watch=r'''Do not copy the standard SVM dual: the penalty is on $\alpha$, not on $w$. The sign constraint on $\alpha$ produces a multiplier $\delta$ and the positive part $(Q\beta)_+$.''',
        in_words=r'''The box $0\le\beta\le C$ and the balance $\sum\beta_iy_i=0$ come from the slack and bias exactly as in the usual SVM. The new feature is the middle step: the stationarity in $\alpha$ links $\alpha$ to $Q\beta$ up to the multiplier of the sign constraint.''',
    ),
    hw=dict(steps=[
        r'''$\mathcal L=\tfrac12\|\alpha\|^2+C\sum\xi_i-\sum\beta_i[y_i(\sum_j\alpha_jy_jG_{ij}+b)-1+\xi_i]-\sum\mu_i\xi_i-\sum\delta_j\alpha_j$, multipliers $\ge0$.''',
        r'''Stationarity: $\xi_i$: $C-\beta_i-\mu_i=0\Rightarrow0\le\beta_i\le C$; $b$: $\sum\beta_iy_i=0$; $\alpha_j$: $\alpha_j=(Q\beta)_j+\delta_j$, $Q_{ij}=y_iy_jG_{ij}$.''',
        r'''Substitute: $\xi$, $b$ terms vanish; $\tfrac12\|\alpha\|^2-\langle\alpha,Q\beta+\delta\rangle+\sum\beta=\sum\beta-\tfrac12\|Q\beta+\delta\|^2$.''',
        r'''Maximize over $\delta\ge0$: $\delta_j=\max\{0,-(Q\beta)_j\}$, so $Q\beta+\delta=(Q\beta)_+$.''',
        r'''Dual: $\max_\beta\sum_i\beta_i-\tfrac12\|(Q\beta)_+\|^2$ s.t. $0\le\beta_i\le C$, $\sum\beta_iy_i=0$; $\alpha_j=\max\{(Q\beta)_j,0\}$. (Free $\alpha$: $\delta=0$, quadratic term $\tfrac12\beta^\top Q^2\beta$.)''',
    ]),
)

# ----------------------------------------------------------------------------- P4c
FIX[(4, 'c')] = dict(
    asking=r'''Replace the penalty $\tfrac12\|\alpha\|_2^2$ by $\|\alpha\|_1$ and keep $\alpha\ge0$. Because $\alpha\ge0$, $\|\alpha\|_1=\sum_j\alpha_j$ is *linear*, so the primal is a linear program. Dualize it the same way as in (b) and compare which constraints the dual has.'''.replace('*linear*', 'linear'),
    example=r'''Same two points ($Q=\begin{pmatrix}1&1\\1&1\end{pmatrix}$). The constraints $\beta_1=\beta_2=\beta$ and $(Q\beta)_j=2\beta\le1$ give $\beta\le\tfrac12$; the LP $\max2\beta$ s.t. $\beta\le\min\{C,\tfrac12\}$ gives value $1$ for $C\ge\tfrac12$. Primal: $\min\alpha_1+\alpha_2$ s.t. $\alpha_1+\alpha_2\ge1$ has value $1$ and any split of $\alpha$ is optimal, so both constraints $(Q\beta)_j\le1$ are tight, as complementary slackness allows.''',
    steps=[
        dict(text=r'''Primal: $$\min_{\alpha,b,\xi}\ \sum_j\alpha_j+C\sum_i\xi_i\quad\text{s.t.}\quad y_i\Big(\sum_j\alpha_jy_jG_{ij}+b\Big)\ge1-\xi_i,\ \xi_i\ge0,\ \alpha_j\ge0.$$ ($\|\alpha\|_1=\sum_j\alpha_j$ on $\alpha\ge0$.)''',
             why=r'''Keeping $\alpha\ge0$ is what makes $\|\alpha\|_1$ differentiable (linear) on the feasible set.'''),
        dict(text=r'''Lagrangian with the same multipliers as in (b): $$\mathcal L=\sum_j\alpha_j+C\sum_i\xi_i-\sum_i\beta_i\Big[y_i\Big(\sum_j\alpha_jy_jG_{ij}+b\Big)-1+\xi_i\Big]-\sum_i\mu_i\xi_i-\sum_j\delta_j\alpha_j.$$ Stationarity in $\xi_i$ and $b$ is unchanged: $0\le\beta_i\le C$, $\sum_i\beta_iy_i=0$. In $\alpha_j$: $1-\sum_i\beta_iy_iy_jG_{ij}-\delta_j=0$, i.e. $(Q\beta)_j=1-\delta_j\le1$.''',
             why=r'''Now $\mathcal L$ is linear in $\alpha$, so the only way the infimum over $\alpha$ is not $-\infty$ is that the coefficient of every $\alpha_j$ vanishes; that is the stationarity condition, and it becomes a constraint on the multipliers.'''),
        dict(text=r'''Substitute: all $\alpha$, $\xi$ and $b$ terms cancel, leaving $\sum_i\beta_i$. Dual (a linear program): $$\max_\beta\ \sum_i\beta_i\quad\text{s.t.}\quad0\le\beta_i\le C,\quad\sum_i\beta_iy_i=0,\quad\sum_i\beta_iy_iy_jG_{ij}\le1\ \ \text{for every }j=1,\dots,m.$$''',
             why=r'''Strong duality holds for feasible LPs. I checked this numerically against a direct LP solution of the primal on random instances.'''),
        dict(text=r'''Differences from the $\ell_2$ dual in (b): (i) the objective is linear, with no quadratic term; (ii) there are $m$ extra linear inequalities $(Q\beta)_j\le1$, one for each coefficient $\alpha_j$ (in (b) the only constraints are the box and the balance, plus the positive part inside the objective); (iii) by complementary slackness $\delta_j\alpha_j=0$ with $\delta_j=1-(Q\beta)_j$, so $\alpha_j>0$ only where $(Q\beta)_j=1$ is tight — typically few $j$, hence sparse $\alpha$. If $\alpha$ were free in sign, the constraint would be two-sided $|(Q\beta)_j|\le1$ (the dual-norm constraint $\|Q\beta\|_\infty\le1$ of the $\ell_1$ norm); with $\alpha\ge0$ it is one-sided.''',
             why=r'''A one-sided inequality is what a sign-constrained variable produces; a free variable produces an equality in the Lagrangian dual of a linear term and, through $\|\cdot\|_1$, the symmetric box. On random instances the one-sided dual matched the primal LP on all of them, while the two-sided one did not.'''),
    ],
    corner=r'''The dual is a linear program, so one can use an LP solver instead of SMO. Sparsity: $\ell_1$ makes coefficients exactly zero for non-tight $j$; in the $\ell_2$ case $\alpha=(Q\beta)_+$ is generally dense. If the primal were not restricted to $\alpha\ge0$ one would split $\alpha=\alpha^+-\alpha^-$ and get the two-sided constraint.''',
    final=r'''With $\alpha\ge0$, $\|\alpha\|_1=\sum\alpha_j$ and the dual is the LP $\max\sum_i\beta_i$ s.t. $0\le\beta_i\le C$, $\sum\beta_iy_i=0$, $\sum_i\beta_iy_iy_j\langle x_i,x_j\rangle\le1$ for all $j$. Versus the $\ell_2$ case: linear (not quadratic) objective, plus one extra inequality per coefficient ($(Q\beta)_j\le1$); tight constraints $\Leftrightarrow\alpha_j>0$ (sparsity). (Free $\alpha$ would give $|(Q\beta)_j|\le1$.)''',
    further=r'''LP duality here is the same mechanism as in the LASSO / basis-pursuit duals ($\ell_1$ primal $\leftrightarrow$ $\ell_\infty$ dual constraint).''',
    hint=dict(
        notation=r'''$Q_{ij}=y_iy_jG_{ij}$, $(Q\beta)_j=\sum_i\beta_iy_iy_jG_{ij}$. $\|\alpha\|_1=\sum_j\alpha_j$ when $\alpha\ge0$. Multipliers $\beta,\mu,\delta\ge0$ as in (b).''',
        watch=r'''With $\alpha\ge0$ the dual constraint is one-sided $(Q\beta)_j\le1$; the two-sided $|(Q\beta)_j|\le1$ belongs to free-sign $\alpha$. Do not write a quadratic term in the dual.''',
        in_words=r'''A linear penalty on $\alpha$ cannot be balanced by the quadratic term in $\alpha$ anymore: the only way the Lagrangian has a finite minimum in $\alpha$ is that its slope in each $\alpha_j$ is non-negative, which becomes one constraint per coefficient on the multipliers.''',
    ),
    hw=dict(steps=[
        r'''Primal: $\min\sum_j\alpha_j+C\sum\xi_i$ s.t. $y_i(\sum_j\alpha_jy_jG_{ij}+b)\ge1-\xi_i$, $\xi\ge0$, $\alpha\ge0$ ($\|\alpha\|_1=\sum\alpha_j$ for $\alpha\ge0$).''',
        r'''$\mathcal L=\sum\alpha_j+C\sum\xi_i-\sum\beta_i[\cdots]-\sum\mu_i\xi_i-\sum\delta_j\alpha_j$. Stationarity: $\xi_i$: $0\le\beta_i\le C$; $b$: $\sum\beta_iy_i=0$; $\alpha_j$: $1-(Q\beta)_j-\delta_j=0\Rightarrow(Q\beta)_j\le1$.''',
        r'''All $\alpha,\xi,b$ terms cancel; dual: $\max\sum_i\beta_i$ s.t. $0\le\beta_i\le C$, $\sum_i\beta_iy_i=0$, $\sum_i\beta_iy_iy_jG_{ij}\le1$ $\forall j$ (LP).''',
        r'''Versus $\ell_2$: linear objective (no $\beta^\top Q\beta$ term), $m$ extra inequalities $(Q\beta)_j\le1$; $\delta_j\alpha_j=0\Rightarrow\alpha_j>0$ only if $(Q\beta)_j=1$ (sparse). Free-sign $\alpha$ would give $|(Q\beta)_j|\le1$.''',
    ]),
)
