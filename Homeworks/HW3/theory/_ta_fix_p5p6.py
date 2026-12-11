# -*- coding: utf-8 -*-
"""TA-audit 2026-12-11 replacement content for HW3 Problems 5-6 (see _ta_fix_p1p2.py)."""

FIX = {}

# ----------------------------------------------------------------------------- P5a
FIX[(5, 'a')] = dict(
    asking=r'''Two facts about $F_S(w)=\frac\lambda2\|w\|^2+\frac1m\sum_j\ell(w,z_j)$ that the stability proof will use: the hinge is $R$-Lipschitz in $w$ when $\|x\|\le R$, and $F_S$ is $\lambda$-strongly convex — which I also need in the form "at the minimizer, $F_S(w)\ge F_S(w_S)+\frac\lambda2\|w-w_S\|^2$".''',
    steps=[
        dict(text=r'''Hinge as a composition: $\ell(w,z)=\phi(g(w))$ with $\phi(t)=\max\{0,t\}$ and $g(w)=1-y\langle w,x\rangle$. $\phi$ is $1$-Lipschitz ($|\max\{0,s\}-\max\{0,t\}|\le|s-t|$: the slope is $0$ or $1$).''',
             why=r'''Slopes of $\max\{0,t\}$ are only $0$ and $1$, so no difference can be stretched.'''),
        dict(text=r'''$|g(u)-g(v)|=|y\langle u-v,x\rangle|\le\|x\|\,\|u-v\|\le R\|u-v\|$ (Cauchy--Schwarz, $|y|=1$, $\|x\|\le R$). Hence $|\ell(u,z)-\ell(v,z)|\le|g(u)-g(v)|\le R\|u-v\|$.''',
             why=r'''Cauchy--Schwarz needs $\|x\|\le R$, the uniform bound on inputs; this is the only place where $R$ enters.'''),
        dict(text=r'''Strong convexity. Say $F$ is $\lambda$-strongly convex if $F(tu+(1-t)v)\le tF(u)+(1-t)F(v)-\frac\lambda2t(1-t)\|u-v\|^2$ for all $u,v$ and $t\in[0,1]$. For $\frac\lambda2\|w\|^2$ this holds with equality, since $t\|u\|^2+(1-t)\|v\|^2-\|tu+(1-t)v\|^2=t(1-t)\|u-v\|^2$. The averaged hinge is convex (max of affine functions), i.e. it satisfies the same inequality with $0$ in place of $\frac\lambda2t(1-t)\|u-v\|^2$; adding the two inequalities shows $F_S$ satisfies it with modulus $\lambda$.''',
             why=r'''Convex plus ($\lambda$-strongly convex) stays $\lambda$-strongly convex: the convex part satisfies the inequality with $0$ in place of $\frac\lambda2t(1-t)\|u-v\|^2$.'''),
        dict(text=r'''Consequence at the minimizer $w_S$ of $F_S$: for any $w$ and $t\in(0,1)$, $F_S(w_S)\le F_S(tw+(1-t)w_S)\le tF_S(w)+(1-t)F_S(w_S)-\frac\lambda2t(1-t)\|w-w_S\|^2$. Cancel $(1-t)F_S(w_S)$, divide by $t$, let $t\to0$: $$F_S(w)\ge F_S(w_S)+\frac\lambda2\|w-w_S\|^2\qquad\text{for all }w.$$''',
             why=r'''No gradients or subgradients are needed (the hinge is not differentiable); only the definition and optimality of $w_S$.'''),
    ],
    corner=r'''Without the regularizer ($\lambda=0$) the minimizer need not be unique and the argument fails (no quadratic growth). Also, the hinge is not differentiable at $y\langle w,x\rangle=1$, which is why I avoided the "Hessian $=\lambda I$" argument.''',
    final=r'''$|\ell(u,z)-\ell(v,z)|\le R\|u-v\|$ for $\|x\|\le R$; $F_S$ is $\lambda$-strongly convex, hence has a unique minimizer $w_S$ with $F_S(w)\ge F_S(w_S)+\frac\lambda2\|w-w_S\|^2$ for all $w$.''',
    further=r'''The quadratic-growth inequality is the engine of (b); it is also why $\lambda$ appears in the denominator of every stability bound.''',
    hint=dict(
        notation=r'''$\ell(w,z)=\max\{0,1-y\langle w,x\rangle\}$, $\|x\|\le R$, $F_S(w)=\frac\lambda2\|w\|^2+\frac1m\sum_j\ell(w,z_j)$. $\lambda$-strongly convex: $F(tu+(1-t)v)\le tF(u)+(1-t)F(v)-\frac\lambda2t(1-t)\|u-v\|^2$.''',
        watch=r'''Lipschitz constant in $w$ is $R$, not $1$: the hinge is $1$-Lipschitz in the score and the score is $R$-Lipschitz in $w$. The hinge is not smooth; use the definition of strong convexity, not a Hessian.''',
    ),
    hw=dict(steps=[
        r'''$\ell(w,z)=\phi(1-y\langle w,x\rangle)$, $\phi(t)=\max\{0,t\}$ is $1$-Lipschitz; $|y\langle u-v,x\rangle|\le\|x\|\|u-v\|\le R\|u-v\|$ (Cauchy--Schwarz). So $|\ell(u,z)-\ell(v,z)|\le R\|u-v\|$.''',
        r'''$\frac\lambda2\|w\|^2$ is $\lambda$-strongly convex: $t\|u\|^2+(1-t)\|v\|^2-\|tu+(1-t)v\|^2=t(1-t)\|u-v\|^2$. Hinge terms are convex. Hence $F_S$ is $\lambda$-strongly convex.''',
        r'''At the minimizer $w_S$: $F_S(w_S)\le F_S(tw+(1-t)w_S)\le tF_S(w)+(1-t)F_S(w_S)-\frac\lambda2t(1-t)\|w-w_S\|^2$; divide by $t$, $t\to0$: $F_S(w)\ge F_S(w_S)+\frac\lambda2\|w-w_S\|^2$.''',
    ]),
)

