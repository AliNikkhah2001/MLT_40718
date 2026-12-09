# -*- coding: utf-8 -*-
"""Condensed write-ups for the MLT HW3 handwriting sheet."""

OVERRIDES = {(1, 'a'): {'steps': ['Separable $\\Rightarrow$ rescale strict separator to margin $\\ge 1$ '
                      '$\\Rightarrow$ hard-margin feasible.',
                      'Feasible $\\Rightarrow$ all constraints have correct sign $\\Rightarrow$ '
                      'separable.',
                      'Constraints give $\\gamma_{\\mathrm{geom}}\\ge 1/\\|w\\|$; minimizing '
                      '$\\tfrac12\\|w\\|^2$ maximizes geometric margin; tight points exist at '
                      'optimum.']},
 (1, 'b'): {'steps': ['Lagrangian hard-margin $\\Rightarrow$ $w=\\sum\\alpha_i y_i x_i$, $\\sum '
                      'y_i\\alpha_i=0$; dual '
                      '$\\max\\sum\\alpha_i-\\tfrac12\\sum_{ij}\\alpha_i\\alpha_j y_i y_j K_{ij}$, '
                      '$\\alpha\\ge 0$.',
                      'Predict $\\mathrm{sgn}(\\sum_j\\alpha_j y_j K_{xj}+b)$; $b$ from support '
                      'vector with $0<\\alpha_i$.',
                      'Soft primal: $\\min\\tfrac12\\|w\\|^2+C\\sum\\xi_i$ s.t.\\ $y_i(\\langle '
                      'w,x_i\\rangle+b)\\ge 1-\\xi_i$, $\\xi\\ge 0$.',
                      'Soft dual: same objective with $0\\le\\alpha_i\\le C$, $\\sum '
                      'y_i\\alpha_i=0$.']},
 (1, 'c'): {'steps': ['At optimum $\\xi_i=\\max\\{0,1-y_i(\\langle w,x_i\\rangle+b)\\}$ (hinge).',
                      'Equate $\\lambda\\|w\\|^2+\\frac1m\\sum\\mathrm{hinge}=k(\\tfrac12\\|w\\|^2+C\\sum\\mathrm{hinge})$: $\\lambda=k/2$, $1/m=kC$.',
                      'Hence $C=1/(2\\lambda m)$ i.e. $\\lambda=1/(2Cm)$ (standard sum-penalty SVM).'],
             'final': 'Soft-margin $\\Leftrightarrow$ hinge ERM; $C=1/(2\\lambda m)$ against $\\tfrac12\\|w\\|^2+C\\sum\\xi_i$.'},
 (2, 'a'): {'steps': ['Talagrand: if $\\phi$ is $L$-Lipschitz with $\\phi(0)=0$, then '
                      '$\\mathfrak{R}_m(\\phi\\circ\\mathcal{F})\\le '
                      'L\\,\\mathfrak{R}_m(\\mathcal{F})$.',
                      'Per coordinate $|\\phi(f(x_i))-\\phi(g(x_i))|\\le L|f(x_i)-g(x_i)|$; bound '
                      '$|\\sum\\sigma_i(\\phi(f(x_i))-\\phi(g(x_i)))|\\le '
                      'L|\\sum\\sigma_i(f(x_i)-g(x_i))|$; pass $\\sup$ over $f$, divide by $m$.']},
 (2, 'b'): {'steps': ['$\\Phi_\\rho=\\min\\{1,\\max\\{0,1-yh(x)/\\rho\\}\\}$: $0$--$1$ loss $\\le '
                      '\\Phi_\\rho\\le \\mathbf{1}\\{yh(x)<\\rho\\}$; penalizes margins below '
                      '$\\rho$.',
                      'Symmetrization + Talagrand ($1/\\rho$ Lipschitz) + union bound over '
                      '$\\rho\\le\\gamma$ gives $$R(h)\\lesssim '
                      '\\widehat{R}_{S,\\rho}+\\frac{2}{\\rho}\\mathfrak{R}_m(\\mathcal{H})+\\sqrt{\\frac{\\log(2+\\log_2(\\gamma/\\rho))}{m}}+\\sqrt{\\frac{\\log(1/\\delta)}{2m}}$$ '
                      'w.p.\\ $\\ge 1-\\delta$.',
                      'If $\\rho$ fixed before data: drop the '
                      '$\\sqrt{\\log(2+\\log_2(\\gamma/\\rho))/m}$ peeling term; '
                      '$\\widehat{R}_{S,\\rho}$ stays sample-dependent.']},
 (2, 'c'): {'steps': ['$\\widehat{\\mathfrak{R}}_S(\\mathcal{H})=\\Lambda\\,\\mathbb{E}\\|\\frac1m\\sum\\sigma_i '
                      'x_i\\|$ (Cauchy on $w$).',
                      '$\\mathbb{E}\\|\\sum\\sigma_i x_i\\|^2=\\sum_i\\|x_i\\|^2\\le mr^2$; Jensen '
                      '$\\Rightarrow$ $\\mathbb{E}\\|\\sum\\sigma_i x_i\\|\\le r\\sqrt{m}$.',
                      'Hence '
                      '$\\widehat{\\mathfrak{R}}_S(\\mathcal{H})\\le\\sqrt{r^2\\Lambda^2/m}$.']},
 (2, 'd'): {'steps': ['Bound (b)+(c): $R(h)\\lesssim \\widehat{R}_{S,\\rho}+O(\\Lambda '
                      'r/(\\rho\\sqrt{m}))$ for $\\|w\\|\\le\\Lambda$, $\\|x\\|\\le r$.',
                      'Hinge upper bound $\\Rightarrow$ minimize '
                      '$\\frac1m\\sum\\max\\{0,1-y_i\\langle w,x_i\\rangle/\\rho\\}$; set '
                      '$v=w/\\rho$, $\\|v\\|\\le\\Lambda/\\rho$.',
                      'Lagrangian on $\\|v\\|^2\\le(\\Lambda/\\rho)^2$ with $\\mu^\\star>0$ gives '
                      'soft-margin SVM (no bias): '
                      '$\\min\\frac{\\mu^\\star}{2}\\|v\\|^2+\\frac1m\\sum\\xi_i$ s.t.\\ margin '
                      'constraints, $C\\sim 1/\\mu^\\star$.']},
 (3, 'a'): {'steps': ['Shattering $\\Rightarrow$ exists $\\|w\\|\\le\\Lambda$, $|w\\cdot x_i|\\ge '
                      '1$ on $S$, with $y_i(w\\cdot x_i)\\ge 1$.',
                      '$d\\le w\\cdot(\\sum y_i x_i)\\le\\Lambda\\|\\sum y_i x_i\\|$ (Cauchy).']},
 (3, 'b'): {'steps': ['Apply (a) to random Rademacher labels $Y_i$; square and take expectation.',
                      '$\\mathbb{E}\\|\\sum Y_i x_i\\|^2=\\sum_i\\|x_i\\|^2$; Jensen '
                      '$\\Rightarrow$ $d\\le\\Lambda\\sqrt{\\sum\\|x_i\\|^2}$.']},
 (3, 'c'): {'steps': ['$\\sum\\|x_i\\|^2\\le dr^2$ $\\Rightarrow$ $d\\le\\Lambda r\\sqrt{d}$.',
                      'For $d>0$: $\\sqrt{d}\\le\\Lambda r$ hence $d\\le r^2\\Lambda^2$.']},
 (4, 'a'): {'steps': ['$\\phi(x)_j=y_j\\langle x_j,x\\rangle$; '
                      '$\\langle\\alpha,\\phi(x)\\rangle=\\sum_j\\alpha_j y_j\\langle '
                      'x_j,x\\rangle=w\\cdot x$.',
                      'Drop $\\alpha\\ge 0$: primal SVM in $\\mathbb{R}^m$ with kernel $K_{ij}=y_i '
                      'y_j\\langle x_i,x_j\\rangle$.']},
 (4, 'b'): {'steps': ['Dual (kernel soft-margin): '
                      '$\\max\\sum\\gamma_i-\\tfrac12\\sum_{ij}\\gamma_i\\gamma_j y_i y_j K_{ij}$ '
                      's.t.\\ $0\\le\\gamma_i\\le C$, $\\sum\\gamma_i y_i=0$.',
                      'Primal $\\alpha\\ge 0$ enforces conic expansion $w=\\sum\\alpha_j y_j x_j$ '
                      'with KKT linkage between $\\alpha_j$ and dual multipliers.']},
 (4, 'c'): {'steps': ['$\\ell_1$ primal: $\\min\\|\\alpha\\|_1+C\\sum\\xi_i$ with same margin '
                      'constraints, $\\alpha\\ge 0$.',
                      'Dual: linear objective $\\sum\\lambda_i$ with $0\\le\\lambda_i\\le C$, '
                      '$\\sum\\lambda_i y_i=0$, and $|\\sum_i\\lambda_i y_i K_{ij}|\\le 1$ for all '
                      '$j$ (infinity-norm coupling) — differs from quadratic $\\ell_2$ dual.']},
 (5, 'a'): {'steps': ['Hinge = $1$-Lipschitz $\\phi$ composed with score; Cauchy $\\Rightarrow$ '
                      '$|\\ell(u,z)-\\ell(v,z)|\\le R\\|u-v\\|$.',
                      '$\\frac{\\lambda}{2}\\|w\\|^2$ is $\\lambda$-strongly convex; adding convex '
                      'hinge preserves modulus $\\lambda$.']},
 (5, 'b'): {'steps': ['Cross-optimality: $F_S(w_S)\\le F_S(w_{S^{(i)}})$ and '
                      "$F_{S^{(i)}}(w_{S^{(i)}})\\le F_{S^{(i)}}(w_S)$; only hinge $i$ differs by "
                      "$\\frac1m(\\ell(u,z_i')-\\ell(u,z_i))$.",
                      'Add inequalities + hinge Lipschitz (a) $\\Rightarrow$ objective gap '
                      '$\\le\\frac{2R}{m}\\|w_S-w_{S^{(i)}}\\|$; $\\lambda$-strong convexity '
                      '$\\Rightarrow$ $\\|w_S-w_{S^{(i)}}\\|\\le 2R/(\\lambda m)$.']},
 (5, 'c'): {'steps': ['$|\\ell(w_S,z)-\\ell(w_{S^{(i)}},z)|\\le R\\|w_S-w_{S^{(i)}}\\|\\le '
                      '2R^2/(\\lambda m)$.',
                      'Same $\\beta$ for all $z,i$: uniform stability of the hinge loss.']},
 (5, 'd'): {'steps': ['Uniform stability $\\Rightarrow$ '
                      '$|\\mathbb{E}_S[L(w_S)-\\widehat{L}_S(w_S)]|\\le 2R^2/(\\lambda m)$.',
                      'Larger $\\lambda$: smaller stability bound but stronger shrinkage of $w$ '
                      '(bias--variance tradeoff).']},
 (6, 'a'): {'steps': ['Freeze $\\alpha_{3:m}$; define $v_i=\\sum_{j\\ge3}\\alpha_j y_j G_{ij}$, '
                      '$\\gamma=-y_1\\sum_{j\\ge3}y_j\\alpha_j$, $s=y_1y_2$.',
                      'Pair objective '
                      '$\\Psi_1=\\alpha_1+\\alpha_2-\\tfrac12G_{11}\\alpha_1^2-\\tfrac12G_{22}\\alpha_2^2-sG_{12}\\alpha_1\\alpha_2-y_1\\alpha_1 '
                      'v_1-y_2\\alpha_2 v_2$ with $\\alpha_1+s\\alpha_2=\\gamma$, box '
                      'constraints.']},
 (6, 'b'): {'steps': ['Substitute $\\alpha_1=\\gamma-s\\alpha_2$ $\\Rightarrow$ '
                      '$\\Psi_2(\\alpha_2)=a+b\\alpha_2-\\tfrac12\\eta\\alpha_2^2$, '
                      '$\\eta=G_{11}+G_{22}-2G_{12}>0$.',
                      "$\\Psi_2'=0$ $\\Rightarrow$ "
                      '$\\alpha_2=[s(G_{11}-G_{12})\\gamma+y_2(v_1-v_2)-s+1]/\\eta$.']},
 (6, 'c'): {'steps': ['Split $f(x)=\\sum_{j=1}^m\\alpha_j^\\star y_j G_{xj}+b^\\star$ into pair '
                      '$(1,2)$ and tail $v_i$.',
                      'Eliminate $\\alpha_1^\\star$ via '
                      '$\\alpha_1^\\star+s\\alpha_2^\\star=\\gamma$ to obtain '
                      '$v_1-v_2=f(x_1)-f(x_2)+\\alpha_2^\\star y_2\\eta-s '
                      'y_2\\gamma(G_{11}-G_{12})$.']},
 (6, 'd'): {'steps': ['Substitute $v_1-v_2$ from (c) into (b).',
                      '$\\alpha_2=\\alpha_2^\\star+y_2[(y_2-f(x_2))-(y_1-f(x_1))]/\\eta$ '
                      '(unclipped).']},
 (6, 'e'): {'steps': ['Clip $\\alpha_2$ to $[L,H]$: $s=+1$: $L=\\max\\{0,\\gamma-C\\}$, '
                      '$H=\\min\\{C,\\gamma\\}$; $s=-1$: $L=\\max\\{0,-\\gamma\\}$, '
                      '$H=\\min\\{C,C-\\gamma\\}$.',
                      '$\\alpha_1=\\alpha_1^\\star+s(\\alpha_2^\\star-\\alpha_2^{\\mathrm{clip}})$ '
                      'preserves $\\sum y_i\\alpha_i=0$. Clipping needed because unconstrained '
                      'step may violate $0\\le\\alpha_i\\le C$.',
                      'For $s=+1$, $\\alpha_1=\\gamma-\\alpha_2$ and box bounds give $L,H$ as '
                      'above.']}}
