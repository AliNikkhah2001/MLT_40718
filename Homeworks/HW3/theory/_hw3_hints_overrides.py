# -*- coding: utf-8 -*-
"""Hints + handwriting overrides for HW3 (merged into emitted data files).
Re-synced 2026-12-11 (second TA pass) from the audited live data."""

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

OVERRIDES = {(1, 'a'): {'steps': ['Separable $\\Rightarrow$ feasible: take a strict separator $(w_0,b_0)$, '
                      '$\\mu=\\min_i y_i(\\langle w_0,x_i\\rangle+b_0)>0$ (finite set); then '
                      '$(w_0,b_0)/\\mu$ satisfies $y_i(\\langle w,x_i\\rangle+b)\\ge1$ (same '
                      'hyperplane, scores stretched).',
                      'Feasible $\\Rightarrow$ separable: $y_i(\\langle w,x_i\\rangle+b)\\ge1>0$, '
                      'so each score has the sign of its label.',
                      'Optimum exists, $w^\\star$ unique: feasible set closed, convex, nonempty; '
                      'on $\\{\\|w\\|\\le\\rho\\}$ the bias is bounded (both labels occur: '
                      '$b\\ge1-\\langle w,x_i\\rangle$ for $y_i=+1$, $b\\le-1-\\langle '
                      'w,x_j\\rangle$ for $y_j=-1$), so the set is compact; $\\tfrac12\\|w\\|^2$ '
                      'is strictly convex, hence $w^\\star$ is unique.',
                      'Any separator $(w,b)$ with margin $\\gamma=\\min_i y_i(\\langle '
                      'w,x_i\\rangle+b)/\\|w\\|$: $(w,b)/(\\gamma\\|w\\|)$ is feasible with norm '
                      '$1/\\gamma$, so $\\|w^\\star\\|\\le 1/\\gamma$, i.e. $\\gamma\\le '
                      '1/\\|w^\\star\\|$.',
                      'For $(w^\\star,b^\\star)$ all numerators are $\\ge1$, so its margin is '
                      '$\\ge 1/\\|w^\\star\\|$; with step 4 applied to itself it equals '
                      '$1/\\|w^\\star\\|\\ge\\gamma$ for every separator.']},
 (1, 'b'): {'steps': ['$\\mathcal L=\\tfrac12\\|w\\|^2-\\sum_i\\alpha_i[y_i(\\langle '
                      'w,x_i\\rangle+b)-1]$, $\\alpha_i\\ge0$. Stationarity (convex in $(w,b)$): '
                      '$w=\\sum_i\\alpha_iy_ix_i$, $\\sum_i\\alpha_iy_i=0$.',
                      'Substitute: $\\sum\\alpha_iy_i\\langle w,x_i\\rangle=\\|w\\|^2$, $b$-term '
                      '$=0$, so $\\mathcal '
                      'L=\\sum\\alpha_i-\\tfrac12\\sum_{ij}\\alpha_i\\alpha_jy_iy_j\\langle '
                      'x_i,x_j\\rangle$. Dual: maximize this over $\\alpha\\ge0$, '
                      '$\\sum\\alpha_iy_i=0$ (convex QP, affine constraints, feasible '
                      '$\\Rightarrow$ no duality gap).',
                      'Predict $\\operatorname{sgn}\\big(\\sum_j\\alpha_jy_j\\langle '
                      'x_j,x\\rangle+b\\big)$. Complementary slackness $\\alpha_i[y_i(\\langle '
                      'w,x_i\\rangle+b)-1]=0$: for $\\alpha_i>0$, $b=y_i-\\langle w,x_i\\rangle$.',
                      'Soft primal: $\\min\\tfrac12\\|w\\|^2+C\\sum\\xi_i$ s.t. $y_i(\\langle '
                      'w,x_i\\rangle+b)\\ge1-\\xi_i$, $\\xi_i\\ge0$. $\\xi_i=0$: outside margin; '
                      '$0<\\xi_i\\le1$: inside margin, correct side; $\\xi_i>1$: misclassified.',
                      'Soft dual: extra multiplier $\\mu_i\\ge0$ on $\\xi_i\\ge0$; '
                      '$\\partial_{\\xi_i}$: $C-\\alpha_i-\\mu_i=0\\Rightarrow\\alpha_i\\le C$; '
                      '$\\xi$-terms cancel, so same dual objective with $0\\le\\alpha_i\\le C$, '
                      '$\\sum\\alpha_iy_i=0$. $b$ from any $0<\\alpha_i<C$ ($\\xi_i=0$ there).']},
 (1, 'c'): {'steps': ['Slack QP: for fixed $(w,b)$ the constraints are '
                      '$\\xi_i\\ge\\ell_i=\\max\\{0,1-y_i(\\langle w,x_i\\rangle+b)\\}$; cost '
                      '$C\\sum\\xi_i$ is increasing, so $\\xi_i=\\ell_i$ at the optimum. Hence '
                      'slack QP $=\\min_{w,b}\\ \\tfrac12\\|w\\|^2+C\\sum_i\\ell_i$.',
                      '$\\lambda\\|w\\|^2+\\frac1m\\sum_i\\ell_i=2\\lambda\\big[\\tfrac12\\|w\\|^2+\\tfrac1{2\\lambda '
                      'm}\\sum_i\\ell_i\\big]$; a positive factor does not change the argmin.',
                      'Hence the problems coincide for $C=\\dfrac1{2\\lambda m}$, i.e. '
                      '$\\lambda=\\dfrac1{2Cm}$ (against the standard sum-of-slacks form).']},
 (2, 'a'): {'steps': ['Claim: $\\phi$ $L$-Lipschitz $\\Rightarrow$ $\\widehat{\\mathfrak '
                      'R}_S(\\phi\\circ\\mathcal F)\\le L\\widehat{\\mathfrak R}_S(\\mathcal F)$, '
                      'where $\\widehat{\\mathfrak R}_S(\\mathcal G)=\\mathbb '
                      'E_\\sigma\\sup_g\\frac1m\\sum\\sigma_ig(x_i)$.',
                      'One coordinate $k$, any $u(f)$ (rest of the sum): $\\mathbb '
                      "E_{\\sigma_k}\\sup_f[u(f)+\\sigma_k\\phi(f(x_k))]=\\tfrac12\\sup_{f,f'}[u(f)+u(f')+\\phi(f(x_k))-\\phi(f'(x_k))]$ "
                      '(two independent sups = one sup over pairs).',
                      "Lipschitz: $\\le\\tfrac12\\sup_{f,f'}[u(f)+u(f')+L|f(x_k)-f'(x_k)|]$. The "
                      "bracket is symmetric in $(f,f')$, so the absolute value can be dropped "
                      "(rename the pair so $f(x_k)\\ge f'(x_k)$): "
                      "$=\\tfrac12\\sup_f[u(f)+Lf(x_k)]+\\tfrac12\\sup_{f'}[u(f')-Lf'(x_k)]=\\mathbb "
                      'E_{\\sigma_k}\\sup_f[u(f)+\\sigma_kLf(x_k)]$.',
                      'Apply this for $k=1,\\dots,m$ in turn (conditioning on the other '
                      'independent signs; the step holds for every $u$): $\\mathbb '
                      'E_\\sigma\\sup_f\\sum\\sigma_i\\phi(f(x_i))\\le L\\,\\mathbb '
                      'E_\\sigma\\sup_f\\sum\\sigma_if(x_i)$. Divide by $m$, then average over $S$ '
                      'for $\\mathfrak R_m$.']},
 (2, 'b'): {'steps': ['$\\Phi_\\rho=\\phi_\\rho(yh(x))$, '
                      '$\\phi_\\rho(t)=\\min\\{1,\\max\\{0,1-t/\\rho\\}\\}$: $\\mathbf '
                      '1\\{yh\\le0\\}\\le\\Phi_\\rho\\le\\mathbf 1\\{yh<\\rho\\}$; '
                      '$\\tfrac1\\rho$-Lipschitz, values in $[0,1]$, nondecreasing in $\\rho$. So '
                      '$R(h)\\le\\mathbb E\\Phi_\\rho$.',
                      'Fixed $\\rho$. $\\Psi(S)=\\sup_h(\\mathbb E\\Phi_\\rho-\\widehat '
                      'R_{S,\\rho}(h))$ has bounded differences $1/m$; McDiarmid ($\\mathbb '
                      'P(\\Psi-\\mathbb E\\Psi\\ge t)\\le e^{-2mt^2}$) $\\Rightarrow$ w.p. '
                      '$\\ge1-\\delta$: $\\Psi\\le\\mathbb E\\Psi+\\sqrt{\\log(1/\\delta)/(2m)}$.',
                      "Symmetrization (ghost sample $S'$, $\\sup\\mathbb E\\le\\mathbb E\\sup$, "
                      "swap $z_i\\leftrightarrow z_i'$ to insert signs): $\\mathbb "
                      'E\\Psi\\le2\\mathfrak R_m(\\mathcal G_\\rho)$, $\\mathcal '
                      'G_\\rho=\\{\\Phi_\\rho(\\cdot;h)\\}$.',
                      'Talagrand (a) with $L=1/\\rho$; $(\\sigma_iy_i)\\overset d=(\\sigma_i)$: '
                      '$\\mathfrak R_m(\\mathcal G_\\rho)\\le\\frac1\\rho\\mathfrak R_m(\\mathcal '
                      'H)$. So for fixed $\\rho$, w.p. $\\ge1-\\delta$, $\\forall h$: '
                      '$R(h)\\le\\widehat R_{S,\\rho}(h)+\\frac2\\rho\\mathfrak R_m(\\mathcal '
                      'H)+\\sqrt{\\log(1/\\delta)/(2m)}$.',
                      'All $\\rho\\le\\gamma$: $\\rho_k=\\gamma2^{-k}$, '
                      '$\\delta_k=\\delta/((k+1)(k+2))$ ($\\sum\\delta_k=\\delta$), union bound. '
                      'For given $\\rho$ take $k=\\lceil\\log_2(\\gamma/\\rho)\\rceil$: '
                      '$\\rho/2<\\rho_k\\le\\rho$, so $\\widehat R_{S,\\rho_k}\\le\\widehat '
                      'R_{S,\\rho}$ ($\\Phi$ nondecreasing in $\\rho$) and $2/\\rho_k<4/\\rho$.',
                      '$\\log(1/\\delta_k)\\le\\log(1/\\delta)+\\log\\tfrac32+2\\log(2+\\ell)$, '
                      '$\\ell=\\log_2(\\gamma/\\rho)$, and $\\sqrt{a+b+c}\\le\\sqrt a+\\sqrt '
                      'b+\\sqrt c$ (the constant $\\log\\tfrac32\\le2\\log2\\le2\\log(2+\\ell)$ is '
                      'no larger than the last term, so it doubles it) $\\Rightarrow$ '
                      '$\\sqrt{\\log(1/\\delta_k)/(2m)}\\le\\sqrt{\\log(1/\\delta)/(2m)}+2\\sqrt{\\log(2+\\ell)/m}$. '
                      'Hence $R(h)\\le\\widehat R_{S,\\rho}+\\frac4\\rho\\mathfrak R_m(\\mathcal '
                      'H)+2\\sqrt{\\log(2+\\log_2\\frac\\gamma\\rho)/m}+\\sqrt{\\log(1/\\delta)/(2m)}$, '
                      'i.e. the handout bound up to constants ($\\lesssim$).',
                      'If $\\rho$ is fixed before seeing $S$: use step 4 only; the term '
                      '$\\sqrt{\\log(2+\\log_2(\\gamma/\\rho))/m}$ disappears.']},
 (2, 'c'): {'steps': ['$\\widehat{\\mathfrak R}_S(\\mathcal H)=\\mathbb '
                      'E_\\sigma\\sup_{\\|w\\|\\le\\Lambda}\\langle '
                      'w,\\frac1m\\sum\\sigma_ix_i\\rangle=\\frac\\Lambda m\\mathbb '
                      'E_\\sigma\\|\\sum_i\\sigma_ix_i\\|$ (Cauchy--Schwarz, equality at '
                      '$w=\\Lambda v/\\|v\\|$).',
                      '$\\mathbb E\\|\\sum\\sigma_ix_i\\|^2=\\sum_i\\|x_i\\|^2+\\sum_{i\\ne '
                      'j}\\mathbb E[\\sigma_i\\sigma_j]\\langle '
                      'x_i,x_j\\rangle=\\sum_i\\|x_i\\|^2\\le mr^2$ (cross terms $0$ by '
                      'independence, mean $0$).',
                      'Jensen ($\\sqrt\\cdot$ concave: $\\mathbb E\\sqrt Z\\le\\sqrt{\\mathbb '
                      'EZ}$): $\\mathbb E\\|\\sum\\sigma_ix_i\\|\\le r\\sqrt m$.',
                      'Hence $\\widehat{\\mathfrak R}_S(\\mathcal H)\\le\\frac\\Lambda m r\\sqrt '
                      'm=\\sqrt{r^2\\Lambda^2/m}$ (so also $\\mathfrak R_m(\\mathcal H)\\le '
                      'r\\Lambda/\\sqrt m$).']},
 (2, 'd'): {'steps': ['(b)+(c), $\\|w\\|\\le\\Lambda$, $\\|x\\|\\le r$, no bias, fixed $\\rho$: '
                      'w.p. $\\ge1-\\delta$, $R(h)\\le\\widehat '
                      'R_{S,\\rho}(h)+\\frac{2r\\Lambda}{\\rho\\sqrt '
                      'm}+\\sqrt{\\log(1/\\delta)/(2m)}$. Only $\\widehat R_{S,\\rho}(h)$ is under '
                      'our control.',
                      '$\\Phi_\\rho=\\min\\{1,u\\}\\le u=\\max\\{0,1-y\\langle '
                      'w,x\\rangle/\\rho\\}$ (hinge, convex).',
                      '$v=w/\\rho$: $y\\langle w,x\\rangle/\\rho=y\\langle v,x\\rangle$, '
                      '$\\|v\\|\\le B=\\Lambda/\\rho$. Minimize '
                      '$\\frac1m\\sum\\max\\{0,1-y_i\\langle v,x_i\\rangle\\}$ over $\\|v\\|\\le '
                      'B$.',
                      'Convex, $g(v)=\\|v\\|^2-B^2$ with $g(0)<0$ (Slater) $\\Rightarrow$ KKT: '
                      '$\\exists\\mu^\\star\\ge0$, $v^\\star$ minimizes '
                      '$\\frac1m\\sum\\mathrm{hinge}+\\mu^\\star(\\|v\\|^2-B^2)$, $\\mu^\\star '
                      'g(v^\\star)=0$.',
                      'If $\\mu^\\star>0$: $v^\\star$ minimizes '
                      '$\\frac1m\\sum\\mathrm{hinge}+\\mu^\\star\\|v\\|^2$; multiply by '
                      '$\\frac1{2\\mu^\\star}$: $\\frac12\\|v\\|^2+C\\sum\\xi_i$, '
                      '$\\xi_i\\ge\\max\\{0,1-y_i\\langle v,x_i\\rangle\\}$, with '
                      '$C=\\frac1{2\\mu^\\star m}$ = soft-margin SVM without bias.',
                      'Converse: a soft-margin solution $v_C$ minimizes the hinge sum on the ball '
                      'of radius $\\|v_C\\|$ '
                      '($\\mathrm{hinge}(v_C)+\\mu\\|v_C\\|^2\\le\\mathrm{hinge}(v)+\\mu\\|v\\|^2\\le\\mathrm{hinge}(v)+\\mu\\|v_C\\|^2$), '
                      'so the two families coincide.']},
 (3, 'a'): {'steps': ['Fix $y\\in\\{\\pm1\\}^d$. Shattering gives $w$ with $\\|w\\|\\le\\Lambda$, '
                      '$\\min_{x\\in S}|\\langle w,x\\rangle|=1$, $\\operatorname{sgn}\\langle '
                      'w,x_i\\rangle=y_i$. As $x_i\\in S$: $y_i\\langle w,x_i\\rangle=|\\langle '
                      'w,x_i\\rangle|\\ge1$.',
                      'Sum: $\\langle w,\\sum_iy_ix_i\\rangle=\\sum_iy_i\\langle w,x_i\\rangle\\ge '
                      'd$.',
                      'Cauchy--Schwarz: '
                      '$d\\le\\|w\\|\\,\\|\\sum_iy_ix_i\\|\\le\\Lambda\\|\\sum_iy_ix_i\\|$.']},
 (3, 'b'): {'steps': ['Shattering $\\Rightarrow$ (a) holds for every $y\\in\\{\\pm1\\}^d$; take '
                      '$Y_i$ i.i.d. uniform signs: $d\\le\\Lambda\\|\\sum_iY_ix_i\\|$ for every '
                      'outcome.',
                      'Expectation over $Y$ (left side constant): $d\\le\\Lambda\\,\\mathbb '
                      'E\\|\\sum_iY_ix_i\\|$.',
                      'Jensen ($\\sqrt\\cdot$ concave, $\\mathbb E\\sqrt Z\\le\\sqrt{\\mathbb '
                      'EZ}$, $Z=\\|\\sum Y_ix_i\\|^2\\ge0$): $\\mathbb E\\|\\sum '
                      'Y_ix_i\\|\\le\\sqrt{\\mathbb E\\|\\sum Y_ix_i\\|^2}$.',
                      '$\\mathbb E\\|\\sum Y_ix_i\\|^2=\\sum_i\\|x_i\\|^2+\\sum_{i\\ne j}\\mathbb '
                      'E[Y_iY_j]\\langle x_i,x_j\\rangle=\\sum_i\\|x_i\\|^2$ ($Y_i^2=1$; $\\mathbb '
                      'E[Y_iY_j]=0$ by independence and mean $0$). Hence '
                      '$d\\le\\Lambda\\sqrt{\\sum_i\\|x_i\\|^2}$.']},
 (3, 'c'): {'steps': ['From (b) with $\\|x_i\\|\\le r$: $\\sum_i\\|x_i\\|^2\\le dr^2$, so '
                      '$d\\le\\Lambda\\sqrt{dr^2}=\\Lambda r\\sqrt d$.',
                      'Divide by $\\sqrt d$ ($d\\ge1$): $\\sqrt d\\le\\Lambda r$, hence $d\\le '
                      'r^2\\Lambda^2$.',
                      '(Tight: $x_i=re_i$, $w=\\frac1r\\sum y_ie_i$ has $\\langle '
                      'w,x_i\\rangle=y_i$, $\\|w\\|=\\sqrt d/r$.)']},
 (4, 'a'): {'steps': ['Problem: $\\min\\tfrac12\\|\\alpha\\|^2+C\\sum\\xi_i$ s.t. '
                      '$y_i(\\sum_j\\alpha_jy_j\\langle x_j,x_i\\rangle+b)\\ge1-\\xi_i$, '
                      '$\\xi_i\\ge0$, $\\alpha_i\\ge0$.',
                      'Feature map $\\psi(x)\\in\\mathbb R^m$, $\\psi(x)_j=y_j\\langle '
                      'x_j,x\\rangle$. Then '
                      '$\\langle\\alpha,\\psi(x)\\rangle=\\sum_j\\alpha_jy_j\\langle '
                      'x_j,x\\rangle=\\langle w,x\\rangle$ with $w=\\sum\\alpha_jy_jx_j$.',
                      'With $u=\\alpha$: $\\min\\tfrac12\\|u\\|^2+C\\sum\\xi_i$ s.t. $y_i(\\langle '
                      'u,\\psi(x_i)\\rangle+b)\\ge1-\\xi_i$, $\\xi\\ge0$ — the standard '
                      'soft-margin SVM in $\\mathbb R^m$ once $\\alpha\\ge0$ is dropped. '
                      '$\\alpha_j$ = weight of training point $j$; Gram matrix '
                      '$\\langle\\psi(x_i),\\psi(x_k)\\rangle=\\sum_j G_{ij}G_{jk}=(G^2)_{ik}$.']},
 (4, 'b'): {'steps': ['$\\mathcal '
                      'L=\\tfrac12\\|\\alpha\\|^2+C\\sum\\xi_i-\\sum\\beta_i[y_i(\\sum_j\\alpha_jy_jG_{ij}+b)-1+\\xi_i]-\\sum\\mu_i\\xi_i-\\sum\\delta_j\\alpha_j$, '
                      'multipliers $\\ge0$.',
                      'Stationarity: $\\xi_i$: $C-\\beta_i-\\mu_i=0\\Rightarrow0\\le\\beta_i\\le '
                      'C$; $b$: $\\sum\\beta_iy_i=0$; $\\alpha_j$: '
                      '$\\alpha_j=(Q\\beta)_j+\\delta_j$, $Q_{ij}=y_iy_jG_{ij}$.',
                      'Substitute: $\\xi$, $b$ terms vanish; '
                      '$\\tfrac12\\|\\alpha\\|^2-\\langle\\alpha,Q\\beta+\\delta\\rangle+\\sum\\beta=\\sum\\beta-\\tfrac12\\|Q\\beta+\\delta\\|^2$.',
                      'Maximize over $\\delta\\ge0$: $\\delta_j=\\max\\{0,-(Q\\beta)_j\\}$, so '
                      '$Q\\beta+\\delta=(Q\\beta)_+$.',
                      'Dual: $\\max_\\beta\\sum_i\\beta_i-\\tfrac12\\|(Q\\beta)_+\\|^2$ s.t. '
                      '$0\\le\\beta_i\\le C$, $\\sum\\beta_iy_i=0$; '
                      '$\\alpha_j=\\max\\{(Q\\beta)_j,0\\}$. (Free $\\alpha$: $\\delta=0$, '
                      'quadratic term $\\tfrac12\\beta^\\top Q^2\\beta$.)']},
 (4, 'c'): {'steps': ['Primal: $\\min\\sum_j\\alpha_j+C\\sum\\xi_i$ s.t. '
                      '$y_i(\\sum_j\\alpha_jy_jG_{ij}+b)\\ge1-\\xi_i$, $\\xi\\ge0$, $\\alpha\\ge0$ '
                      '($\\|\\alpha\\|_1=\\sum\\alpha_j$ for $\\alpha\\ge0$).',
                      '$\\mathcal '
                      'L=\\sum\\alpha_j+C\\sum\\xi_i-\\sum\\beta_i[\\cdots]-\\sum\\mu_i\\xi_i-\\sum\\delta_j\\alpha_j$. '
                      'Stationarity: $\\xi_i$: $0\\le\\beta_i\\le C$; $b$: $\\sum\\beta_iy_i=0$; '
                      '$\\alpha_j$: $1-(Q\\beta)_j-\\delta_j=0\\Rightarrow(Q\\beta)_j\\le1$.',
                      'All $\\alpha,\\xi,b$ terms cancel; dual: $\\max\\sum_i\\beta_i$ s.t. '
                      '$0\\le\\beta_i\\le C$, $\\sum_i\\beta_iy_i=0$, '
                      '$\\sum_i\\beta_iy_iy_jG_{ij}\\le1$ $\\forall j$ (LP).',
                      'Versus $\\ell_2$: linear objective (no $\\beta^\\top Q\\beta$ term), $m$ '
                      'extra inequalities $(Q\\beta)_j\\le1$; '
                      '$\\delta_j\\alpha_j=0\\Rightarrow\\alpha_j>0$ only if $(Q\\beta)_j=1$ '
                      '(sparse). Free-sign $\\alpha$ would give $|(Q\\beta)_j|\\le1$.']},
 (5, 'a'): {'steps': ['$\\ell(w,z)=\\phi(1-y\\langle w,x\\rangle)$, $\\phi(t)=\\max\\{0,t\\}$ is '
                      '$1$-Lipschitz; $|y\\langle u-v,x\\rangle|\\le\\|x\\|\\|u-v\\|\\le '
                      'R\\|u-v\\|$ (Cauchy--Schwarz). So $|\\ell(u,z)-\\ell(v,z)|\\le R\\|u-v\\|$.',
                      '$\\frac\\lambda2\\|w\\|^2$ is $\\lambda$-strongly convex: '
                      '$t\\|u\\|^2+(1-t)\\|v\\|^2-\\|tu+(1-t)v\\|^2=t(1-t)\\|u-v\\|^2$. Hinge '
                      'terms are convex. Hence $F_S$ is $\\lambda$-strongly convex.',
                      'At the minimizer $w_S$: $F_S(w_S)\\le F_S(tw+(1-t)w_S)\\le '
                      'tF_S(w)+(1-t)F_S(w_S)-\\frac\\lambda2t(1-t)\\|w-w_S\\|^2$; divide by $t$, '
                      '$t\\to0$: $F_S(w)\\ge F_S(w_S)+\\frac\\lambda2\\|w-w_S\\|^2$.']},
 (5, 'b'): {'steps': ["$F=F_S$, $F'=F_{S^{(i)}}$, $w=w_S$, $w'=w_{S^{(i)}}$, $\\Delta=w-w'$. Only "
                      'the $i$-th hinge differs: '
                      "$F(u)-F'(u)=\\frac1m[\\ell(u,z_i)-\\ell(u,z_i')]$.",
                      "Quadratic growth (a) at each minimizer: $F(w')\\ge "
                      "F(w)+\\frac\\lambda2\\|\\Delta\\|^2$, $F'(w)\\ge "
                      "F'(w')+\\frac\\lambda2\\|\\Delta\\|^2$. Add: "
                      "$[F(w')-F'(w')]+[F'(w)-F(w)]\\ge\\lambda\\|\\Delta\\|^2$.",
                      'Left side '
                      "$=\\frac1m[\\ell(w',z_i)-\\ell(w,z_i)]+\\frac1m[\\ell(w,z_i')-\\ell(w',z_i')]\\le\\frac{2R}m\\|\\Delta\\|$ "
                      "(part (a), $\\|x_i\\|,\\|x_i'\\|\\le R$).",
                      'So $\\lambda\\|\\Delta\\|^2\\le\\frac{2R}m\\|\\Delta\\|$; divide by '
                      '$\\|\\Delta\\|$ (trivial if $0$): '
                      '$\\|w_S-w_{S^{(i)}}\\|\\le\\frac{2R}{\\lambda m}$.']},
 (5, 'c'): {'steps': ['For any $z=(x,y)$ with $\\|x\\|\\le R$: '
                      '$|\\ell(w_S,z)-\\ell(w_{S^{(i)}},z)|\\le R\\|w_S-w_{S^{(i)}}\\|$ '
                      '(Lipschitz, (a)).',
                      'By (b): $\\le R\\cdot\\frac{2R}{\\lambda m}=\\frac{2R^2}{\\lambda m}$.',
                      "The constant does not depend on $S$, on the replaced index $i$, on $z_i'$, "
                      'or on the test point $z$ (worst case over all of them): this is why it is '
                      'called uniform stability, $\\beta=2R^2/(\\lambda m)$.']},
 (5, 'd'): {'steps': ["$L(w_S)=\\mathbb E_{z_i'}\\ell(w_S,z_i')$ for a fresh $z_i'$ independent of "
                      "$S$; so $\\mathbb E L(w_S)=\\mathbb E\\,\\ell(w_S,z_i')$ for each $i$. Also "
                      '$\\mathbb E\\widehat L_S(w_S)=\\frac1m\\sum_i\\mathbb E\\,\\ell(w_S,z_i)$.',
                      "All of $z_1,\\dots,z_m,z_i'$ are i.i.d.: swapping $z_i\\leftrightarrow "
                      "z_i'$ maps $(S,z_i')$ to $(S^{(i)},z_i)$ without changing the law, so "
                      "$\\mathbb E\\,\\ell(w_S,z_i')=\\mathbb E\\,\\ell(w_{S^{(i)}},z_i)$.",
                      'Thus $\\mathbb E[L(w_S)-\\widehat L_S(w_S)]=\\frac1m\\sum_i\\mathbb '
                      'E[\\ell(w_{S^{(i)}},z_i)-\\ell(w_S,z_i)]$.',
                      'By (c) at $z=z_i$ each integrand is $\\le\\frac{2R^2}{\\lambda m}$ in '
                      'absolute value, so $|\\mathbb E_S[L(w_S)-\\widehat '
                      'L_S(w_S)]|\\le\\frac{2R^2}{\\lambda m}$.',
                      'Larger $\\lambda$: bound $\\propto1/\\lambda$ (more stable), but '
                      '$\\frac\\lambda2\\|w_S\\|^2\\le F_S(0)=1$ forces '
                      '$\\|w_S\\|\\le\\sqrt{2/\\lambda}$, so $w_S\\to0$, training hinge $\\to1$: '
                      'stability is bought with a worse fit (bias).']},
 (6, 'a'): {'steps': ['$W(\\alpha)=\\sum\\alpha_i-\\frac12\\sum_{ij}\\alpha_i\\alpha_jy_iy_jG_{ij}$. '
                      'Split indices $\\{1,2\\}$ / $\\ge3$; mixed terms occur twice ($G$ '
                      'symmetric). Keeping terms with $\\alpha_1,\\alpha_2$: '
                      '$W=\\alpha_1+\\alpha_2-\\frac12G_{11}\\alpha_1^2-\\frac12G_{22}\\alpha_2^2-y_1y_2G_{12}\\alpha_1\\alpha_2-\\alpha_1y_1v_1-\\alpha_2y_2v_2+\\text{const}$, '
                      '$v_i=\\sum_{j\\ge3}\\alpha_jy_jG_{ij}$. This is $\\Psi_1$ ($s=y_1y_2$).',
                      'Constraint: $y_1\\alpha_1+y_2\\alpha_2=-\\sum_{j\\ge3}y_j\\alpha_j$; '
                      'multiply by $y_1$ ($y_1^2=1$): $\\alpha_1+s\\alpha_2=\\gamma$, '
                      '$\\gamma=-y_1\\sum_{j\\ge3}y_j\\alpha_j$; box $0\\le\\alpha_1,\\alpha_2\\le '
                      'C$.']},
 (6, 'b'): {'steps': ['Facts: $s^2=1$, $y_1s=y_2$. '
                      '$\\Psi_2(\\alpha_2)=\\Psi_1(\\gamma-s\\alpha_2,\\alpha_2)=(\\gamma-s\\alpha_2)+\\alpha_2-\\frac12G_{11}(\\gamma-s\\alpha_2)^2-\\frac12G_{22}\\alpha_2^2-sG_{12}(\\gamma-s\\alpha_2)\\alpha_2-y_1(\\gamma-s\\alpha_2)v_1-y_2\\alpha_2v_2$.',
                      'Derivative term by term: $-s$; $1$; $sG_{11}\\gamma-G_{11}\\alpha_2$; '
                      '$-G_{22}\\alpha_2$; $-sG_{12}\\gamma+2G_{12}\\alpha_2$; $+y_2v_1$; '
                      '$-y_2v_2$. So '
                      "$\\Psi_2'=1-s+s(G_{11}-G_{12})\\gamma+y_2(v_1-v_2)-\\eta\\alpha_2$, "
                      '$\\eta=G_{11}+G_{22}-2G_{12}$.',
                      "$\\Psi_2''=-\\eta<0$ ($\\eta=\\|x_1-x_2\\|^2>0$ by assumption), so "
                      "$\\Psi_2$ is a concave parabola and $\\Psi_2'=0$ gives the global maximizer "
                      'on the line: '
                      '$\\alpha_2=[s(G_{11}-G_{12})\\gamma+y_2(v_1-v_2)-s+1]/\\eta$.']},
 (6, 'c'): {'steps': ['Old point: $f(x_i)=v_i+\\alpha_1^\\star y_1G_{i1}+\\alpha_2^\\star '
                      'y_2G_{i2}+b^\\star$ ($i=1,2$), the $j\\ge3$ terms being the tail $v_i$.',
                      'Subtract ($b^\\star$ cancels, $G_{21}=G_{12}$): '
                      '$v_1-v_2=f(x_1)-f(x_2)-\\alpha_1^\\star y_1(G_{11}-G_{12})-\\alpha_2^\\star '
                      'y_2(G_{12}-G_{22})$.',
                      'Old point is on the line: $\\alpha_1^\\star=\\gamma-s\\alpha_2^\\star$; '
                      'with $y_1s=y_2$, $y_1=sy_2$: '
                      '$y_1\\alpha_1^\\star=sy_2\\gamma-y_2\\alpha_2^\\star$. So '
                      '$-\\alpha_1^\\star '
                      'y_1(G_{11}-G_{12})=-sy_2\\gamma(G_{11}-G_{12})+y_2\\alpha_2^\\star(G_{11}-G_{12})$.',
                      'Coefficient of $\\alpha_2^\\star y_2$: '
                      '$(G_{11}-G_{12})-(G_{12}-G_{22})=\\eta$. Hence '
                      '$v_1-v_2=f(x_1)-f(x_2)+\\alpha_2^\\star '
                      'y_2\\eta-sy_2\\gamma(G_{11}-G_{12})$.']},
 (6, 'd'): {'steps': ['(c)$\\times y_2$ ($y_2^2=1$): '
                      '$y_2(v_1-v_2)=y_2(f(x_1)-f(x_2))+\\alpha_2^\\star\\eta-s\\gamma(G_{11}-G_{12})$.',
                      'Insert in (b): '
                      '$\\eta\\alpha_2=s\\gamma(G_{11}-G_{12})+y_2(f(x_1)-f(x_2))+\\alpha_2^\\star\\eta-s\\gamma(G_{11}-G_{12})-s+1=\\eta\\alpha_2^\\star+y_2(f(x_1)-f(x_2))+1-s$ '
                      '(the $\\gamma$-terms cancel).',
                      '$y_2[(y_2-f(x_2))-(y_1-f(x_1))]=1-y_2f(x_2)-y_2y_1+y_2f(x_1)=1-s+y_2(f(x_1)-f(x_2))$ '
                      '($y_2^2=1$, $y_1y_2=s$).',
                      'Hence $\\alpha_2=\\alpha_2^\\star+y_2[(y_2-f(x_2))-(y_1-f(x_1))]/\\eta$.']},
 (6, 'e'): {'steps': ['Constraints: $0\\le\\alpha_2\\le C$ and '
                      '$0\\le\\alpha_1=\\gamma-s\\alpha_2\\le C$.',
                      '$s=+1$: '
                      '$\\alpha_1=\\gamma-\\alpha_2\\in[0,C]\\iff\\gamma-C\\le\\alpha_2\\le\\gamma$; '
                      'so $L=\\max\\{0,\\gamma-C\\}$, $H=\\min\\{C,\\gamma\\}$.',
                      '$s=-1$: $\\alpha_1=\\gamma+\\alpha_2\\in[0,C]\\iff-\\gamma\\le\\alpha_2\\le '
                      'C-\\gamma$; so $L=\\max\\{0,-\\gamma\\}$, $H=\\min\\{C,C-\\gamma\\}$.',
                      'Clipping needed: the (d) value maximizes the concave parabola $\\Psi_2$ on '
                      'the whole line, but may leave $[L,H]$ (then $\\alpha_1$ or '
                      '$\\alpha_2\\notin[0,C]$). On $[L,H]$ the best point of a concave parabola '
                      'is the nearest to its vertex: $\\alpha_2^{\\rm clip}=L,\\ \\alpha_2,\\ H$ '
                      'for $\\alpha_2\\le L$, $L<\\alpha_2<H$, $\\alpha_2\\ge H$.',
                      'Keep the line: '
                      '$\\alpha_1+s\\alpha_2=\\gamma=\\alpha_1^\\star+s\\alpha_2^\\star\\Rightarrow\\alpha_1=\\alpha_1^\\star+s(\\alpha_2^\\star-\\alpha_2^{\\rm '
                      'clip})\\in[0,C]$; $\\sum y_i\\alpha_i=0$ preserved.']}}