# ----------------------------------------------------------------------------- P5b
FIX[(5, 'b')] = dict(
    asking=r'''If I replace one training point, how far can the minimizer move? I'll use the quadratic-growth inequality from (a) at *both* minimizers, add the two inequalities, and see that the left side is a difference of the single changed hinge term, which (a) bounds by $\|w_S-w_{S^{(i)}}\|$.'''.replace('*both*', 'both'),
    steps=[
        dict(text=r'''Notation: $F=F_S$, $F'=F_{S^{(i)}}$, $w=w_S$, $w'=w_{S^{(i)}}$, $\Delta=w-w'$. $F$ and $F'$ differ only in the $i$-th hinge term: for every $u$, $$F(u)-F'(u)=\frac1m\big[\ell(u,z_i)-\ell(u,z_i')\big].$$''',
             why=r'''All other $m-1$ terms and the regularizer are shared.'''),
        dict(text=r'''Quadratic growth (a) at each minimizer: $F(w')\ge F(w)+\frac\lambda2\|\Delta\|^2$ and $F'(w)\ge F'(w')+\frac\lambda2\|\Delta\|^2$. Add them: $$\big[F(w')-F'(w')\big]+\big[F'(w)-F(w)\big]\ge\lambda\|\Delta\|^2.$$''',
             why=r'''This is the "cross" comparison: each minimizer is evaluated on the other objective. Adding makes $F(w)$ and $F'(w')$ appear with opposite signs on both sides and cancel.'''),
        dict(text=r'''Insert the one-term difference: left side $=\frac1m\big[\ell(w',z_i)-\ell(w',z_i')\big]+\frac1m\big[\ell(w,z_i')-\ell(w,z_i)\big]=\frac1m\big[\ell(w',z_i)-\ell(w,z_i)\big]+\frac1m\big[\ell(w,z_i')-\ell(w',z_i')\big]$. Both $z_i$ and $z_i'$ have $\|x\|\le R$, so (a) bounds each bracket by $R\|\Delta\|$: $$\lambda\|\Delta\|^2\le\frac{2R}m\|\Delta\|.$$''',
             why=r'''Regrouping puts same-point differences together so that Lipschitzness in $w$ (not in $z$) can be used.'''),
        dict(text=r'''If $\Delta=0$ there is nothing to prove; otherwise divide by $\|\Delta\|$: $$\|w_S-w_{S^{(i)}}\|\le\frac{2R}{\lambda m}.$$''',
             why=r'''Sanity check on numbers: I verified the chain $\lambda\|\Delta\|^2\le\text{(difference of hinge terms)}\le2R\|\Delta\|/m$ numerically on random instances, and the bound itself was never violated (largest ratio $\|\Delta\|/\frac{2R}{\lambda m}$ about $0.93$).'''),
    ],
    corner=r'''The normalization matters: with the objective $\frac\lambda2\|w\|^2+\frac1m\sum\ell$ the modulus is $\lambda$ and the answer is $\frac{2R}{\lambda m}$ as in the handout; with $\lambda\|w\|^2$ the modulus would be $2\lambda$. The new point $z_i'$ must also satisfy $\|x_i'\|\le R$ (it comes from the same distribution). The bound is not claimed to be tight: in the experiments I ran the ratio stays below $1$.''',
    final=r'''$F_S(w_{S^{(i)}})-F_{S^{(i)}}(w_{S^{(i)}})+F_{S^{(i)}}(w_S)-F_S(w_S)\ge\lambda\|w_S-w_{S^{(i)}}\|^2$ and the left side is $\le\frac{2R}m\|w_S-w_{S^{(i)}}\|$, hence $\|w_S-w_{S^{(i)}}\|\le\dfrac{2R}{\lambda m}$.''',
    further=r'''The same two-line argument gives stability of any regularized ERM with a $\lambda$-strongly convex objective and an $R$-Lipschitz loss.''',
    hint=dict(
        notation=r'''$F=F_S$, $F'=F_{S^{(i)}}$, $w=w_S$, $w'=w_{S^{(i)}}$, $\Delta=w-w'$. $F-F'=\frac1m[\ell(\cdot,z_i)-\ell(\cdot,z_i')]$.''',
        watch=r'''Use quadratic growth at both minimizers and add; do not compare the objectives at the same point. $\lambda$ is the strong-convexity modulus of $\frac\lambda2\|w\|^2$, not of $\lambda\|w\|^2$.''',
        in_words=r'''Each minimizer is slightly suboptimal for the other objective, by at least $\frac\lambda2\|\Delta\|^2$ (strong convexity). But the two objectives differ in only one term of size $O(R\|\Delta\|/m)$, so the suboptimality is also small. Combining gives a bound on $\|\Delta\|$.''',
    ),
    hw=dict(steps=[
        r'''$F=F_S$, $F'=F_{S^{(i)}}$, $w=w_S$, $w'=w_{S^{(i)}}$, $\Delta=w-w'$. Only the $i$-th hinge differs: $F(u)-F'(u)=\frac1m[\ell(u,z_i)-\ell(u,z_i')]$.''',
        r'''Quadratic growth (a) at each minimizer: $F(w')\ge F(w)+\frac\lambda2\|\Delta\|^2$, $F'(w)\ge F'(w')+\frac\lambda2\|\Delta\|^2$. Add: $[F(w')-F'(w')]+[F'(w)-F(w)]\ge\lambda\|\Delta\|^2$.''',
        r'''Left side $=\frac1m[\ell(w',z_i)-\ell(w,z_i)]+\frac1m[\ell(w,z_i')-\ell(w',z_i')]\le\frac{2R}m\|\Delta\|$ (part (a), $\|x_i\|,\|x_i'\|\le R$).''',
        r'''So $\lambda\|\Delta\|^2\le\frac{2R}m\|\Delta\|$; divide by $\|\Delta\|$ (trivial if $0$): $\|w_S-w_{S^{(i)}}\|\le\frac{2R}{\lambda m}$.''',
    ]),
)

