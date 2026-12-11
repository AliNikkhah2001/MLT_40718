# -*- coding: utf-8 -*-
"""Detailed notation + in-words + watch-out hints for every HW2 part.

Keys: (problem_number, part_id) -> {notation, watch, in_words}
"""

HINTS = {
    (1, "a"): {
        "notation": r'''Disk $B_r(0)=\{x\in\mathbb{R}^2:\|x\|\le r\}$; hypothesis $h_r(x)=\mathbf{1}\{\|x\|\le r\}$. PAC parameters $\varepsilon\in(0,1)$ (target error), $\delta\in(0,1)$ (failure probability). $R(h)=\mathbb{P}_{x\sim D}(h(x)\ne y)$ is the true error. Realizable: labels come from some $C^\star\in\mathcal{C}$, here radius $R^\star$.''',
        "watch": r'''$\hat r$ is the learned radius, $R^\star$ the true one---do not swap. ``No VC'' means no VC dimension, no Sauer, no growth function in Problem~1. The region we need the sample to hit is defined from $D$ and $R^\star$, never from the sample.''',
        "in_words": r'''In words: learn the radius of a circle about the origin from labeled points. The learner takes the farthest positive point. Any mistake is mass in the thin ring between $\hat r$ and the true radius, and the chance that $m$ random points all miss a ring of mass $\varepsilon$ is $(1-\varepsilon)^m$.''',
    },
    (1, "b"): {
        "notation": r'''Triangle $\Delta(a,b)$ with vertices $(0,0),(a,0),(0,b)$; inside the first quadrant iff $x/a+y/b\le1$. I use $u=1/a$, $v=1/b$ so the test is the linear $ux+vy\le1$. $\gamma$ = margin in the LP. $c=|I|\le3$ = number of remembered sample points; $z=(\gamma,u,v)$ the LP variable; $\hat z$ its lexicographically best point (largest $\gamma$, then smallest $u$, then smallest $v$). Same $(\varepsilon,\delta)$ as (a).''',
        "watch": r'''Legs lie on the \emph{positive} axes only, right angle at the origin. The intersection of two such triangles is \emph{not} a triangle, and coordinatewise maxima of positives need not even give a triangle containing them. Strict inequality for negatives vs.\ $\le$ for positives is deliberate.''',
        "in_words": r'''In words: in the $(u,v)$ plane every sample point is a linear constraint, so I can solve an LP for the ``most central'' consistent triangle. That LP optimum is determined by three sample points, and fresh points are an independent test of those three, which gives the $(m+1)^3(1-\varepsilon)^{m-3}$ bound.''',
    },
    (1, "c"): {
        "notation": r'''Box $B=\prod_{i=1}^n[a_i,b_i]$; $h_{\mathbf a,\mathbf b}(x)=\mathbf{1}\{\forall i: a_i\le x_i\le b_i\}$. Learner: $\hat a_i=\min$ positive $x_i$, $\hat b_i=\max$ positive $x_i$. Faces: $2n$ of them (low/high in each coordinate).''',
        "watch": r'''Dimension $n$ enters through the number $2n$ of faces: the per-face mass is $\varepsilon/(2n)$ \emph{and} there is a factor $2n$ from the union bound. Empty positive set is a degenerate corner case.''',
        "in_words": r'''In words: each coordinate is an interval-learning problem glued together. A bad box means some face stayed too far inside, and then a slab of mass $\ge\varepsilon/(2n)$ next to that face had no positive sample.''',
    },
    (1, "d"): {
        "notation": r'''Union $\bigcup_{j=1}^p[a_j,b_j]$ with $a_j\le b_j$. Remembered points $I\subseteq\{1,\dots,m\}$, $|I|\le2p$; $\rho$ rebuilds the set from them; $S_I$ = the sub-sample indexed by $I$.''',
        "watch": r'''$p$ is the \emph{maximum} number of intervals. The family of candidate sets depends on the sample, so you cannot union-bound over $|\mathcal{H}_S|$ with the same sample; the correct trick is to union-bound over the \emph{indices} $I$ and use the other points as an independent test.''',
        "in_words": r'''In words: the learner draws as few intervals as the data forces, anchored at positive points. That set is determined by $2p$ sample points; the remaining points are fresh evidence that it is accurate, and there are only polynomially many choices of the remembered points.''',
    },
    (2, "a"): {
        "notation": r'''$\mathrm{conv}(\mathcal{F})=\{\sum_j\alpha_j f_j:\alpha_j\ge0,\sum\alpha_j=1,\ f_j\in\mathcal{F}\}$. Empirical Rademacher $\hat{\mathfrak{R}}_S(\mathcal{F})=\frac1m\mathbb{E}_\sigma\sup_{f\in\mathcal{F}}\sum_i\sigma_i f(x_i)$ with independent Rademachers $\sigma_i\in\{\pm1\}$.''',
        "watch": r'''Convex hull is in \emph{function space} on the fixed sample $S$, not geometric hull in $\mathbb{R}^n$. $\mathcal{F}$ is finite in parts (a--f).''',
        "in_words": r'''In words: for each Rademacher draw, the max correlation over convex combinations of functions equals the max over the original functions, because the objective is linear in coefficients.''',
    },
    (2, "b"): {
        "notation": r'''Minkowski class $\mathcal{F}+\mathcal{G}=\{f+g:f\in\mathcal{F},g\in\mathcal{G}\}$. Population $\mathfrak{R}(\mathcal{F})=\mathbb{E}_S\hat{\mathfrak{R}}_S(\mathcal{F})$.''',
        "watch": r'''The supremum is over pairs $(f,g)$ jointly; the sum of the two separate maxima is attained because $f$ and $g$ are chosen independently. Equality, not just $\le$.''',
        "in_words": r'''In words: Rademacher complexity is subadditive under pointwise sums because the $\sigma$-weighted sum splits; achievability is by picking separate maximizers for $f$ and $g$.''',
    },
    (2, "c"): {
        "notation": r'''$\mathcal{X}=[n]$, $f_t(x)=\mathbf{1}\{x\le t\}$, $\mathcal{M}=\{h:[n]\to[0,1]:h(1)\ge\cdots\ge h(n)\}$. Prefix sums $W_t=\sum_{i=1}^t\sigma_i$.''',
        "watch": r'''$f_0\equiv0$ is needed so the convex weights sum to exactly $1$. The maximum has \emph{no} absolute value. $S=[n]$ is fixed here, so $\mathfrak R_S$ and $\hat{\mathfrak R}_S$ agree.''',
        "in_words": r'''In words: a nonincreasing vector is a mixture of staircases that turn off mass level by level. Rademacher complexity of monotone functions equals that of thresholds, i.e.\ expected maximum of a random walk prefix.''',
    },
    (2, "d"): {
        "notation": r'''Interval indicators $h_{(a,b]}(x)=\mathbf{1}\{a<x\le b\}$; difference representation $h_{(a,b]}=f_b-f_a$.''',
        "watch": r'''The factor $2$ comes from $\mathcal F+(-\mathcal F)$ via (b) \emph{and} the symmetry $\sigma\mapsto-\sigma$, not from absolute values. $\mathcal{F}\subseteq\mathcal{I}$ gives the easy direction.''',
        "in_words": r'''In words: every interval is a wedge between two thresholds; Rademacher of differences is at most twice Rademacher of thresholds.''',
    },
    (2, "e"): {
        "notation": r'''$\mathcal{I}_k$ = unions of at most $k$ disjoint intervals on $[n]$.''',
        "watch": r'''Bound is $2k\hat{\mathfrak{R}}(\mathcal{F})$, not $k^2$. Disjointness lets you sum interval contributions with triangle inequality.''',
        "in_words": r'''In words: split a $k$-interval indicator into $k$ disjoint interval pieces and pay $k$ times the single-interval complexity (each $\le2\hat{\mathfrak{R}}(\mathcal{F})$).''',
    },
    (2, "f"): {
        "notation": r'''Random walk $W_t=\sum_{i=1}^t\sigma_i$ ($W_0=0$), running max $M_n=\max_{0\le t\le n}W_t\ge0$. $\hat{\mathfrak R}_S(\mathcal F)=\frac1n\mathbb E M_n$ (no absolute value). $\mathbb E W_n^2=n$, $\mathbb E W_n^4=3n^2-2n$.''',
        "watch": r'''Bonus asks $\Theta(n^{-1/2})$ \emph{after} dividing by $n$. Do not replace $M_n$ by $\max_t|W_t|$. The $\Theta$ is about the order in $n$; the constants $\frac1{2\sqrt3}$ and $1$ are explicit.''',
        "in_words": r'''In words: threshold Rademacher complexity is exactly a normalized expected maximum fluctuation of a simple symmetric random walk---hence square-root scaling.''',
    },
    (3, "a"): {
        "notation": r'''Growth function $\Pi_{\mathcal{H}}(m)$ = number of distinct $0/1$ labelings induced by $\mathcal{H}$ on a fixed $m$-point set. Boolean template $f$ applied to sets $A_i\in\mathcal{S}_i$.''',
        "watch": r'''Inequality is on label counts, not VC dimension yet. Product bound can be loose if $f$ merges many tuples.''',
        "in_words": r'''In words: each labeling of $\mathcal{T}$ comes from picking a labeling in each base class and applying a fixed Boolean recipe---at most product many distinct outcomes.''',
    },
    (3, "b"): {
        "notation": r'''$s=\sum_i d_i$ with $d_i=\mathrm{VCdim}(\mathcal S_i)$. Sauer: $\Pi_{\mathcal H}(m)\le\sum_{j=0}^d\binom mj\le(m+1)^d$. Hint: for $x\ge4$, $\log_2x\le x/2$.''',
        "watch": r'''The hint inequality is $\log_2x\le x/2$, \emph{not} $x/2\le\log_2x$. $s=0$ means each $\mathcal S_i$ is a single set---do not plug into $\log_2(4s)$. The $4s\log_2(4s)$ bound is $O(s\log s)$ and not tight.''',
        "in_words": r'''In words: multiply polynomial upper bounds on each factor; if $m$ is huge compared to $s$, you cannot shatter $m$ points because $2^m$ labelings outgrow $(m+1)^s$.''',
    },
    (3, "c"): {
        "notation": r'''Tree $T=(V,E)$ with $\ge3$ leaves. $\mathcal F=\{\varnothing,V\}\cup\{\text{both components of }T-e:e\in E\}$. A leaf is a vertex of degree $1$; its pendant edge isolates it.''',
        "watch": r'''Both sides of every cut are in $\mathcal F$ (so a leaf can be labeled $1$ with the rest $0$, and the reverse). A path has only $2$ leaves; that is the case with answer $2$. The ``$\ge3$ leaves'' hypothesis exists for the lower bound.''',
        "in_words": r'''In words: three leaves can always be made ``the odd one out'' by one edge cut each, giving all $8$ patterns; four vertices would need two different $2$--$2$ splits, but two edge cuts of a tree can never produce two crossing splits.''',
    },
    (3, "d"): {
        "notation": r'''$D_e$ = vertices whose path to the root $r$ uses edge $e$ (the subtree below $e$). $\mathcal D=\{\varnothing\}\cup\{D_e\}$. $\mathcal A_k=\{V\setminus(D_1\cup\cdots\cup D_k)\}$: the root component after deleting $\le k$ edges.''',
        "watch": r'''$\mathcal A_k$ is the single component containing $r$, not a union of components. The class $\mathcal D$ uses one side of a cut only; its VC dimension is $2$, not $1$. The target is $O(k\log k)$, not $O(k)$.''',
        "in_words": r'''In words: ``$v$ is still connected to $r$'' means ``no deleted edge on $v$'s path''. That is the complement of a union of $k$ subtrees, so 3(b) applies with $s=O(k)$.''',
    },
    (3, "e"): {
        "notation": r'''$C(E')=V\setminus\bigcup_{e\in E'}D_e$ = vertices connected to $r$ after deleting $E'$. $E_{\rm del}$ deleted ($|E_{\rm del}|\le k$), $R\subseteq E_{\rm del}$ restored. $B=C(E_{\rm del}\setminus R)\setminus C(E_{\rm del})$.''',
        "watch": r'''Read the sentence carefully: ``before'' means after the deletion and before the restoring. The recipe uses $2k$ subtree sets ($k$ from each graph), not two copies of $\mathcal A_k$.''',
        "in_words": r'''In words: the new vertices are those cut off from $r$ by some deleted edge but no longer cut off once the restored edges are back; that is an AND of a complement of a union with a union of subtrees.''',
    },
    (4, "a"): {
        "notation": r'''Triangle = closed non-degenerate triangle in $\mathbb R^2$ (interior and boundary). ``Strictly convex position'': every point is a vertex of the hull and no three are collinear.''',
        "watch": r'''The upper bound is \emph{not} a parameter count (a triangle has $6$ parameters, but parameters do not bound the VC dimension). The proof is geometric: alternating labeling on $8$ convex-position points, each side excludes at most one negative.''',
        "in_words": r'''In words: points on a circle can be shattered because every point can be cut off by its own side; but a triangle has only three sides, so alternating labelings on $8$ points (four negatives) are out of reach.''',
    },
    (4, "b"): {
        "notation": r'''Convex $\le d$-gon: bounded region $=\bigcap$ of $\le d$ closed half-planes. $2d+1$ points on a circle, in strictly convex position.''',
        "watch": r'''Do the lower bound by cases $|Q|\le d$ (hull) vs $|Q|\ge d+1$ (cut off $\le d$ negatives). Do the upper bound with the \emph{alternating} labeling on $2d+2$ convex-position points.''',
        "in_words": r'''In words: a $d$-gon has $d$ sides, each side can slice off one negative point sitting between positives, so $d$ negatives are fine but $d+1$ alternating negatives are not.''',
    },
    (4, "c"): {
        "notation": r'''$\mathcal T$ = triangles, $\mathrm{VCdim}(\mathcal T)=7$ by (a). $\mathcal P_d$ = simple polygons with $\le d$ vertices, triangulated into $\le d-2$ triangles.''',
        "watch": r'''Union of $d-2$ triangles gives $s=7(d-2)$, not $7$; 3(b) then yields $O(d\log d)$ and the $\log$ factor is the price of the generic composition. Monotonicity: a subclass has smaller VC dimension.''',
        "in_words": r'''In words: each simple polygon indicator is a Boolean OR of triangle indicators from a triangulation---compose VC bounds.''',
    },
    (4, "d"): {
        "notation": r'''Box $B=\prod_i[a_i,b_i]$, $a_i\le b_i$. $e_i$ = standard basis vector. For the upper bound: for each coordinate pick a minimizer and a maximizer in $S$.''',
        "watch": r'''In the lower bound all intervals must contain $0$ (coordinates of the other points). The upper bound is the extreme-point argument, not a parameter count: $2n$ parameters do not by themselves bound the VC dimension.''',
        "in_words": r'''In words: $2n$ points $\pm e_i$ each own one endpoint; with $2n+1$ points one point is never an extreme point in any coordinate, so any box containing the others contains it.''',
    },
    (4, "e"): {
        "notation": r'''$h_\omega(x)=\mathbf 1\{\sin(\omega x)>0\}$. Points $x_j=10^{-j}$. Reduce angles mod $2\pi$.''',
        "watch": r'''The explicit $\omega$ matters: ``IVT in $\omega$'' is not a proof. Keep signs strict (never land on $\sin=0$).''',
        "in_words": r'''In words: choose $\omega$ so that, for each point, the part of $\omega x_j$ coming from larger indices is a multiple of $2\pi$ (invisible) and the part from smaller indices is a small positive angle; the digit $1-b_j$ then adds $0$ or $\pi$.''',
    },
    (5, "a"): {
        "notation": r'''Affine dependence: $\sum\alpha_ix_i=0$ and $\sum\alpha_i=0$ (not $1$), from linear dependence of $(x_i,1)\in\mathbb R^{n+1}$.''',
        "watch": r'''The weights must sum to $0$ and then be normalized by $s=\sum_{\alpha_i>0}\alpha_i$. No induction is needed.''',
        "in_words": r'''In words: balance positive weights against negative ones; the common weighted average is a point in both hulls.''',
    },
    (5, "b"): {
        "notation": r'''$f(x)=\langle w,x\rangle+b$ affine; halfspace $=\{f\ge0\}$. Affine function preserves convex combinations.''',
        "watch": r'''Lower bound: solve $f(x_i)=y_i$ by affine independence (no ``general position'' hand-wave). Upper bound: use Radon with the labeling $A$ positive and $B$ negative.''',
        "in_words": r'''In words: $n+1$ affinely independent points can be given any $\pm1$ values by an affine function; $n+2$ points have two groups with a common convex-hull point, which a single affine function cannot put on both sides.''',
    },
    (5, "c"): {
        "notation": r'''$\mathcal B_n^{\rm rot}$: boxes in an arbitrary orthonormal frame, arbitrary centre. $\mathcal H_n$: halfspaces, $\mathrm{VCdim}=n+1$.''',
        "watch": r'''Count: $2n$ halfspaces each of VC dimension $n+1$, so $s=2n(n+1)=O(n^2)$ and 3(b) gives $O(n^2\log n)$. No need to count rotation parameters.''',
        "in_words": r'''In words: a rotated box is an AND of $2n$ halfspaces; 3(b) turns that into $O(n^2\log n)$.''',
    },
    (6, "a"): {
        "notation": r'''Weights $w_i\ge0$ fixed, $\sum w_i=1$; $\Phi(S)=\sup_g(\mathbb Eg-\sum w_ig(Z_i))$; $\hat{\mathfrak R}_{S,w}=\mathbb E_\sigma\sup_g\sum w_i\sigma_ig(Z_i)$, $\mathfrak R_{m,w}=\mathbb E_S\hat{\mathfrak R}_{S,w}$. McDiarmid: $\mathbb P(\Phi-\mathbb E\Phi\ge t)\le e^{-2t^2/\sum c_j^2}$.''',
        "watch": r'''Variance term is $\sum w_i^2$, not $(\sum w_i)^2$. Symmetrization uses $\sum w_i=1$ to write $\mathbb Eg=\mathbb E_{S'}\sum w_ig(Z_i')$. The weights are fixed numbers: do not swap them.''',
        "in_words": r'''In words: McDiarmid with Lipschitz constants $w_i$ controls the fluctuation of the worst gap, and a ghost sample plus random swaps bounds its mean by twice the weighted Rademacher complexity.''',
    },
    (6, "b"): {
        "notation": r'''$\hat{\mathfrak R}_{S,w}$ changes by $\le w_j$ when $Z_j$ changes. Failure probabilities: $\delta/2$ for (a) and $\delta/2$ for the McDiarmid step on $\hat{\mathfrak R}_{S,w}$.''',
        "watch": r'''Use $\log(2/\delta)$ in both tails; the count $2+1=3$ comes from the factor $2$ in front of $\mathfrak R_{m,w}$.''',
        "in_words": r'''In words: population bound, plus ``the empirical complexity is within a McDiarmid tail of the population one'', union-bounded.''',
    },
    (7, "a"): {
        "notation": r'''$h_S$: a fixed-rule choice of a bad hypothesis depending only on $S$. $X=m\hat R_{S'}(h_S)\sim\mathrm{Bin}(m,R(h_S))$ given $S$. Chebyshev: $\mathbb P(|X-\mu|\ge a)\le\mathrm{Var}X/a^2$.''',
        "watch": r'''The condition is $m\varepsilon\ge8$ (not $2$): $4/(m\varepsilon)\le1/2$. The hypothesis must be chosen from $S$ alone before looking at $S'$.''',
        "in_words": r'''In words: if a bad hypothesis exists, a fresh sample reveals it as bad (more than $\varepsilon m/2$ errors) with probability at least $\tfrac12$.''',
    },
    (7, "b"): {
        "notation": r'''Slots $1,\dots,2m$; $S$ = uniformly random $m$-subset of slots; $e_1,\dots,e_\ell$ the error slots of $h$ on $T$. $F_j$: all errors except $e_j$ are in $S'$.''',
        "watch": r'''The split is a uniform $m$-subset (hypergeometric), not i.i.d. coins: each step is $\frac{m-i}{2m-i}\le\frac12$. The union has $\ell$ events, so the factor is $\ell$ (not $\ell+1$).''',
        "in_words": r'''In words: at most one error in $S$ means some error is ``excused'' and all the rest sit in $S'$; each choice of excused error costs at most $2^{-(\ell-1)}$.''',
    },
    (7, "c"): {
        "notation": r'''$T$ = pooled $2m$ slots, split uniformly; $h|_T$ = error pattern; $\Pi_{\mathcal H}(2m)$ bounds the number of patterns. $g(x)=x2^{-(x-1)}$ decreasing for $x\ge2$.''',
        "watch": r'''Use $\ell>m\varepsilon/2\ge4$ so $g$ is decreasing and the worst case is the smallest $\ell$. The result $2m\Pi2^{-m\varepsilon/2}$ is within the requested $8m$.''',
        "in_words": r'''In words: ghost sample reduces to a random split of $2m$ points; there are only $\Pi(2m)$ patterns, and each bad pattern has too many errors to hide all but one of them in $S'$ by luck.''',
    },
    (7, "d"): {
        "notation": r'''Sauer: $\Pi_{\mathcal H}(2m)\le(2em/d)^d$ for $d\le2m$. Take $\varepsilon_0=\frac2m(d\log_2\frac{2em}d+\log_2\frac{8m}\delta)$.''',
        "watch": r'''Check $m\varepsilon_0\ge8$ and $\varepsilon_0<1$ (else trivial). Absorb $\log_2(8m)$ using $d\ge1$: $d\ln(em/d)\ge\ln(em)$. State $d\ge1$.''',
        "in_words": r'''In words: choose $\varepsilon_0$ so that $8m(2em/d)^d2^{-m\varepsilon_0/2}=\delta$, then clean up the logs into the clean $C\,\frac{d\log(em/d)+\log(1/\delta)}m$ form.''',
    },
    (8, "a"): {
        "notation": r'''$C$: $2m$ points; $f_1,\dots,f_T$, $T=2^{2m}$, all labelings of $C$; $D_i$ uniform over $\{(x,f_i(x))\}$. $v_1..v_p$: points of $C$ unseen in a given training sequence, $p\ge m$.''',
        "watch": r'''The denominator is $2m$ (all of $C$) but only the $p\ge m$ unseen points are counted, so $\ge\frac1{2p}\cdot$. Reverse Markov: $\mathbb P(Z\ge a)\ge(\mathbb EZ-a)/(1-a)$, which gives $1/7$ at $a=1/8$.''',
        "in_words": r'''In words: among $2^{2m}$ equally plausible target labelings, at each point the learner has not seen it guesses wrong in half of them; averaging gives error $\ge\tfrac14$, and an error that large on average cannot be rare.''',
    },
    (8, "b"): {
        "notation": r'''PAC-learnable: $\exists A,m(\varepsilon,\delta)$: for all realizable $D$, $\mathbb P_S[\ell_D(A(S))>\varepsilon]\le\delta$. Take any $\varepsilon<1/8$ and $\delta<1/7$ (say both $1/10$): the event $\ell_D\ge1/8$ then sits inside $\ell_D>\varepsilon$.''',
        "watch": r'''Use (a) with $m=m(\varepsilon,\delta)$; it applies for every $m$ because $\mathcal X$ is infinite. Mind strict vs.\ non-strict: (a) gives $\ell_D\ge\frac18$, PAC bounds $\ell_D>\varepsilon$, so need $\varepsilon<\frac18$. Answer both halves: the proof and the discussion (no contradiction, with reasons).''',
        "in_words": r'''In words: for every sample size there is a world defeating the learner; practice works because the world is not adversarial and the model has a bias.''',
    },
}