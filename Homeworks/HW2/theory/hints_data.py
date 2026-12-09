# -*- coding: utf-8 -*-
"""Detailed notation + in-words + watch-out hints for every HW2 part.

Keys: (problem_number, part_id) -> {notation, watch, in_words}
"""

HINTS = {
    (1, "a"): {
        "notation": r'''Disk $B_r(0)=\{x\in\mathbb{R}^2:\|x\|\le r\}$; hypothesis $h_r(x)=\mathbf{1}\{\|x\|\le r\}$. PAC parameters $\varepsilon\in(0,1)$ (target error), $\delta\in(0,1)$ (failure probability). ERM = empirical risk minimization on the sample. Realizable: labels come from some $C^\star\in\mathcal{C}$.''',
        "watch": r'''$\|x\|$ is Euclidean length, not an abstract norm choice issue. ``No VC'' means do not cite VC dimension or Sauer's lemma for Problem~1. $\hat r$ is the learned radius; $R^\star$ is the true radius---do not swap.''',
        "in_words": r'''In words: learn the radius of a circle about the origin from labeled points. ERM takes the farthest positive point. Any mistake is mass in the thin ring between $\hat r$ and the true radius. Basic PAC either traps that ring (miss probability $(1-\varepsilon)^m$) or discretizes radii and uses a finite hypothesis union bound.''',
    },
    (1, "b"): {
        "notation": r'''Triangle $\Delta(a,b)$ with vertices $(0,0),(a,0),(0,b)$; inside the first quadrant iff $x\ge0,y\ge0$ and $x/a+y/b\le1$. Same PAC $(\varepsilon,\delta)$ notation as (a).''',
        "watch": r'''Legs must lie on the \emph{positive} axes only---not arbitrary right triangles. Two parameters $(a,b)$; sample complexity naive grid is polynomial in $1/\varepsilon$.''',
        "in_words": r'''In words: shrink the triangle by taking coordinate-wise maxima of positive examples, exactly like clipping a box to data. Error lives in slivers near the hypotenuse. Same trapping or discretization pattern as disks.''',
    },
    (1, "c"): {
        "notation": r'''Box $B=\prod_{i=1}^n[a_i,b_i]$; $h_{\mathbf a,\mathbf b}(x)=\mathbf{1}\{\forall i: a_i\le x_i\le b_i\}$. ERM: $\hat a_i=\min$ positive $x_i$, $\hat b_i=\max$ positive $x_i$.''',
        "watch": r'''Dimension $n$ enters linearly in the face-trapping bound ($2n$ faces). Empty positives break ERM---realizability normally prevents this.''',
        "in_words": r'''In words: each axis is an independent interval learning subproblem glued together. A bad hypothesis means at least one face slipped outward; one face carries at least $\varepsilon/(2n)$ mass.''',
    },
    (1, "d"): {
        "notation": r'''Union $\bigcup_{j=1}^p[a_j,b_j]$; sorted sample breakpoints $x_{(1)}\le\cdots\le x_{(m)}$; finite class size $|\mathcal{H}_S|\le(m+2)^{2p}$. Growth-style PAC bound $\mathbb{P}(\exists h:\hat R_S=0,R>\varepsilon)\le|\mathcal{H}|e^{-\varepsilon m/2}$ (standard $\varepsilon/2$ shell).''',
        "watch": r'''$p$ is the \emph{maximum} number of intervals, not the number seen in one sample. Endpoints only need to live at sample points---between points labels are constant.''',
        "in_words": r'''In words: reduce the infinite continuum of intervals to a finite menu of breakpoint choices on the sorted sample, then apply the finite-class PAC inequality and solve for $m$ in $\varepsilon,\delta,p$.''',
    },
    (2, "a"): {
        "notation": r'''$\mathrm{conv}(\mathcal{F})=\{\sum_j\alpha_j f_j:\alpha_j\ge0,\sum\alpha_j=1,\ f_j\in\mathcal{F}\}$. Empirical Rademacher $\hat{\mathfrak{R}}_S(\mathcal{F})=\frac1m\mathbb{E}_\sigma\sup_{f\in\mathcal{F}}\sum_i\sigma_i f(x_i)$ with independent Rademachers $\sigma_i\in\{\pm1\}$.''',
        "watch": r'''Convex hull is in \emph{function space} on the fixed sample $S$, not geometric hull in $\mathbb{R}^n$. $\mathcal{F}$ is finite in parts (a--f).''',
        "in_words": r'''In words: for each Rademacher draw, the max correlation over convex combinations of functions equals the max over the original functions, because the objective is linear in coefficients.''',
    },
    (2, "b"): {
        "notation": r'''Minkowski class $\mathcal{F}+\mathcal{G}=\{f+g:f\in\mathcal{F},g\in\mathcal{G}\}$. Population $\mathfrak{R}(\mathcal{F})=\mathbb{E}_S\hat{\mathfrak{R}}_S(\mathcal{F})$.''',
        "watch": r'''Functions map to $[0,1]$ so $f+g$ may need clipping in general; homework assumes the stated class is valid. Supremum is over pairs $(f,g)$ jointly.''',
        "in_words": r'''In words: Rademacher complexity is subadditive under pointwise sums because the $\sigma$-weighted sum splits; achievability is by picking separate maximizers for $f$ and $g$.''',
    },
    (2, "c"): {
        "notation": r'''$\mathcal{X}=[n]$, $f_t(x)=\mathbf{1}\{x\le t\}$, $\mathcal{M}=\{h:[n]\to[0,1]:h(1)\ge\cdots\ge h(n)\}$. Prefix sums $W_t=\sum_{i=1}^t\sigma_i$.''',
        "watch": r'''$f_0\equiv0$ may be needed so convex coefficients sum to at most $1$. $\mathfrak{R}_S$ on fixed $S=[n]$ equals empirical here.''',
        "in_words": r'''In words: a nonincreasing vector is a mixture of staircases that turn off mass level by level. Rademacher complexity of monotone functions equals that of thresholds, i.e.\ expected maximum of a random walk prefix.''',
    },
    (2, "d"): {
        "notation": r'''Interval indicators $h_{(a,b]}(x)=\mathbf{1}\{a<x\le b\}$; difference representation $h_{(a,b]}=f_b-f_a$.''',
        "watch": r'''Factor $2$ comes from bounding $\mathcal{F}-\mathcal{F}$, not from absolute values alone. $\mathcal{F}\subseteq\mathcal{I}$ gives the easy direction.''',
        "in_words": r'''In words: every interval is a wedge between two thresholds; Rademacher of differences is at most twice Rademacher of thresholds.''',
    },
    (2, "e"): {
        "notation": r'''$\mathcal{I}_k$ = unions of at most $k$ disjoint intervals on $[n]$.''',
        "watch": r'''Bound is $2k\hat{\mathfrak{R}}(\mathcal{F})$, not $k^2$. Disjointness lets you sum interval contributions with triangle inequality.''',
        "in_words": r'''In words: split a $k$-interval indicator into $k$ disjoint interval pieces and pay $k$ times the single-interval complexity (each $\le2\hat{\mathfrak{R}}(\mathcal{F})$).''',
    },
    (2, "f"): {
        "notation": r'''Random walk $W_t=\sum_{i=1}^t\sigma_i$; $\mathbb{E}|W_n|=\Theta(\sqrt n)$; $\mathbb{E}\max_t|W_t|=\Theta(\sqrt n)$.''',
        "watch": r'''Bonus asks $\Theta(n^{-1/2})$ after dividing by $n$ in $\hat{\mathfrak{R}}$. Constants in $\Theta$ are not the focus.''',
        "in_words": r'''In words: threshold Rademacher complexity is exactly a normalized expected maximum fluctuation of a simple symmetric random walk---hence square-root scaling.''',
    },
    (3, "a"): {
        "notation": r'''Growth function $\Pi_{\mathcal{H}}(m)$ = number of distinct $0/1$ labelings induced by $\mathcal{H}$ on a fixed $m$-point set. Boolean template $f$ applied to sets $A_i\in\mathcal{S}_i$.''',
        "watch": r'''Inequality is on label counts, not VC dimension yet. Product bound can be loose if $f$ merges many tuples.''',
        "in_words": r'''In words: each labeling of $\mathcal{T}$ comes from picking a labeling in each base class and applying a fixed Boolean recipe---at most product many distinct outcomes.''',
    },
    (3, "b"): {
        "notation": r'''$s=\sum_i d_i$ with $d_i=\mathrm{VCdim}(\mathcal{S}_i)$. Sauer: $\Pi_{\mathcal{H}}(m)\le\sum_{j=0}^d\binom mj\le(m+1)^d$. Hint: $\sum_{j=0}^d\binom mj\le(m+1)^d$; for $x\ge4$, $x/2\le\log_2 x$.''',
        "watch": r'''$s=0$ means each $\mathcal{S}_i$ is a singleton---do not divide by $s$ in logs. The $4s\log_2(4s)$ bound is $O(s\log s)$, not tight constant.''',
        "in_words": r'''In words: multiply polynomial upper bounds on each factor; if $m$ is huge compared to $s$, you cannot shatter $m$ points because $2^m$ labelings outgrow $(m+1)^s$.''',
    },
    (3, "c"): {
        "notation": r'''Tree $T=(V,E)$, root $r$, $\ge3$ leaves. $\mathcal{F}$: $\varnothing,V$, and both vertex sets from deleting one edge.''',
        "watch": r'''Hypotheses must be \emph{connected} sides of a single edge cut (or empty/whole). Three collinear path vertices cannot realize pattern $(1,0,1)$.''',
        "in_words": r'''In words: you are learning ``one edge cut'' clusters on a tree. Only two vertices can be shattered because a single cut cannot realize alternating triple labels on a path.''',
    },
    (3, "d"): {
        "notation": r'''$\mathcal{A}_k$: vertices connected to $r$ after removing $\le k$ edges (union of root-side components).''',
        "watch": r'''This is not the same as $\mathcal{F}$ for $k\ge2$; you compose many cut decisions. Target is $O(k\log k)$, not $O(k)$.''',
        "in_words": r'''In words: encode each allowed hypothesis as a Boolean function of $O(k)$ elementary edge-decision classes and import the Problem~3(b) VC bound.''',
    },
    (3, "e"): {
        "notation": r'''$\mathcal{B}_k$: delete $\le k$ edges, re-add a subset, then take vertices connected to $r$ in the final graph that were not connected before deletion (per problem wording).''',
        "watch": r'''Read the Persian/English hybrid carefully---parameters are still $O(k)$ bits composed Booleanly.''',
        "in_words": r'''In words: another bounded-description cut class; VC dimension inherits $O(k\log k)$ from the same Boolean composition template.''',
    },
    (4, "a"): {
        "notation": r'''Triangles in $\mathbb{R}^2$; $\mathrm{VCdim}(\mathcal{H})$ = largest $m$ such that some $m$ points are shattered.''',
        "watch": r'''Degenerate (collinear) triangles excluded. Classical exact value is $7$, not $6$.''',
        "in_words": r'''In words: seven points in convex position can realize all labelings with a triangle; eight points cannot because three halfplane constraints cannot separate all patterns.''',
    },
    (4, "b"): {
        "notation": r'''Convex polygons with at most $d$ vertices in $\mathbb{R}^2$; intersection of halfplanes.''',
        "watch": r'''Answer $2d+1$, not $O(d\log d)$ here---tight geometric construction vs Boolean coarse bound.''',
        "in_words": r'''In words: degrees of freedom of supporting lines cap shattering at $2d+1$; an explicit ellipse construction hits the lower bound.''',
    },
    (4, "c"): {
        "notation": r'''$\mathcal{P}_d$ = simple polygons, $\le d$ vertices. Triangulation into $\le d-2$ triangles (allowed theorem).''',
        "watch": r'''OR of triangle classes blows VC by Problem~3; simple $\neq$ convex.''',
        "in_words": r'''In words: each simple polygon indicator is a Boolean OR of triangle indicators from a triangulation---compose VC bounds.''',
    },
    (4, "d"): {
        "notation": r'''Axis-aligned box $\mathcal{B}_n=\prod_i[a_i,b_i]$ in $\mathbb{R}^n$.''',
        "watch": r'''Lower construction uses $2n$ points $\pm e_i$; upper bound matches $2n$ parameters.''',
        "in_words": r'''In words: independent threshold pairs per coordinate give VC dimension exactly $2n$.''',
    },
    (4, "e"): {
        "notation": r'''$\mathcal{H}_{\mathrm{sin}}=\{x\mapsto\mathbf{1}\{\sin(\omega x)>0\}:\omega\in\mathbb{R}\}$.''',
        "watch": r'''Frequency $\omega$ is continuous---no uniform PAC on infinite VC. Shattering uses unbounded $\omega$.''',
        "in_words": r'''In words: by cranking $\omega$, you can flip signs on any finite list of points independently in order---so any large $m$ is shattered.''',
    },
    (5, "a"): {
        "notation": r'''$\mathrm{conv}(A)$ = convex hull; Radon partition $A\sqcup B$ disjoint, $|A|+|B|=n+2$ in $\mathbb{R}^n$.''',
        "watch": r'''Need exactly $n+2$ points in $n$ dimensions---$n+1$ affine independent corners do not Radon-fail the same way.''',
        "in_words": r'''In words: affine dependence among $n+2$ points gives a convex combination that splits into two nonnegative chunks---the intersection point of the hulls.''',
    },
    (5, "b"): {
        "notation": r'''Halfspace $\{x:\langle w,x\rangle+b\ge0\}$; $\mathrm{VCdim}(\mathcal{H}_n)$ in $\mathbb{R}^n$.''',
        "watch": r'''Radon gives \emph{upper} $n+1$; affine independent $n+1$ points give \emph{lower} $n+1$.''',
        "in_words": r'''In words: a hyperplane cannot separate two sets whose convex hulls intersect---Radon kills $n+2$ shattering.''',
    },
    (5, "c"): {
        "notation": r'''$\mathcal{B}_n^{\mathrm{rot}}$ = translated/oriented boxes in $\mathbb{R}^n$ as intersections of $2n$ halfspaces.''',
        "watch": r'''Problem~3 gives $O(n^2\log n)$ via $2n$ halfspace classes each VC $n+1$. Tighter geometry exists but is not required.''',
        "in_words": r'''In words: a rotated box is a Boolean AND of finitely many halfspaces---import the composed VC bound.''',
    },
    (6, "a"): {
        "notation": r'''Weights $w_i\ge0$, $\sum w_i=1$. Weighted empirical Rademacher $\hat{\mathfrak{R}}_{S,w}(\mathcal{G})=\mathbb{E}_\sigma\sup_g\sum_i w_i\sigma_i g(Z_i)$; population $\mathfrak{R}_{m,w}=\mathbb{E}_S\hat{\mathfrak{R}}_{S,w}$. McDiarmid: bounded difference $w_j$ when coordinate $j$ changes.''',
        "watch": r'''Variance term is $\sum w_i^2$, not $(\sum w_i)^2$. Uniform weights recover $\log(1/\delta)/(2m)$.''',
        "in_words": r'''In words: re-run Theorem~3.3's McDiarmid step with Lipschitz constants $w_i$ instead of $1/m$, then symmetrize with weighted ghosts.''',
    },
    (6, "b"): {
        "notation": r'''Empirical complexity $\hat{\mathfrak{R}}_{S,w}$; union bound with $\delta/2$ on two concentration events.''',
        "watch": r'''Factor $3$ mirrors the unweighted empirical theorem; do not drop the $\log(2/\delta)$.''',
        "in_words": r'''In words: population bound plus concentration of empirical Rademacher around population, union-bounded.''',
    },
    (7, "a"): {
        "notation": r'''$\hat R_S(h)$ = empirical $0$--$1$ error on $S$; $R(h)=\mathbb{E}\hat R_S(h)$. Allow $\hat R_S(h)\le1/m$ (one mistake). Ghost sample $S'$ independent.''',
        "watch": r'''Assume $m\varepsilon\ge2$ as in the handout. Factor $2$ is ghost symmetrization, not Chernoff slack alone.''',
        "in_words": r'''In words: if true error is $>\varepsilon$, a fresh sample should look bad at $\varepsilon/2$ unless unlucky---swap expectations.''',
    },
    (7, "b"): {
        "notation": r'''Pool $T$ of $2m$ labeled points; random split into $|S|=|S'|=m$. $\ell$ errors on $T$.''',
        "watch": r'''The handout states an \textbf{upper bound} $\le\ell\cdot2^{-(\ell-1)}$, not an exact probability for finite $m$. Do not confuse with hypergeometric identities unless you also prove equality.''',
        "in_words": r'''In words: to have at most one error on $S$, place exactly one of the $\ell$ errors in $S$ and the rest in $S'$.''',
    },
    (7, "c"): {
        "notation": r'''Growth function $\Pi_{\mathcal{H}}(2m)$; symmetrization over $2m$ pool. Bound $8m\,\Pi_{\mathcal{H}}(2m)2^{-m\varepsilon/2}$.''',
        "watch": r'''$\ell>m\varepsilon/2$ needed for $\hat R_{S'}>\varepsilon/2$. Constant $8$ is per proof version in the sheet.''',
        "in_words": r'''In words: combine ghost (a), split counting (b), and union over labelings realizable on $2m$ points.''',
    },
    (7, "d"): {
        "notation": r'''$\mathrm{VCdim}(\mathcal{H})=d\le m$; Sauer $\Pi_{\mathcal{H}}(2m)\le(2em/d)^d$. Solve for $\varepsilon$ with confidence $1-\delta$.''',
        "watch": r'''Rate is $O((d\log(em/d)+\log(1/\delta))/m)$, not $1/\sqrt m$. Constant $C$ absorbs combinatorial factors.''',
        "in_words": r'''In words: plug polynomial growth into (c) and invert for the $\varepsilon$ that makes failure probability $\le\delta$.''',
    },
    (8, "a"): {
        "notation": r'''Domain $\mathcal{X}$, $|S|=m\le|\mathcal{X}|/2$, learner $A(S)$, loss $\ell_D(h)=\mathbb{P}[h(x)\ne y]$.''',
        "watch": r'''Constants $1/8$ and $1/7$ are from the textbook NFL averaging---any fixed positive failure probability works conceptually.''',
        "in_words": r'''In words: on $2m$ points, the learner sees labels on half and guesses blind on the other half---some target labeling forces constant error.''',
    },
    (8, "b"): {
        "notation": r'''$\mathcal{H}=\{0,1\}^{\mathcal{X}}$ all binary functions on $\mathcal{X}$; PAC learnability requires uniform success over realizable $D$.''',
        "watch": r'''NFL is worst-case over distributions; practice assumes structure---not a logical contradiction.''',
        "in_words": r'''In words: embed finite NFL on each size-$2m$ subset to show all functions class is not PAC-learnable; modern ML succeeds by restricting targets/data, not by refuting NFL.''',
    },
}