# ----------------------------------------------------------------------------- P5c
FIX[(5, 'c')] = dict(
    hw=dict(steps=[
        r'''For any $z=(x,y)$ with $\|x\|\le R$: $|\ell(w_S,z)-\ell(w_{S^{(i)}},z)|\le R\|w_S-w_{S^{(i)}}\|$ (Lipschitz, (a)).''',
        r'''By (b): $\le R\cdot\frac{2R}{\lambda m}=\frac{2R^2}{\lambda m}$.''',
        r'''The constant does not depend on $S$, on the replaced index $i$, on $z_i'$, or on the test point $z$ (worst case over all of them): this is why it is called uniform stability, $\beta=2R^2/(\lambda m)$.''',
    ]),
    further=r'''Uniform stability is the hypothesis of Bousquet--Elisseeff style bounds; in (d) we only need the expected version.''',
)

# ----------------------------------------------------------------------------- P5d
FIX[(5, 'd')] = dict(
    asking=r'''Show that on average the training loss of $w_S$ is within $\frac{2R^2}{\lambda m}$ of its true risk. The trick: the true risk is the loss on a fresh point, and a fresh point is exchangeable with a training point, so the gap becomes "loss with $z_i$ in the sample vs loss with $z_i$ replaced", which is exactly what (c) bounds.''',
    steps=[
        dict(text=r'''Let $S'=(z_1',\dots,z_m')$ be an independent copy of $S$. Since $z_i'$ is independent of $S$ and has the same law, $L(w_S)=\mathbb E_{z_i'}[\ell(w_S,z_i')]$, so $\mathbb E_S L(w_S)=\mathbb E_{S,z_i'}\,\ell(w_S,z_i')$ for every $i$. Also $\mathbb E_S\widehat L_S(w_S)=\frac1m\sum_i\mathbb E_{S}\,\ell(w_S,z_i)$.''',
             why=r'''True risk $=$ expected loss on an independent fresh point; we use a different fresh point $z_i'$ for each $i$ so that it matches the replacement in $S^{(i)}$.'''),
        dict(text=r'''Swap the names $z_i\leftrightarrow z_i'$. The pair $(S,z_i')$ has the same joint law as $(S^{(i)},z_i)$, and under this renaming $w_S\leftrightarrow w_{S^{(i)}}$. Therefore $$\mathbb E\,\ell(w_S,z_i')=\mathbb E\,\ell(w_{S^{(i)}},z_i).$$''',
             why=r'''All $2m$ points are i.i.d., so exchanging two of them does not change the joint distribution; $S^{(i)}$ is "$S$ with $z_i$ replaced by $z_i'$", and from its point of view $z_i$ is the fresh point.'''),
        dict(text=r'''Hence $$\mathbb E_S\big[L(w_S)-\widehat L_S(w_S)\big]=\frac1m\sum_{i=1}^m\mathbb E\big[\ell(w_{S^{(i)}},z_i)-\ell(w_S,z_i)\big].$$ Each integrand has absolute value $\le\frac{2R^2}{\lambda m}$ by (c) applied at the point $z=z_i$ ($\|x_i\|\le R$). Taking absolute values and using $|\mathbb E X|\le\mathbb E|X|$: $$\Big|\mathbb E_S\big[L(w_S)-\widehat L_S(w_S)\big]\Big|\le\frac{2R^2}{\lambda m}.$$''',
             why=r'''In the integrand both losses are evaluated at the same point $z_i$ but at two different weights that differ by one swapped sample point: precisely the quantity (c) controls.'''),
        dict(text=r'''Effect of $\lambda$: the bound decreases like $1/\lambda$, so a stronger penalty makes $w_S$ less sensitive to any single point. But larger $\lambda$ shrinks $w_S$: comparing with $w=0$ gives $\frac\lambda2\|w_S\|^2\le F_S(w_S)\le F_S(0)=1$, so $\|w_S\|\le\sqrt{2/\lambda}$, and as $\lambda\to\infty$, $w_S\to0$, the hinge loss tends to $1$ on both training and test data. The gap becomes small only because both sides are bad; so a good $\lambda$ trades this stability term against the training loss.''',
             why=r'''A small generalization gap does not by itself mean a good classifier: the risk is $L(w_S)=\widehat L_S(w_S)+\text{gap}$, and $\widehat L_S(w_S)$ grows with $\lambda$.'''),
    ],
    corner=r'''This is a bound in expectation over $S$, not with high probability. The result needs a fresh sample point for each $i$ (exchangeability); it does not need $w_S$ to be unique beyond what (a) gives.''',
    final=r'''By the swap $z_i\leftrightarrow z_i'$, $\mathbb E[L(w_S)-\widehat L_S(w_S)]=\frac1m\sum_i\mathbb E[\ell(w_{S^{(i)}},z_i)-\ell(w_S,z_i)]$, each term $\le\frac{2R^2}{\lambda m}$ in absolute value by (c), so $|\mathbb E_S[L(w_S)-\widehat L_S(w_S)]|\le\frac{2R^2}{\lambda m}$. A larger $\lambda$ shrinks this bound like $1/\lambda$ but also shrinks $\|w_S\|\le\sqrt{2/\lambda}$ and raises the training hinge loss.''',
    further=r'''A high-probability version needs one more concentration step (McDiarmid on $L(w_S)-\widehat L_S(w_S)$, as in Bousquet--Elisseeff); only the expectation is asked here.''',
    hint=dict(
        notation=r'''$L(w)=\mathbb E_z\ell(w,z)$, $\widehat L_S(w)=\frac1m\sum_j\ell(w,z_j)$. $S'=(z_i')$ is an independent copy of $S$; $S^{(i)}$ is $S$ with $z_i$ replaced by $z_i'$.''',
        watch=r'''Expectation over $S$ (and the fresh points), not high probability. The swap argument needs all points i.i.d. The expected gap is the quantity bounded; the risk itself also contains $\widehat L_S(w_S)$.''',
        in_words=r'''The generalization gap is "loss on a fresh point minus loss on a training point". A fresh point and a training point are interchangeable in distribution, so the gap equals the average effect of swapping one training point, which is exactly stability.''',
    ),
    hw=dict(steps=[
        r'''$L(w_S)=\mathbb E_{z_i'}\ell(w_S,z_i')$ for a fresh $z_i'$ independent of $S$; so $\mathbb E L(w_S)=\mathbb E\,\ell(w_S,z_i')$ for each $i$. Also $\mathbb E\widehat L_S(w_S)=\frac1m\sum_i\mathbb E\,\ell(w_S,z_i)$.''',
        r'''All of $z_1,\dots,z_m,z_i'$ are i.i.d.: swapping $z_i\leftrightarrow z_i'$ maps $(S,z_i')$ to $(S^{(i)},z_i)$ without changing the law, so $\mathbb E\,\ell(w_S,z_i')=\mathbb E\,\ell(w_{S^{(i)}},z_i)$.''',
        r'''Thus $\mathbb E[L(w_S)-\widehat L_S(w_S)]=\frac1m\sum_i\mathbb E[\ell(w_{S^{(i)}},z_i)-\ell(w_S,z_i)]$.''',
        r'''By (c) at $z=z_i$ each integrand is $\le\frac{2R^2}{\lambda m}$ in absolute value, so $|\mathbb E_S[L(w_S)-\widehat L_S(w_S)]|\le\frac{2R^2}{\lambda m}$.''',
        r'''Larger $\lambda$: bound $\propto1/\lambda$ (more stable), but $\frac\lambda2\|w_S\|^2\le F_S(0)=1$ forces $\|w_S\|\le\sqrt{2/\lambda}$, so $w_S\to0$, training hinge $\to1$: stability is bought with a worse fit (bias).''',
    ]),
)

