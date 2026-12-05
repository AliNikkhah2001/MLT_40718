# -*- coding: utf-8 -*-
"""Condensed write-ups for the MLT HW1 handwriting sheet.

Every named inequality / lemma is stated in-line (formula + why it applies),
so the sheet stays self-contained for copying onto paper.

Keys: (problem_number, part_id) -> {steps: [str,...], final?: str, note?: str}
"""

OVERRIDES = {
    (1, "a"): {
        "steps": [
            r'''Sample space: nonempty $\Omega$; outcomes $\omega\in\Omega$.''',
            r'''$\sigma$-algebra $\mathcal{F}\subseteq 2^\Omega$: (i) $\Omega\in\mathcal{F}$; (ii) $A\in\mathcal{F}\Rightarrow A^c\in\mathcal{F}$; (iii) $A_n\in\mathcal{F}\Rightarrow\bigcup_n A_n\in\mathcal{F}$.''',
            r'''Probability $\mathbb{P}:\mathcal{F}\to[0,1]$ with $\mathbb{P}(\Omega)=1$ and countable additivity: if $A_n$ pairwise disjoint then $\mathbb{P}(\bigcup_n A_n)=\sum_n\mathbb{P}(A_n)$. (Finite additivity alone is not enough for later limit arguments.)''',
        ],
    },
    (1, "b"): {
        "steps": [
            r'''Let $B_\infty=\bigcap_k B_k$ and $D_k=B_k\setminus B_{k+1}$ (disjoint shells). Every point of $B_n$ either stays forever ($B_\infty$) or leaves at a unique $k\ge n$, so $B_n=B_\infty\,\dot\cup\,\bigsqcup_{k\ge n}D_k$.''',
            r'''Countable additivity on that disjoint union: $\mathbb{P}(B_n)=\mathbb{P}(B_\infty)+\sum_{k\ge n}\mathbb{P}(D_k)$.''',
            r'''The series $\sum_k\mathbb{P}(D_k)=\mathbb{P}(B_1)-\mathbb{P}(B_\infty)<\infty$, so its tail $\to 0$. Therefore $\mathbb{P}(B_n)\to\mathbb{P}(B_\infty)$ (continuity from above).''',
        ],
    },
    (1, "c"): {
        "steps": [
            r'''Write $\limsup_n A_n=\bigcap_k B_k$ with $B_k=\bigcup_{n\ge k}A_n$ nested decreasing ($B_k\downarrow$).''',
            r'''Disjointify: $D_k=A_k$, $D_n=A_n\setminus\bigcup_{k\le i<n}A_i$ for $n>k$. Then $D_n\subseteq A_n$, $\bigcup_{n\ge k}D_n=B_k$, so by countable additivity and monotonicity $\mathbb{P}(B_k)=\sum_{n\ge k}\mathbb{P}(D_n)\le\sum_{n\ge k}\mathbb{P}(A_n)$ (union bound; no independence used).''',
            r'''If $\sum\mathbb{P}(A_n)<\infty$ then the remainder $\sum_{n\ge k}\mathbb{P}(A_n)\to 0$, hence $\mathbb{P}(B_k)\to 0$. Continuity from above (part b) gives $\mathbb{P}(\limsup A_n)=\lim_k\mathbb{P}(B_k)=0$.''',
        ],
        "final": r'''If $\sum\mathbb{P}(A_n)<\infty$, then $\mathbb{P}(A_n\text{ i.o.})=0$ (Borel--Cantelli I; independence not used).''',
    },
    (1, "d"): {
        "steps": [
            r'''$\xi_i=\mathbf{1}\{X_i\le t\}$ i.i.d.\ Bern$(F(t))$; $\widehat F_n(t)=\frac1n\sum_i\xi_i$.''',
            r'''Linearity: $\mathbb{E}\widehat F_n(t)=F(t)$. Independence of the $\xi_i$ kills covariances, so $\mathrm{Var}(\widehat F_n(t))=F(t)(1-F(t))/n\le 1/(4n)$ (since $p(1-p)\le 1/4$).''',
            r'''Chebyshev (Markov on $(Y-\mathbb{E}Y)^2$): $\mathbb{P}(|Y-\mathbb{E}Y|\ge\varepsilon)\le\mathrm{Var}(Y)/\varepsilon^2$. With $Y=\widehat F_n(t)$ this is $\le 1/(4n\varepsilon^2)\to 0$, i.e.\ $\widehat F_n(t)\xrightarrow{P}F(t)$.''',
        ],
    },
    (1, "e"): {
        "steps": [
            r'''Bounded differences: replacing one $X_i$ flips at most one indicator, so $|\Delta\widehat F_n(t)|\le 1/n$. McDiarmid: if changing coordinate $i$ moves $g$ by at most $c_i$, then $\mathbb{P}(|g-\mathbb{E}g|\ge\varepsilon)\le 2\exp(-2\varepsilon^2/\sum c_i^2)$. Here $\sum c_i^2=1/n$, so $\mathbb{P}(|\widehat F_n(t)-F(t)|\ge\varepsilon)\le 2e^{-2n\varepsilon^2}$.''',
            r'''Let $A_n^{(\varepsilon)}=\{|\widehat F_n(t)-F(t)|\ge\varepsilon\}$. Then $\sum_n\mathbb{P}(A_n^{(\varepsilon)})<\infty$ (geometric). Borel--Cantelli I (part c): $\mathbb{P}(A_n^{(\varepsilon)}\text{ i.o.})=0$.''',
        ],
        "final": r'''For fixed $t,\varepsilon>0$: $\mathbb{P}(|\widehat F_n(t)-F(t)|\ge\varepsilon)\le 2e^{-2n\varepsilon^2}$, hence a.s.\ only finitely many $\varepsilon$-deviations.''',
    },
    (1, "f"): {
        "steps": [
            r'''Real analysis: $a_n\not\to L$ iff $\exists\varepsilon>0$ with $|a_n-L|\ge\varepsilon$ for infinitely many $n$. Restrict to $\varepsilon=1/m$ (countable): $B_t=\{\widehat F_n(t)\not\to F(t)\}=\bigcup_{m\ge 1}\limsup_n A_n^{(1/m)}$.''',
            r'''Each $\limsup_n A_n^{(1/m)}$ is null by the exponential tail + BC I in (e). A countable union of null sets is null, so $\mathbb{P}(B_t)=0$.''',
        ],
        "final": r'''For each fixed $t$, $\widehat F_n(t)\xrightarrow{a.s.}F(t)$.''',
    },
    (1, "g"): {
        "steps": [
            r'''Grid. For $m\ge 2$ and $j=1,\dots,m-1$ set $t_j:=\inf\{t:F(t)\ge j/m\}$, and $t_0=-\infty$, $t_m=+\infty$. Right-continuity $\Rightarrow F(t_j)\ge j/m$; for $t<t_j$, $F(t)<j/m$; also $F(t_j^-)\le j/m$.''',
            r'''Cell mass. For $j=1,\dots,m$: $F(t_j^-)-F(t_{j-1})\le 1/m$, using $F(t_j^-)\le j/m$ and $F(t_{j-1})\ge(j-1)/m$ (endpoints $F(t_0)=0$, $F(t_m^-)=1$).''',
            r'''Sandwich. Let $\Delta=\max_{1\le j<m}\max\{|\widehat F_n(t_j)-F(t_j)|,|\widehat F_n(t_j^-)-F(t_j^-)|\}$ with $\widehat F_n(t_j^-)=\frac1n\sum_i\mathbf{1}\{X_i<t_j\}$. For $t_{j-1}\le t<t_j$, both $\widehat F_n$ and $F$ are monotone, so $|\widehat F_n(t)-F(t)|\le\tfrac1m+\Delta$.''',
            r'''Take $\sup_t$: $\sup_t|\widehat F_n-F|\le\tfrac1m+\Delta$ (deterministic).''',
        ],
        "final": r'''$\displaystyle\sup_t|\widehat F_n-F|\le\frac1m+\max_{1\le j<m}\max\bigl\{|\widehat F_n(t_j)-F(t_j)|,|\widehat F_n(t_j^-)-F(t_j^-)|\bigr\}$.''',
    },
    (1, "h"): {
        "steps": [
            r'''From (g): if $\sup_t|\widehat F_n-F|>1/m+\varepsilon$, then some grid endpoint (value or left limit) is more than $\varepsilon$ off. At most $2(m-1)$ such endpoints.''',
            r'''Each fixed endpoint is an average of i.i.d.\ $[0,1]$ indicators. Bounded differences $c_i=1/n$ as in (e), so McDiarmid/Hoeffding gives $\mathbb{P}(\text{endpoint off by }\ge\varepsilon)\le 2e^{-2n\varepsilon^2}$. Union over $\le 2(m-1)$ endpoints: $\le 4(m-1)e^{-2n\varepsilon^2}$.''',
            r'''Choose $m=n$, $\varepsilon_n=n^{-1/4}$: failure prob $\le 4n\,e^{-2\sqrt n}$. Series $e^x\ge x^6/720$ with $x=2\sqrt n$ shows this is $O(1/n^2)$, summable. Borel--Cantelli I $\Rightarrow$ a.s.\ only finitely many failures, so $\sup_t|\widehat F_n-F|\to 0$.''',
        ],
        "final": r'''$\sup_t|\widehat F_n(t)-F(t)|\xrightarrow{a.s.}0$ (Glivenko--Cantelli).''',
    },
    (2, "a"): {
        "steps": [
            r'''Block means $Y_j=\frac1m\sum_{i\in\text{block }j}X_i$: $\mathbb{E}Y_j=\mu$, $\mathrm{Var}(Y_j)=\sigma^2/m$ (i.i.d.\ finite variance).''',
            r'''Chebyshev: $\mathbb{P}(|Y-\mathbb{E}Y|\ge t)\le\mathrm{Var}(Y)/t^2$. With $t=2\sigma/\sqrt{m}$: $\mathbb{P}(|Y_j-\mu|\ge 2\sigma/\sqrt{m})\le(\sigma^2/m)/(4\sigma^2/m)=1/4$.''',
        ],
    },
    (2, "b"): {
        "steps": [
            r'''$Z_j=\mathbf{1}\{|Y_j-\mu|\ge 2\sigma/\sqrt{m}\}$: $\mathbb{E}Z_j=\mathbb{P}(Z_j=1)\le 1/4$ by (a).''',
            r'''Blocks use disjoint index sets of independent $X_i$, so functions of different blocks are independent: $(Z_1,\dots,Z_k)$ independent.''',
        ],
    },
    (2, "c"): {
        "steps": [
            r'''$\hat\mu=\mathrm{median}(Y_1,\dots,Y_k)=Y_{((k+1)/2)}$ ($k$ odd).''',
            r'''If $\hat\mu\ge\mu+2\sigma/\sqrt{m}$, then every $Y_{(r)}$ for $r\ge(k+1)/2$ is at least that far right, so at least $(k+1)/2$ blocks are bad: $\sum Z_j\ge(k+1)/2$. Same argument on the left.''',
            r'''Hence $|\hat\mu-\mu|\ge 2\sigma/\sqrt{m}\Rightarrow\sum_{j=1}^k Z_j\ge(k+1)/2$.''',
        ],
    },
    (2, "d"): {
        "steps": [
            r'''Hoeffding for independent $[0,1]$-bounded summands: $\mathbb{P}(\sum Z_j-\mathbb{E}\sum Z_j\ge t)\le\exp(-2t^2/k)$. (Applies because the $Z_j$ are independent in $[0,1]$ by (b).)''',
            r'''$\mathbb{E}\sum Z_j\le k/4$ and majority threshold $(k+1)/2$ give gap $t\ge k/4$. Plug in: $\exp(-2(k/4)^2/k)=\exp(-k/8)$. With (c): $\mathbb{P}(|\hat\mu-\mu|\ge 2\sigma/\sqrt{m})\le e^{-k/8}$.''',
        ],
    },
    (2, "e"): {
        "steps": [
            r'''Need $e^{-k/8}\le\delta$ roughly: take smallest odd $k\ge 8\log(2/\delta)$, set $m=\lfloor N/k\rfloor$, discard $<k$ leftovers so blocks are equal size.''',
            r'''Then the MoM failure probability from (d) is $\le\delta$, and the accuracy scale is $2\sigma/\sqrt{m}=O\bigl(\sigma\sqrt{\log(1/\delta)/N}\bigr)$.''',
            r'''Collecting constants as in the handout: w.p.\ $\ge 1-\delta$, $|\hat\mu-\mu|\le 10\sigma\sqrt{\log(2/\delta)/N}$.''',
        ],
    },
    (3, "a"): {
        "steps": [
            r'''Fix coin $j$. $\widehat p_n(j)$ is an average of i.i.d.\ Bern$(1/2)$, so Hoeffding gives $\mathbb{P}(|\widehat p_n(j)-1/2|\ge\varepsilon)\le 2e^{-2n\varepsilon^2}$. Summable in $n$ $\Rightarrow$ Borel--Cantelli I $\Rightarrow\widehat p_n(j)\xrightarrow{a.s.}1/2$. Let $N_j$ be that null failure set.''',
            r'''$\bigcup_{j=1}^\infty N_j$ is null (countable union of null sets). Outside it, every coin converges: simultaneous SLLN.''',
        ],
    },
    (3, "b"): {
        "steps": [
            r'''Fix streak length $n$. One coin is all-heads with probability $2^{-n}$. Independence across coins: $\mathbb{P}(\text{none of first $m$})=\bigl(1-2^{-n}\bigr)^m$.''',
            r'''As $m\to\infty$, $(1-2^{-n})^m\to 0$ (base in $[0,1)$). So $\mathbb{P}(\exists j\text{ all-heads in $n$ rounds})=1$.''',
        ],
    },
    (3, "c"): {
        "steps": [
            r'''On the a.s.\ event of (b), some $j$ has $\widehat p_n(j)=1$, hence $\sup_j|\widehat p_n(j)-1/2|\ge 1/2$.''',
            r'''Always $|\widehat p_n(j)-1/2|\le 1/2$, so the sup equals $1/2$. Intersect over all $n$: a.s.\ this holds for every $n$ (pointwise LLN from (a) does not give uniform control).''',
        ],
        "final": r'''A.s., $\sup_j|\widehat p_n(j)-1/2|=1/2$ for every $n$.''',
    },
    (4, "a"): {
        "steps": [
            r'''$\chi(G-v)\le\chi(G)$: any proper coloring of $G$ remains proper on $G-v$. $\chi(G)\le\chi(G-v)+1$: take an optimal coloring of $G-v$ and give $v$ a brand-new color.''',
            r'''Therefore if two graphs differ only in edges incident to one vertex, their chromatic numbers differ by at most $1$.''',
        ],
    },
    (4, "b"): {
        "steps": [
            r'''Vertex exposure: $Z_i=$ edges from $i$ to $\{1,\dots,i-1\}$. Disjoint edge supports $\Rightarrow$ the $Z_i$ are independent, and $\chi(G)=g(Z_1,\dots,Z_n)$.''',
            r'''Changing $Z_i$ only rewires edges at vertex $i$, so by the Lipschitz property in (a), $|\Delta\chi|\le 1$ (McDiarmid constants $c_i\le 1$).''',
        ],
    },
    (4, "c"): {
        "steps": [
            r'''McDiarmid: $\mathbb{P}(|g-\mathbb{E}g|\ge t)\le 2\exp(-2t^2/\sum_i c_i^2)$. With $c_i\le 1$ we have $\sum c_i^2\le n$, hence $\mathbb{P}(|\chi-\mathbb{E}\chi|\ge t)\le 2e^{-2t^2/n}$.''',
        ],
    },
    (5, "a"): {
        "steps": [
            r'''For interior $i$, the triple $(X_{i-1},X_i,X_{i+1})$ is i.i.d.\ continuous, so all $3!$ orderings are equally likely; exactly $2$ put the largest in the middle $\Rightarrow\mathbb{P}(\text{peak at }i)=1/3$.''',
            r'''$P_n=\sum_{i=2}^{n-1}I_i$ with $\mathbb{E}I_i=1/3$. Linearity of expectation (no independence needed) gives $\mathbb{E}P_n=(n-2)/3$.''',
        ],
    },
    (5, "b"): {
        "steps": [
            r'''Peak at site $j$ depends only on $(X_{j-1},X_j,X_{j+1})$. Coordinate $X_i$ appears in at most the three windows centered at $i-1,i,i+1$, so changing $X_i$ flips at most three indicators: $|\Delta P_n|\le 3$ ($c_i=3$).''',
        ],
    },
    (5, "c"): {
        "steps": [
            r'''McDiarmid with $c_i=3$: $\sum c_i^2=9n$, so $\mathbb{P}(|P_n-\mathbb{E}P_n|\ge t)\le 2\exp(-2t^2/(9n))$.''',
        ],
    },
    (5, "d"): {
        "steps": [
            r'''Choose $t_n=n^{2/3}$. Part (c) gives $\mathbb{P}(|P_n-\mathbb{E}P_n|\ge t_n)\le 2\exp(-2n^{1/3}/9)$, which is summable in $n$.''',
            r'''Borel--Cantelli I $\Rightarrow|P_n-\mathbb{E}P_n|/n\to 0$ a.s. Combined with $\mathbb{E}P_n/n\to 1/3$ from (a): $P_n/n\to 1/3$ a.s.''',
        ],
    },
    (6, "a"): {
        "steps": [
            r'''$X_i=\mathbf{1}\{\text{run $i$ correct}\}$, $\mathbb{E}X_i=\tfrac12+\gamma$, $S_N=\sum_{i=1}^N X_i$. For odd $N$ there is no $S_N=N/2$ tie, so majority fails iff $S_N<N/2$.''',
        ],
    },
    (6, "b"): {
        "steps": [
            r'''$\mathbb{E}S_N=N(\tfrac12+\gamma)$. Error $\Leftrightarrow S_N-\mathbb{E}S_N\le -N\gamma$.''',
            r'''One-sided Hoeffding for independent $[0,1]$ summands: $\mathbb{P}(S_N-\mathbb{E}S_N\le -t)\le\exp(-2t^2/N)$. With $t=N\gamma$: $\mathbb{P}(\text{error})\le e^{-2N\gamma^2}$. (Independence of runs is used for the MGF product.)''',
        ],
    },
    (6, "c"): {
        "steps": [
            r'''Need $e^{-2N\gamma^2}\le\varepsilon$, i.e.\ $N\ge\log(1/\varepsilon)/(2\gamma^2)$. Take the smallest odd integer meeting this bound.''',
        ],
    },
    (6, "d"): {
        "steps": [
            r'''Where independence enters: Hoeffding's proof bounds $\mathbb{E}e^{\lambda(S_N-\mathbb{E}S_N)}$ and factors it as $\prod_i\mathbb{E}e^{\lambda(X_i-\mathbb{E}X_i)}$, which needs mutual independence of the $X_i$.''',
            r'''Same-seed counterexample: $X_1=\cdots=X_N$ gives $S_N\in\{0,N\}$ and $\mathbb{P}(\text{error})=\tfrac12-\gamma$ for every odd $N$ (no amplification).''',
            r'''Pairwise independence only: covariances vanish so $\mathrm{Var}(S_N)\le N/4$. Chebyshev then gives $\mathbb{P}(|S_N-\mathbb{E}S_N|\ge N\gamma)\le(N/4)/(N^2\gamma^2)=1/(4N\gamma^2)$ — only polynomial decay, not the exponential Hoeffding rate.''',
        ],
    },
    (7, "a"): {
        "steps": [
            r'''Fix $S\subseteq[n]$. Cross edges are i.i.d.\ Bern$(p)$, so $\widehat p_n(S)=\frac{1}{|S|(n-|S|)}\sum_{i\in S,j\notin S}A_{ij}$ has $\mathbb{E}\widehat p_n(S)=p$ (unbiased).''',
        ],
    },
    (7, "b"): {
        "steps": [
            r'''Balanced cuts: $|S|\in[n/3,2n/3]$ forces $|S|(n-|S|)\ge 2n^2/9$. Hoeffding on that many $[0,1]$ edge indicators: $\mathbb{P}(|\widehat p_n(S)-p|>\varepsilon)\le 2\exp(-2\cdot(2n^2/9)\varepsilon^2)=2e^{-4n^2\varepsilon^2/9}$.''',
            r'''At most $2^n$ subsets. Union bound: $\mathbb{P}(\exists\text{ balanced }S:|\widehat p_n(S)-p|>\varepsilon)\le 2^{n+1}e^{-4n^2\varepsilon^2/9}$.''',
        ],
    },
    (7, "c"): {
        "steps": [
            r'''Set the union bound from (b) $\le\delta$ and solve for $\varepsilon$: need $4n^2\varepsilon^2/9\ge\log(2^{n+1}/\delta)$, i.e.\ $\varepsilon\ge\frac{3}{2n}\sqrt{\log(2^{n+1}/\delta)}$. Then w.p.\ $\ge 1-\delta$, every balanced cut satisfies $|\widehat p_n(S)-p|\le\varepsilon$.''',
        ],
    },
    (7, "d"): {
        "steps": [
            r'''Couple nested graphs $G_n\subseteq G_{n+1}$ on one probability space so the estimators are jointly defined. Choose $\varepsilon_n=n^{-1/4}$: the (b)-style failure probability is $\le 2^{n+1}\exp(-4n^{3/2}/9)$, summable because $n^{3/2}$ beats $n\log 2$.''',
            r'''Borel--Cantelli I on that coupled space: a.s., for all large $n$, $\sup_{\text{balanced }S}|\widehat p_n(S)-p|\le\varepsilon_n\to 0$.''',
        ],
    },
}
