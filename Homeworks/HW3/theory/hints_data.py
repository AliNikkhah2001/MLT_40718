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
 (1, 'b'): {'notation': 'Dual variables $\\alpha_i\\ge 0$ on margin constraints; kernel '
                        '$K_{ij}=\\langle x_i,x_j\\rangle$. Soft slacks $\\xi_i\\ge 0$, penalty '
                        '$C\\sum\\xi_i$. Prediction score $f(x)=\\sum_j\\alpha_j y_j K_{xj}+b$.',
            'watch': 'Hard margin: only $\\alpha_i\\ge 0$. Soft margin adds upper cap '
                     '$\\alpha_i\\le C$. Do not confuse $\\xi_i$ (primal slack) with $\\alpha_i$ '
                     '(dual).',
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
 (2, 'a'): {'notation': 'Rademacher complexity '
                        '$\\mathfrak{R}_m(\\mathcal{F})=\\mathbb{E}_{S,\\sigma}[\\sup_{f\\in\\mathcal{F}}\\frac1m\\sum_i\\sigma_i '
                        'f(x_i)]$. $\\phi$ is $L$-Lipschitz: $|\\phi(s)-\\phi(t)|\\le L|s-t|$.',
            'watch': 'Talagrand bounds the *Rademacher* complexity, not VC dimension directly. The '
                     '$\\phi(0)=0$ hypothesis avoids constant shifts.',
            'in_words': 'Composing scores with a Lipschitz loss cannot make the empirical process '
                        'more complex than scaling the original class by $L$. Proof = '
                        'symmetrization + Jensen on sign flips.'},
 (2, 'b'): {'notation': 'Margin loss $\\Phi_\\rho=\\min\\{1,\\max\\{0,1-yh(x)/\\rho\\}\\}$. '
                        'Empirical margin risk $\\widehat{R}_{S,\\rho}$. True $0$--$1$ risk '
                        '$R(h)$. Grid over $\\rho\\le\\gamma$ adds '
                        '$\\sqrt{\\log(2+\\log_2(\\gamma/\\rho))/m}$.',
            'watch': '$\\lesssim$ hides universal constants. Fixing $\\rho$ before data removes '
                     'the union-bound log term over margins; tuning $\\rho$ on $S$ does not.',
            'in_words': '$\\Phi_\\rho$ is a softened “did we beat margin $\\rho$?” indicator. '
                        'Concentration of the surrogate plus complexity of $\\mathcal{H}$ controls '
                        'true misclassification uniformly over $h$ (and $\\rho$ if not fixed '
                        'early).'},
 (2, 'c'): {'notation': '$\\mathcal{H}=\\{x\\mapsto\\langle w,x\\rangle:\\|w\\|\\le\\Lambda\\}$. '
                        'Data ball $\\|x_i\\|\\le r$. Empirical Rademacher '
                        '$\\widehat{\\mathfrak{R}}_S$.',
            'watch': 'No bias term here: adding $b$ changes the function class unless you center '
                     'data. Cauchy--Schwarz is applied to $\\sum\\sigma_i x_i$, not to $w$ '
                     'directly.',
            'in_words': 'Linear classes have Rademacher complexity controlled by $\\Lambda '
                        'r/\\sqrt{m}$: random signs create a vector whose expected norm is about '
                        '$r\\sqrt{m}$.'},
 (2, 'd'): {'notation': 'Rescaled weights $v=w/\\rho$, constraint $\\|v\\|\\le\\Lambda/\\rho$. '
                        'Hinge $\\max\\{0,1-y\\langle v,x\\rangle\\}$. Lagrange multiplier $\\mu$ '
                        'on $\\|v\\|^2\\le(\\Lambda/\\rho)^2$.',
            'watch': 'Upper-bounding a bound is optimistic: minimizing hinge on a surrogate does '
                     'not guarantee minimizing true risk. Active $\\mu^\\star>0$ is needed for '
                     'penalized SVM equivalence.',
            'in_words': 'Plug the linear Rademacher rate into the margin bound, replace '
                        '$\\Phi_\\rho$ by hinge, rescale $w$, then recognize the norm-constrained '
                        'hinge minimizer as soft-margin SVM when the norm multiplier is positive.'},
 (3, 'a'): {'notation': 'Canonical $w$: $\\|w\\|\\le\\Lambda$, $\\min_{x\\in S}|w\\cdot x|\\ge 1$, '
                        'label $\\mathrm{sgn}(w\\cdot x)$. Shattered set size $d$.',
            'watch': '$w\\cdot x$ uses Euclidean inner product; $\\|w\\|$ is dual norm. Summation '
                     '$\\sum_i y_i x_i$ is a single vector in $\\mathbb{R}^d$.',
            'in_words': 'If a labeling is realized with margin at least $1$, summing $y_i(w\\cdot '
                        'x_i)\\ge 1$ across $d$ points and Cauchy--Schwarz caps $d$ by $\\Lambda$ '
                        'times the norm of the signed centroid $\\sum y_i x_i$.'},
 (3, 'b'): {'notation': '$Y_i$ independent Rademacher random signs. $\\mathbb{E}[Y_iY_j]=0$ for '
                        '$i\\neq j$. Jensen: $\\mathbb{E}\\|Z\\|\\le\\sqrt{\\mathbb{E}\\|Z\\|^2}$ '
                        'for concave $\\sqrt{\\cdot}$.',
            'watch': 'Random $Y$ is valid because shattering includes every deterministic '
                     'labeling. Squaring needs both sides $\\ge 0$.',
            'in_words': 'Apply (a) to random labels, take expectation to kill cross-terms, then '
                        'Jensen to move expectation inside the square root.'},
 (3, 'c'): {'notation': 'Ball constraint $\\|x_i\\|\\le r$ implies $\\sum\\|x_i\\|^2\\le d r^2$. '
                        'VC upper bound $d\\le r^2\\Lambda^2$.',
            'watch': 'This is an upper bound on cardinality, not a construction showing tightness.',
            'in_words': 'Insert the ball bound into (b) and solve $\\sqrt{d}\\lesssim \\Lambda r$ '
                        'for $d$.'},
 (4, 'a'): {'notation': '$w=\\sum_j\\alpha_j y_j x_j$. Feature map $\\phi(x)_j=y_j\\langle '
                        'x_j,x\\rangle$. Kernel $K_{ij}=y_i y_j\\langle x_i,x_j\\rangle$.',
            'watch': 'Primal $\\alpha$ are coefficients in the expansion, not the same symbols as '
                     'dual multipliers in standard SVM unless you relabel.',
            'in_words': 'Signed coefficients with lifted features $\\phi(x)$ turn the handout '
                        'problem into an ordinary primal SVM in $\\mathbb{R}^m$.'},
 (4, 'b'): {'notation': 'Dual multipliers $\\gamma_i$ (or handout dual $\\alpha$) with box '
                        '$0\\le\\gamma_i\\le C$, balance $\\sum\\gamma_i y_i=0$, objective '
                        '$-\\tfrac12\\gamma^\\top (YKY)\\gamma+\\mathbf{1}^\\top\\gamma$.',
            'watch': 'Keeping $\\alpha_j\\ge 0$ in primal restricts $w$ to conic combinations of '
                     '$y_j x_j$; dual feasibility gains extra inequalities beyond the box.',
            'in_words': 'Dualize the slack QP in the $\\alpha$ parametrization — you should '
                        'recover kernel soft-margin SVM with the same $K_{ij}$.'},
 (4, 'c'): {'notation': '$\\ell_1$ penalty $\\|\\alpha\\|_1$ encourages sparse coefficients. Dual '
                        'of $\\|\\cdot\\|_1$ enforces $\\|\\theta\\|_\\infty\\le 1$ on paired dual '
                        'vectors.',
            'watch': '$\\ell_2$ dual is quadratic; $\\ell_1$ dual is linear with extra '
                     'infinity-norm constraints on columns of $K$.',
            'in_words': 'Sparsity in $\\alpha$ changes the Fenchel dual: instead of a kernel '
                        'quadratic form, you get linear objective plus $|K^\\top(\\lambda\\odot '
                        'y)|_\\infty\\le 1$ style constraints.'},
 (5, 'a'): {'notation': 'Hinge $\\ell(w,z)=\\max\\{0,1-y\\langle w,x\\rangle\\}$, $\\|x\\|\\le R$. '
                        'Regularizer $\\frac{\\lambda}{2}\\|w\\|^2$. Strong convexity modulus '
                        '$\\lambda$.',
            'watch': 'Lipschitz constant is $R$ from Cauchy on $\\langle w,x\\rangle$, not $1$. '
                     'Subgradients exist everywhere for hinge.',
            'in_words': 'Hinge is 1-Lipschitz in the score and scores are $R$-Lipschitz in $w$, '
                        'compose to get $R$-Lipschitz in $w$. The quadratic ridge supplies '
                        '$\\lambda$-strong convexity.'},
 (5, 'b'): {'notation': '$w_S=\\arg\\min F_S$, $w_{S^{(i)}}$ on leave-one-replaced sample. Only '
                        'one hinge term differs between $F_S$ and $F_{S^{(i)}}$.',
            'watch': 'Use optimality inequalities crossed between $w_S$ and $w_{S^{(i)}}$, not '
                     'just compare objectives at the same point.',
            'in_words': 'Optimality + one-term difference + strong convexity gives $O(1/(\\lambda '
                        'm))$ movement of weights when a single training point changes.'},
 (5, 'c'): {'notation': 'Uniform stability: $|\\ell(w_S,z)-\\ell(w_{S^{(i)}},z)|\\le\\beta$ for '
                        'all $z$ and $i$ with same $\\beta$. Here $\\beta=2R^2/(\\lambda m)$.',
            'watch': 'Stability is on hinge loss values, not on classification error directly near '
                     'the decision boundary.',
            'in_words': 'Chain weight stability with hinge-Lipschitz in $w$. “Uniform” means one '
                        'constant works for every test point and every swapped index.'},
 (5, 'd'): {'notation': 'True risk $L(w)=\\mathbb{E}_z[\\ell(w,z)]$, empirical '
                        '$\\widehat{L}_S(w)=\\frac1m\\sum_j\\ell(w,z_j)$. Expectation '
                        '$\\mathbb{E}_S$ over training draw.',
            'watch': 'This is an in-expectation gap bound, not high-probability. Larger $\\lambda$ '
                     'tightens stability but can increase bias.',
            'in_words': 'Stability theorems turn uniform loss stability into a bound on $| '
                        '\\mathbb{E}[L(w_S)-\\widehat{L}_S(w_S)] |$. The same $\\beta$ appears.'},
 (6, 'a'): {'notation': 'SMO pair $(\\alpha_1,\\alpha_2)$, $s=y_1y_2$, '
                        '$\\gamma=-y_1\\sum_{j\\ge3}y_j\\alpha_j$, frozen tail '
                        '$v_i=\\sum_{j\\ge3}\\alpha_j y_j G_{ij}$, kernel $G_{ij}=\\langle '
                        'x_i,x_j\\rangle$.',
            'watch': 'Indices $(1,2)$ are working pair labels — reindex any violating pair. '
                     'Constraint written as $\\alpha_1+s\\alpha_2=\\gamma$.',
            'in_words': 'Fix all but two multipliers; the dual reduces to a 2D quadratic on a line '
                        'slice of the box $[0,C]^2$.'},
 (6, 'b'): {'notation': '$\\eta=G_{11}+G_{22}-2G_{12}>0$ is the curvature of the pair quadratic '
                        'along the feasible line. $\\Psi_2$ is $\\Psi_1$ after substituting '
                        '$\\alpha_1=\\gamma-s\\alpha_2$.',
            'watch': 'Unconstrained formula still needs clipping to $[0,C]$. $\\eta\\le 0$ signals '
                     'degenerate kernel on the pair.',
            'in_words': 'One-variable concave quadratic → set derivative to zero; expand '
                        'coefficients to match the handout numerator.'},
 (6, 'c'): {'notation': 'Pre-update $f(x)=\\sum_j\\alpha_j^\\star y_j G_{xj}+b^\\star$. Identity '
                        'rewrites $v_1-v_2$ using $f(x_1)-f(x_2)$ and pair terms.',
            'watch': '$v_i$ excludes the pair $(1,2)$ from the sum — do not double-count when '
                     'expanding $f$.',
            'in_words': 'Expand $f$ on $x_1,x_2$, split pair vs frozen contributions, eliminate '
                        '$\\alpha_1^\\star$ with the linear constraint.'},
 (6, 'd'): {'notation': 'Dual residuals $y_i-f(x_i)$ measure KKT violation. Update '
                        '$\\alpha_2=\\alpha_2^\\star+y_2[(y_2-f(x_2))-(y_1-f(x_1))]/\\eta$.',
            'watch': 'This is before clipping; $f$ uses pre-update $\\alpha^\\star,b^\\star$.',
            'in_words': 'Plug (c) into (b) so the step uses cached decision values — the form SMO '
                        'implements in code.'},
 (6, 'e'): {'notation': 'Clip interval $[L,H]$ depends on $s=\\pm1$ and $\\gamma$. Sync '
                        '$\\alpha_1$ so $\\alpha_1+s\\alpha_2=\\gamma$ after clip: '
                        '$\\alpha_1=\\alpha_1^\\star+s(\\alpha_2^\\star-\\alpha_2^{\\mathrm{clip}})$.',
            'watch': 'For $s=+1$, $\\alpha_1=\\gamma-\\alpha_2$. Derive endpoints by intersecting '
                     '$0\\le\\alpha_1,\\alpha_2\\le C$.',
            'in_words': 'The unconstrained step may leave the box or violate $0\\le\\alpha_i\\le '
                        'C$; clipping projects back to the feasible segment on the equality line.'}}