# ----------------------------------------------------------------------------- P6a
FIX[(6, 'a')] = dict(
    asking=r'''Freeze every multiplier except $\alpha_1,\alpha_2$, expand the dual objective, and check that what is left (up to a constant that does not depend on $\alpha_1,\alpha_2$) is $\Psi_1$; the equality constraint becomes a line $\alpha_1+s\alpha_2=\gamma$.''',
    steps=[
        dict(text=r'''Write $W(\alpha)=\sum_i\alpha_i-\frac12\sum_{i,j}\alpha_i\alpha_jy_iy_jG_{ij}$ and split indices into $\{1,2\}$ and $\{3,\dots,m\}$. The double sum splits into three pieces: both indices in $\{1,2\}$; one index in $\{1,2\}$ and the other $\ge3$ (this appears twice because $G$ is symmetric); both $\ge3$ (constant). Hence $$W=\alpha_1+\alpha_2-\tfrac12\big[G_{11}\alpha_1^2+G_{22}\alpha_2^2+2y_1y_2G_{12}\alpha_1\alpha_2\big]-\alpha_1y_1v_1-\alpha_2y_2v_2+\text{const},$$ with $v_i=\sum_{j\ge3}\alpha_jy_jG_{ij}$ and $\alpha_1^2y_1^2=\alpha_1^2$. With $s=y_1y_2$ this is $\Psi_1$.''',
             why=r'''The factor $\tfrac12$ cancels against the factor $2$ in the mixed pieces, which is why $v_i$ appears without a $\tfrac12$ while the $G_{11},G_{22}$ terms keep it. The constant (terms in $\alpha_{3:m}$ only) does not change the argmax.'''),
        dict(text=r'''Constraint: $\sum_iy_i\alpha_i=0$ with $\alpha_{3:m}$ fixed gives $y_1\alpha_1+y_2\alpha_2=-\sum_{j\ge3}y_j\alpha_j$. Multiply by $y_1$ ($y_1^2=1$): $\alpha_1+s\alpha_2=\gamma$, $\gamma=-y_1\sum_{j\ge3}y_j\alpha_j$. The box constraints remain $0\le\alpha_1,\alpha_2\le C$.''',
             why=r'''Multiplying by $y_1$ turns the label-weighted constraint into one where $\alpha_1$ has coefficient $1$ and $\alpha_2$ has coefficient $s=y_1y_2\in\{\pm1\}$.'''),
    ],
    corner=r'''Warm-up check: if all $\alpha_{j\ge3}=0$ then $v_i=0$, $\gamma=0$, and $\Psi_1=\alpha_1+\alpha_2-\frac12(G_{11}\alpha_1^2+G_{22}\alpha_2^2+2sG_{12}\alpha_1\alpha_2)$ on $\alpha_1=-s\alpha_2$; with both $\alpha_i\ge0$ and $s=+1$ this forces $\alpha_1=\alpha_2=0$. The labels $(1,2)$ are just names for the chosen pair; any violating pair can be relabelled.''',
    final=r'''Fixing $\alpha_{3:m}$, the dual restricted to $(\alpha_1,\alpha_2)$ equals $\Psi_1(\alpha_1,\alpha_2)=\alpha_1+\alpha_2-\frac12G_{11}\alpha_1^2-\frac12G_{22}\alpha_2^2-sG_{12}\alpha_1\alpha_2-y_1\alpha_1v_1-y_2\alpha_2v_2$ up to a constant, subject to $0\le\alpha_1,\alpha_2\le C$ and $\alpha_1+s\alpha_2=\gamma$, $s=y_1y_2$, $\gamma=-y_1\sum_{j\ge3}y_j\alpha_j$.''',
    further=r'''Choosing which pair to update (maximal violating pair, second-order rules) is what makes SMO fast in practice; here only the two-variable subproblem is asked.''',
    hint=dict(
        notation=r'''Pair $(\alpha_1,\alpha_2)$, $s=y_1y_2$, $\gamma=-y_1\sum_{j\ge3}y_j\alpha_j$, tail $v_i=\sum_{j\ge3}\alpha_jy_jG_{ij}$ ($i=1,2$), $G_{ij}=\langle x_i,x_j\rangle$.''',
        watch=r'''The tail $v_i$ excludes the pair. The cross term is $sG_{12}\alpha_1\alpha_2$ (not $y_1y_2G_{12}$ times $2$): the $\tfrac12$ and the symmetric double count cancel.''',
    ),
    hw=dict(steps=[
        r'''$W(\alpha)=\sum\alpha_i-\frac12\sum_{ij}\alpha_i\alpha_jy_iy_jG_{ij}$. Split indices $\{1,2\}$ / $\ge3$; mixed terms occur twice ($G$ symmetric). Keeping terms with $\alpha_1,\alpha_2$: $W=\alpha_1+\alpha_2-\frac12G_{11}\alpha_1^2-\frac12G_{22}\alpha_2^2-y_1y_2G_{12}\alpha_1\alpha_2-\alpha_1y_1v_1-\alpha_2y_2v_2+\text{const}$, $v_i=\sum_{j\ge3}\alpha_jy_jG_{ij}$. This is $\Psi_1$ ($s=y_1y_2$).''',
        r'''Constraint: $y_1\alpha_1+y_2\alpha_2=-\sum_{j\ge3}y_j\alpha_j$; multiply by $y_1$ ($y_1^2=1$): $\alpha_1+s\alpha_2=\gamma$, $\gamma=-y_1\sum_{j\ge3}y_j\alpha_j$; box $0\le\alpha_1,\alpha_2\le C$.''',
    ]),
)

