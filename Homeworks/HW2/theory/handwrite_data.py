# -*- coding: utf-8 -*-
"""Condensed write-ups for the MLT HW2 handwriting sheet.

Keys: (problem_number, part_id) -> {steps: [str,...], final?: str, note?: str}
"""

OVERRIDES = {
    (1, "a"): {
        "steps": [
            r'''ERM: $\hat r=\max\{\|x\|:(x,1)\in S\}$; realizable $\Rightarrow\hat r\le R^\star$.''',
            r'''Risk $R(h_{\hat r})=\Pr(\hat r<\|X\|\le R^\star)$. If $R>\varepsilon$, annulus mass $>\varepsilon$.''',
            r'''Miss all of annulus: $(1-\varepsilon)^m\le e^{-\varepsilon m}$. Set $m\ge\frac1\varepsilon\ln\frac1\delta$. (Or discretize $r$: $|\mathcal{H}|=O(1/\varepsilon)$, finite PAC.)''',
        ],
        "final": r'''Consistent ERM; $m=O(\varepsilon^{-1}(\ln\frac1\delta+\ln\frac1\varepsilon))$.''',
    },
    (1, "b"): {
        "steps": [
            r'''ERM: $\hat a=\max x$ on positives, $\hat b=\max y$; realizable $\Rightarrow\hat a\le a^\star,\hat b\le b^\star$.''',
            r'''Error region $\subseteq\Delta(a^\star,b^\star)\setminus\Delta(\hat a,\hat b)$ in first quadrant.''',
            r'''Trap or grid: $m\ge\frac1\varepsilon\ln\frac1\delta$ or $|\mathcal{H}|=O(\varepsilon^{-2})$ on a bounded domain.''',
        ],
    },
    (1, "c"): {
        "steps": [
            r'''ERM per axis: $\hat a_i=\min x_i^+$, $\hat b_i=\max x_i^+$.''',
            r'''Bad mass in union of $2n$ face slabs; some slab $\ge\varepsilon/(2n)$.''',
            r'''$m\ge\frac{2n}{\varepsilon}\ln\frac1\delta$ (or $|\mathcal{H}|\le m^{2n}$ discretization).''',
        ],
        "final": r'''$m=O\bigl(\frac n\varepsilon(\ln m+\ln\frac1\delta)\bigr)$.''',
    },
    (1, "d"): {
        "steps": [
            r'''Sort sample; endpoints w.l.o.g.\ at $x_{(i)}$ or $\pm\infty$.''',
            r'''$|\mathcal{H}_S|\le(m+2)^{2p}$. Finite PAC: $\mathbb{P}(\exists h:\hat R_S=0,R>\varepsilon)\le|\mathcal{H}|2e^{-\varepsilon m/2}$.''',
            r'''Solve $m=O\bigl(\frac p\varepsilon(\ln\frac1\varepsilon+\ln\frac1\delta)\bigr)$.''',
        ],
    },
    (2, "a"): {
        "steps": [
            r'''For fixed $\sigma$, $\Phi(f)=\sum_i\sigma_i f(x_i)$ is linear on $\mathrm{conv}(\mathcal{F})$.''',
            r'''Sup of linear functional on convex hull = max at extreme point $\in\mathcal{F}$.''',
            r'''Take $\mathbb{E}_\sigma$, divide by $m$.''',
        ],
        "final": r'''$\hat{\mathfrak{R}}_S(\mathrm{conv}(\mathcal{F}))=\hat{\mathfrak{R}}_S(\mathcal{F})$.''',
    },
    (2, "b"): {
        "steps": [
            r'''$\sum\sigma_i(f+g)(x_i)=\sum\sigma_i f(x_i)+\sum\sigma_i g(x_i)$.''',
            r'''$\sup_{f,g}(\cdot)\le\sup_f\sum\sigma_i f+\sup_g\sum\sigma_i g$; equality at $(f^\star,g^\star)$.''',
            r'''$\mathfrak{R}(\mathcal{F}+\mathcal{G})=\mathbb{E}_S\hat{\mathfrak{R}}_S(\mathcal{F}+\mathcal{G})$ same split.''',
        ],
    },
    (2, "c"): {
        "steps": [
            r'''Telescoping: $h(i)=\sum_{t=i}^n\alpha_t$, $\alpha_t=h(t)-h(t+1)\ge0$ $\Rightarrow h\in\mathrm{conv}\{f_t\}$.''',
            r'''$\mathcal{M}=\mathrm{conv}(\mathcal{F})$.''',
            r'''$\hat{\mathfrak{R}}_S(\mathcal{M})=\frac1n\mathbb{E}_\sigma\max_{t\le n}|\sum_{i=1}^t\sigma_i|$.''',
        ],
    },
    (2, "d"): {
        "steps": [
            r'''$\mathcal{F}\subseteq\mathcal{I}$ $\Rightarrow$ $\hat{\mathfrak{R}}(\mathcal{F})\le\hat{\mathfrak{R}}(\mathcal{I})$.''',
            r'''Interval $(a,b]$: indicator $=f_b-f_a$.''',
            r'''$\hat{\mathfrak{R}}(\mathcal{I})\le\hat{\mathfrak{R}}(\mathcal{F}-\mathcal{F})\le2\hat{\mathfrak{R}}(\mathcal{F})$.''',
        ],
    },
    (2, "e"): {
        "steps": [
            r'''$k$ disjoint intervals $I_j$: $h=\sum_j h_{I_j}$.''',
            r'''Triangle inequality on Rademacher sums $\Rightarrow\le k\,\hat{\mathfrak{R}}(\mathcal{I})$.''',
            r'''By (d): $\hat{\mathfrak{R}}(\mathcal{I}_k)\le2k\,\hat{\mathfrak{R}}(\mathcal{F})$.''',
        ],
    },
    (2, "f"): {
        "steps": [
            r'''$\hat{\mathfrak{R}}_S(\mathcal{F})=\frac1n\mathbb{E}\max_{t\le n}|W_t|$, $W_t$ random walk.''',
            r'''$\mathbb{E}\max|W_t|=\Theta(\sqrt n)$ $\Rightarrow$ $\hat{\mathfrak{R}}_S(\mathcal{F})=\Theta(n^{-1/2})$.''',
            r'''$\mathcal{M},\mathcal{I}$ same order; $\mathcal{I}_k\le Ck/\sqrt n$.''',
        ],
        "final": r'''$\hat{\mathfrak{R}}_S(\mathcal{F})=\Theta(n^{-1/2})$.''',
    },
    (3, "a"): {
        "steps": [
            r'''Each $T=f(A_1,\ldots,A_k)$ determined by restrictions $(A_i|_S)$.''',
            r'''At most $\prod_i\Pi_{\mathcal{S}_i}(m)$ distinct $k$-tuples on $S$.''',
            r'''$\Rightarrow\Pi_{\mathcal{T}}(m)\le\prod_i\Pi_{\mathcal{S}_i}(m)$.''',
        ],
    },
    (3, "b"): {
        "steps": [
            r'''Sauer per factor: $\Pi_{\mathcal{S}_i}(m)\le(m+1)^{d_i}$. Product $\le(m+1)^s$.''',
            r'''Need $m$ with $(m+1)^s<2^m$; $m\le4s\log_2(4s)$ blocks shattering.''',
            r'''$s=0$: singleton classes $\Rightarrow\mathrm{VCdim}=0$. If $d_i\le d$: $O(dk\log(dk))$.''',
        ],
        "final": r'''$\mathrm{VCdim}(\mathcal{T})\le4s\log_2(4s)$.''',
    },
    (3, "c"): {
        "steps": [
            r'''Nontrivial $h\in\mathcal{F}$ = one side of single edge cut (connected).''',
            r'''Path $a$--$b$--$c$: label $(1,0,1)$ impossible for one cut. $\Rightarrow\mathrm{VCdim}\le2$.''',
            r'''Any edge endpoints shatter two vertices $\Rightarrow\mathrm{VCdim}\ge2$.''',
        ],
        "final": r'''$\mathrm{VCdim}(\mathcal{F})=2$.''',
    },
    (3, "d"): {
        "steps": [
            r'''$\mathcal{A}_k$ = Boolean function of $\le k$ edge-cut bits toward $r$.''',
            r'''$s=O(k)$ sum of VC dims of elementary classes.''',
            r'''Problem 3(b): $\mathrm{VCdim}(\mathcal{A}_k)=O(k\log k)$.''',
        ],
    },
    (3, "e"): {
        "steps": [
            r'''Encode delete/re-add of $\le k$ edges ($O(k)$ binary inputs).''',
            r'''Boolean composition of $O(k)$ classes each $O(1)$ VC on tree nodes.''',
            r'''$\mathrm{VCdim}(\mathcal{B}_k)=O(k\log k)$.''',
        ],
    },
    (4, "a"): {
        "steps": [
            r'''Lower ($\ge 7$): same $7$-point construction as convex $\le 3$-gons in (b); every convex $3$-gon is a triangle.''',
            r'''Upper ($\le 7$): triangle $=$ convex $3$-gon (three halfplanes, $6$ parameters); shattered $m$ forces $2^m\le m^{O(1)}$ (Warren / same bound $2d+1$ with $d=3$ as part (b)).''',
        ],
        "final": r'''$\mathrm{VCdim}(\text{triangles})=7$.''',
    },
    (4, "b"): {
        "steps": [
            r'''Upper: convex $\le d$-gon $\subseteq$ intersection of $\le d$ halfplanes $\Rightarrow\mathrm{VCdim}\le2d+1$.''',
            r'''Lower: construction on $2d+1$ points (ellipse arc).''',
        ],
        "final": r'''$\mathrm{VCdim}=2d+1$.''',
    },
    (4, "c"): {
        "steps": [
            r'''Triangulate simple $d$-gon into $\le d-2$ triangles.''',
            r'''Indicator $h_P=\bigvee h_{\text{triangle}}$; $T\le d-2$ factors VC $7$.''',
            r'''Problem 3(b): $\mathrm{VCdim}(\mathcal{P}_d)=O(d\log d)$.''',
        ],
    },
    (4, "d"): {
        "steps": [
            r'''Lower: points $\pm e_i$ shattered independently per axis ($2n$ points).''',
            r'''Upper: $2n$ parameters $(a_i,b_i)$ $\Rightarrow$ cannot shatter $>2n$.''',
        ],
        "final": r'''$\mathrm{VCdim}(\mathcal{B}_n)=2n$.''',
    },
    (4, "e"): {
        "steps": [
            r'''Given $m$ points $x_1<\cdots<x_m$, choose $\omega$ so signs $\mathrm{sign}(\sin(\omega x_i))$ realize any labeling (IVT in $\omega$).''',
            r'''No uniform bound on $m$ $\Rightarrow$ $\mathrm{VCdim}=\infty$.''',
        ],
    },
    (5, "a"): {
        "steps": [
            r'''Induction on $n$; base $n=1$ (3 collinear points).''',
            r'''Affine dependence of $n+2$ points in $\mathbb{R}^n$ $\Rightarrow$ split weights $+$ / $-$ into hull intersection.''',
        ],
        "final": r'''Radon: $n+2$ points, disjoint partition, intersecting convex hulls.''',
    },
    (5, "b"): {
        "steps": [
            r'''Lower: $n+1$ affine independent points shattered by hyperplanes.''',
            r'''Upper: Radon on any $n+2$ labeled set forbids strict linear separation of two nonempty parts.''',
        ],
        "final": r'''$\mathrm{VCdim}(\mathcal{H}_n)=n+1$.''',
    },
    (5, "c"): {
        "steps": [
            r'''Rotated box $=\bigcap_{j=1}^{2n}$ halfspace; each class VC $n+1$.''',
            r'''$s=O(n^2)$ in Problem 3(b) $\Rightarrow$ $O(n^2\log n)$.''',
        ],
    },
    (6, "a"): {
        "steps": [
            r'''$\Phi(S)=\sup_g(\mathbb{E}g-\sum w_i g(Z_i))$; change one $Z_j$ $\Rightarrow|\Delta\Phi|\le w_j$.''',
            r'''McDiarmid: tail $\sqrt{\frac{\log(1/\delta)}{2}\sum w_i^2}$.''',
            r'''Symmetrization: $\mathbb{E}\Phi\le2\mathfrak{R}_{m,w}(\mathcal{G})$.''',
        ],
    },
    (6, "b"): {
        "steps": [
            r'''Population bound (a) + concentration $\mathfrak{R}_{m,w}\le\hat{\mathfrak{R}}_{S,w}+$ slack.''',
            r'''Union bound $\delta/2+\delta/2$ $\Rightarrow$ factor $3$ on variance term.''',
        ],
        "final": r'''$\mathbb{E}g\le\sum w_i g(Z_i)+2\hat{\mathfrak{R}}_{S,w}+3\sqrt{\frac{\log(2/\delta)}{2}\sum w_i^2}$ w.h.p.''',
    },
    (7, "a"): {
        "steps": [
            r'''Bad $h$: $\hat R_S\le1/m$, $R>\varepsilon$. Ghost $S'$: $\hat R_{S'}$ binomial mean $R$.''',
            r'''Chebyshev: $\mathbb{P}(\hat R_{S'}>\varepsilon/2)$ large when $R>\varepsilon$, $m\varepsilon\ge2$.''',
            r'''Swap expectations $\Rightarrow$ factor $2$ (ghost symmetrization).''',
        ],
    },
    (7, "b"): {
        "steps": [
            r'''$\hat R_S\le1/m$ iff $\le1$ error of $h$ on $T$ lies in $S$.''',
            r'''Split: $0$ errors in $S$ (prob.\ $2^{-\ell}$) or unique error $j$ in $S$ (events $E_j$, disjoint).''',
            r'''$\mathbb{P}(\hat R_S\le1/m)\le 2^{-\ell}+\ell\cdot2^{-\ell}=(\ell+1)2^{-\ell}\le\ell\cdot2^{-(\ell-1)}$ for $\ell\ge1$.''',
        ],
    },
    (7, "c"): {
        "steps": [
            r'''$2m$ pool $T$; split $(S,S')$. Bad $\Rightarrow\ell>m\varepsilon/2$.''',
            r'''(b) per labeling: $\le2m\cdot2^{-m\varepsilon/2}$.''',
            r'''Union $\Pi_{\mathcal{H}}(2m)$ and symmetrization: $\le8m\,\Pi_{\mathcal{H}}(2m)2^{-m\varepsilon/2}$.''',
        ],
    },
    (7, "d"): {
        "steps": [
            r'''Sauer: $\Pi_{\mathcal{H}}(2m)\le(2em/d)^d$.''',
            r'''Set (c) $\le\delta$; solve $\varepsilon=\Theta\bigl(\frac{d\log(em/d)+\log(1/\delta)}{m}\bigr)$.''',
        ],
        "final": r'''$R(h)=O\bigl(\frac{d\log(em/d)+\log(1/\delta)}{m}\bigr)$ for $\hat R_S\le1/m$.''',
    },
    (8, "a"): {
        "steps": [
            r'''$\mathcal{X}_0$, $|\mathcal{X}_0|=2m$; uniform $D$; random $f$ on $\mathcal{X}_0$.''',
            r'''Learner sees $m$ labels; expected error on unseen half $\ge1/4$ under random $f$.''',
            r'''Exist $f$ with $\mathbb{P}_S[\ell_D(A(S))\ge1/8]\ge1/7$.''',
        ],
    },
    (8, "b"): {
        "steps": [
            r'''Embed finite NFL on size-$2m$ subset for each $m$ $\Rightarrow$ $\{0,1\}^{\mathcal{X}}$ not PAC.''',
            r'''Practice: structural assumptions (manifold, margin, low norm) restrict targets; not contradicting worst-case NFL.''',
        ],
        "final": r'''All functions class not PAC-learnable on infinite $\mathcal{X}$; modern ML relies on assumptions NFL removes.''',
    },
}