# -*- coding: utf-8 -*-
"""Detailed notation + in-words + watch-out hints for every HW3 part."""

HINTS = {(1, 'a'): {'notation': '$S=\\{(x_i,y_i)\\}_{i=1}^m$, labels $y_i\\in\\{\\pm 1\\}$. Hard-margin '
                        'primal: minimize $\\tfrac12\\|w\\|^2$ subject to $y_i(\\langle '
                        'w,x_i\\rangle+b)\\ge 1$. Geometric margin '
                        '$\\gamma_{\\mathrm{geom}}=\\min_i y_i(\\langle w,x_i\\rangle+b)/\\|w\\|$.',
            'watch': 'Feasibility $\\neq$ optimality. Scaling $(w,b)$ changes raw scores but not '
                     'the separating hyperplane. $\\ge 1$ is the homework normalization — some '
                     'books use $\\ge\\rho$.',
            'in_words': 'First connect “can we draw a margin-1 band?” to linear separability. Then '
                        'notice maximizing the thinnest correct band is the same as minimizing '
                        '$\\|w\\|$ under those inequalities.'},
 (1, 'b'): {'notation': 'Dual variables $\\alpha_i\\ge0$ on margin constraints, $\\mu_i\\ge0$ on '
                        '$\\xi_i\\ge0$; $K_{ij}=\\langle x_i,x_j\\rangle$. Soft slacks '
                        '$\\xi_i\\ge0$, penalty $C\\sum\\xi_i$. Score '
                        '$f(x)=\\sum_j\\alpha_jy_jK(x_j,x)+b$.',
            'watch': 'Hard margin: only $\\alpha_i\\ge0$. Soft margin adds the cap $\\alpha_i\\le '
                     'C$. Do not confuse $\\xi_i$ (primal slack) with $\\alpha_i$ (dual), and note '
                     '$b$ is read from a point with $0<\\alpha_i<C$ in the soft case.',
            'in_words': 'Lagrange the inequalities to get a quadratic program in $\\alpha$ that '
                        'depends only on inner products. Slacks soften constraints to $ \\ge '
                        '1-\\xi_i$; large $C$ punishes violations heavily.'},
 (1, 'c'): {'notation': 'Hinge $\\max\\{0,1-y_i(\\langle w,x_i\\rangle+b)\\}$. Homework uses '
                        '$\\lambda\\|w\\|^2+\\frac1m\\sum\\mathrm{hinge}$; slack form uses '
                        '$\\tfrac12\\|w\\|^2+C\\sum\\xi_i$.',
            'watch': 'Track whether the handout sums $m$ hinge terms or averages with $1/m$. That '
                     'single choice shifts the reported $C\\leftrightarrow\\lambda$ relation.',
            'in_words': 'At optimum, slacks equal hinges. Match coefficients between the hinge '
                        'objective and the slack QP to read off how $\\lambda$ maps to the box '
                        'constraint $C$ in the dual.'},
 (2, 'a'): {'notation': '$\\widehat{\\mathfrak R}_S(\\mathcal G)=\\mathbb '
                        'E_\\sigma\\sup_{g\\in\\mathcal G}\\frac1m\\sum_i\\sigma_ig(x_i)$ (no '
                        'absolute value); $\\mathfrak R_m(\\mathcal G)=\\mathbb '
                        'E_S\\widehat{\\mathfrak R}_S(\\mathcal G)$. $\\phi$ is $L$-Lipschitz: '
                        '$|\\phi(s)-\\phi(t)|\\le L|s-t|$.',
            'watch': 'Talagrand compares Rademacher complexities, not VC dimensions. The '
                     'inequality is for the whole sup and expectation, not for each fixed '
                     '$\\sigma$. $\\phi(0)=0$ is not needed here (it is for the absolute-value '
                     'definition).',
            'in_words': 'Composing every function with the same $L$-Lipschitz squashing cannot '
                        'make the class look richer to random signs than the original class scaled '
                        'by $L$. The proof peels off one coordinate at a time and uses a '
                        'pair-of-functions trick to get rid of $\\phi$.'},
 (2, 'b'): {'notation': '$\\Phi_\\rho(x,y;h)=\\min\\{1,\\max\\{0,1-yh(x)/\\rho\\}\\}$; $\\widehat '
                        'R_{S,\\rho}(h)=\\frac1m\\sum_i\\Phi_\\rho(x_i,y_i;h)$; $R(h)=\\mathbb '
                        'P(yh(x)\\le0)$; $\\mathfrak R_m(\\mathcal H)=\\mathbb '
                        'E_S\\widehat{\\mathfrak R}_S(\\mathcal H)$. Dyadic grid '
                        '$\\rho_k=\\gamma2^{-k}$.',
            'watch': '$\\lesssim$ hides absolute constants only. $\\widehat R_{S,\\rho}$ is the '
                     'empirical margin loss, not the training error. $\\Phi_\\rho$ is '
                     'nondecreasing in $\\rho$, which is why the grid point must be $\\le\\rho$.',
            'in_words': '$\\Phi_\\rho$ is a smoothed "did the point beat margin $\\rho$?" '
                        'indicator. For one fixed $\\rho$ it is a bounded Lipschitz loss, so the '
                        'usual Rademacher bound works. To let $\\rho$ depend on the data we run '
                        'the fixed-$\\rho$ bound on a geometric grid of scales and split the '
                        'failure probability, which costs only a $\\log\\log$ term.'},
 (2, 'c'): {'notation': '$\\mathcal{H}=\\{x\\mapsto\\langle w,x\\rangle:\\|w\\|\\le\\Lambda\\}$. '
                        'Data ball $\\|x_i\\|\\le r$. Empirical Rademacher '
                        '$\\widehat{\\mathfrak{R}}_S$.',
            'watch': 'No bias term: adding $b$ changes the class. Cauchy--Schwarz is used for the '
                     'supremum over $w$ (inner product with the vector '
                     '$\\frac1m\\sum\\sigma_ix_i$); Jensen is used afterwards for the expectation.',
            'in_words': 'Linear classes have Rademacher complexity controlled by $\\Lambda '
                        'r/\\sqrt{m}$: random signs create a vector whose expected norm is about '
                        '$r\\sqrt{m}$.'},
 (2, 'd'): {'notation': '$v=w/\\rho$, radius $B=\\Lambda/\\rho$. Hinge $\\max\\{0,1-y\\langle '
                        'v,x\\rangle\\}$. $\\mu\\ge0$ is the Lagrange multiplier of $\\|v\\|^2\\le '
                        'B^2$; $C=\\frac1{2\\mu^\\star m}$ (hinge averaged with $1/m$).',
            'watch': 'Upper-bounding the margin loss by the hinge is a relaxation: small hinge sum '
                     '$\\Rightarrow$ small margin loss, not the reverse. Only a positive '
                     'multiplier $\\mu^\\star>0$ gives a finite $C$.',
            'in_words': 'Plug the linear Rademacher rate into the margin bound, replace '
                        '$\\Phi_\\rho$ by hinge, rescale $w$, then recognize the norm-constrained '
                        'hinge minimizer as soft-margin SVM when the norm multiplier is positive.'},
 (3, 'a'): {'notation': 'Canonical $w$: $\\|w\\|\\le\\Lambda$, $\\min_{x\\in S}|w\\cdot x|\\ge 1$, '
                        'label $\\mathrm{sgn}(w\\cdot x)$. Shattered set size $d$.',
            'watch': '$w\\cdot x$ uses Euclidean inner product; the Euclidean norm is its own '
                     'dual. $\\sum_i y_i x_i$ is one vector in the ambient space of the $x_i$ (not '
                     'in $\\mathbb R^d$: here $d$ counts points, not coordinates).',
            'in_words': 'If a labeling is realized with margin at least $1$, summing $y_i(w\\cdot '
                        'x_i)\\ge 1$ across $d$ points and Cauchy--Schwarz caps $d$ by $\\Lambda$ '
                        'times the norm of the signed centroid $\\sum y_i x_i$.'},
 (3, 'b'): {'notation': '$Y_i$ i.i.d. uniform on $\\{\\pm1\\}$ (Rademacher), so $\\mathbb E '
                        'Y_i=0$, $Y_i^2=1$, $\\mathbb E[Y_iY_j]=0$ for $i\\ne j$. Jensen for the '
                        'concave $\\sqrt\\cdot$: $\\mathbb E\\sqrt Z\\le\\sqrt{\\mathbb EZ}$.',
            'watch': 'Expectation is over the random labels $Y$ only; the points $x_i$ are the '
                     'fixed shattered points. Take the expectation of the unsquared inequality '
                     'first, then use Jensen.',
            'in_words': 'Apply (a) to random labels, take expectation to kill cross-terms, then '
                        'Jensen to move expectation inside the square root.'},
 (3, 'c'): {'notation': 'Ball constraint $\\|x_i\\|\\le r$ implies $\\sum\\|x_i\\|^2\\le d r^2$. '
                        'VC upper bound $d\\le r^2\\Lambda^2$.',
            'watch': 'Upper bound on cardinality. The orthogonal example $x_i=re_i$ shows it is '
                     'attained, so it cannot be improved without more assumptions.',
            'in_words': 'Insert the ball bound into (b) and solve $\\sqrt{d}\\lesssim \\Lambda r$ '
                        'for $d$.'},
 (4, 'a'): {'notation': '$G_{ij}=\\langle x_i,x_j\\rangle$, $Q_{ij}=y_iy_jG_{ij}$, '
                        '$w=\\sum_j\\alpha_jy_jx_j$. Feature map $\\psi(x)_j=y_j\\langle '
                        'x_j,x\\rangle$, weights $u=\\alpha\\in\\mathbb R^m$.',
            'watch': 'The regularizer is on $\\alpha$, not on $w$. The Gram matrix of $\\psi$ is '
                     '$G^2$, not $Q$ or $G$. The $\\alpha_j$ here are primal coefficients, not '
                     'dual multipliers.',
            'in_words': "Instead of penalizing the hyperplane's length, we penalize the sizes of "
                        'the coefficients on training points. That is the same as an ordinary SVM '
                        'whose features are "how similar is $x$ to each training point (signed by '
                        'its label)".'},
 (4, 'b'): {'notation': 'Multipliers: $\\beta_i\\ge0$ (margin), $\\mu_i\\ge0$ ($\\xi\\ge0$), '
                        '$\\delta_j\\ge0$ ($\\alpha\\ge0$). $Q_{ij}=y_iy_jG_{ij}$, $G=XX^\\top$. '
                        '$(\\cdot)_+$ = entrywise positive part. $\\alpha=Q\\beta+\\delta$.',
            'watch': 'Do not copy the standard SVM dual: the penalty is on $\\alpha$, not on $w$. '
                     'The sign constraint on $\\alpha$ produces a multiplier $\\delta$ and the '
                     'positive part $(Q\\beta)_+$.',
            'in_words': 'The box $0\\le\\beta\\le C$ and the balance $\\sum\\beta_iy_i=0$ come '
                        'from the slack and bias exactly as in the usual SVM. The new feature is '
                        'the middle step: the stationarity in $\\alpha$ links $\\alpha$ to '
                        '$Q\\beta$ up to the multiplier of the sign constraint.'},
 (4, 'c'): {'notation': '$Q_{ij}=y_iy_jG_{ij}$, $(Q\\beta)_j=\\sum_i\\beta_iy_iy_jG_{ij}$. '
                        '$\\|\\alpha\\|_1=\\sum_j\\alpha_j$ when $\\alpha\\ge0$. Multipliers '
                        '$\\beta,\\mu,\\delta\\ge0$ as in (b).',
            'watch': 'With $\\alpha\\ge0$ the dual constraint is one-sided $(Q\\beta)_j\\le1$; the '
                     'two-sided $|(Q\\beta)_j|\\le1$ belongs to free-sign $\\alpha$. Do not write '
                     'a quadratic term in the dual.',
            'in_words': 'A linear penalty on $\\alpha$ cannot be balanced by the quadratic term in '
                        '$\\alpha$ anymore: the only way the Lagrangian has a finite minimum in '
                        '$\\alpha$ is that its slope in each $\\alpha_j$ is non-negative, which '
                        'becomes one constraint per coefficient on the multipliers.'},
 (5, 'a'): {'notation': '$\\ell(w,z)=\\max\\{0,1-y\\langle w,x\\rangle\\}$, $\\|x\\|\\le R$, '
                        '$F_S(w)=\\frac\\lambda2\\|w\\|^2+\\frac1m\\sum_j\\ell(w,z_j)$. '
                        '$\\lambda$-strongly convex: $F(tu+(1-t)v)\\le '
                        'tF(u)+(1-t)F(v)-\\frac\\lambda2t(1-t)\\|u-v\\|^2$.',
            'watch': 'Lipschitz constant in $w$ is $R$, not $1$: the hinge is $1$-Lipschitz in the '
                     'score and the score is $R$-Lipschitz in $w$. The hinge is not smooth; use '
                     'the definition of strong convexity, not a Hessian.',
            'in_words': 'Hinge is 1-Lipschitz in the score and scores are $R$-Lipschitz in $w$, '
                        'compose to get $R$-Lipschitz in $w$. The quadratic ridge supplies '
                        '$\\lambda$-strong convexity.'},
 (5, 'b'): {'notation': "$F=F_S$, $F'=F_{S^{(i)}}$, $w=w_S$, $w'=w_{S^{(i)}}$, $\\Delta=w-w'$. "
                        "$F-F'=\\frac1m[\\ell(\\cdot,z_i)-\\ell(\\cdot,z_i')]$.",
            'watch': 'Use quadratic growth at both minimizers and add; do not compare the '
                     'objectives at the same point. $\\lambda$ is the strong-convexity modulus of '
                     '$\\frac\\lambda2\\|w\\|^2$, not of $\\lambda\\|w\\|^2$.',
            'in_words': 'Each minimizer is slightly suboptimal for the other objective, by at '
                        'least $\\frac\\lambda2\\|\\Delta\\|^2$ (strong convexity). But the two '
                        'objectives differ in only one term of size $O(R\\|\\Delta\\|/m)$, so the '
                        'suboptimality is also small. Combining gives a bound on $\\|\\Delta\\|$.'},
 (5, 'c'): {'notation': 'Uniform stability: $|\\ell(w_S,z)-\\ell(w_{S^{(i)}},z)|\\le\\beta$ for '
                        'all $z$ and $i$ with same $\\beta$. Here $\\beta=2R^2/(\\lambda m)$.',
            'watch': 'Stability is on hinge loss values, not on classification error directly near '
                     'the decision boundary.',
            'in_words': 'Chain weight stability with hinge-Lipschitz in $w$. “Uniform” means one '
                        'constant works for every test point and every swapped index.'},
 (5, 'd'): {'notation': '$L(w)=\\mathbb E_z\\ell(w,z)$, $\\widehat '
                        "L_S(w)=\\frac1m\\sum_j\\ell(w,z_j)$. $S'=(z_i')$ is an independent copy "
                        "of $S$; $S^{(i)}$ is $S$ with $z_i$ replaced by $z_i'$.",
            'watch': 'Expectation over $S$ (and the fresh points), not high probability. The swap '
                     'argument needs all points i.i.d. The expected gap is the quantity bounded; '
                     'the risk itself also contains $\\widehat L_S(w_S)$.',
            'in_words': 'The generalization gap is "loss on a fresh point minus loss on a training '
                        'point". A fresh point and a training point are interchangeable in '
                        'distribution, so the gap equals the average effect of swapping one '
                        'training point, which is exactly stability.'},
 (6, 'a'): {'notation': 'Pair $(\\alpha_1,\\alpha_2)$, $s=y_1y_2$, '
                        '$\\gamma=-y_1\\sum_{j\\ge3}y_j\\alpha_j$, tail '
                        '$v_i=\\sum_{j\\ge3}\\alpha_jy_jG_{ij}$ ($i=1,2$), $G_{ij}=\\langle '
                        'x_i,x_j\\rangle$.',
            'watch': 'The tail $v_i$ excludes the pair. The cross term is '
                     '$sG_{12}\\alpha_1\\alpha_2$ (not $y_1y_2G_{12}$ times $2$): the $\\tfrac12$ '
                     'and the symmetric double count cancel.',
            'in_words': 'Fix all but two multipliers; the dual reduces to a 2D quadratic on a line '
                        'slice of the box $[0,C]^2$.'},
 (6, 'b'): {'notation': '$\\eta=G_{11}+G_{22}-2G_{12}=\\|x_1-x_2\\|^2$ is minus the curvature of '
                        '$\\Psi_2$. $\\Psi_2(\\alpha_2)=\\Psi_1(\\gamma-s\\alpha_2,\\alpha_2)$. '
                        'Facts used: $s^2=1$, $y_1s=y_2$.',
            'watch': 'Do not forget the chain-rule signs from $\\alpha_1=\\gamma-s\\alpha_2$. The '
                     'formula is the unconstrained maximizer; clip afterwards. $\\eta$ is a '
                     'squared distance, not a determinant.',
            'in_words': 'After eliminating $\\alpha_1$ the pair problem is a downward parabola in '
                        '$\\alpha_2$; the vertex is the unconstrained optimum.'},
 (6, 'c'): {'notation': 'Pre-update $f(x)=\\sum_j\\alpha_j^\\star y_j G_{xj}+b^\\star$. Identity '
                        'rewrites $v_1-v_2$ using $f(x_1)-f(x_2)$ and pair terms.',
            'watch': '$v_i$ excludes the pair $(1,2)$. $f$ uses the old multipliers and the old '
                     'bias; $y_1\\alpha_1^\\star=y_1\\gamma-y_2\\alpha_2^\\star$ is the '
                     'elimination step.',
            'in_words': 'Write each old score as "pair contribution + frozen tail $+\\,b^\\star$", '
                        'subtract to remove $b^\\star$, and use the equality constraint to trade '
                        '$\\alpha_1^\\star$ for $\\alpha_2^\\star$ and $\\gamma$.'},
 (6, 'd'): {'notation': 'Dual residuals $y_i-f(x_i)$ measure KKT violation. Update '
                        '$\\alpha_2=\\alpha_2^\\star+y_2[(y_2-f(x_2))-(y_1-f(x_1))]/\\eta$.',
            'watch': 'This is before clipping; $f$ uses pre-update $\\alpha^\\star,b^\\star$.',
            'in_words': 'Plug (c) into (b) so the step uses cached decision values — the form SMO '
                        'implements in code.'},
 (6, 'e'): {'notation': '$[L,H]$ = feasible interval for $\\alpha_2$ on the line '
                        '$\\alpha_1+s\\alpha_2=\\gamma$ inside $[0,C]^2$. Clipping '
                        '$\\alpha_2^{\\rm clip}=\\min\\{H,\\max\\{L,\\alpha_2\\}\\}$; '
                        '$\\alpha_1=\\alpha_1^\\star+s(\\alpha_2^\\star-\\alpha_2^{\\rm clip})$.',
            'watch': '$s=+1$ and $s=-1$ give different formulas; derive both from '
                     '$0\\le\\alpha_1=\\gamma-s\\alpha_2\\le C$. $L\\le H$ always holds for a '
                     'feasible starting point.',
            'in_words': 'The (d) update is the best on the infinite line; the box cuts the line to '
                        'a segment; for a concave parabola the best point on a segment is the '
                        'clipped vertex.'}}