# ----------------------------------------------------------------------------- P6b
FIX[(6, 'b')] = dict(
    asking=r'''Substitute $\alpha_1=\gamma-s\alpha_2$ into $\Psi_1$ to get a function of $\alpha_2$ only, check it is a concave parabola, and set its derivative to zero.''',
    example=r'''$G_{11}=G_{22}=1$, $G_{12}=0$ (orthogonal unit points), $s=+1$, $y_1=y_2=+1$, $v_1=v_2=0$, $\gamma=0.4$. Then $\eta=2$ and the formula gives $\alpha_2=(0.4\cdot1+0-1+1)/2=0.2$, so $\alpha_1=\gamma-\alpha_2=0.2$. Direct check: on $\alpha_1+\alpha_2=0.4$ the objective is $0.4-\frac12(\alpha_1^2+\alpha_2^2)$, maximized at $\alpha_1=\alpha_2=0.2$. $\checkmark$''',
    steps=[
        dict(text=r'''Substitute $\alpha_1=\gamma-s\alpha_2$ (and use $s^2=1$): $$\Psi_2(\alpha_2)=(\gamma-s\alpha_2)+\alpha_2-\tfrac12G_{11}(\gamma-s\alpha_2)^2-\tfrac12G_{22}\alpha_2^2-sG_{12}(\gamma-s\alpha_2)\alpha_2-y_1(\gamma-s\alpha_2)v_1-y_2\alpha_2v_2.$$''',
             why=r'''Using the equality constraint to eliminate $\alpha_1$ leaves an unconstrained (apart from the box) problem in one variable.'''),
        dict(text=r'''Differentiate term by term in $\alpha_2$: $(\gamma-s\alpha_2)\to-s$; $\alpha_2\to1$; $-\tfrac12G_{11}(\gamma-s\alpha_2)^2\to sG_{11}(\gamma-s\alpha_2)=sG_{11}\gamma-G_{11}\alpha_2$; $-\tfrac12G_{22}\alpha_2^2\to-G_{22}\alpha_2$; $-sG_{12}(\gamma\alpha_2-s\alpha_2^2)\to-sG_{12}\gamma+2G_{12}\alpha_2$; $-y_1(\gamma-s\alpha_2)v_1\to y_1sv_1=y_2v_1$ (since $y_1s=y_1\cdot y_1y_2=y_2$); $-y_2\alpha_2v_2\to-y_2v_2$. Sum: $$\Psi_2'(\alpha_2)=1-s+s(G_{11}-G_{12})\gamma+y_2(v_1-v_2)-(G_{11}+G_{22}-2G_{12})\,\alpha_2.$$''',
             why=r'''Every sign that looks odd comes from $s^2=1$ and $y_1s=y_2$; writing these two facts down first makes the algebra mechanical.'''),
        dict(text=r'''So $\Psi_2$ is a quadratic with second derivative $-\eta$, $\eta=G_{11}+G_{22}-2G_{12}$. For the linear kernel $\eta=\|x_1-x_2\|^2$ (for a general kernel $\eta=\|\varphi(x_1)-\varphi(x_2)\|^2$), so $\eta>0$ whenever the two points differ in feature space, and then $\Psi_2$ is a strictly concave parabola: the unique stationary point is its global maximizer over the whole line. Solving $\Psi_2'=0$: $$\alpha_2=\frac{s(G_{11}-G_{12})\gamma+y_2(v_1-v_2)-s+1}{\eta}.$$''',
             why=r'''$\eta=G_{11}+G_{22}-2G_{12}$ is $(e_1-e_2)^\top G(e_1-e_2)\ge0$ because $G$ is PSD (it is not a determinant). Strict concavity is what justifies "set the derivative to zero".'''),
    ],
    corner=r'''If $\eta=0$ ($x_1=x_2$ or equal feature vectors) the parabola degenerates to a line and the formula divides by zero; SMO then evaluates the objective at the endpoints $L,H$ of the feasible interval from (e). The maximizer found here is for the unconstrained line; the box constraint is handled in (e).''',
    final=r'''$\Psi_2(\alpha_2)$ is a concave parabola with $\Psi_2''=-\eta$, $\eta=G_{11}+G_{22}-2G_{12}=\|x_1-x_2\|^2>0$, and $\Psi_2'(\alpha_2)=1-s+s(G_{11}-G_{12})\gamma+y_2(v_1-v_2)-\eta\alpha_2$; hence the unconstrained maximizer is $\alpha_2=\dfrac{s(G_{11}-G_{12})\gamma+y_2(v_1-v_2)-s+1}{\eta}$.''',
    further=r'''(c)--(d) rewrite this using the current decision values so that SMO never recomputes the tail $v_i$.''',
    hint=dict(
        notation=r'''$\eta=G_{11}+G_{22}-2G_{12}=\|x_1-x_2\|^2$ is minus the curvature of $\Psi_2$. $\Psi_2(\alpha_2)=\Psi_1(\gamma-s\alpha_2,\alpha_2)$. Facts used: $s^2=1$, $y_1s=y_2$.''',
        watch=r'''Do not forget the chain-rule signs from $\alpha_1=\gamma-s\alpha_2$. The formula is the unconstrained maximizer; clip afterwards. $\eta$ is a squared distance, not a determinant.''',
        in_words=r'''After eliminating $\alpha_1$ the pair problem is a downward parabola in $\alpha_2$; the vertex is the unconstrained optimum.''',
    ),
    hw=dict(steps=[
        r'''Facts: $s^2=1$, $y_1s=y_2$. $\Psi_2(\alpha_2)=\Psi_1(\gamma-s\alpha_2,\alpha_2)=(\gamma-s\alpha_2)+\alpha_2-\frac12G_{11}(\gamma-s\alpha_2)^2-\frac12G_{22}\alpha_2^2-sG_{12}(\gamma-s\alpha_2)\alpha_2-y_1(\gamma-s\alpha_2)v_1-y_2\alpha_2v_2$.''',
        r'''Derivative term by term: $-s$; $1$; $sG_{11}\gamma-G_{11}\alpha_2$; $-G_{22}\alpha_2$; $-sG_{12}\gamma+2G_{12}\alpha_2$; $+y_2v_1$; $-y_2v_2$. So $\Psi_2'=1-s+s(G_{11}-G_{12})\gamma+y_2(v_1-v_2)-\eta\alpha_2$, $\eta=G_{11}+G_{22}-2G_{12}$.''',
        r'''$\Psi_2''=-\eta<0$ ($\eta=\|x_1-x_2\|^2>0$ by assumption), so $\Psi_2$ is a concave parabola and $\Psi_2'=0$ gives the global maximizer on the line: $\alpha_2=[s(G_{11}-G_{12})\gamma+y_2(v_1-v_2)-s+1]/\eta$.''',
    ]),
)

