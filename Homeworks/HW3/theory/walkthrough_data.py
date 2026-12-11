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
             'asking': 'Two things. First: the constraints $y_i(\\langle w,x_i\\rangle+b)\\ge 1$ '
                       'can all be satisfied exactly when some hyperplane separates the two '
                       'labels. Second: among all separating hyperplanes, the one the hard-margin '
                       'QP picks (smallest $\\|w\\|$) is the one whose closest point is farthest '
                       'away.',
             'example': 'Take $x_1=(1,1),\\,x_2=(2,2)$ labeled $+1$ and $x_3=(1,0),\\,x_4=(0,0)$ '
                        'labeled $-1$; the line $x_2=\\tfrac12$ separates them. Try $w=(0,2)$, '
                        '$b=-1$: the scores $\\langle w,x\\rangle+b$ are $1,\\,3,\\,-1,\\,-1$, so '
                        'every $y_i\\cdot\\text{score}\\ge 1$ and three points sit exactly on the '
                        'margin. The geometric margin is $1/\\|w\\|=\\tfrac12$, half the vertical '
                        'gap between the two rows. (Solving the QP by hand — the constraints give '
                        '$w_1+w_2\\ge 1-b\\ge 2$ and $w_1\\le -1-b$ — shows $\\|w\\|=2$ is the '
                        'smallest possible, so this is the optimum.)',
             'steps': [{'text': 'Separable $\\Rightarrow$ feasible. Suppose $(w_0,b_0)$ separates '
                                'strictly: $y_i(\\langle w_0,x_i\\rangle+b_0)>0$ for all $i$. '
                                'There are finitely many points, so $\\mu=\\min_i y_i(\\langle '
                                'w_0,x_i\\rangle+b_0)>0$. Put $(w,b)=(w_0/\\mu,\\;b_0/\\mu)$. Then '
                                '$y_i(\\langle w,x_i\\rangle+b)\\ge 1$ for all $i$.',
                        'why': 'Dividing $w_0$ and $b_0$ by the same positive number keeps the '
                               'hyperplane and the sign of every score; it only stretches the '
                               'scores until the worst one equals $1$.'},
                       {'text': 'Feasible $\\Rightarrow$ separable. A feasible $(w,b)$ has '
                                '$y_i(\\langle w,x_i\\rangle+b)\\ge 1>0$, so every score has the '
                                'sign of its label, i.e. $(w,b)$ itself is a separating '
                                'hyperplane.',
                        'why': 'Nothing to prove here: a feasible point is a separator.'},
                       {'text': 'An optimum exists and $w^\\star$ is unique: when the data are '
                                'separable the feasible set is nonempty, closed and convex, and '
                                '$\\tfrac12\\|w\\|^2$ is strictly convex and tends to $\\infty$ '
                                'with $\\|w\\|$.',
                        'why': 'Minimize over the feasible set intersected with a large ball '
                               '$\\{\\|w\\|\\le\\rho\\}$. That set is compact because $b$ is '
                               'trapped: a point with $y_i=+1$ forces $b\\ge1-\\langle '
                               'w,x_i\\rangle$ and a point with $y_j=-1$ forces $b\\le-1-\\langle '
                               'w,x_j\\rangle$ (this is where "both signs present" is used), so a '
                               'minimizer exists. Strict convexity of $\\tfrac12\\|w\\|^2$ gives '
                               'uniqueness of $w^\\star$.'},
                       {'text': 'Margin comparison. For any separating $(w,b)$ let '
                                '$\\gamma(w,b)=\\min_i y_i(\\langle w,x_i\\rangle+b)/\\|w\\|>0$ be '
                                'its geometric margin. The rescaled pair $(\\tilde w,\\tilde '
                                'b)=(w,b)/(\\gamma(w,b)\\|w\\|)$ has $\\min_i y_i(\\langle\\tilde '
                                'w,x_i\\rangle+\\tilde b)=1$, so it is feasible, and $\\|\\tilde '
                                'w\\|=1/\\gamma(w,b)$. Optimality of $w^\\star$ gives '
                                '$\\|w^\\star\\|\\le 1/\\gamma(w,b)$, i.e. $\\gamma(w,b)\\le '
                                '1/\\|w^\\star\\|$. For $(w^\\star,b^\\star)$ itself every '
                                'numerator is $\\ge 1$, so $\\gamma(w^\\star,b^\\star)\\ge '
                                '1/\\|w^\\star\\|$. Hence '
                                '$\\gamma(w^\\star,b^\\star)=1/\\|w^\\star\\|\\ge\\gamma(w,b)$ for '
                                'every separator.',
                        'why': 'The geometric margin does not change under rescaling (numerator '
                               'and $\\|w\\|$ scale together) but $\\|w\\|$ does — that is exactly '
                               'how "largest margin" turns into "smallest norm". Applying the '
                               'inequality to $(w^\\star,b^\\star)$ itself also shows some '
                               'constraint is tight at the optimum.'}],
             'corner': 'If every label were $+1$ the "separating" hyperplane could be pushed to '
                       'infinity and the margin would be meaningless — that is why both signs are '
                       'assumed. If the data are not separable the QP is infeasible and there is '
                       'no optimum at all; that is the reason slack variables appear in (b).',
             'final': 'Hard-margin SVM is feasible $\\Leftrightarrow$ the data are linearly '
                      'separable. Its optimum $(w^\\star,b^\\star)$ ($w^\\star$ unique) has '
                      'geometric margin $1/\\|w^\\star\\|$, which is at least the geometric margin '
                      '$\\min_i y_i(\\langle w,x_i\\rangle+b)/\\|w\\|$ of every separating '
                      'hyperplane.',
             'further': 'The same "rescale so the tightest point has score $1$" trick defines '
                        'canonical hyperplanes in Problem 3.'},
            {'id': 'b',
             'title': 'Duals, prediction, soft margin',
             'question': 'Derive the hard-margin dual; explain prediction on a new point; write '
                         'the soft-margin primal with slacks $\\xi_i$ and its dual.',
             'asking': 'Four small tasks: (i) Lagrange the margin constraints and eliminate $w,b$ '
                       'to get the dual; (ii) say how a new point is labeled and how $b$ is '
                       'recovered; (iii) when the data are not separable, write the primal with '
                       'slack variables and say what each $\\xi_i$ means; (iv) dualize that too '
                       'and see what changes.',
             'example': 'One-dimensional, $x_1=+1$ ($y_1=+1$), $x_2=-1$ ($y_2=-1$). The '
                        'hard-margin solution is $w=1,\\ b=0$. In the dual, '
                        '$\\sum_i\\alpha_iy_i=0$ forces $\\alpha_1=\\alpha_2=a$ and the objective '
                        'is $2a-\\tfrac12(a+a)^2=2a-2a^2$, maximized at $a=\\tfrac12$. Then '
                        '$w=\\sum_i\\alpha_iy_ix_i=\\tfrac12+\\tfrac12=1$ and $b=y_1-w x_1=0$. '
                        'Both points are support vectors ($\\alpha_i>0$).',
             'steps': [{'text': 'Lagrangian with multipliers $\\alpha_i\\ge0$ for $y_i(\\langle '
                                'w,x_i\\rangle+b)\\ge1$: $$\\mathcal '
                                'L(w,b,\\alpha)=\\tfrac12\\|w\\|^2-\\sum_i\\alpha_i\\big[y_i(\\langle '
                                'w,x_i\\rangle+b)-1\\big].$$ Minimizing over $(w,b)$ (an '
                                'unconstrained convex quadratic) means setting gradients to zero: '
                                '$\\nabla_w\\mathcal L=w-\\sum_i\\alpha_iy_ix_i=0$, so '
                                '$w=\\sum_i\\alpha_iy_ix_i$, and $\\partial_b\\mathcal '
                                'L=-\\sum_i\\alpha_iy_i=0$.',
                        'why': 'For fixed $\\alpha\\ge0$, $\\mathcal L$ is convex in $(w,b)$, so '
                               'the stationary point is the minimizer; $b$ appears only linearly, '
                               'which is why it produces a constraint on $\\alpha$ instead of a '
                               'formula for $b$.'},
                       {'text': 'Substitute back. Using $w=\\sum\\alpha_iy_ix_i$: '
                                '$\\sum_i\\alpha_iy_i\\langle w,x_i\\rangle=\\|w\\|^2$, and the '
                                '$b$-term is $b\\sum_i\\alpha_iy_i=0$. So $$\\mathcal '
                                'L=\\tfrac12\\|w\\|^2-\\|w\\|^2+\\sum_i\\alpha_i=\\sum_i\\alpha_i-\\tfrac12\\sum_{i,j}\\alpha_i\\alpha_jy_iy_j\\langle '
                                'x_i,x_j\\rangle.$$ Dual: $\\max_\\alpha\\ '
                                '\\sum_i\\alpha_i-\\tfrac12\\sum_{i,j}\\alpha_i\\alpha_jy_iy_j\\langle '
                                'x_i,x_j\\rangle$ s.t. $\\alpha_i\\ge0$, $\\sum_i\\alpha_iy_i=0$.',
                        'why': 'The primal is a convex QP with affine constraints and is feasible '
                               '(separable data), so strong duality holds and the dual optimum '
                               'equals the primal optimum. Only inner products $\\langle '
                               'x_i,x_j\\rangle$ appear, which is what makes kernels possible.'},
                       {'text': 'Prediction. A new $x$ gets the label $\\operatorname{sgn} f(x)$ '
                                'with $f(x)=\\langle w,x\\rangle+b=\\sum_j\\alpha_j y_j\\langle '
                                'x_j,x\\rangle+b$. For $b$: complementary slackness says '
                                '$\\alpha_i[y_i(\\langle w,x_i\\rangle+b)-1]=0$, so for any $i$ '
                                'with $\\alpha_i>0$ we have $y_i(\\langle w,x_i\\rangle+b)=1$, '
                                'i.e. $b=y_i-\\langle w,x_i\\rangle$.',
                        'why': 'Points with $\\alpha_i=0$ drop out of the sum, so only the support '
                               'vectors (the points on the margin) determine the classifier. '
                               '$y_i=\\pm1$ is why $1/y_i=y_i$ in the formula for $b$.'},
                       {'text': 'Non-separable data: the constraints can be infeasible, so allow '
                                'violations. Soft-margin primal: $$\\min_{w,b,\\xi}\\ '
                                '\\tfrac12\\|w\\|^2+C\\sum_i\\xi_i\\quad\\text{s.t.}\\quad '
                                'y_i(\\langle w,x_i\\rangle+b)\\ge1-\\xi_i,\\ \\ \\xi_i\\ge0.$$ '
                                'Role of $\\xi_i$: $\\xi_i=0$ means the point is correct and '
                                'outside the margin; $0<\\xi_i\\le1$ means it is on the correct '
                                'side but inside the margin; $\\xi_i>1$ means it is misclassified. '
                                'So $\\sum_i\\xi_i$ upper-bounds the number of training errors, '
                                'and $C$ prices margin violations against the margin width '
                                '$1/\\|w\\|$.',
                        'why': 'Any $(w,b)$ becomes feasible once the $\\xi_i$ are large enough, '
                               'so this QP is always feasible. $\\xi_i\\ge0$ is needed, otherwise '
                               'a point could "earn credit" by lying far outside the margin.'},
                       {'text': 'Soft dual. Add multipliers $\\mu_i\\ge0$ for $\\xi_i\\ge0$: '
                                '$\\mathcal '
                                'L=\\tfrac12\\|w\\|^2+C\\sum\\xi_i-\\sum\\alpha_i[y_i(\\langle '
                                'w,x_i\\rangle+b)-1+\\xi_i]-\\sum\\mu_i\\xi_i$. The $w$ and $b$ '
                                'conditions are unchanged, and the new condition '
                                '$\\partial_{\\xi_i}\\mathcal L=C-\\alpha_i-\\mu_i=0$ gives '
                                '$\\alpha_i=C-\\mu_i\\le C$. The $\\xi$-terms cancel, so the dual '
                                'is the same function as before with $0\\le\\alpha_i\\le C$ and '
                                '$\\sum_i\\alpha_iy_i=0$. KKT: $\\alpha_i=0\\Rightarrow '
                                'y_if(x_i)\\ge1$; $0<\\alpha_i<C\\Rightarrow y_if(x_i)=1$ (then '
                                '$\\mu_i>0$, so $\\xi_i=0$) and $b=y_i-\\langle w,x_i\\rangle$ as '
                                'before; $\\alpha_i=C\\Rightarrow y_if(x_i)\\le1$ (margin '
                                'violators).',
                        'why': 'The cap $C$ is just the statement "multiplier $\\alpha_i$ plus '
                               'multiplier $\\mu_i$ must add up to the price $C$ of one unit of '
                               'slack", and $\\mu_i\\ge0$ forces $\\alpha_i\\le C$.'}],
             'corner': 'If $C\\to\\infty$ on separable data the slacks are forced to $0$ and the '
                       'soft dual becomes the hard dual. If $C\\to0$ the penalty on $\\|w\\|$ '
                       'dominates and $w\\to0$ (trivial classifier). With $\\alpha_i=C$ exactly, '
                       'the point may be inside the margin or misclassified; $b$ must then be read '
                       'from a point with $0<\\alpha_i<C$.',
             'final': 'Hard dual: '
                      '$\\max\\sum_i\\alpha_i-\\tfrac12\\sum_{i,j}\\alpha_i\\alpha_jy_iy_j\\langle '
                      'x_i,x_j\\rangle$ s.t. $\\alpha_i\\ge0$, $\\sum_i\\alpha_iy_i=0$, with '
                      '$w=\\sum\\alpha_iy_ix_i$; predict '
                      '$\\operatorname{sgn}(\\sum_j\\alpha_jy_j\\langle x_j,x\\rangle+b)$, '
                      '$b=y_i-\\langle w,x_i\\rangle$ for any $\\alpha_i>0$. Soft primal: '
                      '$\\min\\tfrac12\\|w\\|^2+C\\sum\\xi_i$, $y_i(\\langle '
                      'w,x_i\\rangle+b)\\ge1-\\xi_i$, $\\xi_i\\ge0$; its dual is the same '
                      'objective with $0\\le\\alpha_i\\le C$, $\\sum\\alpha_iy_i=0$ ($b$ from '
                      '$0<\\alpha_i<C$).',
             'further': 'Replace $\\langle x_i,x_j\\rangle$ by a kernel $K(x_i,x_j)$ and nothing '
                        'in the dual changes; P4 reuses exactly this Lagrangian bookkeeping.'},
            {'id': 'c',
             'title': 'Hinge form and $\\lambda$ vs $C$',
             'question': 'Show $$\\min_{w,b}\\ '
                         '\\lambda\\|w\\|^2+\\frac1m\\sum_{i=1}^m\\max\\{0,1-y_i(\\langle '
                         'w,x_i\\rangle+b)\\}$$ is a soft-margin SVM for suitable $\\lambda,C$, '
                         'and relate $\\lambda$ and $C$.',
             'asking': 'The problem '
                       '$\\min_{w,b}\\lambda\\|w\\|^2+\\frac1m\\sum_i\\max\\{0,1-y_i(\\langle '
                       'w,x_i\\rangle+b)\\}$ looks different from the slack QP of (b). I have to '
                       'show it is the same optimization problem up to a positive constant, and '
                       'read off $C$ as a function of $\\lambda$.',
             'example': 'Take $m=10$ and $\\lambda=\\tfrac1{20}$. The hinge objective is '
                        '$\\tfrac1{20}\\|w\\|^2+\\tfrac1{10}\\sum_i\\ell_i=\\tfrac1{10}\\big[\\tfrac12\\|w\\|^2+\\sum_i\\ell_i\\big]$, '
                        'a positive multiple of the slack objective with $C=1$. The formula below '
                        'gives $C=1/(2\\lambda m)=1/(2\\cdot\\tfrac1{20}\\cdot10)=1$. '
                        '$\\checkmark$',
             'steps': [{'text': 'Write $\\ell_i(w,b)=\\max\\{0,1-y_i(\\langle '
                                'w,x_i\\rangle+b)\\}$. In the slack QP, for fixed $(w,b)$ the '
                                'constraints say $\\xi_i\\ge\\ell_i(w,b)$ (that is '
                                '$\\xi_i\\ge1-y_i(\\cdot)$ and $\\xi_i\\ge0$). The cost '
                                '$C\\sum\\xi_i$ with $C>0$ is increasing in each $\\xi_i$, so at '
                                'the optimum $\\xi_i=\\ell_i(w,b)$. Plugging this in, the slack QP '
                                'is $\\min_{w,b}\\ \\tfrac12\\|w\\|^2+C\\sum_i\\ell_i(w,b)$ (same '
                                'minimizers $(w,b)$).',
                        'why': 'Minimizing over $\\xi$ first is allowed because the minimum over '
                               '$(w,b,\\xi)$ can be taken in two stages.'},
                       {'text': 'Compare with the homework objective. Factor out $2\\lambda$: '
                                '$$\\lambda\\|w\\|^2+\\frac1m\\sum_i\\ell_i=2\\lambda\\Big[\\tfrac12\\|w\\|^2+\\frac1{2\\lambda '
                                'm}\\sum_i\\ell_i\\Big].$$ A positive constant multiple does not '
                                'change the argmin, so the two problems coincide exactly when '
                                '$$C=\\frac1{2\\lambda '
                                'm}\\qquad\\Longleftrightarrow\\qquad\\lambda=\\frac1{2Cm}.$$',
                        'why': 'Two objectives with the same minimizers for all data must differ '
                               'by a positive scalar; matching the coefficient of $\\|w\\|^2$ '
                               '($\\lambda$ vs $\\tfrac12$) fixes the scalar $2\\lambda$, and then '
                               'the hinge coefficient $\\tfrac1m$ vs $C$ gives $C$.'},
                       {'text': 'Sanity check on the dual: the cap $0\\le\\alpha_i\\le '
                                'C=\\frac1{2\\lambda m}$. Strong regularization (large $\\lambda$) '
                                'means small $C$: the multipliers are squeezed and many points are '
                                'bound at $\\alpha_i=C$. Weak regularization (small $\\lambda$) '
                                'means large $C$, approaching the hard margin. The factor $m$ is '
                                'there because the hinge term is an average, while the standard '
                                'primal uses a sum.',
                        'why': 'This is only the dictionary between the two parametrizations; no '
                               'new claim is proved.'}],
             'corner': 'If a book writes the slack penalty as an average, '
                       '$\\tfrac12\\|w\\|^2+\\tfrac Cm\\sum\\xi_i$, the same matching gives '
                       '$C=1/(2\\lambda)$ with no $m$. The handout asks for the standard form (sum '
                       'of slacks, as in (b)), so the answer is $C=1/(2\\lambda m)$. Always say '
                       'which convention you compare against.',
             'final': 'At the optimum $\\xi_i=\\max\\{0,1-y_i(\\langle w,x_i\\rangle+b)\\}$, so '
                      'the hinge problem is the soft-margin SVM '
                      '$\\min\\tfrac12\\|w\\|^2+C\\sum_i\\xi_i$ with $C=\\dfrac1{2\\lambda m}$ '
                      '(equivalently $\\lambda=\\dfrac1{2Cm}$).',
             'further': 'Same dictionary reappears in P5, where the objective is written as '
                        '$\\tfrac\\lambda2\\|w\\|^2+\\frac1m\\sum\\ell$, i.e. $C=1/(\\lambda m)$ '
                        'in that normalization.'}]},
 {'num': 2,
  'title': 'Margin theory',
  'points': '20',
  'setup': 'We compose Lipschitz losses with hypotheses, bound true $0$--$1$ risk via margin '
           'surrogates, specialize to norm-bounded linear classes, then recover a scaled hinge '
           'SVM.',
  'parts': [{'id': 'a',
             'title': 'Talagrand (Lipschitz contraction)',
             'question': "State and prove Talagrand's lemma: composing a class with an "
                         '$L$-Lipschitz map cannot increase Rademacher complexity by more than '
                         '$L$.',
             'asking': 'Take a function class $\\mathcal F$ and apply a fixed scalar map $\\phi$ '
                       'to every function: $\\phi\\circ\\mathcal F=\\{\\phi\\circ f\\}$. If '
                       '$\\phi$ is $L$-Lipschitz, the lemma says the Rademacher complexity gets '
                       'multiplied by at most $L$. I have to state that precisely and prove it.',
             'example': '$m=1$, $\\mathcal F=\\{f,g\\}$ with $f(x_1)=1$, $g(x_1)=-1$ and '
                        '$\\phi(t)=|t|$ (1-Lipschitz). Then $\\widehat{\\mathfrak R}_S(\\mathcal '
                        'F)=\\mathbb E_\\sigma\\max\\{\\sigma,-\\sigma\\}=1$, while $\\phi\\circ '
                        'f=\\phi\\circ g\\equiv1$ gives $\\widehat{\\mathfrak '
                        'R}_S(\\phi\\circ\\mathcal F)=\\mathbb E[\\sigma]=0\\le1\\cdot1$. With '
                        '$\\phi(t)=t$ we get equality, so the constant $L$ cannot be improved in '
                        'general.',
             'steps': [{'text': "Statement (Talagrand's contraction lemma). Let $\\mathcal F$ be a "
                                'class of real functions on $\\mathcal X$, $\\phi:\\mathbb '
                                'R\\to\\mathbb R$ with $|\\phi(s)-\\phi(t)|\\le L|s-t|$, and '
                                '$S=(x_1,\\dots,x_m)$. With $\\widehat{\\mathfrak R}_S(\\mathcal '
                                'G)=\\mathbb E_\\sigma\\sup_{g\\in\\mathcal '
                                'G}\\frac1m\\sum_i\\sigma_ig(x_i)$ (independent signs '
                                '$\\sigma_i\\in\\{\\pm1\\}$), $$\\widehat{\\mathfrak '
                                'R}_S(\\phi\\circ\\mathcal F)\\le L\\,\\widehat{\\mathfrak '
                                'R}_S(\\mathcal F),\\qquad\\text{hence}\\qquad\\mathfrak '
                                'R_m(\\phi\\circ\\mathcal F)\\le L\\,\\mathfrak R_m(\\mathcal F)$$ '
                                'after averaging over $S$. (We assume the suprema are finite.)',
                        'why': 'With this definition, with no absolute value inside the supremum, '
                               'no condition like $\\phi(0)=0$ is needed: a constant added to '
                               '$\\phi$ adds $c\\sum_i\\sigma_i$ to every term, whose expectation '
                               'is $0$. The condition $\\phi(0)=0$ (and an extra factor $2$) only '
                               'enters for the version with $|\\cdot|$ inside the sup.'},
                       {'text': 'Key one-coordinate step. Fix a coordinate $k$ and any function '
                                '$u:\\mathcal F\\to\\mathbb R$ (it will stand for the rest of the '
                                'sum). I claim $$\\mathbb '
                                'E_{\\sigma_k}\\sup_{f}\\big[u(f)+\\sigma_k\\phi(f(x_k))\\big]\\le\\mathbb '
                                'E_{\\sigma_k}\\sup_{f}\\big[u(f)+\\sigma_kL\\,f(x_k)\\big].$$ '
                                'Proof. Average over the two values of $\\sigma_k$ and merge the '
                                'two suprema into one over pairs: '
                                "$$\\text{LHS}=\\tfrac12\\sup_{f,f'}\\big[u(f)+u(f')+\\phi(f(x_k))-\\phi(f'(x_k))\\big]\\le\\tfrac12\\sup_{f,f'}\\big[u(f)+u(f')+L|f(x_k)-f'(x_k)|\\big].$$ "
                                "The expression in the last sup is symmetric in $(f,f')$, so we "
                                "may always name the pair so that $f(x_k)\\ge f'(x_k)$; dropping "
                                'the absolute value changes nothing: '
                                "$$=\\tfrac12\\sup_{f,f'}\\big[u(f)+Lf(x_k)+u(f')-Lf'(x_k)\\big]=\\tfrac12\\sup_f[u(f)+Lf(x_k)]+\\tfrac12\\sup_{f'}[u(f')-Lf'(x_k)],$$ "
                                'and this is exactly $\\mathbb '
                                'E_{\\sigma_k}\\sup_f[u(f)+\\sigma_kLf(x_k)]$. $\\square$',
                        'why': 'Two independent suprema (one for $\\sigma_k=+1$, one for '
                               '$\\sigma_k=-1$) can be written as a single sup over pairs, and the '
                               'Lipschitz bound is applied to one number, '
                               "$\\phi(f(x_k))-\\phi(f'(x_k))$, not to a sum with signs. That is "
                               'where a mistake is easy to make: the inequality '
                               '$|\\sum_i\\sigma_i(\\phi(f(x_i))-\\phi(g(x_i)))|\\le '
                               'L|\\sum_i\\sigma_i(f(x_i)-g(x_i))|$ is false (see the corner '
                               'case).'},
                       {'text': 'Induction over coordinates. Condition on all signs except '
                                '$\\sigma_1$ and apply the step with $k=1$ and '
                                '$u(f)=\\sum_{i\\ge2}\\sigma_i\\phi(f(x_i))$: this replaces '
                                '$\\phi(f(x_1))$ by $Lf(x_1)$ inside $\\mathbb '
                                'E_{\\sigma_1}\\sup$. Now do the same for $k=2$ with '
                                '$u(f)=L\\sigma_1f(x_1)+\\sum_{i\\ge3}\\sigma_i\\phi(f(x_i))$, and '
                                'so on up to $k=m$. After $m$ steps $$\\mathbb '
                                'E_\\sigma\\sup_f\\sum_i\\sigma_i\\phi(f(x_i))\\le L\\,\\mathbb '
                                'E_\\sigma\\sup_f\\sum_i\\sigma_if(x_i).$$ Divide by $m$.',
                        'why': 'The step holds for every $u$, so it does not matter that $u$ now '
                               'contains already-contracted terms or other random signs (they are '
                               'independent of $\\sigma_k$).'},
                       {'text': 'Average over $S$: $\\mathfrak R_m(\\phi\\circ\\mathcal '
                                'F)=\\mathbb E_S\\widehat{\\mathfrak R}_S(\\phi\\circ\\mathcal '
                                'F)\\le L\\,\\mathbb E_S\\widehat{\\mathfrak R}_S(\\mathcal '
                                'F)=L\\,\\mathfrak R_m(\\mathcal F)$.',
                        'why': 'The inequality holds for every fixed sample, so it survives the '
                               'expectation.'}],
             'corner': 'The tempting "per-coordinate" proof is wrong. Take $\\phi(t)=|t|$, signs '
                       '$\\sigma=(1,1)$, $f=(1,-1)$ and $g=(0,0)$. Then '
                       '$\\sum_i\\sigma_i(f_i-g_i)=0$ but $\\sum_i\\sigma_i(|f_i|-|g_i|)=2$, so '
                       '$|\\sum\\sigma_i(\\phi f-\\phi g)|\\le L|\\sum\\sigma_i(f-g)|$ fails. The '
                       'contraction only holds after taking the supremum and expectation over '
                       '$\\sigma$, which is what the pair argument above does. Also: with a '
                       'different $\\phi_i$ per coordinate the same proof works.',
             'final': 'If $\\phi$ is $L$-Lipschitz then $\\widehat{\\mathfrak '
                      'R}_S(\\phi\\circ\\mathcal F)\\le L\\,\\widehat{\\mathfrak R}_S(\\mathcal '
                      'F)$ and $\\mathfrak R_m(\\phi\\circ\\mathcal F)\\le L\\,\\mathfrak '
                      'R_m(\\mathcal F)$ (no $\\phi(0)=0$ needed for the '
                      'sup-without-absolute-value definition).',
             'further': 'We use this in (b) with '
                        '$\\phi_\\rho(t)=\\min\\{1,\\max\\{0,1-t/\\rho\\}\\}$, $L=1/\\rho$. '
                        'Reading: Mohri et al., Foundations of Machine Learning, Lemma 5.7; '
                        'Ledoux–Talagrand for the version with absolute values.'},
            {'id': 'b',
             'title': 'Margin loss and uniform bound',
             'question': 'Define $\\Phi_\\rho$, compare to $0$--$1$ loss, and prove the '
                         'simultaneous margin generalization bound; say which term changes if '
                         '$\\rho$ is fixed before data.',
             'asking': 'Three things: (i) define $\\Phi_\\rho$ and say how it differs from the '
                       '$0$--$1$ loss; (ii) prove the margin bound, first for one fixed $\\rho$, '
                       'then simultaneously for every $0<\\rho\\le\\gamma$ (the '
                       '$\\log(2+\\log_2(\\gamma/\\rho))$ term is the price of that); (iii) say '
                       'which term disappears if $\\rho$ is chosen before seeing the data.',
             'example': 'Margin $t=yh(x)$ and $\\rho=1$. $t=2$: $\\Phi_\\rho=0$ and the $0$--$1$ '
                        'loss is $0$. $t=\\tfrac12$: the point is right but close to the boundary, '
                        '$\\Phi_\\rho=\\tfrac12$ while the $0$--$1$ loss is $0$ (so $\\Phi_\\rho$ '
                        'still charges it). $t=-3$: $\\Phi_\\rho=1=$ the $0$--$1$ loss. Always '
                        '$\\Phi_\\rho\\ge\\mathbf 1\\{t\\le0\\}$.',
             'steps': [{'text': 'The loss. $\\Phi_\\rho(x,y;h)=\\phi_\\rho(yh(x))$ with '
                                '$\\phi_\\rho(t)=\\min\\{1,\\max\\{0,1-t/\\rho\\}\\}$: it equals '
                                '$1$ for $t\\le0$, falls linearly to $0$ on $[0,\\rho]$, and is '
                                '$0$ for $t\\ge\\rho$. Hence $$\\mathbf '
                                '1\\{yh(x)\\le0\\}\\le\\Phi_\\rho(x,y;h)\\le\\mathbf '
                                '1\\{yh(x)<\\rho\\}.$$ So $R(h)=\\mathbb P(yh(x)\\le0)\\le\\mathbb '
                                'E\\,\\Phi_\\rho$ and $\\widehat '
                                'R_{S,\\rho}(h)=\\frac1m\\sum_i\\Phi_\\rho(x_i,y_i;h)$ lies '
                                'between the training error and the fraction of points with margin '
                                '$<\\rho$. Difference from the $0$--$1$ loss: $\\Phi_\\rho$ is '
                                'continuous, $\\tfrac1\\rho$-Lipschitz in the margin, charges '
                                'correct-but-close points, and takes values in $[0,1]$. Also '
                                '$\\phi_\\rho(t)$ is nondecreasing in $\\rho$.',
                        'why': 'This sandwich is what lets us bound the real error by a surrogate '
                               'that is Lipschitz (so Talagrand applies) and still bounded in '
                               '$[0,1]$ (so McDiarmid applies).'},
                       {'text': 'Fixed $\\rho$, step 1: concentration. Let $\\mathcal '
                                'G_\\rho=\\{(x,y)\\mapsto\\Phi_\\rho(x,y;h):h\\in\\mathcal H\\}$ '
                                'and $\\Psi(S)=\\sup_h\\big(\\mathbb E\\Phi_\\rho-\\widehat '
                                'R_{S,\\rho}(h)\\big)$. Changing one sample point $z_i$ changes '
                                'each $\\widehat R_{S,\\rho}(h)$ by at most $1/m$ (loss in '
                                "$[0,1]$), hence $\\Psi$ by at most $1/m$. McDiarmid's inequality "
                                '(for independent $z_i$ and a function with bounded differences '
                                '$c_i$): $\\mathbb P(\\Psi-\\mathbb E\\Psi\\ge '
                                't)\\le\\exp(-2t^2/\\sum_ic_i^2)=\\exp(-2mt^2)$. So with '
                                'probability $\\ge1-\\delta$: $\\Psi(S)\\le\\mathbb '
                                'E\\Psi+\\sqrt{\\log(1/\\delta)/(2m)}$.',
                        'why': 'Hypotheses check: independent samples, and the bounded-difference '
                               'constant is $c_i=1/m$ because '
                               '$|\\sup_hA_h-\\sup_hB_h|\\le\\sup_h|A_h-B_h|$.'},
                       {'text': 'Fixed $\\rho$, step 2: symmetrization. Take an independent ghost '
                                "sample $S'=(z_1',\\dots,z_m')$. Since $\\mathbb "
                                "E\\Phi_\\rho=\\mathbb E_{S'}\\widehat R_{S',\\rho}(h)$ and "
                                '$\\sup\\mathbb E\\le\\mathbb E\\sup$: $$\\mathbb '
                                'E\\Psi\\le\\mathbb '
                                "E_{S,S'}\\sup_h\\frac1m\\sum_i\\big(\\Phi_\\rho(z_i';h)-\\Phi_\\rho(z_i;h)\\big)=\\mathbb "
                                "E_{S,S',\\sigma}\\sup_h\\frac1m\\sum_i\\sigma_i\\big(\\Phi_\\rho(z_i';h)-\\Phi_\\rho(z_i;h)\\big)\\le2\\,\\mathfrak "
                                'R_m(\\mathcal G_\\rho).$$ The middle equality: swapping '
                                "$z_i\\leftrightarrow z_i'$ does not change the joint law but "
                                'flips the sign of the $i$-th term, so inserting a random sign '
                                '$\\sigma_i$ changes nothing. The last step splits the sup of a '
                                'difference into two sups; $-\\sigma$ has the same law as '
                                '$\\sigma$.',
                        'why': 'This is the standard "uniform deviation $\\le2\\times$ Rademacher '
                               'complexity" statement, proved in full here so it is not a black '
                               'box.'},
                       {'text': 'Fixed $\\rho$, step 3: contraction. '
                                '$\\Phi_\\rho(x,y;h)=\\phi_\\rho(yh(x))$ and $\\phi_\\rho$ is '
                                '$\\tfrac1\\rho$-Lipschitz (slope $-1/\\rho$ on $[0,\\rho]$, $0$ '
                                'elsewhere). By Talagrand (part (a), $L=1/\\rho$): '
                                '$\\widehat{\\mathfrak R}_S(\\mathcal '
                                'G_\\rho)\\le\\frac1\\rho\\,\\mathbb '
                                'E_\\sigma\\sup_h\\frac1m\\sum_i\\sigma_iy_ih(x_i)=\\frac1\\rho\\widehat{\\mathfrak '
                                'R}_S(\\mathcal H)$, because for fixed labels $(\\sigma_iy_i)_i$ '
                                'has the same law as $(\\sigma_i)_i$. Taking $\\mathbb E_S$ gives '
                                '$\\mathfrak R_m(\\mathcal G_\\rho)\\le\\frac1\\rho\\mathfrak '
                                'R_m(\\mathcal H)$. Combining steps 1--3: for fixed $\\rho$, with '
                                'probability $\\ge1-\\delta$, for all $h\\in\\mathcal H$, '
                                '$$R(h)\\le\\widehat R_{S,\\rho}(h)+\\frac2\\rho\\mathfrak '
                                'R_m(\\mathcal H)+\\sqrt{\\frac{\\log(1/\\delta)}{2m}}.$$',
                        'why': 'Here $\\mathfrak R_m(\\mathcal H)$ is the expected Rademacher '
                               'complexity, as in the handout, so no further concentration of '
                               '$\\widehat{\\mathfrak R}_S$ is needed.'},
                       {'text': 'All $0<\\rho\\le\\gamma$ at once (peeling). Let '
                                '$\\rho_k=\\gamma2^{-k}$ and $\\delta_k=\\delta/((k+1)(k+2))$, '
                                '$k=0,1,2,\\dots$; $\\sum_k\\delta_k=\\delta$ (telescoping). Apply '
                                'the fixed-$\\rho$ bound to each $\\rho_k$ with $\\delta_k$; by a '
                                'union bound all of them hold simultaneously with probability '
                                '$\\ge1-\\delta$. Given $\\rho\\in(0,\\gamma]$ pick '
                                '$k=\\lceil\\log_2(\\gamma/\\rho)\\rceil$, so '
                                '$\\rho/2<\\rho_k\\le\\rho$. Then (i) '
                                '$\\phi_{\\rho_k}\\le\\phi_\\rho$, so $\\widehat '
                                'R_{S,\\rho_k}\\le\\widehat R_{S,\\rho}$; (ii) '
                                '$2/\\rho_k<4/\\rho$; (iii) with $\\ell=\\log_2(\\gamma/\\rho)$, '
                                '$k+1\\le\\ell+2$ and $k+2\\le\\ell+3\\le\\tfrac32(\\ell+2)$, so '
                                '$\\log\\frac1{\\delta_k}\\le\\log\\frac1\\delta+\\log\\tfrac32+2\\log(2+\\ell)$, '
                                'and $\\sqrt{a+b+c}\\le\\sqrt a+\\sqrt b+\\sqrt c$ gives '
                                '$\\sqrt{\\tfrac{\\log(1/\\delta_k)}{2m}}\\le\\sqrt{\\tfrac{\\log(1/\\delta)}{2m}}+2\\sqrt{\\tfrac{\\log(2+\\ell)}{m}}$ '
                                '(using $\\log\\tfrac32\\le2\\log2\\le 2\\log(2+\\ell)$). '
                                'Therefore, simultaneously for all $h$ and $0<\\rho\\le\\gamma$, '
                                '$$R(h)\\le\\widehat R_{S,\\rho}(h)+\\frac4\\rho\\mathfrak '
                                'R_m(\\mathcal '
                                'H)+2\\sqrt{\\frac{\\log(2+\\log_2(\\gamma/\\rho))}{m}}+\\sqrt{\\frac{\\log(1/\\delta)}{2m}},$$ '
                                'which is the handout bound with $\\lesssim$ absorbing the '
                                'absolute constants ($4$ instead of $2$, $2$ instead of $1$).',
                        'why': 'We cannot use $\\rho_k>\\rho$ because '
                               '$\\phi_{\\rho_k}\\le\\phi_\\rho$ needs $\\rho_k\\le\\rho$, and the '
                               'price for being at most a factor $2$ off is the factor $2$ in '
                               '$1/\\rho_k<2/\\rho$. The $\\log\\log$ term comes from '
                               '$\\log(k+1)(k+2)$ with $k\\approx\\log_2(\\gamma/\\rho)$: the '
                               'number of dyadic scales that must share the failure probability '
                               '$\\delta$.'},
                       {'text': 'If $\\rho$ is fixed in advance (chosen without looking at $S$): '
                                'only the fixed-$\\rho$ bound is needed, so the term '
                                '$\\sqrt{\\log(2+\\log_2(\\gamma/\\rho))/m}$ disappears (and the '
                                'constant in front of $\\mathfrak R_m(\\mathcal H)/\\rho$ is $2$, '
                                'no factor $2$ loss).',
                        'why': 'No union bound over scales is needed because there is only one '
                               'scale. The empirical term $\\widehat R_{S,\\rho}(h)$ and the term '
                               '$\\frac2\\rho\\mathfrak R_m(\\mathcal H)$ stay.'}],
             'corner': 'If you look at the margins on $S$ and then choose the $\\rho$ that gives '
                       'the nicest bound, you are using the uniform-in-$\\rho$ version; the '
                       'log-log term is the honest price. As $\\rho\\to0$, '
                       '$\\Phi_\\rho\\to\\mathbf 1\\{yh\\le0\\}$ but $\\frac2\\rho\\mathfrak R_m$ '
                       'blows up, so $\\rho$ trades the empirical term against complexity. If '
                       '$\\gamma<\\rho$ is allowed the grid has to be extended.',
             'final': '$\\mathbf 1\\{yh\\le0\\}\\le\\Phi_\\rho\\le\\mathbf 1\\{yh<\\rho\\}$ '
                      '($\\Phi_\\rho$ is a $\\tfrac1\\rho$-Lipschitz surrogate). With probability '
                      '$\\ge1-\\delta$, for all $h\\in\\mathcal H$ and all $0<\\rho\\le\\gamma$: '
                      '$R(h)\\lesssim\\widehat R_{S,\\rho}(h)+\\frac2\\rho\\mathfrak R_m(\\mathcal '
                      'H)+\\sqrt{\\frac{\\log(2+\\log_2(\\gamma/\\rho))}{m}}+\\sqrt{\\frac{\\log(1/\\delta)}{2m}}$ '
                      '(explicit constants $4$, $2$, $1$ from the derivation). If $\\rho$ is fixed '
                      'in advance, the term $\\sqrt{\\log(2+\\log_2(\\gamma/\\rho))/m}$ drops and '
                      'the constant in front of $\\mathfrak R_m(\\mathcal H)/\\rho$ is $2$.',
             'further': '(d) plugs the linear bound $\\mathfrak R_m(\\mathcal H)\\le '
                        'r\\Lambda/\\sqrt m$ from (c) into the fixed-$\\rho$ form.'},
            {'id': 'c',
             'title': 'Linear Rademacher bound',
             'question': 'For $\\mathcal{H}=\\{x\\mapsto\\langle '
                         'w,x\\rangle:\\|w\\|\\le\\Lambda\\}$ and $S\\subseteq\\{x:\\|x\\|\\le '
                         'r\\}$, prove '
                         '$\\widehat{\\mathfrak{R}}_S(\\mathcal{H})\\le\\sqrt{r^2\\Lambda^2/m}$.',
             'asking': 'Linear classes are special: the supremum over $w$ in a ball can be '
                       'computed exactly. So the Rademacher complexity reduces to the expected '
                       'length of a random signed sum of the data points, which I can bound with a '
                       'second-moment computation and Jensen.',
             'example': '$m=1$: $\\widehat{\\mathfrak R}_S(\\mathcal H)=\\mathbb '
                        'E_\\sigma\\sup_{\\|w\\|\\le\\Lambda}\\sigma\\langle '
                        'w,x_1\\rangle=\\Lambda\\|x_1\\|\\le\\Lambda r$, which equals '
                        '$r\\Lambda/\\sqrt1$. $m=2$ with orthogonal $x_1,x_2$ of norm $r$: '
                        '$\\|\\sigma_1x_1+\\sigma_2x_2\\|=r\\sqrt2$ for every sign pattern, so '
                        '$\\widehat{\\mathfrak R}_S=\\frac\\Lambda2r\\sqrt2=r\\Lambda/\\sqrt2$: '
                        'the bound is attained.',
             'steps': [{'text': 'For fixed $S$, linearity in $w$ lets us pull $w$ out: '
                                '$$\\widehat{\\mathfrak R}_S(\\mathcal H)=\\mathbb '
                                'E_\\sigma\\sup_{\\|w\\|\\le\\Lambda}\\frac1m\\sum_i\\sigma_i\\langle '
                                'w,x_i\\rangle=\\mathbb '
                                'E_\\sigma\\sup_{\\|w\\|\\le\\Lambda}\\Big\\langle '
                                'w,\\frac1m\\sum_i\\sigma_ix_i\\Big\\rangle.$$',
                        'why': 'The sup over $w$ now only sees one vector, '
                               '$v_\\sigma=\\frac1m\\sum_i\\sigma_ix_i$.'},
                       {'text': 'Cauchy--Schwarz gives $\\langle '
                                'w,v_\\sigma\\rangle\\le\\|w\\|\\|v_\\sigma\\|\\le\\Lambda\\|v_\\sigma\\|$, '
                                'with equality at $w=\\Lambda v_\\sigma/\\|v_\\sigma\\|$. So the '
                                'sup equals $\\Lambda\\|v_\\sigma\\|$ and $\\widehat{\\mathfrak '
                                'R}_S(\\mathcal H)=\\frac\\Lambda m\\,\\mathbb '
                                'E_\\sigma\\big\\|\\sum_i\\sigma_ix_i\\big\\|$.',
                        'why': 'Equality is attained, so this is an identity, not just a bound.'},
                       {'text': 'Second moment: $\\mathbb '
                                'E_\\sigma\\|\\sum_i\\sigma_ix_i\\|^2=\\sum_i\\|x_i\\|^2+\\sum_{i\\ne '
                                'j}\\mathbb E[\\sigma_i\\sigma_j]\\langle '
                                'x_i,x_j\\rangle=\\sum_i\\|x_i\\|^2\\le mr^2$, since $\\mathbb '
                                'E[\\sigma_i\\sigma_j]=0$ for $i\\ne j$ and $\\sigma_i^2=1$. '
                                'Jensen with the concave $\\sqrt\\cdot$ ($\\mathbb E\\sqrt '
                                'Z\\le\\sqrt{\\mathbb EZ}$ for $Z\\ge0$): $\\mathbb '
                                'E\\|\\sum\\sigma_ix_i\\|\\le\\sqrt{\\mathbb '
                                'E\\|\\sum\\sigma_ix_i\\|^2}\\le r\\sqrt m$.',
                        'why': 'Independent mean-zero signs are uncorrelated, so the cross terms '
                               'vanish. The $x_i$ are fixed here (we condition on $S$).'},
                       {'text': 'Combine: $\\widehat{\\mathfrak R}_S(\\mathcal '
                                'H)\\le\\frac\\Lambda m\\cdot r\\sqrt m=\\frac{r\\Lambda}{\\sqrt '
                                'm}=\\sqrt{r^2\\Lambda^2/m}$. Since this holds for every sample in '
                                'the ball, also $\\mathfrak R_m(\\mathcal H)=\\mathbb '
                                'E_S\\widehat{\\mathfrak R}_S(\\mathcal H)\\le r\\Lambda/\\sqrt '
                                'm$.',
                        'why': 'This is the complexity term that plugs into the margin bound (b) '
                               'and then (d).'}],
             'corner': 'If some $\\|x_i\\|>r$, replace $r$ by $\\max_i\\|x_i\\|$; the homework '
                       'assumes $\\|x\\|\\le r$ on $S$.',
             'final': '$\\widehat{\\mathfrak{R}}_S(\\mathcal{H})\\le\\sqrt{r^2\\Lambda^2/m}$ for '
                      '$\\|w\\|\\le\\Lambda$, $\\|x_i\\|\\le r$.',
             'further': 'The $1/\\sqrt m$ rate is dimension-free; compare with VC bounds that '
                        'depend on $d$ (Problem 3 shows the VC dimension of canonical hyperplanes '
                        'is also dimension-free).'},
            {'id': 'd',
             'title': 'From bound to soft-margin SVM (no bias)',
             'question': 'Derive a generalization bound for hyperplanes, pass through hinge + '
                         'change $v=w/\\rho$, and show KKT with a positive multiplier recovers '
                         'soft-margin SVM without bias.',
             'asking': 'Combine (b) and (c) to get a generalization bound for norm-bounded '
                       'hyperplanes; then see that the only data-dependent quantity is the '
                       'empirical margin loss, upper-bound it by a hinge loss, rescale $w$ to '
                       '$v=w/\\rho$, and finally show that the resulting norm-constrained hinge '
                       'minimization is a soft-margin SVM (no bias) once the Lagrange multiplier '
                       'of the norm constraint is positive.',
             'example': 'One point, $m=1$, $x=1$, $y=1$, in one dimension, and radius '
                        '$B=\\Lambda/\\rho$. The objective is $\\max\\{0,1-v\\}$ on $|v|\\le B$. '
                        'If $B\\ge1$, then $v=1$ is feasible with loss $0$: the constraint is '
                        'inactive and $\\mu^\\star=0$. If $B=\\tfrac12$, the minimizer sits on the '
                        'boundary $v=\\tfrac12$; the stationarity condition $-1+2\\mu v=0$ gives '
                        '$\\mu^\\star=1>0$, and the soft-margin SVM '
                        '$\\tfrac12v^2+C\\max\\{0,1-v\\}$ with $C=\\frac1{2\\mu^\\star '
                        'm}=\\tfrac12$ has stationary point $v-C=0$, i.e. $v=\\tfrac12$. '
                        '$\\checkmark$',
             'steps': [{'text': 'Bound. Take $h(x)=\\langle w,x\\rangle$, $\\|w\\|\\le\\Lambda$, '
                                '$\\|x\\|\\le r$, no bias. By (c), $\\mathfrak R_m(\\mathcal '
                                'H)\\le r\\Lambda/\\sqrt m$; by (b) for a fixed $\\rho$, with '
                                'probability $\\ge1-\\delta$ for all such $h$: $$R(h)\\le\\widehat '
                                'R_{S,\\rho}(h)+\\frac{2r\\Lambda}{\\rho\\sqrt '
                                'm}+\\sqrt{\\frac{\\log(1/\\delta)}{2m}}$$ (and the same with '
                                '$\\lesssim$ and the $\\log\\log$ term if $\\rho$ is allowed to '
                                'vary).',
                        'why': 'Everything except $\\widehat R_{S,\\rho}(h)$ is fixed once '
                               '$\\Lambda,\\rho,r,m,\\delta$ are fixed, so to make the bound small '
                               'we should make the empirical margin loss small.'},
                       {'text': 'Hinge upper bound. $\\Phi_\\rho(x,y;h)=\\min\\{1,u\\}$ with '
                                '$u=\\max\\{0,1-yh(x)/\\rho\\}$, so $\\Phi_\\rho\\le '
                                'u=\\max\\{0,1-y\\langle w,x\\rangle/\\rho\\}$. Averaging, '
                                '$\\widehat '
                                'R_{S,\\rho}(h)\\le\\frac1m\\sum_i\\max\\{0,1-y_i\\langle '
                                'w,x_i\\rangle/\\rho\\}$.',
                        'why': 'The minimum with $1$ can only decrease the value. The hinge is '
                               'convex in $w$ (the margin loss is not), which is why we pass to '
                               'it.'},
                       {'text': 'Change of variables $v=w/\\rho$: $y\\langle '
                                'w,x\\rangle/\\rho=y\\langle v,x\\rangle$ and '
                                '$\\|w\\|\\le\\Lambda\\iff\\|v\\|\\le\\Lambda/\\rho$. Minimizing '
                                'the bound on the empirical term therefore gives '
                                '$$\\min_{\\|v\\|\\le\\Lambda/\\rho}\\ '
                                '\\frac1m\\sum_{i=1}^m\\max\\{0,1-y_i\\langle v,x_i\\rangle\\}.$$',
                        'why': '$\\rho$ disappears from the objective and shows up only as the '
                               'radius $B=\\Lambda/\\rho$ of the ball; a margin of $1$ for $v$ is '
                               'a margin of $\\rho$ for $w$.'},
                       {'text': 'Lagrangian. The problem is convex with constraint '
                                '$g(v)=\\|v\\|^2-B^2\\le0$, and $v=0$ has $g(0)=-B^2<0$ (Slater), '
                                'so strong duality and KKT hold: there is $\\mu^\\star\\ge0$ with '
                                '$v^\\star$ minimizing $\\frac1m\\sum_i\\max\\{0,1-y_i\\langle '
                                'v,x_i\\rangle\\}+\\mu^\\star(\\|v\\|^2-B^2)$ and $\\mu^\\star '
                                'g(v^\\star)=0$. If $\\mu^\\star>0$ (so $\\|v^\\star\\|=B$), drop '
                                'the constant $\\mu^\\star B^2$ and multiply by '
                                '$\\frac1{2\\mu^\\star}$: $v^\\star$ minimizes '
                                '$$\\frac12\\|v\\|^2+C\\sum_i\\max\\{0,1-y_i\\langle '
                                'v,x_i\\rangle\\},\\qquad C=\\frac1{2\\mu^\\star m},$$ i.e. (with '
                                'slacks $\\xi_i\\ge\\max\\{0,1-y_i\\langle v,x_i\\rangle\\}$) the '
                                'soft-margin SVM without bias '
                                '$\\min\\frac12\\|v\\|^2+C\\sum\\xi_i$ s.t. $y_i\\langle '
                                'v,x_i\\rangle\\ge1-\\xi_i$, $\\xi_i\\ge0$.',
                        'why': 'Positive multiplier means the constraint is active and acts like a '
                               'penalty $\\mu^\\star\\|v\\|^2$; dividing by $2\\mu^\\star$ makes '
                               'the quadratic term $\\frac12\\|v\\|^2$ as in the SVM, which leaves '
                               'the hinge coefficient $\\frac1{2\\mu^\\star m}=C$ (compare '
                               '$C=\\frac1{2\\lambda m}$ in P1(c) with $\\lambda=\\mu^\\star$).'},
                       {'text': 'Converse (so the equivalence is genuine). For any $C>0$ let $v_C$ '
                                'be the soft-margin solution and $B=\\|v_C\\|$. For any $v$ with '
                                '$\\|v\\|\\le B$: '
                                '$\\frac1m\\sum\\ell(v_C)+\\mu\\|v_C\\|^2\\le\\frac1m\\sum\\ell(v)+\\mu\\|v\\|^2\\le\\frac1m\\sum\\ell(v)+\\mu '
                                'B^2$ ($\\mu=\\frac1{2Cm}$), so $v_C$ minimizes the hinge sum over '
                                'the ball of radius $B$. As $C$ ranges over $(0,\\infty)$ the '
                                'constrained problems with radius $\\Lambda/\\rho$ and the '
                                'soft-margin SVMs describe the same family of solutions.',
                        'why': 'This shows the correspondence $\\Lambda/\\rho\\leftrightarrow C$ '
                               'is two-sided (for radii at which the constraint is active).'}],
             'corner': 'If $\\mu^\\star=0$ the norm constraint is inactive: $v^\\star$ is just an '
                       'unregularized hinge minimizer inside the ball (e.g. separable data with a '
                       'large radius). That is the limit $C=\\infty$, not a soft-margin SVM with '
                       'finite $C$. Also minimizing the hinge upper bound does not minimize the '
                       'true error: the bound is loose when many points have margin between $0$ '
                       'and $\\rho$ or far beyond $\\rho$.',
             'final': '$R(h)\\le\\widehat R_{S,\\rho}(h)+\\frac{2r\\Lambda}{\\rho\\sqrt '
                      'm}+\\sqrt{\\log(1/\\delta)/(2m)}$; since $\\Phi_\\rho\\le$ '
                      'hinge$(\\cdot/\\rho)$, with $v=w/\\rho$ we minimize '
                      '$\\frac1m\\sum_i\\max\\{0,1-y_i\\langle v,x_i\\rangle\\}$ over '
                      '$\\|v\\|\\le\\Lambda/\\rho$. If the optimal multiplier $\\mu^\\star>0$, '
                      'this is the soft-margin SVM without bias '
                      '$\\min\\frac12\\|v\\|^2+C\\sum\\xi_i$ with $C=\\dfrac1{2\\mu^\\star m}$.',
             'further': 'Reading the other way: choosing $C$ in the SVM is choosing the radius '
                        '$\\Lambda/\\rho$ of the hypothesis ball, i.e. the complexity term of the '
                        'bound.'}]},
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
             'example': 'Take $x_1=+1$, $x_2=-1$ on a line and the labeling $y=(+1,-1)$. A '
                        'canonical $w$ needs $w\\cdot x_1\\ge1$ and $w\\cdot x_2\\le-1$, i.e. '
                        '$w\\cdot(x_1-x_2)\\ge2$; $w=1$ works. Here $\\sum_iy_ix_i=x_1-x_2=2$ and '
                        'the claim reads $2\\le\\Lambda\\cdot2$, i.e. $\\Lambda\\ge1=\\|w\\|$: '
                        'tight. (The labeling $(+1,+1)$ is not realizable for these two points at '
                        'all, so this pair is not shattered; the inequality is only claimed for '
                        'labelings that are realized.)',
             'steps': [{'text': 'Fix a labeling $y\\in\\{\\pm1\\}^d$. Shattering says some '
                                'canonical hyperplane realizes it: there is $w$ with '
                                '$\\|w\\|\\le\\Lambda$, $\\min_{x\\in S}|\\langle w,x\\rangle|=1$ '
                                'and $\\operatorname{sgn}\\langle w,x_i\\rangle=y_i$ for all '
                                '$i\\le d$. Since $x_i\\in S$ we have $|\\langle '
                                'w,x_i\\rangle|\\ge1$, and the sign is $y_i$, so $y_i\\langle '
                                'w,x_i\\rangle=|\\langle w,x_i\\rangle|\\ge1$.',
                        'why': 'The canonical normalization is on all of $S$, so in particular on '
                               'the $d$ shattered points: no shattered point may be closer than '
                               '$1$ in score.'},
                       {'text': 'Sum over $i$ and use linearity of the inner product: $\\langle '
                                'w,\\sum_iy_ix_i\\rangle=\\sum_iy_i\\langle w,x_i\\rangle\\ge d$.',
                        'why': 'Linearity turns $d$ separate margin inequalities into one inner '
                               'product with the single vector $\\sum_iy_ix_i$.'},
                       {'text': 'Cauchy--Schwarz ($\\langle a,b\\rangle\\le\\|a\\|\\|b\\|$): '
                                '$d\\le\\langle '
                                'w,\\sum_iy_ix_i\\rangle\\le\\|w\\|\\,\\|\\sum_iy_ix_i\\|\\le\\Lambda\\|\\sum_iy_ix_i\\|$.',
                        'why': 'We only need an upper bound, so the direction of $w$ does not '
                               'matter, just $\\|w\\|\\le\\Lambda$.'}],
             'corner': 'Ties $w\\cdot x_i=0$ are excluded by canonical normalization on $S$; '
                       'without $\\min|w\\cdot x|\\ge 1$ the VC dimension could be infinite even '
                       'in bounded balls.',
             'final': 'For every labeling $y\\in\\{\\pm1\\}^d$ of shattered points '
                      '$x_1,\\dots,x_d\\in S$: $d\\le\\Lambda\\big\\|\\sum_{i=1}^dy_ix_i\\big\\|$.',
             'further': '(b) averages this over random $y$; the bound has the form "number of '
                        'points $\\le$ norm bound $\\times$ length of a random signed sum".'},
            {'id': 'b',
             'title': 'Random signs + Jensen',
             'question': 'Take independent Rademacher $Y_i$ and use Jensen to show '
                         '$d\\le\\Lambda\\sqrt{\\sum_i\\|x_i\\|^2}$.',
             'asking': '(a) is true for every labeling, so it is true for a random one. Averaging '
                       'over random signs turns the norm of a signed sum into something computable '
                       '(the squared norm has no cross terms), and Jensen moves the expectation '
                       'inside the square root.',
             'example': 'Orthogonal points $x_i=re_i$, $i\\le d$. For every sign vector '
                        '$\\|\\sum_iy_ix_i\\|^2=dr^2$, so $\\mathbb E\\|\\cdot\\|=r\\sqrt d$ '
                        'exactly, Jensen is an equality, and (b) reads $d\\le\\Lambda r\\sqrt d$.',
             'steps': [{'text': 'Let $Y_1,\\dots,Y_d$ be i.i.d. uniform on $\\{\\pm1\\}$. Every '
                                'pattern in $\\{\\pm1\\}^d$ is realized by the class (shattering), '
                                'so (a) applies to each realization: '
                                '$d\\le\\Lambda\\|\\sum_iY_ix_i\\|$ for every outcome of $Y$.',
                        'why': 'Shattering means all $2^d$ labelings, so a random labeling is a '
                               'legal input to (a); the points $x_i$ are fixed, only $Y$ is '
                               'random.'},
                       {'text': 'Take expectation over $Y$. The left side is a constant, so '
                                '$d\\le\\Lambda\\,\\mathbb E\\big\\|\\sum_iY_ix_i\\big\\|$.',
                        'why': 'An inequality that holds for every outcome holds on average.'},
                       {'text': "Jensen's inequality for the concave function $\\sqrt\\cdot$: "
                                '$\\mathbb E\\sqrt Z\\le\\sqrt{\\mathbb EZ}$ for $Z\\ge0$. Apply '
                                'it with $Z=\\|\\sum_iY_ix_i\\|^2$: $$\\mathbb '
                                'E\\Big\\|\\sum_iY_ix_i\\Big\\|\\le\\sqrt{\\mathbb '
                                'E\\Big\\|\\sum_iY_ix_i\\Big\\|^2}.$$',
                        'why': 'Concavity: the chord lies below the curve, so the mean of $\\sqrt '
                               'Z$ is at most the square root of the mean.'},
                       {'text': 'Compute the second moment: $\\mathbb '
                                'E\\|\\sum_iY_ix_i\\|^2=\\sum_i\\|x_i\\|^2+\\sum_{i\\ne j}\\mathbb '
                                'E[Y_iY_j]\\langle x_i,x_j\\rangle=\\sum_i\\|x_i\\|^2$, because '
                                '$Y_i^2=1$ and, by independence and mean $0$, $\\mathbb '
                                'E[Y_iY_j]=\\mathbb E Y_i\\,\\mathbb E Y_j=0$ for $i\\ne j$. '
                                'Combine: $d\\le\\Lambda\\sqrt{\\sum_{i=1}^d\\|x_i\\|^2}$.',
                        'why': 'Cross terms vanish because independent signs are uncorrelated.'}],
             'corner': 'Squaring (a) first and averaging gives $d^2\\le\\Lambda^2\\sum\\|x_i\\|^2$ '
                       'directly, the same bound without Jensen; the handout asks for the Jensen '
                       'route. Jensen loses nothing when $\\|\\sum Y_ix_i\\|$ does not depend on '
                       '$Y$ (orthogonal points of equal norm, as in the warm-up). The argument '
                       'needs $Y$ independent of the points, which holds because the $x_i$ are '
                       'fixed.',
             'final': 'Using (a) for random independent signs, then Jensen and $\\mathbb '
                      'E[Y_iY_j]=0$ ($i\\ne j$): $d\\le\\Lambda\\,\\mathbb '
                      'E\\|\\sum_iY_ix_i\\|\\le\\Lambda\\sqrt{\\sum_{i=1}^d\\|x_i\\|^2}$.',
             'further': 'Same trick as the Rademacher complexity of linear classes in P2(c): signs '
                        'make the squared norm of a sum additive.'},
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
             'corner': 'Tightness: take $x_i=re_i$ for $i\\le d$ (orthogonal, $S=\\{x_i\\}$). For '
                       'any labeling $y$ the vector $w=\\frac1r\\sum_iy_ie_i$ has $\\langle '
                       'w,x_i\\rangle=y_i$, so $\\min_S|\\langle w,x\\rangle|=1$, and '
                       '$\\|w\\|=\\sqrt d/r\\le\\Lambda$ iff $d\\le r^2\\Lambda^2$. So when '
                       '$r^2\\Lambda^2\\ge d$ the class does shatter these $d$ points and the '
                       'bound $d\\le r^2\\Lambda^2$ cannot be improved in general. If '
                       '$r\\Lambda<1$ no point can be shattered at all (the canonical conditions '
                       'are infeasible). The bound is dimension-free: the ambient dimension never '
                       'entered.',
             'final': 'On $S\\subseteq\\{\\|x\\|\\le r\\}$, any set of canonical hyperplanes with '
                      '$\\|w\\|\\le\\Lambda$ can shatter at most $d\\le r^2\\Lambda^2$ points; the '
                      'bound is attained by orthogonal points $re_i$ when $r^2\\Lambda^2=d$.',
             'further': 'This is the "margin $\\Rightarrow$ small VC dimension" fact behind '
                        'large-margin generalization: with $\\Lambda\\sim1/\\text{margin}$, '
                        '$d\\le(r/\\text{margin})^2$.'}]},
 {'num': 4,
  'title': 'Sparse SVM',
  'points': '20',
  'setup': 'Parametrize $w=\\sum_{j=1}^m\\alpha_j y_j x_j$ and penalize $\\alpha$ instead of $w$ '
           'directly. Compare $\\ell_2$ vs $\\ell_1$ regularization on coefficients.',
  'parts': [{'id': 'a',
             'title': 'Signed $\\alpha$ as primal SVM',
             'question': 'If $\\alpha_i\\ge 0$ is dropped, show the problem is a primal SVM; '
                         'identify the feature map and coefficients.',
             'asking': 'Write the $\\alpha$-parametrized problem out and see it is just the '
                       'ordinary soft-margin primal $\\min\\frac12\\|u\\|^2+C\\sum\\xi_i$ s.t. '
                       '$y_i(\\langle u,\\psi(x_i)\\rangle+b)\\ge1-\\xi_i$ for some explicit '
                       'feature map $\\psi$ and weight vector $u$, once the sign constraint '
                       '$\\alpha_i\\ge0$ is dropped. I also have to say what the new coefficients '
                       'mean.',
             'example': '$m=2$, $x_1=1$ ($y_1=+1$), $x_2=-1$ ($y_2=-1$), $G_{ij}=x_ix_j$. The '
                        'score is $\\sum_j\\alpha_jy_jG_{ij}+b$ at $x_i$. Feature map '
                        '$\\psi(x)=(y_1x_1x,\\;y_2x_2x)=(x,\\;x)$, weights '
                        '$u=\\alpha=(\\alpha_1,\\alpha_2)$: '
                        '$\\langle\\alpha,\\psi(x)\\rangle=(\\alpha_1+\\alpha_2)x$, the same as '
                        '$\\sum_j\\alpha_jy_jG_{xj}$. $\\checkmark$',
             'steps': [{'text': 'The handout problem with $G_{ij}=\\langle x_i,x_j\\rangle$: '
                                '$$\\min_{\\alpha,b,\\xi}\\ '
                                '\\tfrac12\\sum_{i=1}^m\\alpha_i^2+C\\sum_i\\xi_i\\quad\\text{s.t.}\\quad '
                                'y_i\\Big(\\sum_{j=1}^m\\alpha_jy_jG_{ij}+b\\Big)\\ge1-\\xi_i,\\ '
                                '\\ \\xi_i\\ge0,\\ \\ \\alpha_i\\ge0.$$',
                        'why': 'Here $w=\\sum_j\\alpha_jy_jx_j$, so '
                               '$\\sum_j\\alpha_jy_jG_{ij}=\\langle w,x_i\\rangle$, but the '
                               'regularizer is on $\\alpha$, not on $w$.'},
                       {'text': 'Define the feature map $\\psi:\\mathcal X\\to\\mathbb R^m$, '
                                '$\\psi(x)_j=y_j\\langle x_j,x\\rangle$ (label times similarity to '
                                'training point $j$). Then '
                                '$\\langle\\alpha,\\psi(x)\\rangle=\\sum_j\\alpha_jy_j\\langle '
                                'x_j,x\\rangle=\\langle w,x\\rangle$. With $u=\\alpha\\in\\mathbb '
                                'R^m$ the constraints read $y_i(\\langle '
                                'u,\\psi(x_i)\\rangle+b)\\ge1-\\xi_i$ and the objective is '
                                '$\\tfrac12\\|u\\|^2+C\\sum\\xi_i$. Dropping $\\alpha_i\\ge0$, '
                                'this is exactly the standard soft-margin SVM primal in the '
                                'feature space $\\mathbb R^m$ (data $\\psi(x_i)$, weights '
                                '$u=\\alpha$).',
                        'why': 'Everything that used to be "kernel $\\times$ coefficient" is now '
                               'an ordinary inner product in a data-dependent $m$-dimensional '
                               'space.'},
                       {'text': 'Role of the new coefficients: $\\alpha_j$ is the weight given to '
                                'training point $j$ (its signed similarity to the new point), so '
                                'the classifier is a weighted vote of the training points; the '
                                'feature $\\psi$ is the "empirical kernel map". Note: the induced '
                                'kernel of this lifted SVM is $\\tilde '
                                "K(x,x')=\\langle\\psi(x),\\psi(x')\\rangle=\\sum_j\\langle "
                                "x,x_j\\rangle\\langle x_j,x'\\rangle$ (labels cancel), i.e. "
                                '$\\tilde K=G^2$ on the training set, not $G$. With '
                                '$\\alpha_j\\ge0$ kept, we get an SVM whose weight vector is '
                                'sign-constrained, so it is not covered by the plain SVM.',
                        'why': 'A common slip is to say the kernel is $y_iy_jG_{ij}$; that is the '
                               'matrix in the dual objective of the original SVM, not the Gram '
                               'matrix of $\\psi$.'}],
             'corner': '$\\psi$ depends on the training set (and labels), and its dimension is $m$ '
                       'regardless of the input dimension. Without $\\alpha\\ge0$ the minimizer '
                       'need not satisfy $\\alpha\\ge0$, so the free problem is a relaxation of '
                       'the original. The regularizer $\\tfrac12\\|\\alpha\\|^2$ is not '
                       '$\\tfrac12\\|w\\|^2$: $\\|w\\|^2=\\alpha^\\top Q\\alpha$ with '
                       '$Q_{ij}=y_iy_jG_{ij}$.',
             'final': 'Without $\\alpha_i\\ge0$ the problem is the standard soft-margin primal '
                      '$\\min\\tfrac12\\|u\\|^2+C\\sum\\xi_i$ s.t. $y_i(\\langle '
                      'u,\\psi(x_i)\\rangle+b)\\ge1-\\xi_i$, $\\xi\\ge0$, with feature map '
                      '$\\psi(x)_j=y_j\\langle x_j,x\\rangle\\in\\mathbb R^m$ and weights '
                      '$u=\\alpha$ (weight on training point $j$); its Gram matrix is $\\tilde '
                      'K=G^2$.',
             'further': '(b) dualizes this with $\\alpha\\ge0$ kept; (c) swaps '
                        '$\\tfrac12\\|\\alpha\\|_2^2$ for $\\|\\alpha\\|_1$.'},
            {'id': 'b',
             'title': 'Dual with $\\alpha_i\\ge 0$',
             'question': 'Write the dual while keeping $\\alpha_i\\ge 0$.',
             'asking': 'Dualize the $\\alpha$-parametrized problem, this time keeping '
                       '$\\alpha_i\\ge0$. Each constraint ($y_i(\\cdot)\\ge1-\\xi_i$, '
                       '$\\xi_i\\ge0$, $\\alpha_j\\ge0$) gets a multiplier, eliminate '
                       '$\\alpha,b,\\xi$, and see what the dual looks like compared with the usual '
                       'kernel SVM dual.',
             'example': 'Same two points as in (a): '
                        '$G=\\begin{pmatrix}1&-1\\\\-1&1\\end{pmatrix}$, '
                        '$Q=\\begin{pmatrix}1&1\\\\1&1\\end{pmatrix}$. $\\sum\\beta_iy_i=0$ forces '
                        '$\\beta_1=\\beta_2=\\beta$ and $Q\\beta=2\\beta(1,1)\\ge0$, so '
                        '$(Q\\beta)_+=Q\\beta$. Dual: '
                        '$2\\beta-\\tfrac12\\cdot8\\beta^2=2\\beta-4\\beta^2$, maximized at '
                        '$\\beta=\\tfrac14$ (needs $C\\ge\\tfrac14$), value $\\tfrac14$, and '
                        '$\\alpha=Q\\beta=(\\tfrac12,\\tfrac12)$. Primal check: with $b=0$ the '
                        'constraints are $\\alpha_1+\\alpha_2\\ge1$ and the cheapest is '
                        '$\\alpha=(\\tfrac12,\\tfrac12)$ with cost '
                        '$\\tfrac12(\\tfrac14+\\tfrac14)=\\tfrac14$. $\\checkmark$ (duality gap '
                        '$0$).',
             'steps': [{'text': 'Lagrangian, with $\\beta_i\\ge0$ for the margin constraints, '
                                '$\\mu_i\\ge0$ for $\\xi_i\\ge0$ and $\\delta_j\\ge0$ for '
                                '$\\alpha_j\\ge0$: $$\\mathcal '
                                'L=\\tfrac12\\|\\alpha\\|^2+C\\sum_i\\xi_i-\\sum_i\\beta_i\\Big[y_i\\Big(\\sum_j\\alpha_jy_jG_{ij}+b\\Big)-1+\\xi_i\\Big]-\\sum_i\\mu_i\\xi_i-\\sum_j\\delta_j\\alpha_j.$$ '
                                'Stationarity: $\\partial_{\\xi_i}$: $C-\\beta_i-\\mu_i=0$, so '
                                '$0\\le\\beta_i\\le C$. $\\partial_b$: $\\sum_i\\beta_iy_i=0$. '
                                '$\\partial_{\\alpha_j}$: '
                                '$\\alpha_j-\\sum_i\\beta_iy_iy_jG_{ij}-\\delta_j=0$, i.e. '
                                '$$\\alpha=Q\\beta+\\delta,\\qquad Q_{ij}=y_iy_jG_{ij}\\ \\ '
                                '(Q\\text{ symmetric}).$$',
                        'why': 'Each condition is "derivative of a convex function of that '
                               'variable $=0$"; the $\\xi$ and $b$ conditions are the same as for '
                               'the plain SVM. The new one is the $\\alpha$-condition, which is '
                               'where the old dual went wrong.'},
                       {'text': 'Substitute. The $\\xi$ terms cancel by the $\\xi$-condition, the '
                                '$b$ term vanishes, and the remaining terms are '
                                '$\\tfrac12\\|\\alpha\\|^2-\\sum_j\\alpha_j(Q\\beta)_j-\\sum_j\\delta_j\\alpha_j+\\sum_i\\beta_i=\\tfrac12\\|\\alpha\\|^2-\\langle\\alpha,Q\\beta+\\delta\\rangle+\\sum\\beta_i$. '
                                'With $\\alpha=Q\\beta+\\delta$ this is '
                                '$$g(\\beta,\\delta)=\\sum_i\\beta_i-\\tfrac12\\|Q\\beta+\\delta\\|^2.$$ '
                                'So the dual is $\\max\\ '
                                '\\sum_i\\beta_i-\\tfrac12\\|Q\\beta+\\delta\\|^2$ over '
                                '$0\\le\\beta\\le C$, $\\sum\\beta_iy_i=0$, $\\delta\\ge0$.',
                        'why': 'Same bookkeeping as in P1(b): plug the stationary point back in, '
                               'so the Lagrangian collapses to a function of the multipliers '
                               'only.'},
                       {'text': 'Eliminate $\\delta$. For fixed $\\beta$ maximizing $g$ over '
                                '$\\delta\\ge0$ means minimizing $\\|Q\\beta+\\delta\\|^2$; this '
                                'is coordinatewise, $\\delta_j=\\max\\{0,-(Q\\beta)_j\\}$, which '
                                'gives $Q\\beta+\\delta=(Q\\beta)_+$ (positive part, entrywise). '
                                'Dual: $$\\max_{\\beta}\\ '
                                '\\sum_i\\beta_i-\\tfrac12\\big\\|(Q\\beta)_+\\big\\|^2\\quad\\text{s.t.}\\quad0\\le\\beta_i\\le '
                                'C,\\ \\ \\sum_i\\beta_iy_i=0,$$ and the primal coefficients are '
                                '$\\alpha_j=\\max\\{(Q\\beta)_j,0\\}$. Strong duality holds '
                                '(convex QP, linear constraints, feasible).',
                        'why': 'Compare: without $\\alpha_j\\ge0$, $\\delta=0$ and the dual is '
                               '$\\sum\\beta_i-\\tfrac12\\beta^\\top Q^2\\beta$, the plain SVM '
                               'dual in feature space with Gram matrix $G^2$ (consistent with '
                               '(a)). The sign constraint on $\\alpha$ replaces $Q\\beta$ by its '
                               'positive part.'},
                       {'text': 'Why this is not the usual kernel dual '
                                '$\\sum\\beta_i-\\tfrac12\\beta^\\top Q\\beta$: that dual belongs '
                                'to the penalty $\\tfrac12\\|w\\|^2=\\tfrac12\\alpha^\\top '
                                'Q\\alpha$ and would put $Q$, not $Q^2$ or $(Q\\beta)_+$, in the '
                                'quadratic term. Here the penalty is $\\tfrac12\\|\\alpha\\|^2$. '
                                'KKT linkage: $\\delta_j\\alpha_j=0$, so $\\alpha_j>0$ only when '
                                '$(Q\\beta)_j>0$; $\\beta_i>0$ marks the support vectors (margin '
                                'constraints that are active), and $0<\\beta_i<C$ gives $b$ from '
                                '$y_i(\\sum_j\\alpha_jy_jG_{ij}+b)=1$.',
                        'why': 'I checked numerically on random small instances that the optimal '
                               'value of this dual equals the optimal value of the primal, and '
                               'that the plain kernel dual has a different value.'}],
             'corner': 'If $Q\\beta\\ge0$ at the optimum the constraint $\\alpha\\ge0$ is inactive '
                       'and the answer coincides with the free-$\\alpha$ dual '
                       '$\\sum\\beta-\\tfrac12\\|Q\\beta\\|^2$. If some $(Q\\beta)_j<0$ that '
                       'coefficient is clamped to $\\alpha_j=0$. The dual objective is no longer a '
                       'plain quadratic form: it is a piecewise-quadratic concave function of '
                       '$\\beta$.',
             'final': '$\\displaystyle\\max_{\\beta}\\ '
                      '\\sum_i\\beta_i-\\tfrac12\\|(Q\\beta)_+\\|^2$ s.t. $0\\le\\beta_i\\le C$, '
                      '$\\sum_i\\beta_iy_i=0$, $Q_{ij}=y_iy_j\\langle x_i,x_j\\rangle$, with '
                      '$\\alpha_j=\\max\\{(Q\\beta)_j,0\\}$. Equivalently '
                      '$\\max_{\\beta,\\delta\\ge0}\\sum\\beta_i-\\tfrac12\\|Q\\beta+\\delta\\|^2$; '
                      'without $\\alpha\\ge0$ it is $\\sum\\beta_i-\\tfrac12\\|Q\\beta\\|^2$.',
             'further': 'Contrast with (c): with $\\|\\alpha\\|_1$ the quadratic term disappears '
                        'altogether.'},
            {'id': 'c',
             'title': '$\\ell_1$ on $\\alpha$ and dual constraints',
             'question': 'Replace $\\tfrac12\\|\\alpha\\|_2^2$ by $\\|\\alpha\\|_1$; derive the '
                         'dual with nonnegativity and explain how dual constraints differ from the '
                         '$\\ell_2$ case.',
             'asking': 'Replace the penalty $\\tfrac12\\|\\alpha\\|_2^2$ by $\\|\\alpha\\|_1$ and '
                       'keep $\\alpha\\ge0$. Because $\\alpha\\ge0$, '
                       '$\\|\\alpha\\|_1=\\sum_j\\alpha_j$ is linear, so the primal is a linear '
                       'program. Dualize it the same way as in (b) and compare which constraints '
                       'the dual has.',
             'example': 'Same two points ($Q=\\begin{pmatrix}1&1\\\\1&1\\end{pmatrix}$). The '
                        'constraints $\\beta_1=\\beta_2=\\beta$ and $(Q\\beta)_j=2\\beta\\le1$ '
                        'give $\\beta\\le\\tfrac12$; the LP $\\max2\\beta$ s.t. '
                        '$\\beta\\le\\min\\{C,\\tfrac12\\}$ gives value $1$ for $C\\ge\\tfrac12$. '
                        'Primal: $\\min\\alpha_1+\\alpha_2$ s.t. $\\alpha_1+\\alpha_2\\ge1$ has '
                        'value $1$ and any split of $\\alpha$ is optimal, so both constraints '
                        '$(Q\\beta)_j\\le1$ are tight, as complementary slackness allows.',
             'steps': [{'text': 'Primal: $$\\min_{\\alpha,b,\\xi}\\ '
                                '\\sum_j\\alpha_j+C\\sum_i\\xi_i\\quad\\text{s.t.}\\quad '
                                'y_i\\Big(\\sum_j\\alpha_jy_jG_{ij}+b\\Big)\\ge1-\\xi_i,\\ '
                                '\\xi_i\\ge0,\\ \\alpha_j\\ge0.$$ '
                                '($\\|\\alpha\\|_1=\\sum_j\\alpha_j$ on $\\alpha\\ge0$.)',
                        'why': 'Keeping $\\alpha\\ge0$ is what makes $\\|\\alpha\\|_1$ '
                               'differentiable (linear) on the feasible set.'},
                       {'text': 'Lagrangian with the same multipliers as in (b): $$\\mathcal '
                                'L=\\sum_j\\alpha_j+C\\sum_i\\xi_i-\\sum_i\\beta_i\\Big[y_i\\Big(\\sum_j\\alpha_jy_jG_{ij}+b\\Big)-1+\\xi_i\\Big]-\\sum_i\\mu_i\\xi_i-\\sum_j\\delta_j\\alpha_j.$$ '
                                'Stationarity in $\\xi_i$ and $b$ is unchanged: $0\\le\\beta_i\\le '
                                'C$, $\\sum_i\\beta_iy_i=0$. In $\\alpha_j$: '
                                '$1-\\sum_i\\beta_iy_iy_jG_{ij}-\\delta_j=0$, i.e. '
                                '$(Q\\beta)_j=1-\\delta_j\\le1$.',
                        'why': 'Now $\\mathcal L$ is linear in $\\alpha$, so the only way the '
                               'infimum over $\\alpha$ is not $-\\infty$ is that the coefficient '
                               'of every $\\alpha_j$ vanishes; that is the stationarity condition, '
                               'and it becomes a constraint on the multipliers.'},
                       {'text': 'Substitute: all $\\alpha$, $\\xi$ and $b$ terms cancel, leaving '
                                '$\\sum_i\\beta_i$. Dual (a linear program): $$\\max_\\beta\\ '
                                '\\sum_i\\beta_i\\quad\\text{s.t.}\\quad0\\le\\beta_i\\le '
                                'C,\\quad\\sum_i\\beta_iy_i=0,\\quad\\sum_i\\beta_iy_iy_jG_{ij}\\le1\\ '
                                '\\ \\text{for every }j=1,\\dots,m.$$',
                        'why': 'Strong duality holds for feasible LPs. I checked this numerically '
                               'against a direct LP solution of the primal on random instances.'},
                       {'text': 'Differences from the $\\ell_2$ dual in (b): (i) the objective is '
                                'linear, with no quadratic term; (ii) there are $m$ extra linear '
                                'inequalities $(Q\\beta)_j\\le1$, one for each coefficient '
                                '$\\alpha_j$ (in (b) the only constraints are the box and the '
                                'balance, plus the positive part inside the objective); (iii) by '
                                'complementary slackness $\\delta_j\\alpha_j=0$ with '
                                '$\\delta_j=1-(Q\\beta)_j$, so $\\alpha_j>0$ only where '
                                '$(Q\\beta)_j=1$ is tight — typically few $j$, hence sparse '
                                '$\\alpha$. If $\\alpha$ were free in sign, the constraint would '
                                'be two-sided $|(Q\\beta)_j|\\le1$ (the dual-norm constraint '
                                '$\\|Q\\beta\\|_\\infty\\le1$ of the $\\ell_1$ norm); with '
                                '$\\alpha\\ge0$ it is one-sided.',
                        'why': 'A one-sided inequality is what a sign-constrained variable '
                               'produces; a free variable produces an equality in the Lagrangian '
                               'dual of a linear term and, through $\\|\\cdot\\|_1$, the symmetric '
                               'box. On random instances the one-sided dual matched the primal LP '
                               'on all of them, while the two-sided one did not.'}],
             'corner': 'The dual is a linear program, so one can use an LP solver instead of SMO. '
                       'Sparsity: $\\ell_1$ makes coefficients exactly zero for non-tight $j$; in '
                       'the $\\ell_2$ case $\\alpha=(Q\\beta)_+$ is generally dense. If the primal '
                       'were not restricted to $\\alpha\\ge0$ one would split '
                       '$\\alpha=\\alpha^+-\\alpha^-$ and get the two-sided constraint.',
             'final': 'With $\\alpha\\ge0$, $\\|\\alpha\\|_1=\\sum\\alpha_j$ and the dual is the '
                      'LP $\\max\\sum_i\\beta_i$ s.t. $0\\le\\beta_i\\le C$, $\\sum\\beta_iy_i=0$, '
                      '$\\sum_i\\beta_iy_iy_j\\langle x_i,x_j\\rangle\\le1$ for all $j$. Versus '
                      'the $\\ell_2$ case: linear (not quadratic) objective, plus one extra '
                      'inequality per coefficient ($(Q\\beta)_j\\le1$); tight constraints '
                      '$\\Leftrightarrow\\alpha_j>0$ (sparsity). (Free $\\alpha$ would give '
                      '$|(Q\\beta)_j|\\le1$.)',
             'further': 'LP duality here is the same mechanism as in the LASSO / basis-pursuit '
                        'duals ($\\ell_1$ primal $\\leftrightarrow$ $\\ell_\\infty$ dual '
                        'constraint).'}]},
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
             'asking': 'Two facts about '
                       '$F_S(w)=\\frac\\lambda2\\|w\\|^2+\\frac1m\\sum_j\\ell(w,z_j)$ that the '
                       'stability proof will use: the hinge is $R$-Lipschitz in $w$ when '
                       '$\\|x\\|\\le R$, and $F_S$ is $\\lambda$-strongly convex — which I also '
                       'need in the form "at the minimizer, $F_S(w)\\ge '
                       'F_S(w_S)+\\frac\\lambda2\\|w-w_S\\|^2$".',
             'example': 'One-dimensional $x=1$, $y=+1$: $\\ell(w)=|\\max\\{0,1-w\\}|$ changes '
                        'slope only at $w=1$; difference across $u,v$ never exceeds $|u-v|$.',
             'steps': [{'text': 'Hinge as a composition: $\\ell(w,z)=\\phi(g(w))$ with '
                                '$\\phi(t)=\\max\\{0,t\\}$ and $g(w)=1-y\\langle w,x\\rangle$. '
                                '$\\phi$ is $1$-Lipschitz '
                                '($|\\max\\{0,s\\}-\\max\\{0,t\\}|\\le|s-t|$: the slope is $0$ or '
                                '$1$).',
                        'why': 'Slopes of $\\max\\{0,t\\}$ are only $0$ and $1$, so no difference '
                               'can be stretched.'},
                       {'text': '$|g(u)-g(v)|=|y\\langle u-v,x\\rangle|\\le\\|x\\|\\,\\|u-v\\|\\le '
                                'R\\|u-v\\|$ (Cauchy--Schwarz, $|y|=1$, $\\|x\\|\\le R$). Hence '
                                '$|\\ell(u,z)-\\ell(v,z)|\\le|g(u)-g(v)|\\le R\\|u-v\\|$.',
                        'why': 'Cauchy--Schwarz needs $\\|x\\|\\le R$, the uniform bound on '
                               'inputs; this is the only place where $R$ enters.'},
                       {'text': 'Strong convexity. Say $F$ is $\\lambda$-strongly convex if '
                                '$F(tu+(1-t)v)\\le '
                                'tF(u)+(1-t)F(v)-\\frac\\lambda2t(1-t)\\|u-v\\|^2$ for all $u,v$ '
                                'and $t\\in[0,1]$. For $\\frac\\lambda2\\|w\\|^2$ this holds with '
                                'equality, since '
                                '$t\\|u\\|^2+(1-t)\\|v\\|^2-\\|tu+(1-t)v\\|^2=t(1-t)\\|u-v\\|^2$. '
                                'The averaged hinge is convex (max of affine functions), i.e. it '
                                'satisfies the same inequality with $0$ in place of '
                                '$\\frac\\lambda2t(1-t)\\|u-v\\|^2$; adding the two inequalities '
                                'shows $F_S$ satisfies it with modulus $\\lambda$.',
                        'why': 'Convex plus ($\\lambda$-strongly convex) stays $\\lambda$-strongly '
                               'convex: the convex part satisfies the inequality with $0$ in place '
                               'of $\\frac\\lambda2t(1-t)\\|u-v\\|^2$.'},
                       {'text': 'Consequence at the minimizer $w_S$ of $F_S$: for any $w$ and '
                                '$t\\in(0,1)$, $F_S(w_S)\\le F_S(tw+(1-t)w_S)\\le '
                                'tF_S(w)+(1-t)F_S(w_S)-\\frac\\lambda2t(1-t)\\|w-w_S\\|^2$. Cancel '
                                '$(1-t)F_S(w_S)$, divide by $t$, let $t\\to0$: $$F_S(w)\\ge '
                                'F_S(w_S)+\\frac\\lambda2\\|w-w_S\\|^2\\qquad\\text{for all }w.$$',
                        'why': 'No gradients or subgradients are needed (the hinge is not '
                               'differentiable); only the definition and optimality of $w_S$.'}],
             'corner': 'Without the regularizer ($\\lambda=0$) the minimizer need not be unique '
                       'and the argument fails (no quadratic growth). Also, the hinge is not '
                       'differentiable at $y\\langle w,x\\rangle=1$, which is why I avoided the '
                       '"Hessian $=\\lambda I$" argument.',
             'final': '$|\\ell(u,z)-\\ell(v,z)|\\le R\\|u-v\\|$ for $\\|x\\|\\le R$; $F_S$ is '
                      '$\\lambda$-strongly convex, hence has a unique minimizer $w_S$ with '
                      '$F_S(w)\\ge F_S(w_S)+\\frac\\lambda2\\|w-w_S\\|^2$ for all $w$.',
             'further': 'The quadratic-growth inequality is the engine of (b); it is also why '
                        '$\\lambda$ appears in the denominator of every stability bound.'},
            {'id': 'b',
             'title': 'Bound $\\|w_S-w_{S^{(i)}}\\|$',
             'question': 'Prove $\\|w_S-w_{S^{(i)}}\\|\\le 2R/(\\lambda m)$.',
             'asking': "If I replace one training point, how far can the minimizer move? I'll use "
                       'the quadratic-growth inequality from (a) at both minimizers, add the two '
                       'inequalities, and see that the left side is a difference of the single '
                       'changed hinge term, which (a) bounds by $\\|w_S-w_{S^{(i)}}\\|$.',
             'example': 'Large $\\lambda$ or large $m$ both shrink the weight movement — more '
                        'regularization or more data stabilizes the ERM.',
             'steps': [{'text': "Notation: $F=F_S$, $F'=F_{S^{(i)}}$, $w=w_S$, $w'=w_{S^{(i)}}$, "
                                "$\\Delta=w-w'$. $F$ and $F'$ differ only in the $i$-th hinge "
                                'term: for every $u$, '
                                "$$F(u)-F'(u)=\\frac1m\\big[\\ell(u,z_i)-\\ell(u,z_i')\\big].$$",
                        'why': 'All other $m-1$ terms and the regularizer are shared.'},
                       {'text': "Quadratic growth (a) at each minimizer: $F(w')\\ge "
                                "F(w)+\\frac\\lambda2\\|\\Delta\\|^2$ and $F'(w)\\ge "
                                "F'(w')+\\frac\\lambda2\\|\\Delta\\|^2$. Add them: "
                                "$$\\big[F(w')-F'(w')\\big]+\\big[F'(w)-F(w)\\big]\\ge\\lambda\\|\\Delta\\|^2.$$",
                        'why': 'This is the "cross" comparison: each minimizer is evaluated on the '
                               "other objective. Adding makes $F(w)$ and $F'(w')$ appear with "
                               'opposite signs on both sides and cancel.'},
                       {'text': 'Insert the one-term difference: left side '
                                "$=\\frac1m\\big[\\ell(w',z_i)-\\ell(w',z_i')\\big]+\\frac1m\\big[\\ell(w,z_i')-\\ell(w,z_i)\\big]=\\frac1m\\big[\\ell(w',z_i)-\\ell(w,z_i)\\big]+\\frac1m\\big[\\ell(w,z_i')-\\ell(w',z_i')\\big]$. "
                                "Both $z_i$ and $z_i'$ have $\\|x\\|\\le R$, so (a) bounds each "
                                'bracket by $R\\|\\Delta\\|$: '
                                '$$\\lambda\\|\\Delta\\|^2\\le\\frac{2R}m\\|\\Delta\\|.$$',
                        'why': 'Regrouping puts same-point differences together so that '
                               'Lipschitzness in $w$ (not in $z$) can be used.'},
                       {'text': 'If $\\Delta=0$ there is nothing to prove; otherwise divide by '
                                '$\\|\\Delta\\|$: $$\\|w_S-w_{S^{(i)}}\\|\\le\\frac{2R}{\\lambda '
                                'm}.$$',
                        'why': 'Sanity check on numbers: I verified the chain '
                               '$\\lambda\\|\\Delta\\|^2\\le\\text{(difference of hinge '
                               'terms)}\\le2R\\|\\Delta\\|/m$ numerically on random instances, and '
                               'the bound itself was never violated (largest ratio '
                               '$\\|\\Delta\\|/\\frac{2R}{\\lambda m}$ about $0.93$).'}],
             'corner': 'The normalization matters: with the objective '
                       '$\\frac\\lambda2\\|w\\|^2+\\frac1m\\sum\\ell$ the modulus is $\\lambda$ '
                       'and the answer is $\\frac{2R}{\\lambda m}$ as in the handout; with '
                       "$\\lambda\\|w\\|^2$ the modulus would be $2\\lambda$. The new point $z_i'$ "
                       "must also satisfy $\\|x_i'\\|\\le R$ (it comes from the same "
                       'distribution). The bound is not claimed to be tight: in the experiments I '
                       'ran the ratio stays below $1$.',
             'final': '$F_S(w_{S^{(i)}})-F_{S^{(i)}}(w_{S^{(i)}})+F_{S^{(i)}}(w_S)-F_S(w_S)\\ge\\lambda\\|w_S-w_{S^{(i)}}\\|^2$ '
                      'and the left side is $\\le\\frac{2R}m\\|w_S-w_{S^{(i)}}\\|$, hence '
                      '$\\|w_S-w_{S^{(i)}}\\|\\le\\dfrac{2R}{\\lambda m}$.',
             'further': 'The same two-line argument gives stability of any regularized ERM with a '
                        '$\\lambda$-strongly convex objective and an $R$-Lipschitz loss.'},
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
                       {'text': 'Uniform (on-loss) stability means the bound holds for every '
                                'admissible $z$ and every index $i$, with the same constant '
                                '$2R^2/(\\lambda m)$ — not merely in expectation over $z$ or $i$. '
                                "That is what ``uniform'' refers to in Bousquet--Elisseeff style "
                                'stability.',
                        'why': 'Why uniformity matters: it feeds a one-line generalization gap '
                               'bound without re-deriving per test point.'}],
             'corner': 'Pointwise stability in $w$ does not automatically give stability of the '
                       'sign of $f_w$ when scores are near zero.',
             'final': '$|\\ell(w_S,z)-\\ell(w_{S^{(i)}},z)|\\le 2R^2/(\\lambda m)$ for all '
                      '$\\|x\\|\\le R$; this is $\\beta$-uniform stability with '
                      '$\\beta=2R^2/(\\lambda m)$.',
             'further': 'Uniform stability is the hypothesis of Bousquet--Elisseeff style bounds; '
                        'in (d) we only need the expected version.'},
            {'id': 'd',
             'title': 'Generalization gap via stability',
             'question': 'Show $| \\mathbb{E}_S[L(w_S)-\\widehat{L}_S(w_S)] |\\le 2R^2/(\\lambda '
                         'm)$ and discuss larger $\\lambda$.',
             'asking': 'Show that on average the training loss of $w_S$ is within '
                       '$\\frac{2R^2}{\\lambda m}$ of its true risk. The trick: the true risk is '
                       'the loss on a fresh point, and a fresh point is exchangeable with a '
                       'training point, so the gap becomes "loss with $z_i$ in the sample vs loss '
                       'with $z_i$ replaced", which is exactly what (c) bounds.',
             'example': 'Doubling $\\lambda$ halves the stability bound but also shrinks '
                        '$\\|w_S\\|$, often increasing training hinge.',
             'steps': [{'text': "Let $S'=(z_1',\\dots,z_m')$ be an independent copy of $S$. Since "
                                "$z_i'$ is independent of $S$ and has the same law, "
                                "$L(w_S)=\\mathbb E_{z_i'}[\\ell(w_S,z_i')]$, so $\\mathbb E_S "
                                "L(w_S)=\\mathbb E_{S,z_i'}\\,\\ell(w_S,z_i')$ for every $i$. Also "
                                '$\\mathbb E_S\\widehat L_S(w_S)=\\frac1m\\sum_i\\mathbb '
                                'E_{S}\\,\\ell(w_S,z_i)$.',
                        'why': 'True risk $=$ expected loss on an independent fresh point; we use '
                               "a different fresh point $z_i'$ for each $i$ so that it matches the "
                               'replacement in $S^{(i)}$.'},
                       {'text': "Swap the names $z_i\\leftrightarrow z_i'$. The pair $(S,z_i')$ "
                                'has the same joint law as $(S^{(i)},z_i)$, and under this '
                                'renaming $w_S\\leftrightarrow w_{S^{(i)}}$. Therefore $$\\mathbb '
                                "E\\,\\ell(w_S,z_i')=\\mathbb E\\,\\ell(w_{S^{(i)}},z_i).$$",
                        'why': 'All $2m$ points are i.i.d., so exchanging two of them does not '
                               'change the joint distribution; $S^{(i)}$ is "$S$ with $z_i$ '
                               'replaced by $z_i\'$", and from its point of view $z_i$ is the '
                               'fresh point.'},
                       {'text': 'Hence $$\\mathbb E_S\\big[L(w_S)-\\widehat '
                                'L_S(w_S)\\big]=\\frac1m\\sum_{i=1}^m\\mathbb '
                                'E\\big[\\ell(w_{S^{(i)}},z_i)-\\ell(w_S,z_i)\\big].$$ Each '
                                'integrand has absolute value $\\le\\frac{2R^2}{\\lambda m}$ by '
                                '(c) applied at the point $z=z_i$ ($\\|x_i\\|\\le R$). Taking '
                                'absolute values and using $|\\mathbb E X|\\le\\mathbb E|X|$: '
                                '$$\\Big|\\mathbb E_S\\big[L(w_S)-\\widehat '
                                'L_S(w_S)\\big]\\Big|\\le\\frac{2R^2}{\\lambda m}.$$',
                        'why': 'In the integrand both losses are evaluated at the same point $z_i$ '
                               'but at two different weights that differ by one swapped sample '
                               'point: precisely the quantity (c) controls.'},
                       {'text': 'Effect of $\\lambda$: the bound decreases like $1/\\lambda$, so a '
                                'stronger penalty makes $w_S$ less sensitive to any single point. '
                                'But larger $\\lambda$ shrinks $w_S$: comparing with $w=0$ gives '
                                '$\\frac\\lambda2\\|w_S\\|^2\\le F_S(w_S)\\le F_S(0)=1$, so '
                                '$\\|w_S\\|\\le\\sqrt{2/\\lambda}$, and as $\\lambda\\to\\infty$, '
                                '$w_S\\to0$, the hinge loss tends to $1$ on both training and test '
                                'data. The gap becomes small only because both sides are bad; so a '
                                'good $\\lambda$ trades this stability term against the training '
                                'loss.',
                        'why': 'A small generalization gap does not by itself mean a good '
                               'classifier: the risk is $L(w_S)=\\widehat L_S(w_S)+\\text{gap}$, '
                               'and $\\widehat L_S(w_S)$ grows with $\\lambda$.'}],
             'corner': 'This is a bound in expectation over $S$, not with high probability. The '
                       'result needs a fresh sample point for each $i$ (exchangeability); it does '
                       'not need $w_S$ to be unique beyond what (a) gives.',
             'final': "By the swap $z_i\\leftrightarrow z_i'$, $\\mathbb E[L(w_S)-\\widehat "
                      'L_S(w_S)]=\\frac1m\\sum_i\\mathbb '
                      'E[\\ell(w_{S^{(i)}},z_i)-\\ell(w_S,z_i)]$, each term '
                      '$\\le\\frac{2R^2}{\\lambda m}$ in absolute value by (c), so $|\\mathbb '
                      'E_S[L(w_S)-\\widehat L_S(w_S)]|\\le\\frac{2R^2}{\\lambda m}$. A larger '
                      '$\\lambda$ shrinks this bound like $1/\\lambda$ but also shrinks '
                      '$\\|w_S\\|\\le\\sqrt{2/\\lambda}$ and raises the training hinge loss.',
             'further': 'A high-probability version needs one more concentration step (McDiarmid '
                        'on $L(w_S)-\\widehat L_S(w_S)$, as in Bousquet--Elisseeff); only the '
                        'expectation is asked here.'}]},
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
             'asking': 'Freeze every multiplier except $\\alpha_1,\\alpha_2$, expand the dual '
                       'objective, and check that what is left (up to a constant that does not '
                       'depend on $\\alpha_1,\\alpha_2$) is $\\Psi_1$; the equality constraint '
                       'becomes a line $\\alpha_1+s\\alpha_2=\\gamma$.',
             'example': 'If all other $\\alpha_j=0$, then $\\gamma=0$ and the problem is just '
                        'maximizing '
                        '$\\alpha_1+\\alpha_2-\\tfrac12(G_{11}\\alpha_1^2+G_{22}\\alpha_2^2+2y_1y_2G_{12}\\alpha_1\\alpha_2)$ '
                        'in the box $[0,C]^2$ with $y_1\\alpha_1+y_2\\alpha_2=0$.',
             'steps': [{'text': 'Write '
                                '$W(\\alpha)=\\sum_i\\alpha_i-\\frac12\\sum_{i,j}\\alpha_i\\alpha_jy_iy_jG_{ij}$ '
                                'and split indices into $\\{1,2\\}$ and $\\{3,\\dots,m\\}$. The '
                                'double sum splits into three pieces: both indices in $\\{1,2\\}$; '
                                'one index in $\\{1,2\\}$ and the other $\\ge3$ (this appears '
                                'twice because $G$ is symmetric); both $\\ge3$ (constant). Hence '
                                '$$W=\\alpha_1+\\alpha_2-\\tfrac12\\big[G_{11}\\alpha_1^2+G_{22}\\alpha_2^2+2y_1y_2G_{12}\\alpha_1\\alpha_2\\big]-\\alpha_1y_1v_1-\\alpha_2y_2v_2+\\text{const},$$ '
                                'with $v_i=\\sum_{j\\ge3}\\alpha_jy_jG_{ij}$ and '
                                '$\\alpha_1^2y_1^2=\\alpha_1^2$. With $s=y_1y_2$ this is '
                                '$\\Psi_1$.',
                        'why': 'The factor $\\tfrac12$ cancels against the factor $2$ in the mixed '
                               'pieces, which is why $v_i$ appears without a $\\tfrac12$ while the '
                               '$G_{11},G_{22}$ terms keep it. The constant (terms in '
                               '$\\alpha_{3:m}$ only) does not change the argmax.'},
                       {'text': 'Constraint: $\\sum_iy_i\\alpha_i=0$ with $\\alpha_{3:m}$ fixed '
                                'gives $y_1\\alpha_1+y_2\\alpha_2=-\\sum_{j\\ge3}y_j\\alpha_j$. '
                                'Multiply by $y_1$ ($y_1^2=1$): $\\alpha_1+s\\alpha_2=\\gamma$, '
                                '$\\gamma=-y_1\\sum_{j\\ge3}y_j\\alpha_j$. The box constraints '
                                'remain $0\\le\\alpha_1,\\alpha_2\\le C$.',
                        'why': 'Multiplying by $y_1$ turns the label-weighted constraint into one '
                               'where $\\alpha_1$ has coefficient $1$ and $\\alpha_2$ has '
                               'coefficient $s=y_1y_2\\in\\{\\pm1\\}$.'}],
             'corner': 'Warm-up check: if all $\\alpha_{j\\ge3}=0$ then $v_i=0$, $\\gamma=0$, and '
                       '$\\Psi_1=\\alpha_1+\\alpha_2-\\frac12(G_{11}\\alpha_1^2+G_{22}\\alpha_2^2+2sG_{12}\\alpha_1\\alpha_2)$ '
                       'on $\\alpha_1=-s\\alpha_2$; with both $\\alpha_i\\ge0$ and $s=+1$ this '
                       'forces $\\alpha_1=\\alpha_2=0$. The labels $(1,2)$ are just names for the '
                       'chosen pair; any violating pair can be relabelled.',
             'final': 'Fixing $\\alpha_{3:m}$, the dual restricted to $(\\alpha_1,\\alpha_2)$ '
                      'equals '
                      '$\\Psi_1(\\alpha_1,\\alpha_2)=\\alpha_1+\\alpha_2-\\frac12G_{11}\\alpha_1^2-\\frac12G_{22}\\alpha_2^2-sG_{12}\\alpha_1\\alpha_2-y_1\\alpha_1v_1-y_2\\alpha_2v_2$ '
                      'up to a constant, subject to $0\\le\\alpha_1,\\alpha_2\\le C$ and '
                      '$\\alpha_1+s\\alpha_2=\\gamma$, $s=y_1y_2$, '
                      '$\\gamma=-y_1\\sum_{j\\ge3}y_j\\alpha_j$.',
             'further': 'Choosing which pair to update (maximal violating pair, second-order '
                        'rules) is what makes SMO fast in practice; here only the two-variable '
                        'subproblem is asked.'},
            {'id': 'b',
             'title': 'Unconstrained $\\alpha_2$ maximizer',
             'question': 'Substitute $\\alpha_1=\\gamma-s\\alpha_2$ into $\\Psi_1$ and show the '
                         'unconstrained maximizer is '
                         '$\\alpha_2=[s(G_{11}-G_{12})\\gamma+y_2(v_1-v_2)-s+1]/\\eta$ with '
                         '$\\eta=G_{11}+G_{22}-2G_{12}>0$.',
             'asking': 'Substitute $\\alpha_1=\\gamma-s\\alpha_2$ into $\\Psi_1$ to get a function '
                       'of $\\alpha_2$ only, check it is a concave parabola, and set its '
                       'derivative to zero.',
             'example': '$G_{11}=G_{22}=1$, $G_{12}=0$ (orthogonal unit points), $s=+1$, '
                        '$y_1=y_2=+1$, $v_1=v_2=0$, $\\gamma=0.4$. Then $\\eta=2$ and the formula '
                        'gives $\\alpha_2=(0.4\\cdot1+0-1+1)/2=0.2$, so '
                        '$\\alpha_1=\\gamma-\\alpha_2=0.2$. Direct check: on '
                        '$\\alpha_1+\\alpha_2=0.4$ the objective is '
                        '$0.4-\\frac12(\\alpha_1^2+\\alpha_2^2)$, maximized at '
                        '$\\alpha_1=\\alpha_2=0.2$. $\\checkmark$',
             'steps': [{'text': 'Substitute $\\alpha_1=\\gamma-s\\alpha_2$ (and use $s^2=1$): '
                                '$$\\Psi_2(\\alpha_2)=(\\gamma-s\\alpha_2)+\\alpha_2-\\tfrac12G_{11}(\\gamma-s\\alpha_2)^2-\\tfrac12G_{22}\\alpha_2^2-sG_{12}(\\gamma-s\\alpha_2)\\alpha_2-y_1(\\gamma-s\\alpha_2)v_1-y_2\\alpha_2v_2.$$',
                        'why': 'Using the equality constraint to eliminate $\\alpha_1$ leaves an '
                               'unconstrained (apart from the box) problem in one variable.'},
                       {'text': 'Differentiate term by term in $\\alpha_2$: '
                                '$(\\gamma-s\\alpha_2)\\to-s$; $\\alpha_2\\to1$; '
                                '$-\\tfrac12G_{11}(\\gamma-s\\alpha_2)^2\\to '
                                'sG_{11}(\\gamma-s\\alpha_2)=sG_{11}\\gamma-G_{11}\\alpha_2$; '
                                '$-\\tfrac12G_{22}\\alpha_2^2\\to-G_{22}\\alpha_2$; '
                                '$-sG_{12}(\\gamma\\alpha_2-s\\alpha_2^2)\\to-sG_{12}\\gamma+2G_{12}\\alpha_2$; '
                                '$-y_1(\\gamma-s\\alpha_2)v_1\\to y_1sv_1=y_2v_1$ (since '
                                '$y_1s=y_1\\cdot y_1y_2=y_2$); $-y_2\\alpha_2v_2\\to-y_2v_2$. Sum: '
                                "$$\\Psi_2'(\\alpha_2)=1-s+s(G_{11}-G_{12})\\gamma+y_2(v_1-v_2)-(G_{11}+G_{22}-2G_{12})\\,\\alpha_2.$$",
                        'why': 'Every sign that looks odd comes from $s^2=1$ and $y_1s=y_2$; '
                               'writing these two facts down first makes the algebra mechanical.'},
                       {'text': 'So $\\Psi_2$ is a quadratic with second derivative $-\\eta$, '
                                '$\\eta=G_{11}+G_{22}-2G_{12}$. For the linear kernel '
                                '$\\eta=\\|x_1-x_2\\|^2$ (for a general kernel '
                                '$\\eta=\\|\\varphi(x_1)-\\varphi(x_2)\\|^2$), so $\\eta>0$ '
                                'whenever the two points differ in feature space, and then '
                                '$\\Psi_2$ is a strictly concave parabola: the unique stationary '
                                'point is its global maximizer over the whole line. Solving '
                                "$\\Psi_2'=0$: "
                                '$$\\alpha_2=\\frac{s(G_{11}-G_{12})\\gamma+y_2(v_1-v_2)-s+1}{\\eta}.$$',
                        'why': '$\\eta=G_{11}+G_{22}-2G_{12}$ is $(e_1-e_2)^\\top G(e_1-e_2)\\ge0$ '
                               'because $G$ is PSD (it is not a determinant). Strict concavity is '
                               'what justifies "set the derivative to zero".'}],
             'corner': 'If $\\eta=0$ ($x_1=x_2$ or equal feature vectors) the parabola degenerates '
                       'to a line and the formula divides by zero; SMO then evaluates the '
                       'objective at the endpoints $L,H$ of the feasible interval from (e). The '
                       'maximizer found here is for the unconstrained line; the box constraint is '
                       'handled in (e).',
             'final': "$\\Psi_2(\\alpha_2)$ is a concave parabola with $\\Psi_2''=-\\eta$, "
                      '$\\eta=G_{11}+G_{22}-2G_{12}=\\|x_1-x_2\\|^2>0$, and '
                      "$\\Psi_2'(\\alpha_2)=1-s+s(G_{11}-G_{12})\\gamma+y_2(v_1-v_2)-\\eta\\alpha_2$; "
                      'hence the unconstrained maximizer is '
                      '$\\alpha_2=\\dfrac{s(G_{11}-G_{12})\\gamma+y_2(v_1-v_2)-s+1}{\\eta}$.',
             'further': '(c)--(d) rewrite this using the current decision values so that SMO never '
                        'recomputes the tail $v_i$.'},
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
             'steps': [{'text': 'Split the decision function at the old point. '
                                '$f(x_i)=\\sum_{j=1}^m\\alpha_j^\\star y_jG_{ij}+b^\\star$, and '
                                'the terms $j\\ge3$ are exactly the tail $v_i$ (those multipliers '
                                'are not being updated): $$f(x_i)=v_i+\\alpha_1^\\star '
                                'y_1G_{i1}+\\alpha_2^\\star y_2G_{i2}+b^\\star,\\qquad i=1,2.$$',
                        'why': 'The tail $v_i$ uses the same $\\alpha_j$ for $j\\ge3$ before and '
                               'after the step, so it can be read off from $f$.'},
                       {'text': 'Subtract the two, with $G$ symmetric ($G_{21}=G_{12}$): '
                                '$$f(x_1)-f(x_2)=v_1-v_2+\\alpha_1^\\star '
                                'y_1(G_{11}-G_{12})+\\alpha_2^\\star y_2(G_{12}-G_{22}),$$ so '
                                '$v_1-v_2=f(x_1)-f(x_2)-\\alpha_1^\\star '
                                'y_1(G_{11}-G_{12})-\\alpha_2^\\star y_2(G_{12}-G_{22})$. The bias '
                                '$b^\\star$ cancels.',
                        'why': 'The bias appears in both scores with the same value, so it drops '
                               'out of the difference.'},
                       {'text': 'Eliminate $\\alpha_1^\\star$ with the constraint line, which the '
                                'old point also satisfies: '
                                '$\\alpha_1^\\star=\\gamma-s\\alpha_2^\\star$, so '
                                '$y_1\\alpha_1^\\star=y_1\\gamma-y_1s\\,\\alpha_2^\\star=y_1\\gamma-y_2\\alpha_2^\\star$ '
                                '(again $y_1s=y_2$), and $y_1=sy_2$ gives '
                                '$y_1\\gamma=sy_2\\gamma$. Then $$-\\alpha_1^\\star '
                                'y_1(G_{11}-G_{12})=-sy_2\\gamma(G_{11}-G_{12})+y_2\\alpha_2^\\star(G_{11}-G_{12}).$$ '
                                'Collect the $\\alpha_2^\\star y_2$ terms: '
                                '$(G_{11}-G_{12})-(G_{12}-G_{22})=G_{11}+G_{22}-2G_{12}=\\eta$. '
                                'Result: $$v_1-v_2=f(x_1)-f(x_2)+\\alpha_2^\\star '
                                'y_2\\eta-sy_2\\gamma(G_{11}-G_{12}).$$',
                        'why': 'I also checked this identity numerically on random SMO states '
                               '(random $\\alpha$ on the constraint set, random $b^\\star$).'}],
             'corner': 'Why bother: SMO caches the decision values $f(x_i)$ (or the errors '
                       '$f(x_i)-y_i$) and updates them incrementally; the tail sums $v_i$ never '
                       'have to be recomputed from scratch. If $x_1=x_2$ the identity degenerates '
                       '($\\eta=0$) but remains true.',
             'final': '$v_1-v_2=f(x_1)-f(x_2)+\\alpha_2^\\star '
                      'y_2\\eta-sy_2\\gamma(G_{11}-G_{12})$, from splitting $f$ into the pair and '
                      'the tail, cancelling $b^\\star$, and using '
                      '$\\alpha_1^\\star+s\\alpha_2^\\star=\\gamma$, $y_1s=y_2$.',
             'further': '(d) plugs this into (b) so that the unknown $\\gamma$-dependent part '
                        'cancels.'},
            {'id': 'd',
             'title': 'Platt-style $\\alpha_2$ update',
             'question': 'Conclude '
                         '$\\alpha_2=\\alpha_2^\\star+y_2[(y_2-f(x_2))-(y_1-f(x_1))]/\\eta$.',
             'asking': 'Plug part (c) into part (b) and recognize KKT residuals $y_i-f(x_i)$.',
             'example': 'Two points, $y=(+1,-1)$, orthonormal $x_1,x_2$ ($G=I$), $C\\ge1$, so '
                        '$s=-1$, $\\gamma=0$, $v_1=v_2=0$, $\\eta=2$. Current feasible point '
                        '$\\alpha^\\star=(0.2,0.2)$, $b^\\star=0$: $f(x_1)=0.2$, $f(x_2)=-0.2$, so '
                        '$(y_2-f(x_2))-(y_1-f(x_1))=-0.8-0.8=-1.6$ and '
                        '$\\alpha_2=0.2+(-1)(-1.6)/2=1$, hence $\\alpha_1=\\alpha_2=1$. Direct '
                        'check: on the line $\\alpha_1=\\alpha_2=a$ the dual is $2a-a^2$, '
                        'maximized at $a=1$. $\\checkmark$ (Point $1$ is inside the margin, '
                        '$y_1f(x_1)=0.2<1$, and so is point $2$; the update pushes both '
                        'multipliers up.)',
             'steps': [{'text': 'Multiply (c) by $y_2$ ($y_2^2=1$): '
                                '$y_2(v_1-v_2)=y_2\\big(f(x_1)-f(x_2)\\big)+\\alpha_2^\\star\\eta-s\\gamma(G_{11}-G_{12})$. '
                                'Insert in '
                                '$\\eta\\alpha_2=s(G_{11}-G_{12})\\gamma+y_2(v_1-v_2)-s+1$ from '
                                '(b): '
                                '$$\\eta\\alpha_2=s\\gamma(G_{11}-G_{12})+y_2(f(x_1)-f(x_2))+\\alpha_2^\\star\\eta-s\\gamma(G_{11}-G_{12})-s+1.$$ '
                                'The two $\\gamma$-terms cancel exactly.',
                        'why': 'The cancellation is the whole point of (c): the dependence on '
                               '$\\gamma$ (i.e. on the frozen tail) is carried by the old '
                               '$\\alpha_2^\\star$, because the old point already lies on the '
                               'constraint line.'},
                       {'text': 'So '
                                '$\\eta\\alpha_2=\\eta\\alpha_2^\\star+y_2\\big(f(x_1)-f(x_2)\\big)+1-s$. '
                                'Now use $y_2\\cdot y_2=1$ and $y_2y_1=s$ to rewrite '
                                '$$y_2\\big[(y_2-f(x_2))-(y_1-f(x_1))\\big]=1-y_2f(x_2)-s+y_2f(x_1)=1-s+y_2\\big(f(x_1)-f(x_2)\\big).$$ '
                                'Therefore '
                                '$$\\alpha_2=\\alpha_2^\\star+\\frac{y_2\\big[(y_2-f(x_2))-(y_1-f(x_1))\\big]}{\\eta}.$$',
                        'why': 'In terms of the errors $E_i=f(x_i)-y_i$ this is '
                               '$\\alpha_2=\\alpha_2^\\star+y_2(E_1-E_2)/\\eta$: the multiplier '
                               'moves in proportion to the difference of the two training errors, '
                               'scaled by the curvature along the line.'}],
             'corner': 'If $E_1=E_2$ nothing moves ($\\alpha_2=\\alpha_2^\\star$): the old point '
                       'is already optimal on the line (KKT-consistent). This is the unclipped '
                       'candidate; (e) projects it into $[L,H]$. $f$ uses the old $\\alpha^\\star$ '
                       'and $b^\\star$ throughout.',
             'final': 'Substituting (c) into (b), the $\\gamma$-terms cancel and '
                      '$\\alpha_2=\\alpha_2^\\star+\\dfrac{y_2\\big[(y_2-f(x_2))-(y_1-f(x_1))\\big]}{\\eta}$ '
                      '(unclipped).',
             'further': "This is Platt's SMO update; bookkeeping of $b$ after the step is a "
                        'separate part of the algorithm and is not asked here.'},
            {'id': 'e',
             'title': 'Clipping and $\\alpha_1$ sync',
             'question': 'State $L,H$ for $s=\\pm1$, clip $\\alpha_2$, update $\\alpha_1$, explain '
                         'why clipping is needed, and derive $L,H$ for $s=+1$ from primal '
                         'constraints.',
             'asking': 'The formula from (d) is the maximizer on the whole line '
                       '$\\alpha_1+s\\alpha_2=\\gamma$, but both multipliers must stay in $[0,C]$. '
                       'I have to (i) find the feasible interval $[L,H]$ for $\\alpha_2$ in both '
                       'sign cases, (ii) argue that clipping is the right fix, and (iii) update '
                       '$\\alpha_1$ so the line constraint (and hence $\\sum y_i\\alpha_i=0$) '
                       'still holds.',
             'example': '$C=1$. $s=+1$, $\\gamma=0.8$: $\\alpha_1=0.8-\\alpha_2\\in[0,1]$ gives '
                        '$\\alpha_2\\in[-0.2,0.8]$, with $\\alpha_2\\in[0,1]$: '
                        '$[0,0.8]=[\\max\\{0,\\gamma-C\\},\\min\\{C,\\gamma\\}]$ $\\checkmark$. '
                        '$s=-1$, $\\gamma=-0.3$: $\\alpha_1=-0.3+\\alpha_2\\in[0,1]$ gives '
                        '$\\alpha_2\\in[0.3,1.3]$, with $[0,1]$: '
                        '$[0.3,1]=[\\max\\{0,-\\gamma\\},\\min\\{C,C-\\gamma\\}]$ $\\checkmark$.',
             'steps': [{'text': 'Feasible interval, $s=+1$: $\\alpha_1=\\gamma-\\alpha_2$. '
                                '$0\\le\\alpha_1\\le C$ means $\\gamma-C\\le\\alpha_2\\le\\gamma$; '
                                'together with $0\\le\\alpha_2\\le C$: '
                                '$$L=\\max\\{0,\\gamma-C\\},\\qquad H=\\min\\{C,\\gamma\\}.$$',
                        'why': 'Four inequalities, but $\\alpha_1$ is an affine function of '
                               '$\\alpha_2$, so each is a one-sided bound on $\\alpha_2$; the '
                               'feasible set is the intersection, i.e. the largest lower bound and '
                               'smallest upper bound.'},
                       {'text': '$s=-1$: $\\alpha_1=\\gamma+\\alpha_2$. '
                                '$0\\le\\gamma+\\alpha_2\\le C$ means $-\\gamma\\le\\alpha_2\\le '
                                'C-\\gamma$; with $0\\le\\alpha_2\\le C$: '
                                '$$L=\\max\\{0,-\\gamma\\},\\qquad H=\\min\\{C,C-\\gamma\\}.$$',
                        'why': 'The sign of the slope changes the direction in which $\\alpha_1$ '
                               'moves, which flips which of the two $\\alpha_1$-bounds gives the '
                               'lower and which the upper bound on $\\alpha_2$.'},
                       {'text': 'Why clipping. $\\Psi_2$ is a concave parabola with vertex at the '
                                'unclipped $\\alpha_2$ from (d). On the interval $[L,H]$ its '
                                'maximum is at the point of $[L,H]$ closest to the vertex: the '
                                'vertex itself if it is inside, otherwise the nearest endpoint. '
                                'That is $$\\alpha_2^{\\rm clip}=\\begin{cases}L,&\\alpha_2\\le '
                                'L,\\\\\\alpha_2,&L<\\alpha_2<H,\\\\H,&\\alpha_2\\ge '
                                'H.\\end{cases}$$ The old $\\alpha_2^\\star$ is feasible, so '
                                '$L\\le\\alpha_2^\\star\\le H$ and the interval is never empty '
                                '($L=H$ means the step cannot move).',
                        'why': 'A concave parabola is increasing up to the vertex and decreasing '
                               'after it, so on any interval the best point is the one nearest the '
                               'vertex. The unclipped formula alone can give $\\alpha_1$ or '
                               '$\\alpha_2$ outside $[0,C]$, which would break the SVM dual '
                               'constraints.'},
                       {'text': 'Update $\\alpha_1$ so the line constraint holds: $\\alpha_1^{\\rm '
                                'new}+s\\alpha_2^{\\rm '
                                'clip}=\\gamma=\\alpha_1^\\star+s\\alpha_2^\\star$, hence '
                                '$$\\alpha_1=\\alpha_1^\\star+s\\big(\\alpha_2^\\star-\\alpha_2^{\\rm '
                                'clip}\\big).$$ It lies in $[0,C]$ by the definition of $[L,H]$, '
                                'and $\\sum_iy_i\\alpha_i=0$ is preserved.',
                        'why': '$\\alpha_2$ moved by $\\alpha_2^{\\rm clip}-\\alpha_2^\\star$ and '
                               '$\\alpha_1$ must move by $-s$ times that so that '
                               '$\\alpha_1+s\\alpha_2$ is unchanged. The dual objective does not '
                               'decrease since $\\alpha_2^\\star$ was feasible and '
                               '$\\alpha_2^{\\rm clip}$ is the best feasible point.'}],
             'corner': 'If $\\eta=0$ the parabola is a line and the maximum on $[L,H]$ is at an '
                       'endpoint (the one with larger $\\Psi_2$). If $L=H$ nothing can change for '
                       'this pair. Numerically I verified, on random small SMO states, that '
                       '$[L,H]$ is exactly the set of feasible $\\alpha_2$ and that the clipped '
                       'step stays feasible and never lowers the dual objective.',
             'final': '$s=+1$: $L=\\max\\{0,\\gamma-C\\}$, $H=\\min\\{C,\\gamma\\}$; $s=-1$: '
                      '$L=\\max\\{0,-\\gamma\\}$, $H=\\min\\{C,C-\\gamma\\}$ (from '
                      '$0\\le\\alpha_2\\le C$ and $0\\le\\alpha_1=\\gamma-s\\alpha_2\\le C$). '
                      'Clipping is needed because the line-maximizer of (d) may leave the box; '
                      '$\\alpha_2^{\\rm clip}=\\min\\{H,\\max\\{L,\\alpha_2\\}\\}$ is the best '
                      'feasible point of the concave parabola, and '
                      '$\\alpha_1=\\alpha_1^\\star+s(\\alpha_2^\\star-\\alpha_2^{\\rm clip})$ '
                      'keeps $\\alpha_1+s\\alpha_2=\\gamma$.',
             'further': 'After the step SMO updates $b$ using the new KKT-tight multiplier and '
                        'picks the next violating pair.'}]}]
