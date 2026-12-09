# -*- coding: utf-8 -*-
"""Hints + handwriting overrides for HW3 (merged into emitted data files)."""

HINTS = {
    (1, "a"): {
        "notation": r'''$S=\{(x_i,y_i)\}_{i=1}^m$, labels $y_i\in\{\pm 1\}$. Hard-margin primal: minimize $\tfrac12\|w\|^2$ subject to $y_i(\langle w,x_i\rangle+b)\ge 1$. Geometric margin $\gamma_{\mathrm{geom}}=\min_i y_i(\langle w,x_i\rangle+b)/\|w\|$.''',
        "watch": r'''Feasibility $\neq$ optimality. Scaling $(w,b)$ changes raw scores but not the separating hyperplane. $\ge 1$ is the homework normalization — some books use $\ge\rho$.''',
        "in_words": r'''First connect “can we draw a margin-1 band?” to linear separability. Then notice maximizing the thinnest correct band is the same as minimizing $\|w\|$ under those inequalities.''',
    },
    (1, "b"): {
        "notation": r'''Dual variables $\alpha_i\ge 0$ on margin constraints; kernel $K_{ij}=\langle x_i,x_j\rangle$. Soft slacks $\xi_i\ge 0$, penalty $C\sum\xi_i$. Prediction score $f(x)=\sum_j\alpha_j y_j K_{xj}+b$.''',
        "watch": r'''Hard margin: only $\alpha_i\ge 0$. Soft margin adds upper cap $\alpha_i\le C$. Do not confuse $\xi_i$ (primal slack) with $\alpha_i$ (dual).''',
        "in_words": r'''Lagrange the inequalities to get a quadratic program in $\alpha$ that depends only on inner products. Slacks soften constraints to $ \ge 1-\xi_i$; large $C$ punishes violations heavily.''',
    },
    (1, "c"): {
        "notation": r'''Hinge $\max\{0,1-y_i(\langle w,x_i\rangle+b)\}$. Homework uses $\lambda\|w\|^2+\frac1m\sum\mathrm{hinge}$; slack form uses $\tfrac12\|w\|^2+C\sum\xi_i$.''',
        "watch": r'''Track whether the handout sums $m$ hinge terms or averages with $1/m$. That single choice shifts the reported $C\leftrightarrow\lambda$ relation.''',
        "in_words": r'''At optimum, slacks equal hinges. Match coefficients between the hinge objective and the slack QP to read off how $\lambda$ maps to the box constraint $C$ in the dual.''',
    },
    (2, "a"): {
        "notation": r'''Rademacher complexity $\mathfrak{R}_m(\mathcal{F})=\mathbb{E}_{S,\sigma}[\sup_{f\in\mathcal{F}}\frac1m\sum_i\sigma_i f(x_i)]$. $\phi$ is $L$-Lipschitz: $|\phi(s)-\phi(t)|\le L|s-t|$.''',
        "watch": r'''Talagrand bounds the *Rademacher* complexity, not VC dimension directly. The $\phi(0)=0$ hypothesis avoids constant shifts.''',
        "in_words": r'''Composing scores with a Lipschitz loss cannot make the empirical process more complex than scaling the original class by $L$. Proof = symmetrization + Jensen on sign flips.''',
    },
    (2, "b"): {
        "notation": r'''Margin loss $\Phi_\rho=\min\{1,\max\{0,1-yh(x)/\rho\}\}$. Empirical margin risk $\widehat{R}_{S,\rho}$. True $0$--$1$ risk $R(h)$. Grid over $\rho\le\gamma$ adds $\sqrt{\log(2+\log_2(\gamma/\rho))/m}$.''',
        "watch": r'''$\lesssim$ hides universal constants. Fixing $\rho$ before data removes the union-bound log term over margins; tuning $\rho$ on $S$ does not.''',
        "in_words": r'''$\Phi_\rho$ is a softened “did we beat margin $\rho$?” indicator. Concentration of the surrogate plus complexity of $\mathcal{H}$ controls true misclassification uniformly over $h$ (and $\rho$ if not fixed early).''',
    },
    (2, "c"): {
        "notation": r'''$\mathcal{H}=\{x\mapsto\langle w,x\rangle:\|w\|\le\Lambda\}$. Data ball $\|x_i\|\le r$. Empirical Rademacher $\widehat{\mathfrak{R}}_S$.''',
        "watch": r'''No bias term here: adding $b$ changes the function class unless you center data. Cauchy--Schwarz is applied to $\sum\sigma_i x_i$, not to $w$ directly.''',
        "in_words": r'''Linear classes have Rademacher complexity controlled by $\Lambda r/\sqrt{m}$: random signs create a vector whose expected norm is about $r\sqrt{m}$.''',
    },
    (2, "d"): {
        "notation": r'''Rescaled weights $v=w/\rho$, constraint $\|v\|\le\Lambda/\rho$. Hinge $\max\{0,1-y\langle v,x\rangle\}$. Lagrange multiplier $\mu$ on $\|v\|^2\le(\Lambda/\rho)^2$.''',
        "watch": r'''Upper-bounding a bound is optimistic: minimizing hinge on a surrogate does not guarantee minimizing true risk. Active $\mu^\star>0$ is needed for penalized SVM equivalence.''',
        "in_words": r'''Plug the linear Rademacher rate into the margin bound, replace $\Phi_\rho$ by hinge, rescale $w$, then recognize the norm-constrained hinge minimizer as soft-margin SVM when the norm multiplier is positive.''',
    },
    (3, "a"): {
        "notation": r'''Canonical $w$: $\|w\|\le\Lambda$, $\min_{x\in S}|w\cdot x|\ge 1$, label $\mathrm{sgn}(w\cdot x)$. Shattered set size $d$.''',
        "watch": r'''$w\cdot x$ uses Euclidean inner product; $\|w\|$ is dual norm. Summation $\sum_i y_i x_i$ is a single vector in $\mathbb{R}^d$.''',
        "in_words": r'''If a labeling is realized with margin at least $1$, summing $y_i(w\cdot x_i)\ge 1$ across $d$ points and Cauchy--Schwarz caps $d$ by $\Lambda$ times the norm of the signed centroid $\sum y_i x_i$.''',
    },
    (3, "b"): {
        "notation": r'''$Y_i$ independent Rademacher random signs. $\mathbb{E}[Y_iY_j]=0$ for $i\neq j$. Jensen: $\mathbb{E}\|Z\|\le\sqrt{\mathbb{E}\|Z\|^2}$ for concave $\sqrt{\cdot}$.''',
        "watch": r'''Random $Y$ is valid because shattering includes every deterministic labeling. Squaring needs both sides $\ge 0$.''',
        "in_words": r'''Apply (a) to random labels, take expectation to kill cross-terms, then Jensen to move expectation inside the square root.''',
    },
    (3, "c"): {
        "notation": r'''Ball constraint $\|x_i\|\le r$ implies $\sum\|x_i\|^2\le d r^2$. VC upper bound $d\le r^2\Lambda^2$.''',
        "watch": r'''This is an upper bound on cardinality, not a construction showing tightness.''',
        "in_words": r'''Insert the ball bound into (b) and solve $\sqrt{d}\lesssim \Lambda r$ for $d$.''',
    },
    (4, "a"): {
        "notation": r'''$w=\sum_j\alpha_j y_j x_j$. Feature map $\phi(x)_j=y_j\langle x_j,x\rangle$. Kernel $K_{ij}=y_i y_j\langle x_i,x_j\rangle$.''',
        "watch": r'''Primal $\alpha$ are coefficients in the expansion, not the same symbols as dual multipliers in standard SVM unless you relabel.''',
        "in_words": r'''Signed coefficients with lifted features $\phi(x)$ turn the handout problem into an ordinary primal SVM in $\mathbb{R}^m$.''',
    },
    (4, "b"): {
        "notation": r'''Dual multipliers $\gamma_i$ (or handout dual $\alpha$) with box $0\le\gamma_i\le C$, balance $\sum\gamma_i y_i=0$, objective $-\tfrac12\gamma^\top (YKY)\gamma+\mathbf{1}^\top\gamma$.''',
        "watch": r'''Keeping $\alpha_j\ge 0$ in primal restricts $w$ to conic combinations of $y_j x_j$; dual feasibility gains extra inequalities beyond the box.''',
        "in_words": r'''Dualize the slack QP in the $\alpha$ parametrization — you should recover kernel soft-margin SVM with the same $K_{ij}$.''',
    },
    (4, "c"): {
        "notation": r'''$\ell_1$ penalty $\|\alpha\|_1$ encourages sparse coefficients. Dual of $\|\cdot\|_1$ enforces $\|\theta\|_\infty\le 1$ on paired dual vectors.''',
        "watch": r'''$\ell_2$ dual is quadratic; $\ell_1$ dual is linear with extra infinity-norm constraints on columns of $K$.''',
        "in_words": r'''Sparsity in $\alpha$ changes the Fenchel dual: instead of a kernel quadratic form, you get linear objective plus $|K^\top(\lambda\odot y)|_\infty\le 1$ style constraints.''',
    },
    (5, "a"): {
        "notation": r'''Hinge $\ell(w,z)=\max\{0,1-y\langle w,x\rangle\}$, $\|x\|\le R$. Regularizer $\frac{\lambda}{2}\|w\|^2$. Strong convexity modulus $\lambda$.''',
        "watch": r'''Lipschitz constant is $R$ from Cauchy on $\langle w,x\rangle$, not $1$. Subgradients exist everywhere for hinge.''',
        "in_words": r'''Hinge is 1-Lipschitz in the score and scores are $R$-Lipschitz in $w$, compose to get $R$-Lipschitz in $w$. The quadratic ridge supplies $\lambda$-strong convexity.''',
    },
    (5, "b"): {
        "notation": r'''$w_S=\arg\min F_S$, $w_{S^{(i)}}$ on leave-one-replaced sample. Only one hinge term differs between $F_S$ and $F_{S^{(i)}}$.''',
        "watch": r'''Use optimality inequalities crossed between $w_S$ and $w_{S^{(i)}}$, not just compare objectives at the same point.''',
        "in_words": r'''Optimality + one-term difference + strong convexity gives $O(1/(\lambda m))$ movement of weights when a single training point changes.''',
    },
    (5, "c"): {
        "notation": r'''Uniform stability: $|\ell(w_S,z)-\ell(w_{S^{(i)}},z)|\le\beta$ for all $z$ and $i$ with same $\beta$. Here $\beta=2R^2/(\lambda m)$.''',
        "watch": r'''Stability is on hinge loss values, not on classification error directly near the decision boundary.''',
        "in_words": r'''Chain weight stability with hinge-Lipschitz in $w$. “Uniform” means one constant works for every test point and every swapped index.''',
    },
    (5, "d"): {
        "notation": r'''True risk $L(w)=\mathbb{E}_z[\ell(w,z)]$, empirical $\widehat{L}_S(w)=\frac1m\sum_j\ell(w,z_j)$. Expectation $\mathbb{E}_S$ over training draw.''',
        "watch": r'''This is an in-expectation gap bound, not high-probability. Larger $\lambda$ tightens stability but can increase bias.''',
        "in_words": r'''Stability theorems turn uniform loss stability into a bound on $| \mathbb{E}[L(w_S)-\widehat{L}_S(w_S)] |$. The same $\beta$ appears.''',
    },
    (6, "a"): {
        "notation": r'''SMO pair $(\alpha_1,\alpha_2)$, $s=y_1y_2$, $\gamma=-y_1\sum_{j\ge3}y_j\alpha_j$, frozen tail $v_i=\sum_{j\ge3}\alpha_j y_j G_{ij}$, kernel $G_{ij}=\langle x_i,x_j\rangle$.''',
        "watch": r'''Indices $(1,2)$ are working pair labels — reindex any violating pair. Constraint written as $\alpha_1+s\alpha_2=\gamma$.''',
        "in_words": r'''Fix all but two multipliers; the dual reduces to a 2D quadratic on a line slice of the box $[0,C]^2$.''',
    },
    (6, "b"): {
        "notation": r'''$\eta=G_{11}+G_{22}-2G_{12}>0$ is the curvature of the pair quadratic along the feasible line. $\Psi_2$ is $\Psi_1$ after substituting $\alpha_1=\gamma-s\alpha_2$.''',
        "watch": r'''Unconstrained formula still needs clipping to $[0,C]$. $\eta\le 0$ signals degenerate kernel on the pair.''',
        "in_words": r'''One-variable concave quadratic → set derivative to zero; expand coefficients to match the handout numerator.''',
    },
    (6, "c"): {
        "notation": r'''Pre-update $f(x)=\sum_j\alpha_j^\star y_j G_{xj}+b^\star$. Identity rewrites $v_1-v_2$ using $f(x_1)-f(x_2)$ and pair terms.''',
        "watch": r'''$v_i$ excludes the pair $(1,2)$ from the sum — do not double-count when expanding $f$.''',
        "in_words": r'''Expand $f$ on $x_1,x_2$, split pair vs frozen contributions, eliminate $\alpha_1^\star$ with the linear constraint.''',
    },
    (6, "d"): {
        "notation": r'''Dual residuals $y_i-f(x_i)$ measure KKT violation. Update $\alpha_2=\alpha_2^\star+y_2[(y_2-f(x_2))-(y_1-f(x_1))]/\eta$.''',
        "watch": r'''This is before clipping; $f$ uses pre-update $\alpha^\star,b^\star$.''',
        "in_words": r'''Plug (c) into (b) so the step uses cached decision values — the form SMO implements in code.''',
    },
    (6, "e"): {
        "notation": r'''Clip interval $[L,H]$ depends on $s=\pm1$ and $\gamma$. Sync $\alpha_1$ so $\alpha_1+s\alpha_2=\gamma$ after clip: $\alpha_1=\alpha_1^\star+s(\alpha_2^\star-\alpha_2^{\mathrm{clip}})$.''',
        "watch": r'''For $s=+1$, $\alpha_1=\gamma-\alpha_2$. Derive endpoints by intersecting $0\le\alpha_1,\alpha_2\le C$.''',
        "in_words": r'''The unconstrained step may leave the box or violate $0\le\alpha_i\le C$; clipping projects back to the feasible segment on the equality line.''',
    },
}