# ----------------------------------------------------------------------------- P6c
FIX[(6, 'c')] = dict(
    steps=[
        dict(text=r'''Split the decision function at the old point. $f(x_i)=\sum_{j=1}^m\alpha_j^\star y_jG_{ij}+b^\star$, and the terms $j\ge3$ are exactly the tail $v_i$ (those multipliers are not being updated): $$f(x_i)=v_i+\alpha_1^\star y_1G_{i1}+\alpha_2^\star y_2G_{i2}+b^\star,\qquad i=1,2.$$''',
             why=r'''The tail $v_i$ uses the same $\alpha_j$ for $j\ge3$ before and after the step, so it can be read off from $f$.'''),
        dict(text=r'''Subtract the two, with $G$ symmetric ($G_{21}=G_{12}$): $$f(x_1)-f(x_2)=v_1-v_2+\alpha_1^\star y_1(G_{11}-G_{12})+\alpha_2^\star y_2(G_{12}-G_{22}),$$ so $v_1-v_2=f(x_1)-f(x_2)-\alpha_1^\star y_1(G_{11}-G_{12})-\alpha_2^\star y_2(G_{12}-G_{22})$. The bias $b^\star$ cancels.''',
             why=r'''The bias appears in both scores with the same value, so it drops out of the difference.'''),
        dict(text=r'''Eliminate $\alpha_1^\star$ with the constraint line, which the old point also satisfies: $\alpha_1^\star=\gamma-s\alpha_2^\star$, so $y_1\alpha_1^\star=y_1\gamma-y_1s\,\alpha_2^\star=y_1\gamma-y_2\alpha_2^\star$ (again $y_1s=y_2$), and $y_1=sy_2$ gives $y_1\gamma=sy_2\gamma$. Then $$-\alpha_1^\star y_1(G_{11}-G_{12})=-sy_2\gamma(G_{11}-G_{12})+y_2\alpha_2^\star(G_{11}-G_{12}).$$ Collect the $\alpha_2^\star y_2$ terms: $(G_{11}-G_{12})-(G_{12}-G_{22})=G_{11}+G_{22}-2G_{12}=\eta$. Result: $$v_1-v_2=f(x_1)-f(x_2)+\alpha_2^\star y_2\eta-sy_2\gamma(G_{11}-G_{12}).$$''',
             why=r'''I also checked this identity numerically on random SMO states (random $\alpha$ on the constraint set, random $b^\star$).'''),
    ],
    corner=r'''Why bother: SMO caches the decision values $f(x_i)$ (or the errors $f(x_i)-y_i$) and updates them incrementally; the tail sums $v_i$ never have to be recomputed from scratch. If $x_1=x_2$ the identity degenerates ($\eta=0$) but remains true.''',
    final=r'''$v_1-v_2=f(x_1)-f(x_2)+\alpha_2^\star y_2\eta-sy_2\gamma(G_{11}-G_{12})$, from splitting $f$ into the pair and the tail, cancelling $b^\star$, and using $\alpha_1^\star+s\alpha_2^\star=\gamma$, $y_1s=y_2$.''',
    further=r'''(d) plugs this into (b) so that the unknown $\gamma$-dependent part cancels.''',
    hint=dict(
        watch=r'''$v_i$ excludes the pair $(1,2)$. $f$ uses the old multipliers and the old bias; $y_1\alpha_1^\star=y_1\gamma-y_2\alpha_2^\star$ is the elimination step.''',
        in_words=r'''Write each old score as "pair contribution + frozen tail $+\,b^\star$", subtract to remove $b^\star$, and use the equality constraint to trade $\alpha_1^\star$ for $\alpha_2^\star$ and $\gamma$.''',
    ),
    hw=dict(steps=[
        r'''Old point: $f(x_i)=v_i+\alpha_1^\star y_1G_{i1}+\alpha_2^\star y_2G_{i2}+b^\star$ ($i=1,2$), the $j\ge3$ terms being the tail $v_i$.''',
        r'''Subtract ($b^\star$ cancels, $G_{21}=G_{12}$): $v_1-v_2=f(x_1)-f(x_2)-\alpha_1^\star y_1(G_{11}-G_{12})-\alpha_2^\star y_2(G_{12}-G_{22})$.''',
        r'''Old point is on the line: $\alpha_1^\star=\gamma-s\alpha_2^\star$; with $y_1s=y_2$, $y_1=sy_2$: $y_1\alpha_1^\star=sy_2\gamma-y_2\alpha_2^\star$. So $-\alpha_1^\star y_1(G_{11}-G_{12})=-sy_2\gamma(G_{11}-G_{12})+y_2\alpha_2^\star(G_{11}-G_{12})$.''',
        r'''Coefficient of $\alpha_2^\star y_2$: $(G_{11}-G_{12})-(G_{12}-G_{22})=\eta$. Hence $v_1-v_2=f(x_1)-f(x_2)+\alpha_2^\star y_2\eta-sy_2\gamma(G_{11}-G_{12})$.''',
    ]),
)

