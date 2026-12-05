# -*- coding: utf-8 -*-
"""Optional condensed write-ups for the handwriting sheet.

Keys: (problem_number, part_id) -> {steps: [str,...], final?: str, note?: str}
If a part is absent, ``_emit_handwrite.py`` uses the walkthrough step bodies + final
(with study-only fields already stripped).
"""

OVERRIDES = {
    # ── longest / most prose-heavy parts ────────────────────────────────────
    (1, "g"): {
        "steps": [
            r'''Grid. For $m\ge 2$ and $j=1,\dots,m-1$ set $t_j:=\inf\{t:F(t)\ge j/m\}$, and $t_0=-\infty$, $t_m=+\infty$. Right-continuity gives $F(t_j)\ge j/m$; for $t<t_j$, $F(t)<j/m$. Also $F(t_j^-)\le j/m$.''',
            r'''Cell mass. For $j=1,\dots,m$: $F(t_j^-)-F(t_{j-1})\le 1/m$ (use $F(t_j^-)\le j/m$ and $F(t_{j-1})\ge(j-1)/m$, with the obvious endpoint conventions $F(t_0)=0$, $F(t_m^-)=1$).''',
            r'''Sandwich. Let $\Delta=\max_{1\le j<m}\max\{|\widehat F_n(t_j)-F(t_j)|,|\widehat F_n(t_j^-)-F(t_j^-)|\}$ with $\widehat F_n(t_j^-)=\frac1n\sum_i\mathbf{1}\{X_i<t_j\}$. For $t_{j-1}\le t<t_j$, monotonicity yields $\widehat F_n(t_{j-1})\le\widehat F_n(t)\le\widehat F_n(t_j^-)$ and $F(t_{j-1})\le F(t)\le F(t_j^-)$, hence $|\widehat F_n(t)-F(t)|\le\tfrac1m+\Delta$.''',
            r'''Uniform bound. Taking $\sup_t$ gives $$\sup_t|\widehat F_n(t)-F(t)|\le\frac1m+\Delta.$$ Deterministic; holds for every sample and every $n$.''',
        ],
        "final": r'''$\displaystyle\sup_t|\widehat F_n-F|\le\frac1m+\max_{1\le j<m}\max\bigl\{|\widehat F_n(t_j)-F(t_j)|,|\widehat F_n(t_j^-)-F(t_j^-)|\bigr\}$.''',
    },
    (1, "a"): {
        "steps": [
            r'''Sample space: nonempty $\Omega$; outcomes $\omega\in\Omega$.''',
            r'''$\sigma$-algebra $\mathcal{F}\subseteq 2^\Omega$: $\Omega\in\mathcal{F}$; $A\in\mathcal{F}\Rightarrow A^c\in\mathcal{F}$; $A_n\in\mathcal{F}\Rightarrow\bigcup_n A_n\in\mathcal{F}$.''',
            r'''Probability $\mathbb{P}:\mathcal{F}\to[0,1]$ with $\mathbb{P}(\Omega)=1$ and countable additivity: pairwise disjoint $A_n\Rightarrow\mathbb{P}(\bigcup_n A_n)=\sum_n\mathbb{P}(A_n)$.''',
        ],
    },
    (1, "b"): {
        "steps": [
            r'''Let $B_\infty=\bigcap_k B_k$ and $D_k=B_k\setminus B_{k+1}$ (disjoint shells). Then $B_n=B_\infty\,\dot\cup\,\bigsqcup_{k\ge n}D_k$.''',
            r'''Countable additivity: $\mathbb{P}(B_n)=\mathbb{P}(B_\infty)+\sum_{k\ge n}\mathbb{P}(D_k)$.''',
            r'''$\sum_k\mathbb{P}(D_k)=\mathbb{P}(B_1)-\mathbb{P}(B_\infty)<\infty$, so the tail $\to 0$. Thus $\mathbb{P}(B_n)\to\mathbb{P}(B_\infty)$.''',
        ],
    },
    (1, "c"): {
        "steps": [
            r'''$\limsup_n A_n=\bigcap_k B_k$ with $B_k=\bigcup_{n\ge k}A_n\downarrow$.''',
            r'''Union bound via disjointification: $\mathbb{P}(B_k)\le\sum_{n\ge k}\mathbb{P}(A_n)$.''',
            r'''If $\sum\mathbb{P}(A_n)<\infty$ then $\sum_{n\ge k}\mathbb{P}(A_n)\to 0$, so $\mathbb{P}(B_k)\to 0$. Continuity from above $\Rightarrow\mathbb{P}(\limsup A_n)=0$.''',
        ],
    },
    (1, "d"): {
        "steps": [
            r'''$\xi_i=\mathbf{1}\{X_i\le t\}$ i.i.d.\ Bern$(F(t))$; $\widehat F_n(t)=\frac1n\sum_i\xi_i$.''',
            r'''$\mathbb{E}\widehat F_n(t)=F(t)$. Independence $\Rightarrow\mathrm{Var}(\widehat F_n(t))=F(t)(1-F(t))/n\le 1/(4n)$.''',
            r'''Chebyshev: $\mathbb{P}(|\widehat F_n(t)-F(t)|\ge\varepsilon)\le\mathrm{Var}/(\varepsilon^2)\to 0$, i.e.\ $\widehat F_n(t)\xrightarrow{P}F(t)$.''',
        ],
    },
    (1, "e"): {
        "steps": [
            r'''Changing one $X_i$ flips at most one indicator, so $|\Delta\widehat F_n(t)|\le 1/n$. McDiarmid: $\mathbb{P}(|\widehat F_n(t)-F(t)|\ge\varepsilon)\le 2e^{-2n\varepsilon^2}$.''',
            r'''With $A_n^{(\varepsilon)}=\{|\widehat F_n(t)-F(t)|\ge\varepsilon\}$, $\sum_n\mathbb{P}(A_n^{(\varepsilon)})<\infty$. Borel--Cantelli I $\Rightarrow\mathbb{P}(A_n^{(\varepsilon)}\text{ i.o.})=0$.''',
        ],
        "final": r'''For fixed $t,\varepsilon>0$: $\mathbb{P}(|\widehat F_n(t)-F(t)|\ge\varepsilon)\le 2e^{-2n\varepsilon^2}$, hence a.s.\ only finitely many $\varepsilon$-deviations.''',
    },
    (1, "f"): {
        "steps": [
            r'''$B_t=\{\widehat F_n(t)\not\to F(t)\}=\bigcup_{m\ge 1}\limsup_n A_n^{(1/m)}$ (failure $\Leftrightarrow$ some rational tolerance $\varepsilon=1/m$ hit i.o.).''',
            r'''Each $\limsup_n A_n^{(1/m)}$ is null by (e). Countable union of null sets is null, so $\mathbb{P}(B_t)=0$.''',
        ],
        "final": r'''For each fixed $t$, $\widehat F_n(t)\xrightarrow{a.s.}F(t)$.''',
    },
    (1, "h"): {
        "steps": [
            r'''By (g): $\{\sup_t|\widehat F_n-F|>1/m+\varepsilon\}$ is contained in ``some grid endpoint (value or left limit) is $>\varepsilon$ off''. $\le 2(m-1)$ endpoints.''',
            r'''Each endpoint: Hoeffding/McDiarmid $\le 2e^{-2n\varepsilon^2}$. Union bound $\le 4(m-1)e^{-2n\varepsilon^2}$.''',
            r'''Take $m=n$, $\varepsilon_n=n^{-1/4}$: $\mathbb{P}(\sup|\widehat F_n-F|>1/n+n^{-1/4})\le 4n\,e^{-2\sqrt n}$. Using $e^{x}\ge x^6/720$ shows this is $O(1/n^2)$, summable. BC I $\Rightarrow\sup_t|\widehat F_n-F|\to 0$ a.s.''',
        ],
        "final": r'''Glivenko--Cantelli: $\sup_t|\widehat F_n(t)-F(t)|\xrightarrow{a.s.}0$.''',
    },
    (2, "a"): {
        "steps": [
            r'''Block means $Y_j=\frac1m\sum_{i\in\text{block }j}X_i$ have $\mathbb{E}Y_j=\mu$ and $\mathrm{Var}(Y_j)=\sigma^2/m$.''',
            r'''Chebyshev: $\mathbb{P}(|Y_j-\mu|\ge 2\sigma/\sqrt{m})\le(\sigma^2/m)/(4\sigma^2/m)=1/4$.''',
        ],
    },
    (2, "b"): {
        "steps": [
            r'''$Z_j=\mathbf{1}\{|Y_j-\mu|\ge 2\sigma/\sqrt{m}\}$ satisfies $\mathbb{E}Z_j\le 1/4$ by (a).''',
            r'''Blocks use disjoint $X_i$'s $\Rightarrow$ $(Z_1,\dots,Z_k)$ independent.''',
        ],
    },
    (2, "c"): {
        "steps": [
            r'''$\hat\mu=\mathrm{median}(Y_1,\dots,Y_k)=Y_{((k+1)/2)}$ ($k$ odd).''',
            r'''If $\hat\mu\ge\mu+2\sigma/\sqrt{m}$, then at least $(k+1)/2$ of the $Y_j$ are $\ge\mu+2\sigma/\sqrt{m}$, so $\sum Z_j\ge(k+1)/2$. Same on the left.''',
            r'''Thus $|\hat\mu-\mu|\ge 2\sigma/\sqrt{m}\Rightarrow\sum_{j=1}^k Z_j\ge(k+1)/2$.''',
        ],
    },
    (2, "d"): {
        "steps": [
            r'''Hoeffding on independent $[0,1]$ bits: $\mathbb{P}(\sum Z_j-\mathbb{E}\sum Z_j\ge t)\le e^{-2t^2/k}$.''',
            r'''$\mathbb{E}\sum Z_j\le k/4$ and majority threshold $(k+1)/2$ give gap $t\ge k/4$, hence $\mathbb{P}(\sum Z_j\ge(k+1)/2)\le e^{-k/8}$. By (c) the same bounds $\mathbb{P}(|\hat\mu-\mu|\ge 2\sigma/\sqrt{m})$.''',
        ],
    },
    (2, "e"): {
        "steps": [
            r'''Choose smallest odd $k\ge 8\log(2/\delta)$, set $m=\lfloor N/k\rfloor$, discard $<k$ leftovers.''',
            r'''Then $e^{-k/8}\le\delta/2$ (absorbing constants as in the handout) and $2\sigma/\sqrt{m}=O\bigl(\sigma\sqrt{\log(1/\delta)/N}\bigr)$.''',
            r'''Combining: with probability $\ge 1-\delta$, $|\hat\mu-\mu|\le 10\sigma\sqrt{\log(2/\delta)/N}$.''',
        ],
    },
    (3, "a"): {
        "steps": [
            r'''For each fixed $j$: Hoeffding + BC I $\Rightarrow\widehat p_n(j)\xrightarrow{a.s.}1/2$. Let $N_j$ be the null failure set.''',
            r'''$\bigcup_{j=1}^\infty N_j$ is null (countable union). Outside it, every coin converges simultaneously.''',
        ],
    },
    (3, "b"): {
        "steps": [
            r'''Fix $n$. $\mathbb{P}(\text{coin $j$ is all-heads in $n$ tosses})=2^{-n}$.''',
            r'''$\mathbb{P}(\text{none of first $m$ coins})=\bigl(1-2^{-n}\bigr)^m\to 0$ as $m\to\infty$. Hence a.s.\ some coin is all-heads in those $n$ rounds.''',
        ],
    },
    (3, "c"): {
        "steps": [
            r'''On the a.s.\ event of (b), some $j$ has $\widehat p_n(j)=1$, so $\sup_j|\widehat p_n(j)-1/2|\ge 1/2$.''',
            r'''Always $\sup_j|\widehat p_n(j)-1/2|\le 1/2$, hence equality. Intersect over $n$: a.s.\ for every $n$, the sup equals $1/2$.''',
        ],
        "final": r'''A.s., $\sup_j|\widehat p_n(j)-1/2|=1/2$ for every $n$ (no uniform LLN).''',
    },
    (4, "a"): {
        "steps": [
            r'''$\chi(G-v)\le\chi(G)$: restrict a proper coloring. $\chi(G)\le\chi(G-v)+1$: color $G-v$ optimally and give $v$ a new color.''',
            r'''If two graphs differ only in edges at one vertex $v$, their chromatic numbers differ by at most $1$.''',
        ],
    },
    (4, "b"): {
        "steps": [
            r'''Vertex exposure: $Z_i=$ edges from $i$ to $\{1,\dots,i-1\}$. The $Z_i$ are independent; $\chi(G)=g(Z_1,\dots,Z_n)$.''',
            r'''Changing $Z_i$ only rewires edges at $i$, so by (a) $|\Delta\chi|\le 1$ ($c_i\le 1$).''',
        ],
    },
    (4, "c"): {
        "steps": [
            r'''McDiarmid: $\mathbb{P}(|\chi-\mathbb{E}\chi|\ge t)\le 2\exp(-2t^2/\sum c_i^2)\le 2e^{-2t^2/n}$.''',
        ],
    },
    (5, "a"): {
        "steps": [
            r'''For interior $i$, $(X_{i-1},X_i,X_{i+1})$ has $3!$ equally likely orderings; $2$ of them are peaks $\Rightarrow\mathbb{P}(\text{peak})=1/3$.''',
            r'''$P_n=\sum_{i=2}^{n-1}I_i$ with $\mathbb{E}I_i=1/3$, so $\mathbb{E}P_n=(n-2)/3$ (linearity; dependence OK).''',
        ],
    },
    (5, "b"): {
        "steps": [
            r'''$X_i$ appears in at most three peak windows ($i-1,i,i+1$), so changing $X_i$ changes $P_n$ by at most $3$ ($c_i=3$).''',
        ],
    },
    (5, "c"): {
        "steps": [
            r'''McDiarmid: $\mathbb{P}(|P_n-\mathbb{E}P_n|\ge t)\le 2\exp(-2t^2/\sum c_i^2)\le 2e^{-2t^2/(9n)}$.''',
        ],
    },
    (5, "d"): {
        "steps": [
            r'''Take $t_n=n^{2/3}$. Then $\sum_n\mathbb{P}(|P_n-\mathbb{E}P_n|\ge t_n)<\infty$ by (c).''',
            r'''BC I $\Rightarrow|P_n-\mathbb{E}P_n|/n\to 0$ a.s. With $\mathbb{E}P_n/n\to 1/3$, get $P_n/n\to 1/3$ a.s.''',
        ],
    },
    (6, "a"): {
        "steps": [
            r'''$X_i=\mathbf{1}\{\text{run $i$ correct}\}$, $\mathbb{E}X_i=\tfrac12+\gamma$, $S_N=\sum_{i=1}^N X_i$. Majority fails iff $S_N<N/2$ (odd $N$: no ties).''',
        ],
    },
    (6, "b"): {
        "steps": [
            r'''$\mathbb{E}S_N=N(\tfrac12+\gamma)$. Error $\Leftrightarrow S_N-\mathbb{E}S_n\le -N\gamma$. One-sided Hoeffding: $\mathbb{P}(\text{error})\le e^{-2N\gamma^2}$.''',
        ],
    },
    (6, "c"): {
        "steps": [
            r'''Need $e^{-2N\gamma^2}\le\varepsilon$, i.e.\ $N\ge\log(1/\varepsilon)/(2\gamma^2)$. Take the smallest odd integer meeting this.''',
        ],
    },
    (6, "d"): {
        "steps": [
            r'''Hoeffding's MGF proof uses $\mathbb{E}e^{\lambda(S_N-\mathbb{E}S_N)}=\prod_i\mathbb{E}e^{\lambda(X_i-\mathbb{E}X_i)}$, needing mutual independence.''',
            r'''Same-seed counterexample: $X_1=\cdots=X_N$ gives $\mathbb{P}(\text{error})=\tfrac12-\gamma$ for every odd $N$ (no amplification).''',
            r'''Pairwise independence: $\mathrm{Var}(S_N)\le N/4$, Chebyshev $\Rightarrow\mathbb{P}(\text{error})\le 1/(4N\gamma^2)$ (only polynomial decay).''',
        ],
    },
    (7, "a"): {
        "steps": [
            r'''For fixed $S\subseteq[n]$, cross edges are i.i.d.\ Bern$(p)$; $\widehat p_n(S)=\frac{1}{|S|(n-|S|)}\sum_{i\in S,j\notin S}A_{ij}$ is unbiased for $p$.''',
        ],
    },
    (7, "b"): {
        "steps": [
            r'''Balanced cuts: $|S|\in[n/3,2n/3]$ so $|S|(n-|S|)\ge 2n^2/9$. Hoeffding + $|\mathcal{S}_n|\le 2^n$ union bound: $$\mathbb{P}\bigl(\exists\text{ balanced }S:|\widehat p_n(S)-p|>\varepsilon\bigr)\le 2^{n+1}e^{-4n^2\varepsilon^2/9}.$$''',
        ],
    },
    (7, "c"): {
        "steps": [
            r'''Set the union bound $\le\delta$ and solve: $\varepsilon\ge\frac{3}{2n}\sqrt{\log(2^{n+1}/\delta)}$. Then w.p.\ $\ge 1-\delta$, all balanced cuts satisfy $|\widehat p_n(S)-p|\le\varepsilon$.''',
        ],
    },
    (7, "d"): {
        "steps": [
            r'''Couple nested graphs $G_n\subseteq G_{n+1}$. Choose $\varepsilon_n=n^{-1/4}$: failure probabilities sum (combinatorial $2^n$ loses to $e^{-\Omega(n^{3/2})})$.''',
            r'''BC I on the coupled space: a.s., for all large $n$, $\sup_{\text{balanced }S}|\widehat p_n(S)-p|\le\varepsilon_n\to 0$.''',
        ],
    },
}
