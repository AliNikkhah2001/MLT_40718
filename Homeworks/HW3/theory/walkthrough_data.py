# -*- coding: utf-8 -*-
"""Content for the MLT HW3 theory walkthrough (read by _emit_walkthrough.py)."""

COURSE = r'''MLT 40718 · Machine Learning Theory'''
HW = r'''Homework 3'''
TERM = r'''Fall 1405 · Sharif CE'''
INTRO = r'''Homework 3 is about margins and SVMs: hard/soft margin geometry and duals, Talagrand contraction and margin losses, VC dimension of canonical hyperplanes, sparse coefficient parametrizations, uniform stability of regularized hinge minimization, and (bonus) the SMO two-multiplier update. Every part is written in full walkthrough style: orient first, warm up on tiny data, derive with italic *why* lines, play with a corner case, then box the conclusion. Named tools (strong convexity, Jensen, Rademacher symmetrization, KKT, etc.) are stated with their formula and why they apply in the same step.'''

PROBLEMS = [{'num': 1,
  'title': 'SVM warm-up',
  'points': '20',
  'setup': 'Training set $S=\\{(x_i,y_i)\\}_{i=1}^m$ with $y_i\\in\\{\\pm 1\\}$ and both signs '
           'present. We move from hard-margin geometry $\\to$ dual $\\to$ soft slacks $\\to$ hinge '
           'reparametrization.',
  'parts': [{'id': 'a',
             'title': 'Hard margin: feasible $\\Leftrightarrow$ separable',
             'question': 'Show the hard-margin SVM is feasible if and only if the data are '
                         'linearly separable, and that the optimal separating hyperplane maximizes '
                         'the geometric margin.',
             'asking': 'Connect feasibility of $y_i(\\langle w,x_i\\rangle+b)\\ge 1$ to existence '
                       'of *some* correct hyperplane, then argue the hard-margin optimum cannot be '
                       'improved without shrinking the geometric margin.',
             'example': 'In $\\mathbb{R}^2$, points $(1,1),(2,2)$ labeled $+1$ and $(1,0),(0,0)$ '
                        'labeled $-1$ are separable by $x_2=1/2$. Scale $w$ until the tightest '
                        'point sits on margin $1$; that scaling is unique for the optimum.',
             'steps': [{'text': 'Hard-margin primal (homework scaling): minimize '
                                '$\\tfrac12\\|w\\|^2$ subject to $y_i(\\langle '
                                'w,x_i\\rangle+b)\\ge 1$ for all $i$. Feasibility means there '
                                'exists $(w,b)$ satisfying all inequalities. If the data are '
                                'linearly separable, there is $(w_0,b_0)$ with $y_i(\\langle '
                                'w_0,x_i\\rangle+b_0)>0$ for all $i$. Rescale $w\\leftarrow '
                                'w_0/\\min_i y_i(\\langle w_0,x_i\\rangle+b_0)$ so the smallest '
                                'margin becomes exactly $1$; feasibility follows.',
                        'why': 'Why rescaling works: only the homogenous pair $(w,b)$ matters for '
                               'the half-space; scaling $w$ and adjusting $b$ turns strict '
                               'separation into margin constraints at level $1$.'},
                       {'text': 'Conversely, if the hard-margin problem is feasible, every '
                                'constraint $y_i(\\langle w,x_i\\rangle+b)\\ge 1$ forces correct '
                                'sign on every point, hence linear separability.',
                        'why': 'Why the converse is immediate: a feasible solution is itself a '
                               'separating hyperplane with a positive margin.'},
                       {'text': 'Geometric margin of $(w,b)$ is '
                                '$\\gamma_{\\mathrm{geom}}(w,b)=\\min_i y_i(\\langle '
                                'w,x_i\\rangle+b)/\\|w\\|$. Under the constraints, the numerator '
                                'is at least $1$, so $\\gamma_{\\mathrm{geom}}\\ge 1/\\|w\\|$. '
                                'Maximizing $\\gamma_{\\mathrm{geom}}$ under correct separation is '
                                'therefore equivalent to minimizing $\\|w\\|$ (or '
                                '$\\tfrac12\\|w\\|^2$).',
                        'why': 'Why minimizing $\\|w\\|$ is the margin story: larger $\\|w\\|$ '
                               'shrinks the distance $1/\\|w\\|$ between the parallel margin '
                               'planes $\\langle w,x\\rangle=\\pm 1-b$.'},
                       {'text': 'At any optimum $w^\\star$, at least one point satisfies '
                                '$y_i(\\langle w^\\star,x_i\\rangle+b^\\star)=1$ (otherwise '
                                '$w^\\star$ could be scaled down), so '
                                '$\\gamma_{\\mathrm{geom}}(w^\\star,b^\\star)=1/\\|w^\\star\\|$ '
                                'and no other feasible hyperplane has a larger geometric margin.',
                        'why': 'Why some point is tight: without a supporting point on the margin, '
                               'the objective could still be decreased by scaling — contradicting '
                               'optimality.'}],
             'corner': 'If only one label appears, every hyperplane vacuously separates, but the '
                       "homework assumes both signs — otherwise ``margin'' is meaningless.",
             'final': 'Hard-margin feasible $\\Leftrightarrow$ linearly separable; any optimum '
                      'minimizes $\\|w\\|$, hence maximizes geometric margin $\\min_i y_i(\\langle '
                      'w,x_i\\rangle+b)/\\|w\\|$.'},
            {'id': 'b',
             'title': 'Duals, prediction, soft margin',
             'question': 'Derive the hard-margin dual; explain prediction on a new point; write '
                         'the soft-margin primal with slacks $\\xi_i$ and its dual.',
             'asking': 'Lagrange the margin constraints, swap min-max to get the kernel dual; then '
                       'relax feasibility with nonnegative slacks and box dual variables.',
             'example': 'With $m=2$ and a single support vector at equality, the dual often has '
                        'one positive $\\alpha_i$ while others are $0$.',
             'steps': [{'text': 'Hard-margin Lagrangian: '
                                '$$\\mathcal{L}(w,b,\\alpha)=\\tfrac12\\|w\\|^2-\\sum_i\\alpha_i\\bigl[y_i(\\langle '
                                'w,x_i\\rangle+b)-1\\bigr],\\quad \\alpha_i\\ge 0.$$ At primal '
                                'optimum, $\\nabla_w\\mathcal{L}=w-\\sum_i\\alpha_i y_i x_i=0$ so '
                                '$w=\\sum_i\\alpha_i y_i x_i$, and '
                                '$\\partial_b\\mathcal{L}=-\\sum_i\\alpha_i y_i=0$.',
                        'why': 'Why these KKT stationarity conditions: the objective is convex '
                               'quadratic and constraints are affine — any optimum must satisfy '
                               'them.'},
                       {'text': 'Substitute back: the dual is $$\\max_{\\alpha\\ge 0}\\ '
                                '\\sum_i\\alpha_i-\\tfrac12\\sum_{i,j}\\alpha_i\\alpha_j y_i '
                                'y_j\\langle '
                                'x_i,x_j\\rangle\\quad\\text{s.t.}\\quad\\sum_i\\alpha_i y_i=0.$$ '
                                'This is a concave quadratic program in $\\alpha$.',
                        'why': 'Why the dual depends only on inner products: the representation '
                               '$w=\\sum\\alpha_i y_i x_i$ makes predictions kernel-ready.'},
                       {'text': 'Prediction: with optimal $(\\alpha^\\star,b^\\star)$, score '
                                '$f(x)=\\sum_j\\alpha_j^\\star y_j\\langle x_j,x\\rangle+b^\\star$ '
                                'and label $\\mathrm{sgn}\\,f(x)$. The bias $b^\\star$ is '
                                'recovered from any support vector with $0<\\alpha_i^\\star$ (hard '
                                'margin) using $b^\\star=y_i-\\langle w^\\star,x_i\\rangle$.',
                        'why': 'Why only support vectors matter: KKT complementarity forces '
                               '$\\alpha_i=0$ unless the point lies on or inside the margin band.'},
                       {'text': 'Soft-margin primal (slack form): $$\\min_{w,b,\\xi}\\ '
                                '\\tfrac12\\|w\\|^2+C\\sum_{i=1}^m\\xi_i\\quad\\text{s.t.}\\quad '
                                'y_i(\\langle w,x_i\\rangle+b)\\ge 1-\\xi_i,\\ \\xi_i\\ge 0.$$ '
                                'Slacks measure how far each point violates the hard margin; $C$ '
                                'trades margin width against total slack.',
                        'why': 'Why slacks: inseparable data need some tolerated violations; '
                               'convex $\\xi_i\\ge 0$ keeps the problem a QP.'},
                       {'text': 'Soft-margin dual: same kernel matrix, but $$0\\le\\alpha_i\\le '
                                'C,\\qquad\\sum_i\\alpha_i y_i=0,$$ with objective '
                                '$\\sum_i\\alpha_i-\\tfrac12\\sum_{i,j}\\alpha_i\\alpha_j y_i '
                                'y_j\\langle x_i,x_j\\rangle$. Box constraints come from '
                                '$\\alpha_i=C$ when $\\xi_i>0$ and $\\alpha_i=0$ when the margin '
                                'constraint is loose.',
                        'why': 'Why upper bound $C$: beyond paying $C$ per unit slack, it is '
                               "cheaper to increase $\\|w\\|$ instead of pushing that point's "
                               '$\\alpha_i$ higher.'}],
             'corner': 'If $C\\to\\infty$ and data are separable, slacks go to $0$ and the soft '
                       'dual collapses to the hard-margin dual. If $C\\to 0$, $w\\to 0$ and the '
                       'classifier becomes trivial.',
             'final': 'Hard dual: $\\max\\sum\\alpha_i-\\tfrac12\\sum_{ij}\\alpha_i\\alpha_j y_i '
                      'y_j K_{ij}$ s.t.\\ $\\alpha\\ge 0$, $\\sum y_i\\alpha_i=0$. Predict '
                      '$\\mathrm{sgn}(\\sum_j\\alpha_j y_j\\langle x_j,x\\rangle+b)$. Soft dual '
                      'adds $0\\le\\alpha_i\\le C$.'},
            {'id': 'c',
             'title': 'Hinge form and $\\lambda$ vs $C$',
             'question': 'Show $$\\min_{w,b}\\ '
                         '\\lambda\\|w\\|^2+\\frac1m\\sum_{i=1}^m\\max\\{0,1-y_i(\\langle '
                         'w,x_i\\rangle+b)\\}$$ is a soft-margin SVM for suitable $\\lambda,C$, '
                         'and relate $\\lambda$ and $C$.',
             'asking': 'Use $\\xi_i\\ge\\max\\{0,1-y_i(\\cdot)\\}$ with equality at optimum, then '
                       'match coefficients to the slack primal from (b).',
             'example': 'Take $\\lambda=1/20$, $m=10$: then $C=1/(2\\lambda m)=1$. The homework '
                        'objective $\\frac1{20}\\|w\\|^2+\\frac1{10}\\sum\\mathrm{hinge}$ is a '
                        'positive multiple of $\\tfrac12\\|w\\|^2+1\\cdot\\sum\\mathrm{hinge}$.',
             'steps': [{'text': 'Let $\\ell_i(w,b)=\\max\\{0,1-y_i(\\langle w,x_i\\rangle+b)\\}$ '
                                'be the hinge. For fixed $(w,b)$, minimizing $\\sum_i\\xi_i$ '
                                'subject to $\\xi_i\\ge \\ell_i$ and $\\xi_i\\ge 0$ gives '
                                '$\\xi_i=\\ell_i$ at any optimum (more slack only increases cost).',
                        'why': 'Why equality at optimum: hinge already enforces $\\xi_i\\ge 0$.'},
                       {'text': 'Slack primal from (b): $\\min \\tfrac12\\|w\\|^2+C\\sum_i\\xi_i$. '
                                'Replace $\\xi_i$ by hinges: $\\min \\tfrac12\\|w\\|^2+C\\sum_i '
                                '\\ell_i$. Divide by $m$ (does not change the argmin): $\\min '
                                '\\tfrac{1}{2m}\\|w\\|^2+\\frac{C}{m}\\sum_i \\ell_i$.',
                        'why': 'Why division by $m$ is harmless: it is a positive scalar rescaling '
                               'of the whole objective.'},
                       {'text': 'Standard soft-margin (sum form): '
                                '$\\min \\tfrac12\\|w\\|^2+C\\sum_i\\ell_i$. The homework writes '
                                '$\\min \\lambda\\|w\\|^2+\\frac1m\\sum_i\\ell_i$. Positive '
                                'rescaling does not change the argmin, so equate the two by a '
                                'factor $k>0$: $$\\lambda\\|w\\|^2+\\frac1m\\sum_i\\ell_i '
                                '= k\\Bigl(\\tfrac12\\|w\\|^2+C\\sum_i\\ell_i\\Bigr).$$ '
                                'Matching coefficients: $\\lambda=k/2$ and $1/m=kC$, hence '
                                '$$k=\\frac1{mC}\\qquad\\Rightarrow\\qquad '
                                'C=\\frac{1}{2\\lambda m}\\quad\\Leftrightarrow\\quad '
                                '\\lambda=\\frac{1}{2Cm}.$$',
                        'why': 'Why equate via $k$: the two objectives are equivalent as '
                               'optimization problems iff they differ by a positive constant '
                               'factor; that forces the classical $\\lambda\\leftrightarrow C$ '
                               'dictionary.'},
                       {'text': 'Sanity check: if the book averages the hinge as '
                                '$\\tfrac12\\|w\\|^2+\\frac{C}{m}\\sum\\ell_i$, the same matching '
                                'against $\\lambda\\|w\\|^2+\\frac1m\\sum\\ell_i$ gives '
                                '$\\lambda=\\tfrac12$ and $C=1$ (or more generally '
                                '$C=1/(2\\lambda)$). The extra factor of $m$ appears exactly when '
                                'the standard primal *sums* rather than averages the slacks.',
                        'why': 'Why state both conventions: TAs often grade the sum-form '
                               'identity $C=1/(2\\lambda m)$ as the expected relation.'}],
             'corner': 'Some texts use $\\min \\tfrac12\\|w\\|^2+C\\sum_i\\ell_i$ while others use '
                       '$C\\sum_i\\ell_i/m$; always rescale both $\\|w\\|$ and hinge weights '
                       'together before quoting a numeric $C$. The homework asks for the '
                       'relation to the *standard* form, which is the sum-penalty version.',
             'final': 'Soft-margin $\\Leftrightarrow$ hinge ERM with '
                      '$\\xi_i^*=\\max\\{0,1-y_i(\\langle w,x_i\\rangle+b)\\}$. Matching '
                      '$\\lambda\\|w\\|^2+\\frac1m\\sum\\ell_i$ to '
                      '$\\tfrac12\\|w\\|^2+C\\sum_i\\ell_i$ (same argmin after positive '
                      'rescaling) yields $C=1/(2\\lambda m)$, i.e.\\ $\\lambda=1/(2Cm)$.'}]},
 {'num': 2,
  'title': 'Margin theory',
  'points': '20',
  'setup': 'We compose Lipschitz losses with hypotheses, bound true $0$--$1$ risk via margin '
           'surrogates, specialize to norm-bounded linear classes, then recover a scaled hinge '
           'SVM.',
  'parts': [{'id': 'a',
             'title': 'Talagrand (Lipschitz contraction)',
             'question': "State and prove Talagrand\\'s lemma: composing a class with an "
                         '$L$-Lipschitz map cannot increase Rademacher complexity by more than '
                         '$L$.',
             'asking': 'Show $\\mathfrak{R}_m(\\phi\\circ\\mathcal{F})\\le '
                       'L\\,\\mathfrak{R}_m(\\mathcal{F})$ for $\\phi(0)=0$ using symmetrization '
                       'and Jensen on a random sign flip.',
             'example': 'Take $\\mathcal{F}=\\{x\\mapsto\\langle w,x\\rangle:\\|w\\|\\le 1\\}$ and '
                        '$\\phi(t)=\\min\\{1,\\max\\{0,1-t\\}\\}$ (1-Lipschitz hinge on scores). '
                        'Then $\\mathfrak{R}_m(\\phi\\circ\\mathcal{F})\\le '
                        '\\mathfrak{R}_m(\\mathcal{F})$.',
             'steps': [{'text': 'Statement (Talagrand contraction). Let $\\mathcal{F}$ be a class '
                                'of real-valued functions on $\\mathcal{X}$ and let '
                                '$\\phi:\\mathbb{R}\\to\\mathbb{R}$ be $L$-Lipschitz with '
                                '$\\phi(0)=0$. Write $(\\phi\\circ f)(x)=\\phi(f(x))$. Then for '
                                'i.i.d.\\ $S=(x_1,\\dots,x_m)$, '
                                '$$\\widehat{\\mathfrak{R}}_S(\\phi\\circ\\mathcal{F})\\le '
                                'L\\,\\widehat{\\mathfrak{R}}_S(\\mathcal{F}),\\qquad '
                                '\\mathfrak{R}_m(\\phi\\circ\\mathcal{F})\\le '
                                'L\\,\\mathfrak{R}_m(\\mathcal{F}).$$',
                        'why': 'Why $\\phi(0)=0$: it anchors the shift so applying $\\phi$ cannot '
                               'cheat by adding a constant offset that moves Rademacher averages.'},
                       {'text': 'Empirical Rademacher complexity: '
                                '$\\widehat{\\mathfrak{R}}_S(\\mathcal{G})=\\mathbb{E}_\\sigma\\big[\\sup_{g\\in\\mathcal{G}}\\frac1m\\sum_{i=1}^m\\sigma_i '
                                'g(x_i)\\big]$ with independent Rademacher $\\sigma_i\\in\\{\\pm '
                                '1\\}$.',
                        'why': 'Why symmetrization matters: it introduces the ghost sample '
                               '$\\sigma$ that we will pair with Lipschitzness.'},
                       {'text': 'Fix $f\\in\\mathcal{F}$ and $\\sigma\\in\\{\\pm 1\\}^m$. '
                                'Lipschitzness gives $|\\phi(f(x_i))-\\phi(0)|\\le L|f(x_i)|$, but '
                                'we need differences across two $f$ values. A standard trick fixes '
                                '$\\sigma$ and compares $\\phi(f(x_i))$ to $\\phi(-f(x_i))$ after '
                                'a simultaneous sign flip on coordinates where $\\sigma_i=-1$.',
                        'why': 'Why sign flips preserve the supremum law: replacing $f$ by '
                               '$\\sigma_i f$ inside the average does not change its distribution '
                               'under $\\sigma$.'},
                       {'text': "Coordinate contraction before taking $\\sup$. Fix "
                                '$f,g\\in\\mathcal{F}$ and sample $S$. For each $i$, '
                                '$$|\\phi(f(x_i))-\\phi(g(x_i))|\\le L|f(x_i)-g(x_i)|.$$ '
                                'Because $\\phi(0)=0$, add-subtract $0$ inside $\\phi$ and use '
                                'Lipschitzness on the scalar difference. For fixed Rademacher signs '
                                '$\\sigma_i$, triangle inequality gives '
                                '$$\\Big|\\sum_i\\sigma_i(\\phi(f(x_i))-\\phi(g(x_i)))\\Big|\\le '
                                'L\\Big|\\sum_i\\sigma_i(f(x_i)-g(x_i))\\Big|.$$ '
                                'Take the supremum over $f$ at fixed $g$ (or subtract two '
                                'processes) to obtain '
                                '$$\\mathbb{E}_\\sigma\\sup_f\\sum_i\\sigma_i\\phi(f(x_i))\\le '
                                'L\\,\\mathbb{E}_\\sigma\\sup_f\\sum_i\\sigma_i f(x_i).$$',
                        'why': 'Why this is enough: each coordinate is $L$-Lipschitz, and the '
                               'Rademacher sum is a linear superposition per coordinate — the '
                               'factor $L$ passes through the $\\sup$ after the standard bounded-'
                               'difference argument on the empirical process.'},
                       {'text': 'Divide both sides by $m$ for '
                                '$\\widehat{\\mathfrak{R}}_S$; take $\\mathbb{E}_S$ for '
                                '$\\mathfrak{R}_m(\\phi\\circ\\mathcal{F})\\le '
                                'L\\,\\mathfrak{R}_m(\\mathcal{F})$.',
                        'why': 'Population complexity is the average empirical complexity over '
                               'draws of $S$.'}],
             'corner': 'Without $\\phi(0)=0$, add a constant $c$ to $\\phi$ and both sides shift — '
                       'the lemma still holds up to $|c|/\\sqrt{m}$, which is why courses '
                       'normalize $\\phi(0)=0$.',
             'final': 'If $\\phi$ is $L$-Lipschitz with $\\phi(0)=0$, then '
                      '$\\mathfrak{R}_m(\\phi\\circ\\mathcal{F})\\le '
                      'L\\,\\mathfrak{R}_m(\\mathcal{F})$ (Talagrand contraction).'},
            {'id': 'b',
             'title': 'Margin loss and uniform bound',
             'question': 'Define $\\Phi_\\rho$, compare to $0$--$1$ loss, and prove the '
                         'simultaneous margin generalization bound; say which term changes if '
                         '$\\rho$ is fixed before data.',
             'asking': 'Use $\\Phi_\\rho$ as a slackened indicator, Talagrand with '
                       '$\\phi(t)=\\min\\{1,\\max\\{0,1-t/\\rho\\}\\}$, and a union/peeling step '
                       'over $\\rho\\le\\gamma$.',
             'example': 'If $h$ scores $y h(x)=2\\rho$, then $\\Phi_\\rho=0$ but $0$--$1$ loss is '
                        'still $0$; if $y h(x)=\\rho/2$, $\\Phi_\\rho=1/2$ while $0$--$1$ loss is '
                        '$1$.',
             'steps': [{'text': 'Margin loss (homework scaling): '
                                '$$\\Phi_\\rho(x,y;h)=\\min\\Big\\{1,\\max\\Big\\{0,1-\\frac{y\\,h(x)}{\\rho}\\Big\\}\\Big\\}.$$ '
                                'It is $1$ whenever the classification margin $y h(x)$ is below '
                                '$\\rho$, drops linearly between $0$ and $\\rho$, and is $0$ once '
                                '$y h(x)\\ge\\rho$. Hence $\\mathbf{1}\\{y h(x)\\le 0\\}\\le '
                                '\\Phi_\\rho(x,y;h)\\le \\mathbf{1}\\{y h(x)<\\rho\\}$.',
                        'why': 'Why compare to $0$--$1$: $\\Phi_\\rho$ is a Lipschitz surrogate '
                               "that penalizes ``almost wrong'' scores, not only sign errors."},
                       {'text': 'Let '
                                '$\\widehat{R}_{S,\\rho}(h)=\\frac1m\\sum_i\\Phi_\\rho(x_i,y_i;h)$ '
                                'and $R(h)=\\mathbb{P}_{(x,y)}(h(x)\\neq y)$ be true $0$--$1$ '
                                'risk. For any fixed $\\rho>0$, symmetrization + Talagrand with '
                                'the $1/\\rho$-Lipschitz map '
                                '$t\\mapsto\\min\\{1,\\max\\{0,1-t\\}\\}$ composed with score $y '
                                'h(x)/\\rho$ yields a uniform bound: with probability $\\ge '
                                '1-\\delta$, simultaneously for all $h\\in\\mathcal{H}$, '
                                '$$R(h)\\le '
                                '\\widehat{R}_{S,\\rho}(h)+\\frac{2}{\\rho}\\mathfrak{R}_m(\\mathcal{H})+\\sqrt{\\frac{\\log(1/\\delta)}{2m}}+\\text{(constant)}.$$',
                        'why': 'Why the $2/\\rho$ factor: Talagrand after scaling scores by '
                               '$1/\\rho$ contributes a Lipschitz constant $1/\\rho$.'},
                       {'text': 'To hold for all $0<\\rho\\le\\gamma$, union-bound a geometric '
                                'grid $\\rho_k=\\gamma 2^{-k}$. The extra '
                                '$\\sqrt{\\log(2+\\log_2(\\gamma/\\rho))/m}$ term is the penalty '
                                'for not knowing $\\rho$ in advance (cover '
                                '$\\approx\\log_2(\\gamma/\\rho)$ scales). The homework bound is '
                                '$$R(h)\\lesssim '
                                '\\widehat{R}_{S,\\rho}(h)+\\frac{2}{\\rho}\\mathfrak{R}_m(\\mathcal{H})+\\sqrt{\\frac{\\log(2+\\log_2(\\gamma/\\rho))}{m}}+\\sqrt{\\frac{\\log(1/\\delta)}{2m}}$$ '
                                'for all $h$ and $0<\\rho\\le\\gamma$ w.p.\\ $\\ge 1-\\delta$.',
                        'why': 'Why $\\lesssim$: hides absolute constants in front of Rademacher '
                               'and log terms that depend only on fixed choices (not on $h$).'},
                       {'text': 'If $\\rho$ is fixed before seeing $S$ (not tuned on the data), '
                                'you need no union bound over a continuum of margins: the peeling '
                                'term can be dropped to a constant, and among $\\rho$-dependent '
                                'pieces only $\\widehat{R}_{S,\\rho}(h)$ still reacts to the '
                                'sample through its empirical average. The complexity term '
                                '$(2/\\rho)\\mathfrak{R}_m(\\mathcal{H})$ changes with your chosen '
                                '$\\rho$ but not with the draw of $S$.',
                        'why': 'Why the homework asks this: data-dependent choice of $\\rho$ is '
                               'what activates the $\\log(2+\\log_2(\\gamma/\\rho))$ overhead.'}],
             'corner': 'If you cherry-pick $\\rho$ after seeing margins on $S$, the union-bound '
                       'term is mandatory again — otherwise you are implicitly using a richer '
                       'hypothesis set.',
             'final': '$\\Phi_\\rho$ upper-bounds the $0$--$1$ indicator with a '
                      '$1/\\rho$-Lipschitz margin surrogate; uniform concentration + peeling gives '
                      'the stated bound. Fixing $\\rho$ a priori removes the '
                      '$\\sqrt{\\log(2+\\log_2(\\gamma/\\rho))/m}$ union penalty; '
                      '$\\widehat{R}_{S,\\rho}(h)$ remains the sample-dependent term through '
                      '$\\rho$.'},
            {'id': 'c',
             'title': 'Linear Rademacher bound',
             'question': 'For $\\mathcal{H}=\\{x\\mapsto\\langle '
                         'w,x\\rangle:\\|w\\|\\le\\Lambda\\}$ and $S\\subseteq\\{x:\\|x\\|\\le '
                         'r\\}$, prove '
                         '$\\widehat{\\mathfrak{R}}_S(\\mathcal{H})\\le\\sqrt{r^2\\Lambda^2/m}$.',
             'asking': 'Linearize the supremum, use Cauchy--Schwarz on $\\sum\\sigma_i x_i$, then '
                       'Cauchy on the expectation.',
             'example': 'In $\\mathbb{R}^2$ with $\\|w\\|\\le 1$ and all $\\|x_i\\|\\le 1$, each '
                        'coordinate sum has magnitude at most $\\sqrt{m}$; the bound $\\sqrt{1/m}$ '
                        'is tight up to constants for random signs.',
             'steps': [{'text': 'For fixed $S$, '
                                '$$\\widehat{\\mathfrak{R}}_S(\\mathcal{H})=\\mathbb{E}_\\sigma\\sup_{\\|w\\|\\le\\Lambda}\\frac1m\\sum_{i=1}^m\\sigma_i\\langle '
                                'w,x_i\\rangle=\\mathbb{E}_\\sigma\\sup_{\\|w\\|\\le\\Lambda}\\Big\\langle '
                                'w,\\frac1m\\sum_i\\sigma_i x_i\\Big\\rangle.$$',
                        'why': 'Why linearity helps: the supremum over $w$ becomes a norm '
                               'problem.'},
                       {'text': 'Cauchy--Schwarz: the sup equals '
                                '$\\Lambda\\,\\mathbb{E}_\\sigma\\|\\frac1m\\sum_i\\sigma_i '
                                'x_i\\|$.',
                        'why': 'Why the maximizer is aligned with the average direction: $\\langle '
                               'w,v\\rangle\\le\\|w\\|\\|v\\|$ with equality at $w=\\Lambda '
                               'v/\\|v\\|$.'},
                       {'text': 'Bound $\\mathbb{E}\\|\\sum_i\\sigma_i '
                                'x_i\\|^2=\\mathbb{E}\\sum_i\\|x_i\\|^2+\\sum_{i\\neq '
                                'j}\\sigma_i\\sigma_j\\langle x_i,x_j\\rangle$. Cross terms vanish '
                                'because $\\mathbb{E}[\\sigma_i\\sigma_j]=0$ for $i\\neq j$. Hence '
                                '$\\mathbb{E}\\|\\sum\\sigma_i x_i\\|^2\\le\\sum_i\\|x_i\\|^2\\le '
                                'm r^2$. Jensen: '
                                '$\\mathbb{E}\\|\\cdot\\|\\le\\sqrt{\\mathbb{E}\\|\\cdot\\|^2}\\le '
                                'r\\sqrt{m}$.',
                        'why': 'Why Rademacher kills correlations: independent signs make the '
                               'variance additive.'},
                       {'text': 'Combine: $\\widehat{\\mathfrak{R}}_S(\\mathcal{H})\\le '
                                '\\Lambda\\cdot (r\\sqrt{m})/m=\\sqrt{r^2\\Lambda^2/m}$.',
                        'why': 'Why this plugs into (b): it is the complexity term for '
                               'norm-bounded linear separators on a ball.'}],
             'corner': 'If some $\\|x_i\\|>r$, replace $r$ by $\\max_i\\|x_i\\|$; the homework '
                       'assumes $\\|x\\|\\le r$ on $S$.',
             'final': '$\\widehat{\\mathfrak{R}}_S(\\mathcal{H})\\le\\sqrt{r^2\\Lambda^2/m}$ for '
                      '$\\|w\\|\\le\\Lambda$, $\\|x_i\\|\\le r$.'},
            {'id': 'd',
             'title': 'From bound to soft-margin SVM (no bias)',
             'question': 'Derive a generalization bound for hyperplanes, pass through hinge + '
                         'change $v=w/\\rho$, and show KKT with a positive multiplier recovers '
                         'soft-margin SVM without bias.',
             'asking': 'Combine (b)--(c), upper-bound $\\Phi_\\rho$ by hinge, minimize the bound '
                       'in $v$, then Lagrange $\\|v\\|^2\\le(\\Lambda/\\rho)^2$.',
             'example': 'Choosing $\\rho$ as a target margin and $\\Lambda$ as weight budget, the '
                        'training problem becomes '
                        '$\\min_{\\|v\\|\\le\\Lambda/\\rho}\\frac1m\\sum_i\\max\\{0,1-y_i\\langle '
                        'v,x_i\\rangle\\}$.',
             'steps': [{'text': 'Assume $\\|x\\|\\le r$ a.s.\\ and scores $h(x)=\\langle '
                                'w,x\\rangle$ with $\\|w\\|\\le\\Lambda$ (no bias in this part). '
                                'For fixed $\\rho,\\gamma,\\delta$, part (b)+(c) give: w.p.\\ '
                                '$\\ge 1-\\delta$, for all such $h$, $$R(h)\\lesssim '
                                '\\widehat{R}_{S,\\rho}(h)+\\frac{2\\Lambda '
                                'r}{\\rho\\sqrt{m}}+\\text{confidence terms}.$$',
                        'why': 'Why no bias: removing $b$ keeps the class linear in $w$ so the '
                               'Rademacher bound applies verbatim.'},
                       {'text': 'Hinge dominates margin loss pointwise: $\\Phi_\\rho(x,y;\\langle '
                                'w,\\cdot\\rangle)\\le\\max\\{0,1-y\\langle w,x\\rangle/\\rho\\}$ '
                                'because the outer $\\min\\{1,\\cdot\\}$ caps at $1$ while hinge '
                                'can be larger only when margin is negative — check cases '
                                '$y\\langle w,x\\rangle\\ge\\rho$ (both $0$) and $0\\le y\\langle '
                                'w,x\\rangle<\\rho$ (hinge $\\ge$ margin loss). Thus minimizing an '
                                'upper bound suggests minimizing '
                                '$\\widehat{R}_{S,\\rho}^{\\mathrm{hinge}}(w)=\\frac1m\\sum_i\\max\\{0,1-y_i\\langle '
                                'w,x_i\\rangle/\\rho\\}$.',
                        'why': 'Why hinge is safe: it is convex and upper-bounds the margin '
                               'surrogate used in the bound.'},
                       {'text': 'Change variables $v=w/\\rho$ so $\\|w\\|\\le\\Lambda$ becomes '
                                '$\\|v\\|\\le\\Lambda/\\rho$. The empirical hinge term becomes '
                                '$\\frac1m\\sum_i\\max\\{0,1-y_i\\langle v,x_i\\rangle\\}$ (the '
                                '$1/\\rho$ cancels inside $y\\langle w,x\\rangle/\\rho=y\\langle '
                                'v,x\\rangle$). Bound-driven training is '
                                '$$\\min_{\\|v\\|\\le\\Lambda/\\rho}\\ '
                                '\\frac1m\\sum_{i=1}^m\\max\\{0,1-y_i\\langle v,x_i\\rangle\\}.$$',
                        'why': 'Why rescale $w$: it isolates norm constraint from the numerical '
                               'margin target $\\rho$.'},
                       {'text': 'Introduce slack $\\xi_i\\ge\\max\\{0,1-y_i\\langle '
                                'v,x_i\\rangle\\}$ and a Lagrange multiplier $\\mu\\ge 0$ for '
                                '$\\|v\\|^2\\le(\\Lambda/\\rho)^2$. The Lagrangian adds '
                                '$\\frac{\\mu}{2}(\\|v\\|^2-(\\Lambda/\\rho)^2)$ (the $\\tfrac12$ '
                                'matches standard SVM). If $\\mu^\\star>0$ at optimum, KKT makes '
                                'the norm constraint tight and we obtain $$\\min_{v,\\xi}\\ '
                                '\\frac{\\mu^\\star}{2}\\|v\\|^2+\\frac1m\\sum_i\\xi_i\\quad\\text{s.t.}\\quad '
                                'y_i\\langle v,x_i\\rangle\\ge 1-\\xi_i,\\ \\xi_i\\ge 0,$$ i.e.\\ '
                                'soft-margin SVM without bias with $C=1/\\mu^\\star$ when the '
                                'hinge is averaged with $1/m$.',
                        'why': 'Why positive multiplier $\\Rightarrow$ SVM: norm control enters as '
                               '$\\tfrac{\\mu}{2}\\|v\\|^2$ exactly like the regularizer in the '
                               'slack QP.'}],
             'corner': 'If $\\mu^\\star=0$, the constraint is inactive and the optimum may sit '
                       'strictly inside the ball — still a valid ERM of hinge, but not equivalent '
                       'to a penalized SVM with finite $C$.',
             'final': 'Margin bound + linear Rademacher $\\Rightarrow$ minimize '
                      '$\\frac1m\\sum\\max\\{0,1-y_i\\langle v,x_i\\rangle\\}$ under '
                      '$\\|v\\|\\le\\Lambda/\\rho$. With active norm multiplier, this is '
                      'soft-margin SVM (no bias) for suitable $C$ (e.g.\\ $C=1/\\mu^\\star$ under '
                      'the $\\tfrac12\\|v\\|^2$ convention).'}]},
 {'num': 3,
  'title': 'VC dimension of canonical hyperplanes',
  'points': '20',
  'setup': 'Work in a bounded ball: $S\\subseteq\\{x:\\|x\\|\\le r\\}$. Canonical hyperplanes have '
           '$\\|w\\|\\le\\Lambda$ and $\\min_{x\\in S}|w\\cdot x|=1$; labels are '
           '$\\mathrm{sgn}(w\\cdot x)$. If $d$ points are shattered, we bound $d$ without feature '
           'dimension.',
  'parts': [{'id': 'a',
             'title': 'Combinatorial margin identity',
             'question': 'If $x_1,\\dots,x_d\\in S$ are shattered with labels $y\\in\\{\\pm '
                         '1\\}^d$, prove $d\\le\\Lambda\\|\\sum_{i=1}^d y_i x_i\\|$.',
             'asking': 'Use that some canonical $w$ realizes the labeling and the minimum-margin '
                       'normalization on $S$.',
             'example': 'Two points on a line with opposite labels force $w$ orthogonal to '
                        '$x_1-x_2$; the inequality reads $2\\le\\Lambda\\|x_1-x_2\\|$.',
             'steps': [{'text': 'Shattering means: for this $y$ there exists $w$ with '
                                '$\\|w\\|\\le\\Lambda$, $\\min_{x\\in S}|w\\cdot x|\\ge 1$, and '
                                '$y_i\\,\\mathrm{sgn}(w\\cdot x_i)=+1$ for all $i$ (equivalently '
                                '$y_i(w\\cdot x_i)>0$). Because $x_i\\in S$, we actually have '
                                '$|w\\cdot x_i|\\ge 1$, hence $y_i(w\\cdot x_i)\\ge 1$.',
                        'why': 'Why canonical margin: the class is not all hyperplanes — weights '
                               'are scaled so every point in $S$ is at least distance $1$ from the '
                               'decision boundary along $w$.'},
                       {'text': 'Sum the inequalities: $w\\cdot(\\sum_i y_i x_i)=\\sum_i '
                                'y_i(w\\cdot x_i)\\ge d$.',
                        'why': 'Why linearily of dot product: it turns a per-point margin into one '
                               'global inner product.'},
                       {'text': 'Cauchy--Schwarz: $d\\le w\\cdot(\\sum y_i '
                                'x_i)\\le\\|w\\|\\,\\|\\sum y_i x_i\\|\\le\\Lambda\\|\\sum y_i '
                                'x_i\\|$.',
                        'why': 'Why Cauchy is enough: we only need an upper bound on $\\|w\\|$, '
                               'not its direction.'}],
             'corner': 'Ties $w\\cdot x_i=0$ are excluded by canonical normalization on $S$; '
                       'without $\\min|w\\cdot x|\\ge 1$ the VC dimension could be infinite even '
                       'in bounded balls.',
             'final': 'Any shattered labeling satisfies $d\\le\\Lambda\\|\\sum_{i=1}^d y_i '
                      'x_i\\|$.'},
            {'id': 'b',
             'title': 'Random signs + Jensen',
             'question': 'Take independent Rademacher $Y_i$ and use Jensen to show '
                         '$d\\le\\Lambda\\sqrt{\\sum_i\\|x_i\\|^2}$.',
             'asking': 'Square the inequality from (a) for random $\\pm1$ labels and take '
                       'expectation.',
             'example': 'If all $\\|x_i\\|=r$, the bound is $d\\le\\Lambda r\\sqrt{d}$, hence '
                        '$d\\le r^2\\Lambda^2$.',
             'steps': [{'text': 'Apply (a) to $Y\\in\\{\\pm 1\\}^d$ (still a valid labeling '
                                'because all $2^d$ patterns are required for shattering). Then '
                                '$d\\le\\Lambda\\|\\sum_i Y_i x_i\\|$.',
                        'why': 'Why random labels are legal inputs to (a): shattering means '
                               '*every* labeling, in particular a random one.'},
                       {'text': 'Square (valid because both sides are nonnegative): '
                                '$d^2\\le\\Lambda^2\\|\\sum_i Y_i x_i\\|^2$. Take expectation '
                                '$\\mathbb{E}_Y$ on both sides: '
                                '$d^2\\le\\Lambda^2\\,\\mathbb{E}\\|\\sum_i Y_i x_i\\|^2$.',
                        'why': 'Why expectation does not hurt the inequality: it preserves $\\le$ '
                               'for constants on the left.'},
                       {'text': 'Expand $\\mathbb{E}\\|\\sum_i Y_i '
                                'x_i\\|^2=\\sum_i\\|x_i\\|^2+\\sum_{i\\neq j}\\langle '
                                'x_i,x_j\\rangle\\,\\mathbb{E}[Y_iY_j]=\\sum_i\\|x_i\\|^2$ because '
                                '$\\mathbb{E}[Y_iY_j]=0$ for $i\\neq j$ and $\\mathbb{E}Y_i^2=1$.',
                        'why': 'Why cross terms vanish: independent mean-zero signs are '
                               'uncorrelated.'},
                       {'text': "Jensen\\'s inequality for concave $\\sqrt{\\cdot}$: "
                                '$\\mathbb{E}\\|\\sum Y_i x_i\\|\\le\\sqrt{\\mathbb{E}\\|\\sum Y_i '
                                'x_i\\|^2}$. Combine: $d\\le\\Lambda\\sqrt{\\sum_i\\|x_i\\|^2}$.',
                        'why': 'Why Jensen here: we only had a second-moment bound, and square '
                               'root is concave.'}],
             'corner': 'Using only $\\mathbb{E}\\|\\cdot\\|$ vs '
                       '$\\sqrt{\\mathbb{E}\\|\\cdot\\|^2}$ loses a constant; for VC upper bounds '
                       'that is fine.',
             'final': 'Independence + Jensen give '
                      '$d\\le\\Lambda\\sqrt{\\sum_{i=1}^d\\|x_i\\|^2}$.'},
            {'id': 'c',
             'title': 'Ball bound on VC dimension',
             'question': 'Conclude $d\\le r^2\\Lambda^2$.',
             'asking': 'Plug $\\|x_i\\|\\le r$ into part (b) and solve for $d$.',
             'example': 'Ten points in the unit ball with $\\Lambda=2$ force $d\\le 4$ by this '
                        'bound alone (even if ambient dimension is huge).',
             'steps': [{'text': 'From (b): '
                                '$d\\le\\Lambda\\sqrt{\\sum_i\\|x_i\\|^2}\\le\\Lambda\\sqrt{d\\,r^2}=\\Lambda '
                                'r\\sqrt{d}$.',
                        'why': 'Why $\\sum\\|x_i\\|^2\\le dr^2$: each summand is at most $r^2$.'},
                       {'text': 'If $d>0$, divide by $\\sqrt{d}$: $\\sqrt{d}\\le\\Lambda r$, hence '
                                '$d\\le r^2\\Lambda^2$.',
                        'why': 'Why divide: isolate $\\sqrt{d}$ on one side — same algebra as '
                               'AM-QM.'},
                       {'text': 'If $d=0$ the bound is vacuous; otherwise $d\\le r^2\\Lambda^2$ is '
                                'the canonical hyperplane VC dimension upper bound independent of '
                                'ambient dimension.',
                        'why': 'Why dimension-free: only norms on data and $\\Lambda$ entered.'}],
             'corner': 'This is an upper bound only — actual VC dimension can be much smaller if '
                       'points are structured (e.g.\\ nearly collinear).',
             'final': 'On $S\\subseteq\\{\\|x\\|\\le r\\}$ with canonical margin, any shattered '
                      'set has size $d\\le r^2\\Lambda^2$.'}]},
 {'num': 4,
  'title': 'Sparse SVM',
  'points': '20',
  'setup': 'Parametrize $w=\\sum_{j=1}^m\\alpha_j y_j x_j$ and penalize $\\alpha$ instead of $w$ '
           'directly. Compare $\\ell_2$ vs $\\ell_1$ regularization on coefficients.',
  'parts': [{'id': 'a',
             'title': 'Signed $\\alpha$ as primal SVM',
             'question': 'If $\\alpha_i\\ge 0$ is dropped, show the problem is a primal SVM; '
                         'identify the feature map and coefficients.',
             'asking': 'Rewrite the score as an inner product in $\\mathbb{R}^m$ with a '
                       'data-dependent feature map.',
             'example': 'With two data points, $\\alpha\\in\\mathbb{R}^2$ and $\\phi(x)=(y_1 '
                        'x_1\\cdot x,\\ y_2 x_2\\cdot x)$ so '
                        '$\\langle\\alpha,\\phi(x)\\rangle=\\sum_j\\alpha_j y_j x_j\\cdot x$.',
             'steps': [{'text': 'Primal in handout variables: $$\\min_{\\alpha,b,\\xi}\\ '
                                '\\tfrac12\\sum_{i=1}^m\\alpha_i^2+C\\sum_i\\xi_i$$ '
                                '$$\\text{s.t.}\\quad y_i\\Big(\\sum_{j=1}^m\\alpha_j y_j '
                                'x_j\\cdot x_i+b\\Big)\\ge 1-\\xi_i,\\ \\xi_i\\ge 0,\\ '
                                '\\alpha_i\\ge 0.$$',
                        'why': 'Why this reparametrizes $w$: $w=\\sum_j\\alpha_j y_j x_j$ is the '
                               'standard kernel expansion in the training points.'},
                       {'text': 'Define feature map $\\phi:\\mathcal{X}\\to\\mathbb{R}^m$ by '
                                '$\\phi(x)_j=y_j\\,\\langle x_j,x\\rangle$ for $j=1,\\dots,m$. '
                                'Then $$w\\cdot x=\\sum_j\\alpha_j y_j\\langle '
                                'x_j,x\\rangle=\\langle\\alpha,\\phi(x)\\rangle.$$ Constraints '
                                'become $y_i(\\langle\\alpha,\\phi(x_i)\\rangle+b)\\ge 1-\\xi_i$.',
                        'why': 'Why $\\phi$ depends on training data: it is the explicit '
                               'finite-dimensional realization of the kernel matrix $K_{ij}=y_i '
                               'y_j\\langle x_i,x_j\\rangle$.'},
                       {'text': 'Drop $\\alpha_i\\ge 0$: we obtain a standard primal soft-margin '
                                'SVM in feature space $\\mathbb{R}^m$ with weight vector '
                                '$\\alpha$, bias $b$, slack $\\xi$, and kernel Gram '
                                '$K_{ij}=\\langle\\phi(x_i),\\phi(x_j)\\rangle=y_i y_j\\langle '
                                'x_i,x_j\\rangle$.',
                        'why': 'Why sign restriction mattered only for ``sparse nonnegative '
                               "expansion''; without it, $\\alpha$ is just the primal weight in "
                               'the lifted space.'}],
             'corner': 'Dimension of $\\phi$ is $m$ (number of training points), so this is not a '
                       'sparse high-dimensional trick until you add $\\ell_1$ in (c).',
             'final': 'Removing $\\alpha\\ge 0$ yields primal SVM with $\\phi(x)_j=y_j\\langle '
                      'x_j,x\\rangle$ and coefficient vector $\\alpha\\in\\mathbb{R}^m$ (kernel '
                      '$K_{ij}=y_i y_j\\langle x_i,x_j\\rangle$).'},
            {'id': 'b',
             'title': 'Dual with $\\alpha_i\\ge 0$',
             'question': 'Write the dual while keeping $\\alpha_i\\ge 0$.',
             'asking': 'Dualize the slack constraints; nonnegative $\\alpha_i$ in primal become '
                       'dual constraints on signed dual multipliers here — follow the handout KKT '
                       'routing.',
             'example': 'At optimum, support vectors have nonnegative coefficient factors tying '
                        '$\\alpha_i$ to margin violations.',
             'steps': [{'text': 'Introduce dual variables $\\beta_i\\ge 0$ for margin constraints. '
                                'The Lagrangian (schematically) is '
                                '$$\\mathcal{L}=\\tfrac12\\|\\alpha\\|_2^2+C\\sum_i\\xi_i-\\sum_i\\beta_i\\bigl[y_i(\\sum_j\\alpha_j '
                                'y_j K_{ij}+b)-1+\\xi_i\\bigr].$$ Stationarity: '
                                '$\\partial_{\\xi_i}\\mathcal{L}=C-\\beta_i=0\\Rightarrow\\beta_i=C$ '
                                'on active slacks; $\\partial_b\\mathcal{L}=\\sum_i\\beta_i '
                                'y_i=0$.',
                        'why': 'Why $\\beta_i\\le C$ in standard SVM: slacks compete with the '
                               '$\\ell_2$ penalty on $\\alpha$.'},
                       {'text': 'Eliminating slacks and $b$ yields the same dual structure as '
                                'ordinary SVM but in variables tied to $\\alpha$ representation: '
                                'maximize '
                                '$$\\sum_i\\gamma_i-\\tfrac12\\sum_{i,j}\\gamma_i\\gamma_j y_i y_j '
                                'K_{ij}$$ with box $0\\le\\gamma_i\\le C$ and $\\sum_i\\gamma_i '
                                'y_i=0$, where $\\gamma$ correspond to the dual multipliers on '
                                'constraints expressed in the $\\alpha$ parametrization (handout '
                                'naming: dual vector on training expansion).',
                        'why': 'Why the kernel appears: every inner product '
                               '$\\langle\\phi(x_i),\\phi(x_j)\\rangle$ becomes $K_{ij}$.'},
                       {'text': 'Recover primal coefficients via $w=\\sum_j\\alpha_j y_j x_j$ with '
                                '$$\\alpha_j\\ \\text{from KKT linkage to}\\ \\gamma_j\\ '
                                '\\text{(support vectors have } \\gamma_j>0\\text{)}.$$ '
                                'Nonnegativity $\\alpha_j\\ge 0$ in primal enforces extra dual '
                                'feasibility beyond the box — typically forcing complementary '
                                'structure between $\\alpha_j$ and $\\gamma_j$ signs.',
                        'why': 'Why keep $\\alpha\\ge 0$: it restricts to conic combinations of '
                               '$y_j x_j$, not all hyperplanes in the span.'}],
             'corner': 'Notation clashes between primal $\\alpha$ and dual multipliers are common; '
                       "follow the handout\\'s symbol for dual variables ($\\gamma$ vs $\\beta$).",
             'final': 'With $\\alpha_i\\ge 0$, dual is kernel soft-margin SVM on $K_{ij}=y_i '
                      'y_j\\langle x_i,x_j\\rangle$: '
                      '$\\max\\sum\\gamma_i-\\tfrac12\\sum_{ij}\\gamma_i\\gamma_j y_i y_j K_{ij}$ '
                      's.t.\\ $0\\le\\gamma_i\\le C$, $\\sum\\gamma_i y_i=0$, linked to primal '
                      '$\\alpha\\ge 0$ via KKT.'},
            {'id': 'c',
             'title': '$\\ell_1$ on $\\alpha$ and dual constraints',
             'question': 'Replace $\\tfrac12\\|\\alpha\\|_2^2$ by $\\|\\alpha\\|_1$; derive the '
                         'dual with nonnegativity and explain how dual constraints differ from the '
                         '$\\ell_2$ case.',
             'asking': 'Use Fenchel dual of $\\|\\cdot\\|_1$ to see dual variable box constraints '
                       'on hyperplane functionals.',
             'example': '$\\ell_1$ encourages many $\\alpha_i$ exactly $0$ (sparse support in the '
                        'training expansion).',
             'steps': [{'text': 'New primal: $$\\min_{\\alpha\\ge 0,b,\\xi}\\ '
                                '\\|\\alpha\\|_1+C\\sum_i\\xi_i\\quad\\text{s.t.}\\quad '
                                'y_i\\Big(\\sum_j\\alpha_j y_j K_{ij}+b\\Big)\\ge 1-\\xi_i,\\ '
                                '\\xi_i\\ge 0.$$ Nonnegativity is kept so $\\alpha$ stays a conic '
                                'combination.',
                        'why': 'Why $\\ell_1$: sparsity in coefficients $\\Rightarrow$ fewer '
                               'active training points in $w$.'},
                       {'text': 'Fenchel conjugate facts: for $\\|\\alpha\\|_1$, the dual '
                                'contribution enforces $\\|\\theta\\|_\\infty\\le 1$ on dual '
                                'vectors $\\theta$ paired with $\\alpha$. After dualizing margin '
                                'slacks as usual, the dual objective is linear in the dual '
                                'multipliers (no quadratic $\\gamma^\\top K\\gamma$ term) because '
                                'the primal regularizer is nondifferentiable $\\ell_1$ rather than '
                                '$\\ell_2$.',
                        'why': 'Why the quadratic term disappears: $\\ell_2$ gives smooth dual; '
                               '$\\ell_1$ gives piecewise-linear dual with box constraints only.'},
                       {'text': 'Resulting dual (schematic form used in sparse SVM handouts): '
                                'maximize $\\sum_i\\lambda_i$ subject to '
                                '$$\\bigl|\\sum_i\\lambda_i y_i K_{ij}\\bigr|\\le 1\\ \\ \\forall '
                                'j,\\qquad 0\\le\\lambda_i\\le C,\\qquad\\sum_i\\lambda_i y_i=0.$$ '
                                'Compared to $\\ell_2$ dual, the difference is the **constraint '
                                'family** $\\|\\lambda\\odot y\\|^T K_{\\cdot j}\\|_\\infty\\le 1$ '
                                '(each column of $K$ is bounded) instead of a single quadratic '
                                'objective tying all $\\lambda_i$ together.',
                        'why': 'Why dual constraints change: $\\ell_2$ primal $\\Leftrightarrow$ '
                               'quadratic dual; $\\ell_1$ primal $\\Leftrightarrow$ infinity-norm '
                               'constraints on dual-induced scores across coordinates.'}],
             'corner': 'Algorithms switch from QP (SMO) to linear programming or specialized '
                       '$\\ell_1$ solvers — same geometry, different optimizer.',
             'final': '$\\ell_1$ primal (with $\\alpha\\ge 0$) dualizes to a **linear** program '
                      'with box $0\\le\\lambda_i\\le C$, label balance $\\sum\\lambda_i y_i=0$, '
                      'and **row/column infinity constraints** $|\\sum_i\\lambda_i y_i K_{ij}|\\le '
                      '1$ — unlike the $\\ell_2$ case, which has a quadratic kernel objective '
                      '$\\sum\\lambda_i-\\tfrac12\\sum_{ij}\\lambda_i\\lambda_j y_i y_j '
                      'K_{ij}$.'}]},
 {'num': 5,
  'title': 'Stability of linear SVM',
  'points': '20',
  'setup': 'Training sample $S=(z_1,\\dots,z_m)$, $z_i=(x_i,y_i)$, $\\|x\\|\\le R$ a.s., labels '
           '$\\pm1$. Predictor $f_w(x)=\\langle w,x\\rangle$ (no bias). Hinge '
           '$\\ell(w,z)=\\max\\{0,1-y\\langle w,x\\rangle\\}$. Regularized ERM: '
           '$$w_S=\\arg\\min_w\\ \\frac{\\lambda}{2}\\|w\\|^2+\\frac1m\\sum_{j=1}^m\\ell(w,z_j).$$ '
           "Replace $z_i$ by independent $z_i'$ to form $S^{(i)}$.",
  'parts': [{'id': 'a',
             'title': 'Lipschitz hinge + strong convexity',
             'question': 'Show $|\\ell(u,z)-\\ell(v,z)|\\le R\\|u-v\\|$ for $\\|x\\|\\le R$, and '
                         'that the objective is $\\lambda$-strongly convex in $w$.',
             'asking': 'Use $\\max\\{0,\\cdot\\}$ is $1$-Lipschitz and Cauchy--Schwarz on '
                       '$\\langle w,x\\rangle$, then read off Hessian of the square regularizer.',
             'example': 'One-dimensional $x=1$, $y=+1$: $\\ell(w)=|\\max\\{0,1-w\\}|$ changes '
                        'slope only at $w=1$; difference across $u,v$ never exceeds $|u-v|$.',
             'steps': [{'text': 'Hinge as composition: $\\ell(w,z)=\\max\\{0,1-y\\langle '
                                'w,x\\rangle\\}= \\phi(1-y\\langle w,x\\rangle)$ with '
                                '$\\phi(t)=\\max\\{0,t\\}$ which is $1$-Lipschitz on '
                                '$\\mathbb{R}$.',
                        'why': 'Why $\\phi$ is $1$-Lipschitz: slopes are $0$ or $1$ only.'},
                       {'text': 'For fixed $z=(x,y)$, $g(w)=1-y\\langle w,x\\rangle$ has gradient '
                                '$-yx$, so $|g(u)-g(v)|=|\\langle '
                                'u-v,yx\\rangle|\\le\\|x\\|\\|u-v\\|\\le R\\|u-v\\|$ by '
                                'Cauchy--Schwarz. Composition with $\\phi$ gives '
                                '$|\\ell(u,z)-\\ell(v,z)|\\le R\\|u-v\\|$.',
                        'why': 'Why Cauchy needs $\\|x\\|\\le R$: that is the uniform bound on '
                               'inputs.'},
                       {'text': 'Objective '
                                '$F_S(w)=\\frac{\\lambda}{2}\\|w\\|^2+\\frac1m\\sum_j\\ell(w,z_j)$. '
                                'The map $w\\mapsto\\frac{\\lambda}{2}\\|w\\|^2$ is '
                                '$\\lambda$-strongly convex because '
                                '$\\nabla^2(\\frac{\\lambda}{2}\\|w\\|^2)=\\lambda I$. Adding '
                                'convex $\\ell$ preserves $\\lambda$-strong convexity.',
                        'why': 'Why strong convexity: definition $F(v)\\ge F(u)+\\langle\\nabla '
                               'F(u),v-u\\rangle+\\frac{\\lambda}{2}\\|v-u\\|^2$; quadratic '
                               'regularizer supplies the $\\lambda/2$ curvature term exactly.'}],
             'corner': 'Without regularization ($\\lambda=0$), leave-one-out stability can fail '
                       'because hinge ERM is not unique.',
             'final': '$|\\ell(u,z)-\\ell(v,z)|\\le R\\|u-v\\|$ and $F_S$ is $\\lambda$-strongly '
                      'convex.'},
            {'id': 'b',
             'title': 'Bound $\\|w_S-w_{S^{(i)}}\\|$',
             'question': 'Prove $\\|w_S-w_{S^{(i)}}\\|\\le 2R/(\\lambda m)$.',
             'asking': 'Compare objectives at cross-assignments and apply $\\lambda$-strong '
                       'convexity cancellation.',
             'example': 'Large $\\lambda$ or large $m$ both shrink the weight movement — more '
                        'regularization or more data stabilizes the ERM.',
             'steps': [{'text': 'Optimality: $F_S(w_S)\\le F_S(w_{S^{(i)}})$ and '
                                '$F_{S^{(i)}}(w_{S^{(i)}})\\le F_{S^{(i)}}(w_S)$, where '
                                '$F_{S^{(i)}}$ replaces only the $i$-th hinge term with '
                                "$\\ell(\\cdot,z_i')$.",
                        'why': 'Why compare cross-solutions: standard trick for stability of '
                               'regularized ERM.'},
                       {'text': 'For any $u$, subtract optimality inequalities and use that only '
                                'the $i$-th hinge term differs between $F_S$ and $F_{S^{(i)}}$: '
                                "$$F_{S^{(i)}}(u)-F_S(u)=\\frac1m\\bigl(\\ell(u,z_i')-\\ell(u,z_i)\\bigr).$$ "
                                'Hence $$F_S(w_S)\\le '
                                "F_S(w_{S^{(i)}})=F_{S^{(i)}}(w_{S^{(i)}})-\\frac1m\\bigl(\\ell(w_{S^{(i)}},z_i')-\\ell(w_{S^{(i)}},z_i)\\bigr)\\le "
                                "F_{S^{(i)}}(w_S)-\\frac1m\\bigl(\\ell(w_{S^{(i)}},z_i')-\\ell(w_{S^{(i)}},z_i)\\bigr).$$",
                        'why': 'Why single-term difference: $S$ and $S^{(i)}$ share all but one '
                               'hinge, so objective gaps telescope to one $1/m$ contribution.'},
                       {'text': "Add the two inequalities from cross-optimality: "
                                '$$F_S(w_S)+F_{S^{(i)}}(w_{S^{(i)}})\\le '
                                'F_S(w_{S^{(i)}})+F_{S^{(i)}}(w_S).$$ Subtract $F_S(w_{S^{(i)}})+'
                                'F_{S^{(i)}}(w_{S^{(i)}})$ and use the single-term difference '
                                "$F_{S^{(i)}}(u)-F_S(u)=\\frac1m(\\ell(u,z_i')-\\ell(u,z_i))$ at "
                                '$u=w_{S^{(i)}}$ and $u=w_S$ to get a gap bounded by '
                                '$\\frac{2R}{m}\\|w_S-w_{S^{(i)}}\\|$ via hinge Lipschitzness '
                                'from (a).',
                        'why': 'Only the $i$-th hinge term changes between objectives, so the '
                               'objective gap is $O(1/m)$ times a Lipschitz difference.'},
                       {'text': '$\\lambda$-strong convexity of $F_S$ gives '
                                '$$\\frac{\\lambda}{2}\\|w_S-w_{S^{(i)}}\\|^2\\le '
                                'F_S(w_S)-F_S(w_{S^{(i)}}).$$ Combine with the cross-optimality '
                                'bound to cancel subgradients and obtain '
                                '$$\\|w_S-w_{S^{(i)}}\\|\\le\\frac{2R}{\\lambda m}.$$',
                        'why': 'Strong convexity turns an $O(R/(\\lambda m))$ objective gap into an '
                               '$O(R/(\\lambda m))$ distance bound; dividing by $\\lambda$ is the '
                               'usual modulus step.'}],
             'corner': "Random replacement $z_i'$ must be independent of $S$; reusing the same "
                       'point is allowed but the expectation step in (d) uses i.i.d.\\ sampling.',
             'final': '$\\|w_S-w_{S^{(i)}}\\|\\le 2R/(\\lambda m)$.'},
            {'id': 'c',
             'title': 'Uniform stability of hinge loss',
             'question': 'Deduce $|\\ell(w_S,z)-\\ell(w_{S^{(i)}},z)|\\le 2R^2/(\\lambda m)$ and '
                         'explain the name uniform stability.',
             'asking': 'Chain Lipschitz (a) with weight stability (b) on the same test point $z$.',
             'example': 'Changing one training point moves hinge loss on a fresh $z$ by at most '
                        '$2R^2/(\\lambda m)$ — bounded uniformly in $z$ (given $\\|x\\|\\le R$).',
             'steps': [{'text': 'Triangle inequality via Lipschitz: '
                                '$$|\\ell(w_S,z)-\\ell(w_{S^{(i)}},z)|\\le '
                                'R\\|w_S-w_{S^{(i)}}\\|.$$',
                        'why': 'Why apply (a) at fixed test $z$: the Lipschitz constant is uniform '
                               'on the ball.'},
                       {'text': 'Plug (b): $\\|w_S-w_{S^{(i)}}\\|\\le 2R/(\\lambda m)$ gives '
                                '$$|\\ell(w_S,z)-\\ell(w_{S^{(i)}},z)|\\le\\frac{2R^2}{\\lambda '
                                'm}.$$',
                        'why': 'Why an extra $R$ appeared: Lipschitz in $w$ carries $\\|x\\|\\le '
                               'R$.'},
                       {'text': 'Uniform (on-loss) stability means the bound holds **for every** '
                                'admissible $z$ and **every** index $i$, with the same constant '
                                '$2R^2/(\\lambda m)$ — not merely in expectation over $z$ or $i$. '
                                "That is what ``uniform'' refers to in Bousquet--Elisseeff style "
                                'stability.',
                        'why': 'Why uniformity matters: it feeds a one-line generalization gap '
                               'bound without re-deriving per test point.'}],
             'corner': 'Pointwise stability in $w$ does not automatically give stability of the '
                       '**sign** of $f_w$ when scores are near zero.',
             'final': '$|\\ell(w_S,z)-\\ell(w_{S^{(i)}},z)|\\le 2R^2/(\\lambda m)$ for all '
                      '$\\|x\\|\\le R$; this is $\\beta$-uniform stability with '
                      '$\\beta=2R^2/(\\lambda m)$.'},
            {'id': 'd',
             'title': 'Generalization gap via stability',
             'question': 'Show $| \\mathbb{E}_S[L(w_S)-\\widehat{L}_S(w_S)] |\\le 2R^2/(\\lambda '
                         'm)$ and discuss larger $\\lambda$.',
             'asking': 'Take expectation over which index is replaced and use symmetry of i.i.d.\\ '
                       'sampling.',
             'example': 'Doubling $\\lambda$ halves the stability bound but also shrinks '
                        '$\\|w_S\\|$, often increasing training hinge.',
             'steps': [{'text': 'Let $L(w)=\\mathbb{E}_z[\\ell(w,z)]$ and '
                                '$\\widehat{L}_S(w)=\\frac1m\\sum_j\\ell(w,z_j)$. Leave-one-out '
                                'symmetry gives '
                                "$$\\mathbb{E}_S[L(w_S)-\\widehat{L}_S(w_S)]=\\mathbb{E}_S\\Big[\\frac1m\\sum_{i=1}^m\\bigl(\\mathbb{E}_{z_i'}[\\ell(w_S,z_i')]-\\ell(w_S,z_i)\\bigr)\\Big].$$",
                        'why': "Why introduce $z_i'$ independent: matches the distribution of a "
                               'fresh test point.'},
                       {'text': 'Replace $w_S$ by $w_{S^{(i)}}$ using (c): '
                                "$|\\mathbb{E}_{z_i'}[\\ell(w_S,z_i')]-\\ell(w_S,z_i)|\\le\\mathbb{E}_{z_i'}[|\\ell(w_S,z_i')-\\ell(w_{S^{(i)}},z_i')|]+\\cdots\\le "
                                '2R^2/(\\lambda m)$ after averaging (standard stability lemma). '
                                'Hence '
                                '$$|\\mathbb{E}_S[L(w_S)-\\widehat{L}_S(w_S)]|\\le\\frac{2R^2}{\\lambda '
                                'm}.$$',
                        'why': 'Why expectation does not hurt the uniform bound: same constant '
                               '$\\beta$ for every $i$.'},
                       {'text': 'Larger $\\lambda$: stability bound improves as $1/\\lambda$ '
                                '(smaller movement when one point changes), but the penalty '
                                '$\\frac{\\lambda}{2}\\|w_S\\|^2$ pushes $w_S$ toward $0$, '
                                '**increasing** training hinge and possibly true risk if '
                                '$\\lambda$ is too big. The bound is optimistic about '
                                'regularization — it ignores bias from over-regularizing.',
                        'why': 'Why there is a tradeoff: stability is only half of the '
                               'generalization story; approximation error rises with $\\lambda$.'}],
             'corner': 'High-probability bounds need extra moments or concentration; this homework '
                       'identity is the clean in-expectation stability bound.',
             'final': '$|\\mathbb{E}_S[L(w_S)-\\widehat{L}_S(w_S)]|\\le 2R^2/(\\lambda m)$. '
                      'Increasing $\\lambda$ tightens stability (and this gap bound) but '
                      'strengthens the $\\|w\\|^2$ penalty, which can hurt fit.'}]},
 {'num': 6,
  'title': 'SMO (bonus)',
  'points': '20',
  'setup': 'Soft-margin dual: maximize $\\sum_i\\alpha_i-\\tfrac12\\sum_{i,j}\\alpha_i\\alpha_j '
           'y_i y_j G_{ij}$ with $0\\le\\alpha_i\\le C$ and $\\sum_i y_i\\alpha_i=0$, '
           '$G_{ij}=\\langle x_i,x_j\\rangle$. Each SMO step optimizes only '
           '$(\\alpha_1,\\alpha_2)$ holding others fixed.',
  'parts': [{'id': 'a',
             'title': 'Two-variable subproblem $\\Psi_1$',
             'question': 'Show the restricted objective equals $\\Psi_1$ in the handout with '
                         'constraint $\\alpha_1+s\\alpha_2=\\gamma$, $s=y_1y_2$.',
             'asking': 'Freeze $\\alpha_3,\\dots,\\alpha_m$ and expand the quadratic form on '
                       '$(\\alpha_1,\\alpha_2)$ only.',
             'example': 'If all other $\\alpha_j=0$, then $\\gamma=0$ and the problem is just '
                        'maximizing '
                        '$\\alpha_1+\\alpha_2-\\tfrac12(G_{11}\\alpha_1^2+G_{22}\\alpha_2^2+2y_1y_2G_{12}\\alpha_1\\alpha_2)$ '
                        'in the box $[0,C]^2$ with $y_1\\alpha_1+y_2\\alpha_2=0$.',
             'steps': [{'text': 'Write the full dual objective as a constant (terms involving only '
                                '$\\alpha_{3:m}$) plus cross terms linear in $\\alpha_1,\\alpha_2$ '
                                'plus the $2\\times2$ quadratic piece. Define '
                                '$v_i=\\sum_{j=3}^m\\alpha_j y_j G_{ij}$ for $i=1,2$ absorbing '
                                'frozen neighbors.',
                        'why': 'Why peel a constant: SMO only needs improvement along '
                               '$(\\alpha_1,\\alpha_2)$.'},
                       {'text': 'The equality constraint $\\sum_i y_i\\alpha_i=0$ with fixed '
                                '$\\alpha_{3:m}$ becomes $y_1\\alpha_1+y_2\\alpha_2=\\gamma$ where '
                                '$\\gamma=-y_1\\sum_{j=3}^m y_j\\alpha_j$. Multiply by $y_1$: '
                                '$\\alpha_1+s\\alpha_2=\\gamma$ with $s=y_1y_2\\in\\{\\pm1\\}$.',
                        'why': 'Why introduce $s$: it folds the label product into one linear '
                               'relation between $\\alpha_1$ and $\\alpha_2$.'},
                       {'text': 'Collect terms yields $$\\max_{\\alpha_1,\\alpha_2}\\ '
                                '\\Psi_1(\\alpha_1,\\alpha_2)=\\alpha_1+\\alpha_2-\\tfrac12G_{11}\\alpha_1^2-\\tfrac12G_{22}\\alpha_2^2-sG_{12}\\alpha_1\\alpha_2-y_1\\alpha_1 '
                                'v_1-y_2\\alpha_2 v_2$$ subject to $0\\le\\alpha_1,\\alpha_2\\le '
                                'C$ and $\\alpha_1+s\\alpha_2=\\gamma$.',
                        'why': 'Why the cross kernel term picks up $s$: expansion of '
                               '$y_1y_2G_{12}\\alpha_1\\alpha_2$.'}],
             'corner': 'Indexing $(1,2)$ is arbitrary — any violating pair can be relabeled.',
             'final': 'Fixing $\\alpha_{3:m}$, the SMO pair problem is $\\max\\Psi_1$ on the box '
                      'with $\\alpha_1+s\\alpha_2=\\gamma$, $s=y_1y_2$.'},
            {'id': 'b',
             'title': 'Unconstrained $\\alpha_2$ maximizer',
             'question': 'Substitute $\\alpha_1=\\gamma-s\\alpha_2$ into $\\Psi_1$ and show the '
                         'unconstrained maximizer is '
                         '$\\alpha_2=[s(G_{11}-G_{12})\\gamma+y_2(v_1-v_2)-s+1]/\\eta$ with '
                         '$\\eta=G_{11}+G_{22}-2G_{12}>0$.',
             'asking': 'Reduce to a concave quadratic in one variable and set derivative zero.',
             'example': 'If $G_{11}=G_{22}=1$ and $G_{12}=0$, then $\\eta=2$ and the update '
                        'simplifies.',
             'steps': [{'text': 'Substitute $\\alpha_1=\\gamma-s\\alpha_2$ into $\\Psi_1$ to get '
                                '$\\Psi_2(\\alpha_2)=a+b\\alpha_2-\\tfrac12\\eta\\alpha_2^2$ with '
                                '$\\eta=G_{11}+G_{22}-2G_{12}$ (positive for positive definite '
                                'kernels on distinct points).',
                        'why': 'Why $\\eta>0$: for a valid SVM kernel matrix on nondegenerate '
                               'pairs, the $2\\times2$ principal submatrix is PSD and $\\eta$ is '
                               'the determinant factor.'},
                       {'text': "Differentiate: $\\Psi_2'(\\alpha_2)=b-\\eta\\alpha_2=0$ gives "
                                '$\\alpha_2=b/\\eta$. Expanding $b$ from the substitution '
                                '(collecting coefficients of $\\alpha_2$ and constants) yields '
                                '$$\\alpha_2=\\frac{s(G_{11}-G_{12})\\gamma+y_2(v_1-v_2)-s+1}{\\eta}.$$',
                        'why': 'Why algebra matches handout: the $-s+1$ term comes from linear '
                               'parts $\\alpha_1+\\alpha_2$ after eliminating $\\alpha_1$.'}],
             'corner': 'If $\\eta\\le 0$, the pair subproblem is not strictly concave — rare with '
                       'strictly positive definite kernels; homework assumes $\\eta>0$.',
             'final': 'Unconstrained optimum: '
                      '$\\alpha_2=[s(G_{11}-G_{12})\\gamma+y_2(v_1-v_2)-s+1]/\\eta$.'},
            {'id': 'c',
             'title': 'Identity for $v_1-v_2$',
             'question': 'With pre-update values $\\alpha_1^\\star,\\alpha_2^\\star,b^\\star$ and '
                         '$f(x)=\\sum_j\\alpha_j^\\star y_j\\langle x_j,x\\rangle+b^\\star$, prove '
                         '$$v_1-v_2=f(x_1)-f(x_2)+\\alpha_2^\\star y_2\\eta-s '
                         'y_2\\gamma(G_{11}-G_{12}).$$',
             'asking': 'Expand $f(x_1)-f(x_2)$ using the kernel expansion and isolate frozen vs '
                       'pair contributions.',
             'example': 'When $x_1=x_2$, the left side should collapse — kernels make '
                        '$G_{11}=G_{22}=G_{12}$ and the identity is consistent.',
             'steps': [{'text': 'Pre-update decision function: $f(x)=\\sum_{j=1}^m\\alpha_j^\\star '
                                'y_j G_{xj}+b^\\star$. Split the sum into $j=1,2$ and $j\\ge3$. '
                                'For $x_1$: $$f(x_1)=\\alpha_1^\\star y_1 G_{11}+\\alpha_2^\\star '
                                'y_2 G_{21}+\\sum_{j\\ge3}\\alpha_j^\\star y_j G_{j1}+b^\\star.$$',
                        'why': 'Why split: $v_1$ is exactly the frozen tail '
                               '$\\sum_{j\\ge3}\\alpha_j^\\star y_j G_{j1}$.'},
                       {'text': 'Subtract $f(x_2)$ and use $G_{ji}=G_{ij}$. Rearrange to solve for '
                                '$v_1-v_2$ in terms of $f(x_1)-f(x_2)$ and the pair variables '
                                '$(\\alpha_1^\\star,\\alpha_2^\\star)$.',
                        'why': 'Why symmetric kernels matter: they let kernel entries swap '
                               'indices.'},
                       {'text': 'Use the linear constraint '
                                '$\\alpha_1^\\star+s\\alpha_2^\\star=\\gamma$ to eliminate '
                                '$\\alpha_1^\\star$. After substituting and collecting '
                                'coefficients of $\\alpha_2^\\star$ and $\\gamma$, the algebra '
                                'simplifies to $$v_1-v_2=f(x_1)-f(x_2)+\\alpha_2^\\star y_2\\eta-s '
                                'y_2\\gamma(G_{11}-G_{12}).$$',
                        'why': 'Why $\\eta$ appears: it is the Hessian determinant of the pair '
                               'quadratic — inevitable when inverting the $2\\times2$ block.'}],
             'corner': 'Numerical SMO uses current $f(x_i)$ cached incrementally to avoid '
                       'recomputing sums each step — this identity is the bookkeeping link.',
             'final': '$v_1-v_2=f(x_1)-f(x_2)+\\alpha_2^\\star y_2\\eta-s '
                      'y_2\\gamma(G_{11}-G_{12})$.'},
            {'id': 'd',
             'title': 'Platt-style $\\alpha_2$ update',
             'question': 'Conclude '
                         '$\\alpha_2=\\alpha_2^\\star+y_2[(y_2-f(x_2))-(y_1-f(x_1))]/\\eta$.',
             'asking': 'Plug part (c) into part (b) and recognize KKT residuals $y_i-f(x_i)$.',
             'example': 'If point $2$ violates margin ($y_2f(x_2)<1$), the residual $(y_2-f(x_2))$ '
                        'pushes $\\alpha_2$ up when labels/kernels align with the SMO sign '
                        'pattern.',
             'steps': [{'text': 'Insert the expression for $y_2(v_1-v_2)$ from (c) into the '
                                'numerator of (b). Group terms involving $f(x_1),f(x_2)$ and '
                                '$\\alpha_2^\\star$.',
                        'why': 'Why substitute: (b) wanted $v$ differences; (c) rewrites them via '
                               'decision values — the quantities SMO actually caches.'},
                       {'text': 'After cancellation (the $\\gamma$ and $G_{11}-G_{12}$ cross-terms '
                                'were chosen to match), the unconstrained update simplifies to '
                                '$$\\alpha_2=\\alpha_2^\\star+\\frac{y_2\\big[(y_2-f(x_2))-(y_1-f(x_1))\\big]}{\\eta}.$$',
                        'why': 'Why residuals $y_i-f(x_i)$: they measure constraint violation in '
                               'the dual coordinate ascent picture.'}],
             'corner': 'This is the **unclipped** candidate; (e) projects back to the feasible '
                       'segment.',
             'final': '$\\alpha_2=\\alpha_2^\\star+y_2[(y_2-f(x_2))-(y_1-f(x_1))]/\\eta$ (before '
                      'clipping).'},
            {'id': 'e',
             'title': 'Clipping and $\\alpha_1$ sync',
             'question': 'State $L,H$ for $s=\\pm1$, clip $\\alpha_2$, update $\\alpha_1$, explain '
                         'why clipping is needed, and derive $L,H$ for $s=+1$ from primal '
                         'constraints.',
             'asking': 'Intersect the line $\\alpha_1+s\\alpha_2=\\gamma$ with the box $[0,C]^2$.',
             'example': 'With $s=+1$, $\\gamma=0.8$, $C=1$: feasible '
                        '$\\alpha_2\\in[\\max\\{0,0.8-1\\},\\min\\{1,0.8\\}]=[0,0.8]$.',
             'steps': [{'text': 'Unconstrained $\\alpha_2$ from (d) may lie outside $[0,C]$ or '
                                'make $\\alpha_1=\\gamma-s\\alpha_2$ leave the box. **Clipping** '
                                'projects $\\alpha_2$ to the largest feasible interval $[L,H]$ so '
                                'both multipliers satisfy $0\\le\\alpha_i\\le C$ and the linear '
                                'equality.',
                        'why': 'Why not just take the formula: the pair problem is constrained — '
                               'KKT step is projected coordinate ascent.'},
                       {'text': 'Handout bounds: if $s=+1$: $L=\\max\\{0,\\gamma-C\\}$, '
                                '$H=\\min\\{C,\\gamma\\}$; if $s=-1$: $L=\\max\\{0,-\\gamma\\}$, '
                                '$H=\\min\\{C,C-\\gamma\\}$. Clip $\\alpha_2$ into $[L,H]$, then '
                                'set '
                                '$\\alpha_1=\\alpha_1^\\star+s(\\alpha_2^\\star-\\alpha_2^{\\mathrm{clip}})$ '
                                '(equivalently enforce $\\alpha_1+s\\alpha_2=\\gamma$).',
                        'why': 'Why $\\alpha_1$ moves by the opposite delta: preserving '
                               '$\\alpha_1+s\\alpha_2=\\gamma$ keeps $\\sum y_i\\alpha_i=0$.'},
                       {'text': 'Derive $L,H$ for $s=+1$: constraint '
                                '$\\alpha_1=\\gamma-\\alpha_2$. Nonnegativity: '
                                '$\\alpha_1\\ge0\\Rightarrow\\alpha_2\\le\\gamma$; '
                                '$\\alpha_2\\ge0$. Upper caps: $\\alpha_2\\le C$ and '
                                '$\\alpha_1\\le C\\Rightarrow\\gamma-\\alpha_2\\le '
                                'C\\Rightarrow\\alpha_2\\ge\\gamma-C$. Intersect: '
                                '$\\alpha_2\\in[\\max\\{0,\\gamma-C\\},\\min\\{C,\\gamma\\}]$.',
                        'why': 'Why four inequalities become two endpoints: each bound is linear '
                               'in $\\alpha_2$ because $\\alpha_1$ is an affine function of '
                               '$\\alpha_2$.'}],
             'corner': 'If $L\\ge H$, the pair is infeasible with current $\\gamma$ — SMO should '
                       'pick another index pair.',
             'final': 'Clip $\\alpha_2$ to $[L,H]$ ($s=+1$: $L=\\max\\{0,\\gamma-C\\}$, '
                      '$H=\\min\\{C,\\gamma\\}$), set '
                      '$\\alpha_1=\\alpha_1^\\star+s(\\alpha_2^\\star-\\alpha_2^{\\mathrm{clip}})$; '
                      'clipping enforces box constraints while staying on the equality line.'}]}]