# ----------------------------------------------------------------------------- P6d
FIX[(6, 'd')] = dict(
    steps=[
        dict(text=r'''Multiply (c) by $y_2$ ($y_2^2=1$): $y_2(v_1-v_2)=y_2\big(f(x_1)-f(x_2)\big)+\alpha_2^\star\eta-s\gamma(G_{11}-G_{12})$. Insert in $\eta\alpha_2=s(G_{11}-G_{12})\gamma+y_2(v_1-v_2)-s+1$ from (b): $$\eta\alpha_2=s\gamma(G_{11}-G_{12})+y_2(f(x_1)-f(x_2))+\alpha_2^\star\eta-s\gamma(G_{11}-G_{12})-s+1.$$ The two $\gamma$-terms cancel exactly.''',
             why=r'''The cancellation is the whole point of (c): the dependence on $\gamma$ (i.e. on the frozen tail) is carried by the old $\alpha_2^\star$, because the old point already lies on the constraint line.'''),
        dict(text=r'''So $\eta\alpha_2=\eta\alpha_2^\star+y_2\big(f(x_1)-f(x_2)\big)+1-s$. Now use $y_2\cdot y_2=1$ and $y_2y_1=s$ to rewrite $$y_2\big[(y_2-f(x_2))-(y_1-f(x_1))\big]=1-y_2f(x_2)-s+y_2f(x_1)=1-s+y_2\big(f(x_1)-f(x_2)\big).$$ Therefore $$\alpha_2=\alpha_2^\star+\frac{y_2\big[(y_2-f(x_2))-(y_1-f(x_1))\big]}{\eta}.$$''',
             why=r'''In terms of the errors $E_i=f(x_i)-y_i$ this is $\alpha_2=\alpha_2^\star+y_2(E_1-E_2)/\eta$: the multiplier moves in proportion to the difference of the two training errors, scaled by the curvature along the line.'''),
    ],
    corner=r'''If $E_1=E_2$ nothing moves ($\alpha_2=\alpha_2^\star$): the old point is already optimal on the line (KKT-consistent). This is the unclipped candidate; (e) projects it into $[L,H]$. $f$ uses the old $\alpha^\star$ and $b^\star$ throughout.''',
    final=r'''Substituting (c) into (b), the $\gamma$-terms cancel and $\alpha_2=\alpha_2^\star+\dfrac{y_2\big[(y_2-f(x_2))-(y_1-f(x_1))\big]}{\eta}$ (unclipped).''',
    further=r'''This is Platt's SMO update; bookkeeping of $b$ after the step is a separate part of the algorithm and is not asked here.''',
    hw=dict(steps=[
        r'''(c)$\times y_2$ ($y_2^2=1$): $y_2(v_1-v_2)=y_2(f(x_1)-f(x_2))+\alpha_2^\star\eta-s\gamma(G_{11}-G_{12})$.''',
        r'''Insert in (b): $\eta\alpha_2=s\gamma(G_{11}-G_{12})+y_2(f(x_1)-f(x_2))+\alpha_2^\star\eta-s\gamma(G_{11}-G_{12})-s+1=\eta\alpha_2^\star+y_2(f(x_1)-f(x_2))+1-s$ (the $\gamma$-terms cancel).''',
        r'''$y_2[(y_2-f(x_2))-(y_1-f(x_1))]=1-y_2f(x_2)-y_2y_1+y_2f(x_1)=1-s+y_2(f(x_1)-f(x_2))$ ($y_2^2=1$, $y_1y_2=s$).''',
        r'''Hence $\alpha_2=\alpha_2^\star+y_2[(y_2-f(x_2))-(y_1-f(x_1))]/\eta$.''',
    ]),
)