OVERRIDES = {
    (1, "a"): {
        "steps": [
            r'''Separable $\Rightarrow$ rescale strict separator to margin $\ge 1$ $\Rightarrow$ hard-margin feasible.''',
            r'''Feasible $\Rightarrow$ all constraints have correct sign $\Rightarrow$ separable.''',
            r'''Constraints give $\gamma_{\mathrm{geom}}\ge 1/\|w\|$; minimizing $\tfrac12\|w\|^2$ maximizes geometric margin; tight points exist at optimum.''',
        ],
    },
    (1, "b"): {
        "steps": [
            r'''Lagrangian hard-margin $\Rightarrow$ $w=\sum\alpha_i y_i x_i$, $\sum y_i\alpha_i=0$; dual $\max\sum\alpha_i-\tfrac12\sum_{ij}\alpha_i\alpha_j y_i y_j K_{ij}$, $\alpha\ge 0$.''',
            r'''Predict $\mathrm{sgn}(\sum_j\alpha_j y_j K_{xj}+b)$; $b$ from support vector with $0<\alpha_i$.''',
            r'''Soft primal: $\min\tfrac12\|w\|^2+C\sum\xi_i$ s.t.\ $y_i(\langle w,x_i\rangle+b)\ge 1-\xi_i$, $\xi\ge 0$.''',
            r'''Soft dual: same objective with $0\le\alpha_i\le C$, $\sum y_i\alpha_i=0$.''',
        ],
    },
    (1, "c"): {
        "steps": [
            r'''At optimum $\xi_i=\max\{0,1-y_i(\langle w,x_i\rangle+b)\}$ (hinge).''',
            r'''Match $\lambda\|w\|^2+\frac1m\sum\mathrm{hinge}$ to $\tfrac12\|w\|^2+\frac{C}{m}\sum\mathrm{hinge}$: $\lambda=\tfrac12$, $C=1$.''',
            r'''If compared to $\tfrac12\|w\|^2+C\sum\mathrm{hinge}$ (sum): $\lambda=\tfrac{1}{2m}$, $C=1$.''',
        ],
    },
    (2, "a"): {
        "steps": [
            r'''Talagrand: if $\phi$ is $L$-Lipschitz with $\phi(0)=0$, then $\mathfrak{R}_m(\phi\circ\mathcal{F})\le L\,\mathfrak{R}_m(\mathcal{F})$.''',
            r'''Proof: coordinatewise Lipschitz $|\phi(f(x_i))-\phi(g(x_i))|\le L|f(x_i)-g(x_i)|$ + symmetrization/Jensen on Rademacher process (Ledoux--Talagrand contraction).''',
        ],
    },
    (2, "b"): {
        "steps": [
            r'''$\Phi_\rho=\min\{1,\max\{0,1-yh(x)/\rho\}\}$: $0$--$1$ loss $\le \Phi_\rho\le \mathbf{1}\{yh(x)<\rho\}$; penalizes margins below $\rho$.''',
            r'''Symmetrization + Talagrand ($1/\rho$ Lipschitz) + union bound over $\rho\le\gamma$ gives $$R(h)\lesssim \widehat{R}_{S,\rho}+\frac{2}{\rho}\mathfrak{R}_m(\mathcal{H})+\sqrt{\frac{\log(2+\log_2(\gamma/\rho))}{m}}+\sqrt{\frac{\log(1/\delta)}{2m}}$$ w.p.\ $\ge 1-\delta$.''',
            r'''If $\rho$ fixed before data: drop the $\sqrt{\log(2+\log_2(\gamma/\rho))/m}$ peeling term; $\widehat{R}_{S,\rho}$ stays sample-dependent.''',
        ],
    },
    (2, "c"): {
        "steps": [
            r'''$\widehat{\mathfrak{R}}_S(\mathcal{H})=\Lambda\,\mathbb{E}\|\frac1m\sum\sigma_i x_i\|$ (Cauchy on $w$).''',
            r'''$\mathbb{E}\|\sum\sigma_i x_i\|^2=\sum_i\|x_i\|^2\le mr^2$; Jensen $\Rightarrow$ $\mathbb{E}\|\sum\sigma_i x_i\|\le r\sqrt{m}$.''',
            r'''Hence $\widehat{\mathfrak{R}}_S(\mathcal{H})\le\sqrt{r^2\Lambda^2/m}$.''',
        ],
    },
    (2, "d"): {
        "steps": [
            r'''Bound (b)+(c): $R(h)\lesssim \widehat{R}_{S,\rho}+O(\Lambda r/(\rho\sqrt{m}))$ for $\|w\|\le\Lambda$, $\|x\|\le r$.''',
            r'''Hinge upper bound $\Rightarrow$ minimize $\frac1m\sum\max\{0,1-y_i\langle w,x_i\rangle/\rho\}$; set $v=w/\rho$, $\|v\|\le\Lambda/\rho$.''',
            r'''Lagrangian on $\|v\|^2\le(\Lambda/\rho)^2$ with $\mu^\star>0$ gives soft-margin SVM (no bias): $\min\frac{\mu^\star}{2}\|v\|^2+\frac1m\sum\xi_i$ s.t.\ margin constraints, $C\sim 1/\mu^\star$.''',
        ],
    },
    (3, "a"): {
        "steps": [
            r'''Shattering $\Rightarrow$ exists $\|w\|\le\Lambda$, $|w\cdot x_i|\ge 1$ on $S$, with $y_i(w\cdot x_i)\ge 1$.''',
            r'''$d\le w\cdot(\sum y_i x_i)\le\Lambda\|\sum y_i x_i\|$ (Cauchy).''',
        ],
    },
    (3, "b"): {
        "steps": [
            r'''Apply (a) to random Rademacher labels $Y_i$; square and take expectation.''',
            r'''$\mathbb{E}\|\sum Y_i x_i\|^2=\sum_i\|x_i\|^2$; Jensen $\Rightarrow$ $d\le\Lambda\sqrt{\sum\|x_i\|^2}$.''',
        ],
    },
    (3, "c"): {
        "steps": [
            r'''$\sum\|x_i\|^2\le dr^2$ $\Rightarrow$ $d\le\Lambda r\sqrt{d}$.''',
            r'''For $d>0$: $\sqrt{d}\le\Lambda r$ hence $d\le r^2\Lambda^2$.''',
        ],
    },
    (4, "a"): {
        "steps": [
            r'''$\phi(x)_j=y_j\langle x_j,x\rangle$; $\langle\alpha,\phi(x)\rangle=\sum_j\alpha_j y_j\langle x_j,x\rangle=w\cdot x$.''',
            r'''Drop $\alpha\ge 0$: primal SVM in $\mathbb{R}^m$ with kernel $K_{ij}=y_i y_j\langle x_i,x_j\rangle$.''',
        ],
    },
    (4, "b"): {
        "steps": [
            r'''Dual (kernel soft-margin): $\max\sum\gamma_i-\tfrac12\sum_{ij}\gamma_i\gamma_j y_i y_j K_{ij}$ s.t.\ $0\le\gamma_i\le C$, $\sum\gamma_i y_i=0$.''',
            r'''Primal $\alpha\ge 0$ enforces conic expansion $w=\sum\alpha_j y_j x_j$ with KKT linkage between $\alpha_j$ and dual multipliers.''',
        ],
    },
    (4, "c"): {
        "steps": [
            r'''$\ell_1$ primal: $\min\|\alpha\|_1+C\sum\xi_i$ with same margin constraints, $\alpha\ge 0$.''',
            r'''Dual: linear objective $\sum\lambda_i$ with $0\le\lambda_i\le C$, $\sum\lambda_i y_i=0$, and $|\sum_i\lambda_i y_i K_{ij}|\le 1$ for all $j$ (infinity-norm coupling) — differs from quadratic $\ell_2$ dual.''',
        ],
    },
    (5, "a"): {
        "steps": [
            r'''Hinge = $1$-Lipschitz $\phi$ composed with score; Cauchy $\Rightarrow$ $|\ell(u,z)-\ell(v,z)|\le R\|u-v\|$.''',
            r'''$\frac{\lambda}{2}\|w\|^2$ is $\lambda$-strongly convex; adding convex hinge preserves modulus $\lambda$.''',
        ],
    },
    (5, "b"): {
        "steps": [
            r'''Cross-optimality $F_S(w_S)\le F_S(w_{S^{(i)}})$, $F_{S^{(i)}}(w_{S^{(i)}})\le F_{S^{(i)}}(w_S)$; objectives differ by one $1/m$ hinge term.''',
            r'''$\lambda$-strong convexity + one-term Lipschitz gap $\Rightarrow$ $\|w_S-w_{S^{(i)}}\|\le 2R/(\lambda m)$.''',
        ],
    },
    (5, "c"): {
        "steps": [
            r'''$|\ell(w_S,z)-\ell(w_{S^{(i)}},z)|\le R\|w_S-w_{S^{(i)}}\|\le 2R^2/(\lambda m)$.''',
            r'''Same $\beta$ for all $z,i$: uniform stability of the hinge loss.''',
        ],
    },
    (5, "d"): {
        "steps": [
            r'''Uniform stability $\Rightarrow$ $|\mathbb{E}_S[L(w_S)-\widehat{L}_S(w_S)]|\le 2R^2/(\lambda m)$.''',
            r'''Larger $\lambda$: smaller stability bound but stronger shrinkage of $w$ (bias--variance tradeoff).''',
        ],
    },
    (6, "a"): {
        "steps": [
            r'''Freeze $\alpha_{3:m}$; define $v_i=\sum_{j\ge3}\alpha_j y_j G_{ij}$, $\gamma=-y_1\sum_{j\ge3}y_j\alpha_j$, $s=y_1y_2$.''',
            r'''Pair objective $\Psi_1=\alpha_1+\alpha_2-\tfrac12G_{11}\alpha_1^2-\tfrac12G_{22}\alpha_2^2-sG_{12}\alpha_1\alpha_2-y_1\alpha_1 v_1-y_2\alpha_2 v_2$ with $\alpha_1+s\alpha_2=\gamma$, box constraints.''',
        ],
    },
    (6, "b"): {
        "steps": [
            r'''Substitute $\alpha_1=\gamma-s\alpha_2$ $\Rightarrow$ $\Psi_2(\alpha_2)=a+b\alpha_2-\tfrac12\eta\alpha_2^2$, $\eta=G_{11}+G_{22}-2G_{12}>0$.''',
            r'''$\Psi_2'=0$ $\Rightarrow$ $\alpha_2=[s(G_{11}-G_{12})\gamma+y_2(v_1-v_2)-s+1]/\eta$.''',
        ],
    },
    (6, "c"): {
        "steps": [
            r'''Split $f(x)=\sum_{j=1}^m\alpha_j^\star y_j G_{xj}+b^\star$ into pair $(1,2)$ and tail $v_i$.''',
            r'''Eliminate $\alpha_1^\star$ via $\alpha_1^\star+s\alpha_2^\star=\gamma$ to obtain $v_1-v_2=f(x_1)-f(x_2)+\alpha_2^\star y_2\eta-s y_2\gamma(G_{11}-G_{12})$.''',
        ],
    },
    (6, "d"): {
        "steps": [
            r'''Substitute $v_1-v_2$ from (c) into (b).''',
            r'''$\alpha_2=\alpha_2^\star+y_2[(y_2-f(x_2))-(y_1-f(x_1))]/\eta$ (unclipped).''',
        ],
    },
    (6, "e"): {
        "steps": [
            r'''Clip $\alpha_2$ to $[L,H]$: $s=+1$: $L=\max\{0,\gamma-C\}$, $H=\min\{C,\gamma\}$; $s=-1$: $L=\max\{0,-\gamma\}$, $H=\min\{C,C-\gamma\}$.''',
            r'''$\alpha_1=\alpha_1^\star+s(\alpha_2^\star-\alpha_2^{\mathrm{clip}})$ preserves $\sum y_i\alpha_i=0$. Clipping needed because unconstrained step may violate $0\le\alpha_i\le C$.''',
            r'''For $s=+1$, $\alpha_1=\gamma-\alpha_2$ and box bounds give $L,H$ as above.''',
        ],
    },
}