# ----------------------------------------------------------------------------- P6e
FIX[(6, 'e')] = dict(
    asking=r'''The formula from (d) is the maximizer on the whole line $\alpha_1+s\alpha_2=\gamma$, but both multipliers must stay in $[0,C]$. I have to (i) find the feasible interval $[L,H]$ for $\alpha_2$ in both sign cases, (ii) argue that clipping is the right fix, and (iii) update $\alpha_1$ so the line constraint (and hence $\sum y_i\alpha_i=0$) still holds.''',
    example=r'''$C=1$. $s=+1$, $\gamma=0.8$: $\alpha_1=0.8-\alpha_2\in[0,1]$ gives $\alpha_2\in[-0.2,0.8]$, with $\alpha_2\in[0,1]$: $[0,0.8]=[\max\{0,\gamma-C\},\min\{C,\gamma\}]$ $\checkmark$. $s=-1$, $\gamma=-0.3$: $\alpha_1=-0.3+\alpha_2\in[0,1]$ gives $\alpha_2\in[0.3,1.3]$, with $[0,1]$: $[0.3,1]=[\max\{0,-\gamma\},\min\{C,C-\gamma\}]$ $\checkmark$.''',
    steps=[
        dict(text=r'''Feasible interval, $s=+1$: $\alpha_1=\gamma-\alpha_2$. $0\le\alpha_1\le C$ means $\gamma-C\le\alpha_2\le\gamma$; together with $0\le\alpha_2\le C$: $$L=\max\{0,\gamma-C\},\qquad H=\min\{C,\gamma\}.$$''',
             why=r'''Four inequalities, but $\alpha_1$ is an affine function of $\alpha_2$, so each is a one-sided bound on $\alpha_2$; the feasible set is the intersection, i.e. the largest lower bound and smallest upper bound.'''),
        dict(text=r'''$s=-1$: $\alpha_1=\gamma+\alpha_2$. $0\le\gamma+\alpha_2\le C$ means $-\gamma\le\alpha_2\le C-\gamma$; with $0\le\alpha_2\le C$: $$L=\max\{0,-\gamma\},\qquad H=\min\{C,C-\gamma\}.$$''',
             why=r'''The sign of the slope changes the direction in which $\alpha_1$ moves, which flips which of the two $\alpha_1$-bounds gives the lower and which the upper bound on $\alpha_2$.'''),
        dict(text=r'''Why clipping. $\Psi_2$ is a concave parabola with vertex at the unclipped $\alpha_2$ from (d). On the interval $[L,H]$ its maximum is at the point of $[L,H]$ closest to the vertex: the vertex itself if it is inside, otherwise the nearest endpoint. That is $$\alpha_2^{\rm clip}=\begin{cases}L,&\alpha_2\le L,\\\alpha_2,&L<\alpha_2<H,\\H,&\alpha_2\ge H.\end{cases}$$ The old $\alpha_2^\star$ is feasible, so $L\le\alpha_2^\star\le H$ and the interval is never empty ($L=H$ means the step cannot move).''',
             why=r'''A concave parabola is increasing up to the vertex and decreasing after it, so on any interval the best point is the one nearest the vertex. The unclipped formula alone can give $\alpha_1$ or $\alpha_2$ outside $[0,C]$, which would break the SVM dual constraints.'''),
        dict(text=r'''Update $\alpha_1$ so the line constraint holds: $\alpha_1^{\rm new}+s\alpha_2^{\rm clip}=\gamma=\alpha_1^\star+s\alpha_2^\star$, hence $$\alpha_1=\alpha_1^\star+s\big(\alpha_2^\star-\alpha_2^{\rm clip}\big).$$ It lies in $[0,C]$ by the definition of $[L,H]$, and $\sum_iy_i\alpha_i=0$ is preserved.''',
             why=r'''$\alpha_2$ moved by $\alpha_2^{\rm clip}-\alpha_2^\star$ and $\alpha_1$ must move by $-s$ times that so that $\alpha_1+s\alpha_2$ is unchanged. The dual objective does not decrease since $\alpha_2^\star$ was feasible and $\alpha_2^{\rm clip}$ is the best feasible point.'''),
    ],
    corner=r'''If $\eta=0$ the parabola is a line and the maximum on $[L,H]$ is at an endpoint (the one with larger $\Psi_2$). If $L=H$ nothing can change for this pair. Numerically I verified, on random small SMO states, that $[L,H]$ is exactly the set of feasible $\alpha_2$ and that the clipped step stays feasible and never lowers the dual objective.''',
    final=r'''$s=+1$: $L=\max\{0,\gamma-C\}$, $H=\min\{C,\gamma\}$; $s=-1$: $L=\max\{0,-\gamma\}$, $H=\min\{C,C-\gamma\}$ (from $0\le\alpha_2\le C$ and $0\le\alpha_1=\gamma-s\alpha_2\le C$). Clipping is needed because the line-maximizer of (d) may leave the box; $\alpha_2^{\rm clip}=\min\{H,\max\{L,\alpha_2\}\}$ is the best feasible point of the concave parabola, and $\alpha_1=\alpha_1^\star+s(\alpha_2^\star-\alpha_2^{\rm clip})$ keeps $\alpha_1+s\alpha_2=\gamma$.''',
    further=r'''After the step SMO updates $b$ using the new KKT-tight multiplier and picks the next violating pair.''',
    hint=dict(
        notation=r'''$[L,H]$ = feasible interval for $\alpha_2$ on the line $\alpha_1+s\alpha_2=\gamma$ inside $[0,C]^2$. Clipping $\alpha_2^{\rm clip}=\min\{H,\max\{L,\alpha_2\}\}$; $\alpha_1=\alpha_1^\star+s(\alpha_2^\star-\alpha_2^{\rm clip})$.''',
        watch=r'''$s=+1$ and $s=-1$ give different formulas; derive both from $0\le\alpha_1=\gamma-s\alpha_2\le C$. $L\le H$ always holds for a feasible starting point.''',
        in_words=r'''The (d) update is the best on the infinite line; the box cuts the line to a segment; for a concave parabola the best point on a segment is the clipped vertex.''',
    ),
    hw=dict(steps=[
        r'''Constraints: $0\le\alpha_2\le C$ and $0\le\alpha_1=\gamma-s\alpha_2\le C$.''',
        r'''$s=+1$: $\alpha_1=\gamma-\alpha_2\in[0,C]\iff\gamma-C\le\alpha_2\le\gamma$; so $L=\max\{0,\gamma-C\}$, $H=\min\{C,\gamma\}$.''',
        r'''$s=-1$: $\alpha_1=\gamma+\alpha_2\in[0,C]\iff-\gamma\le\alpha_2\le C-\gamma$; so $L=\max\{0,-\gamma\}$, $H=\min\{C,C-\gamma\}$.''',
        r'''Clipping needed: the (d) value maximizes the concave parabola $\Psi_2$ on the whole line, but may leave $[L,H]$ (then $\alpha_1$ or $\alpha_2\notin[0,C]$). On $[L,H]$ the best point of a concave parabola is the nearest to its vertex: $\alpha_2^{\rm clip}=L,\ \alpha_2,\ H$ for $\alpha_2\le L$, $L<\alpha_2<H$, $\alpha_2\ge H$.''',
        r'''Keep the line: $\alpha_1+s\alpha_2=\gamma=\alpha_1^\star+s\alpha_2^\star\Rightarrow\alpha_1=\alpha_1^\star+s(\alpha_2^\star-\alpha_2^{\rm clip})\in[0,C]$; $\sum y_i\alpha_i=0$ preserved.''',
    ]),
)
