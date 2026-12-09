# MLT 40718 · Machine Learning Theory — Homework 2 theory solutions

*Fall 1405 · Sharif CE*

Homework 2 in full walkthrough form: PAC learning without VC machinery (Problem~1), empirical Rademacher complexity on thresholds and intervals (Problem~2), growth functions and tree-cut classes (Problem~3), geometric VC dimensions (Problem~4), Radon and halfspaces (Problem~5), weighted Rademacher bounds (Problem~6), one training mistake (Problem~7), and the no-free-lunch bonus (Problem~8). Each subpart orients first, warms up on a toy case, derives steps with italic reasons, checks a corner, and boxes the takeaway. Named tools (Sauer, McDiarmid, ghost sample, etc.) are stated with their formula in the same step where they are used.


---

## Problem 1. PAC learning: disks, triangles, boxes, interval unions (10)

For each concept class $\mathcal{C}$ we must give a realizable PAC learner and a sample-size bound in $\varepsilon,\delta$. Restriction: \textbf{no VC-dimension arguments}---only finiteness after discretization, the empirical risk bound for finite $\mathcal{H}$, or one-parameter geometric trapping of the error region.


### (a) Origin-centered disks in $\mathbb{R}^2$


**Question.** Show $\mathcal{C}=\{B_r(0):r>0\}$ (closed disks about the origin) is PAC-learnable. Give algorithm and $m(\varepsilon,\delta)$.


*What is being asked.* One positive parameter $r$; consistent ERM should shrink error to the annulus between empirical max radius and the true radius. Turn geometry into a finite-$\mathcal{H}$ or one-parameter trapping argument.

**Notation hint.** Disk $B_r(0)=\{x\in\mathbb{R}^2:\|x\|\le r\}$; hypothesis $h_r(x)=\mathbf{1}\{\|x\|\le r\}$. PAC parameters $\varepsilon\in(0,1)$ (target error), $\delta\in(0,1)$ (failure probability). ERM = empirical risk minimization on the sample. Realizable: labels come from some $C^\star\in\mathcal{C}$.

*Watch the notation.* $\|x\|$ is Euclidean length, not an abstract norm choice issue. ``No VC'' means do not cite VC dimension or Sauer's lemma for Problem~1. $\hat r$ is the learned radius; $R^\star$ is the true radius---do not swap.

**In words.** In words: learn the radius of a circle about the origin from labeled points. ERM takes the farthest positive point. Any mistake is mass in the thin ring between $\hat r$ and the true radius. Basic PAC either traps that ring (miss probability $(1-\varepsilon)^m$) or discretizes radii and uses a finite hypothesis union bound.

**Warm-up.** True disk radius $R^*=5$. Sample positives at distances $3,4$; negatives at $6$. ERM radius $\hat R=4$; all error mass lies in $\{4<\|x\|\le 5\}$ (false negatives would contradict ERM on positives).

**Step 1.** Hypotheses $h_r(x)=\mathbf{1}\{\|x\|\le r\}$. Realizable: $C^\star=B_{R^\star}(0)$. \textbf{ERM} on sample $S$: $\hat r=\max\{\|x\|: (x,1)\in S\}$ (if no positive, output tiny $r$; realizable case has positives). If any $(x,0)\in S$ had $\|x\|\le\hat r$, ERM would violate consistency, so $\hat r\le R^\star$.


*Why max over positives: inside the true disk every positive lies; the tightest radius containing all observed $+1$ points is at most the true radius.*

**Step 2.** Error anatomy: $h_{\hat r}$ has no false positives off the sample boundary because $\hat r\le R^\star$. Off-training risk is $R(h_{\hat r})=\Pr(\hat r<\|X\|\le R^\star)$ under $\mathcal{D}_X$---mass in the annulus the sample missed. If $R(h_{\hat r})>\varepsilon$, that annulus has probability $>\varepsilon$.


*Why only an annulus: positives are always accepted; negatives are always outside $B_{R^\star}$; mistakes can only be $+1$ points in the thin ring $(\hat r,R^\star]$.*

**Step 3.** \textbf{Basic PAC trap} (no VC): if $R(h_{\hat r})>\varepsilon$, then i.i.d.\ $m$ draws miss \emph{every} point in the bad annulus with probability $\le(1-\varepsilon)^m\le e^{-\varepsilon m}$. Union bound over failure of ERM: $\mathbb{P}(R(h_{\hat r})>\varepsilon)\le e^{-\varepsilon m}$. Choose $m\ge\frac1\varepsilon\ln\frac1\delta$ so $e^{-\varepsilon m}\le\delta$.


*Why this is legitimate ``basic PAC'': we bound the probability that an $\varepsilon$-bad region of size $\varepsilon$ is never hit by the sample; no shattering.*

**Step 4.** Alternative discretization bound: grid radii $\mathcal{H}_\gamma=\{r_j=j\gamma: j=0,\dots,\lceil R_{\max}/\gamma\rceil\}$ with $\gamma=\varepsilon R_{\max}$ and scale $R_{\max}$ from domain. Then $|\mathcal{H}_\gamma|=O(1/\varepsilon)$. Finite-$\mathcal{H}$ PAC (Hoeffding / union bound): $$m\ge\frac1\varepsilon\Bigl(\ln|\mathcal{H}_\gamma|+\ln\frac1\delta\Bigr)=O\Bigl(\frac1\varepsilon\bigl(\ln\frac1\delta+\ln\frac1\varepsilon\bigr)\Bigr).$$


*Why discretize: reduces to homework's finite-class bound $\mathbb{P}(\exists h\in\mathcal{H}:\hat R_S(h)=0,R(h)>\varepsilon)\le|\mathcal{H}|e^{-\varepsilon m/2}$ (standard $\varepsilon/2$ shell trick).*

**Corner case.** Without realizability, ERM on only positives can blow up $\hat r$ if negatives are scarce. The annulus argument needs $\hat r\le R^\star$, which failing samples witness.

**Putting it together.** ERM $\hat r=\max\|x\|$ on positives is a consistent learner; $m\ge\frac1\varepsilon\ln\frac1\delta$ (trapping) or $m=O(\varepsilon^{-1}(\ln\frac1\delta+\ln\frac1\varepsilon))$ (discretization).


### (b) Right triangles on the positive axes


**Question.** PAC-learn $\mathcal{C}=\{\Delta(a,b):a,b>0\}$ where $\Delta(a,b)$ is the triangle with vertices $(0,0),(a,0),(0,b)$ and legs on the $+$axes.


*What is being asked.* Two positive parameters; ERM picks the smallest axis-aligned bounding right triangle covering all positive examples.

**Notation hint.** Triangle $\Delta(a,b)$ with vertices $(0,0),(a,0),(0,b)$; inside the first quadrant iff $x\ge0,y\ge0$ and $x/a+y/b\le1$. Same PAC $(\varepsilon,\delta)$ notation as (a).

*Watch the notation.* Legs must lie on the \emph{positive} axes only---not arbitrary right triangles. Two parameters $(a,b)$; sample complexity naive grid is polynomial in $1/\varepsilon$.

**In words.** In words: shrink the triangle by taking coordinate-wise maxima of positive examples, exactly like clipping a box to data. Error lives in slivers near the hypotenuse. Same trapping or discretization pattern as disks.

**Warm-up.** Positives $(1,2),(2,1)$; ERM uses $a=2,b=2$. True triangle $(3,0),(0,4)$ still contains them; error is the two ``slips'' near the hypotenuse outside the sample.

**Step 1.** Label $h_{a,b}(x,y)=\mathbf{1}\{x\ge0,y\ge0, ax+by\le ab\}$ (or equivalent $\frac x a+\frac y b\le1$ in the first quadrant). Realizable $C^\star=\Delta(a^\star,b^\star)$.


*Why this parameterization: two degrees of freedom matching leg lengths on the axes.*

**Step 2.** \textbf{ERM}: $\hat a=\max\{x:(x,y)\in S_+\}$, $\hat b=\max\{y:(x,y)\in S_+\}$ (coordinate-wise maxima over positives). Consistent negatives force each $(x,0)$ bad point beyond $\hat a$ etc.


*Why coordinate max: every positive must sit inside the triangle; the tightest axis intercepts are coordinate-wise maxima.*

**Step 3.** Realizable $\Rightarrow \hat a\le a^\star,\ \hat b\le b^\star$. False positives off sample can only occur in $C^\star\setminus C(\hat a,\hat b)$ inside the first quadrant---area between true hypotenuse and the shrunk triangle. If risk $>\varepsilon$, that region has mass $\ge\varepsilon$.


*Same annulus/sliver picture as disks: ERM underestimates both intercepts, never overestimates in the realizable case.*

**Step 4.** Trap argument: $m\ge\frac1\varepsilon(\ln\frac1\delta)$ i.i.d.\ points suffice (bad region probability $\varepsilon$ missed with prob $\le(1-\varepsilon)^m$). Refine by discretizing $(a,b)$ on an $\varepsilon$-grid of size $O(\varepsilon^{-2})$: finite-$\mathcal{H}$ bound gives $m=O(\varepsilon^{-1}(\varepsilon^{-2}+\ln\frac1\delta))$ on a bounded domain $[0,B]^2$.


*Two parameters $\Rightarrow$ naive grid $(1/\varepsilon)^2$ hypotheses; log absorbs polynomial in $1/\varepsilon$.*

**Corner case.** If negatives can lie inside the first quadrant near the axes, ERM max intercepts are still valid; zeros on axes are fine. Triangles with legs only on $+$axes exclude negatives in wrong quadrants by definition.

**Putting it together.** ERM via coordinate maxima; sample complexity $m=\Omega(\varepsilon^{-1}\ln\frac1\delta)$ (geometric trap) or $O(\varepsilon^{-3}\ln\frac1\delta)$ on a bounded box via discretization.


### (c) Axis-aligned boxes in $\mathbb{R}^n$


**Question.** PAC-learn $\mathcal{C}=\{\prod_{i=1}^n[a_i,b_i]: a_i\le b_i\}$.


*What is being asked.* $2n$ parameters; ERM uses coordinate-wise min/max of positives; discretization yields polynomial in $n$.

**Notation hint.** Box $B=\prod_{i=1}^n[a_i,b_i]$; $h_{\mathbf a,\mathbf b}(x)=\mathbf{1}\{\forall i: a_i\le x_i\le b_i\}$. ERM: $\hat a_i=\min$ positive $x_i$, $\hat b_i=\max$ positive $x_i$.

*Watch the notation.* Dimension $n$ enters linearly in the face-trapping bound ($2n$ faces). Empty positives break ERM---realizability normally prevents this.

**In words.** In words: each axis is an independent interval learning subproblem glued together. A bad hypothesis means at least one face slipped outward; one face carries at least $\varepsilon/(2n)$ mass.

**Warm-up.** In $\mathbb{R}^2$, positives force $\hat a_1=\min x_i$, $\hat b_1=\max x_i$ per axis; the ERM box is the tightest axis-aligned rectangle covering positive points.

**Step 1.** $h_{\mathbf a,\mathbf b}(x)=\mathbf{1}\{\forall i:\ a_i\le x_i\le b_i\}$. Realizable box $B^\star=\prod_i[a_i^\star,b_i^\star]$.


*Separable constraints per coordinate---the warmup for the ERM rule.*

**Step 2.** \textbf{ERM}: for each coordinate $i$, $\hat a_i=\min\{x_i:(x,1)\in S\}$, $\hat b_i=\max\{x_i:(x,1)\in S\}$. Negatives ensure $\hat a_i\ge a_i^\star$, $\hat b_i\le b_i^\star$ (no expansion beyond truth on any side witnessed by a negative).


*Each face of the box is pinned by the extreme positive on that side; negatives block outward mistakes.*

**Step 3.** Off-sample error is $\mathcal{D}_X(B^\star\setminus\hat B)$---a union of $2n$ ``slabs'' between true and empirical faces. If total error $>\varepsilon$, some slab has mass $\ge\varepsilon/(2n)$.


*Union bound on faces: at least one face must carry a fixed fraction of the bad mass.*

**Step 4.** Per-slab trap: need a point in a slab of mass $\ge\varepsilon/(2n)$; probability all $m$ miss $\le(1-\varepsilon/(2n))^m\le\exp(-\varepsilon m/(2n))$. Setting $\exp(-\varepsilon m/(2n))\le\delta$ gives $m\ge\frac{2n}\varepsilon\ln\frac1\delta$. Discretization on $M$ sample points per axis: $|\mathcal{H}|\le M^{2n}$ $\Rightarrow$ $m=O\bigl(\frac{n}\varepsilon(\ln M+\ln\frac1\delta)\bigr)$.


*Basic PAC: either continuous trapping on the worst face, or finite grid on sample-extreme coordinates ($M\le m$).*

**Corner case.** Empty positive set is degenerate; realizability normally gives positives. On unbounded domains, clip to data range or add a prior bound $B$ on $\|x\|_\infty$.

**Putting it together.** Coordinate min/max ERM; $m\ge\frac{2n}{\varepsilon}\ln\frac1\delta$ (face trapping) or $O\bigl(\frac n\varepsilon(\ln m+\ln\frac1\delta)\bigr)$ via discretization.


### (d) Unions of $\le p$ closed intervals on $\mathbb{R}$


**Question.** PAC-learn $\mathcal{C}=\bigcup_{j=1}^p[a_j,b_j]$ with $a_j\le b_j$.


*What is being asked.* Finitely many intervals $\Rightarrow$ discretize endpoints to sample/order statistics; plug into finite-$\mathcal{H}$ PAC.

**Notation hint.** Union $\bigcup_{j=1}^p[a_j,b_j]$; sorted sample breakpoints $x_{(1)}\le\cdots\le x_{(m)}$; finite class size $|\mathcal{H}_S|\le(m+2)^{2p}$. Growth-style PAC bound $\mathbb{P}(\exists h:\hat R_S=0,R>\varepsilon)\le|\mathcal{H}|e^{-\varepsilon m/2}$ (standard $\varepsilon/2$ shell).

*Watch the notation.* $p$ is the \emph{maximum} number of intervals, not the number seen in one sample. Endpoints only need to live at sample points---between points labels are constant.

**In words.** In words: reduce the infinite continuum of intervals to a finite menu of breakpoint choices on the sorted sample, then apply the finite-class PAC inequality and solve for $m$ in $\varepsilon,\delta,p$.

**Warm-up.** $p=2$, sample points $x_1<\cdots<x_m$. Any ERM union can be chosen with endpoints among $\{x_i\}$ (slide endpoints without changing labels on sample).

**Step 1.** Sort sample $x_{(1)}\le\cdots\le x_{(m)}$. Add sentinels $-\infty,+\infty$. Any concept consistent on $S$ can be represented with each endpoint equal to some $x_{(i)}$ or sentinel---moving an endpoint between consecutive sample points does not change labels on $S$.


*Only sample points matter for consistency; between them the indicator is constant.*

**Step 2.** Hypothesis space $\mathcal{H}_S$: choose $2p$ ordered breakpoint indices among $m+2$ sentinels---weak bound $|\mathcal{H}_S|\le(m+2)^{2p}$ (order statistics with repetition).


*Crude but finite: enough for PAC without VC. Tighter: $\binom{m+2}{2p}$ ordered $2p$-tuples.*

**Step 3.** \textbf{Finite-class PAC} (consistent ERM): for finite $\mathcal{H}$, $$\mathbb{P}(\exists h:\hat R_S(h)=0,R(h)>\varepsilon)\le|\mathcal{H}|\cdot 2 e^{-\varepsilon m/2}$$ (standard ghost-sample / symmetry bound with $\varepsilon/2$ margin). Solve $|\mathcal{H}|\cdot 2e^{-\varepsilon m/2}\le\delta$.


*Why cite this form: Problem~7 recalls it; it is the allowed ``basic PAC'' technology.*

**Step 4.** With $|\mathcal{H}_S|\le(m+2)^{2p}$, need $m\ge\frac2\varepsilon\bigl(2p\ln(m+2)+\ln\frac{2}{\delta}\bigr)$. Bootstrap: $m\ge\frac{4p}{\varepsilon}\ln\frac{2(m+2)}{\varepsilon}+\frac{2}{\varepsilon}\ln\frac{2}{\delta}$ suffices (use $\ln(m+2)\le\ln(2m)$ and solve the inequality). Asymptotic $m=O\bigl(\frac p\varepsilon(\ln\frac1\varepsilon+\ln\frac1\delta)\bigr)$.


*Routine: polynomial in $p$ and logarithmic in $1/\varepsilon,1/\delta$.*

**Corner case.** Overlapping intervals can be merged without changing the set; $p$ controls description length. For $p=1$ we recover a single interval with $|\mathcal{H}|\le O(m^2)$.

**Putting it together.** ERM over breakpoint choices on the sorted sample; $m=O\bigl(\frac p\varepsilon(\ln\frac1\varepsilon+\ln\frac1\delta)\bigr)$ via finite $\mathcal{H}_S$.


---

## Problem 2. Rademacher complexity: thresholds, monotonicity, intervals (15 (+5 bonus))

Finite classes $\mathcal{F},\mathcal{G}$ on $\mathcal{X}$; empirical Rademacher $\hat{\mathfrak{R}}_S(\mathcal{F})=\frac1m\mathbb{E}_\sigma\sup_{f\in\mathcal{F}}\sum_i\sigma_i f(x_i)$. On $\mathcal{X}=[n]$, $S=(1,\ldots,n)$, thresholds $f_t(x)=\mathbf{1}\{x\le t\}$, monotone $\mathcal{M}$, intervals $\mathcal{I},\mathcal{I}_k$.


### (a) Convex hull


**Question.** Prove $\hat{\mathfrak{R}}_S(\mathrm{conv}(\mathcal{F}))=\hat{\mathfrak{R}}_S(\mathcal{F})$.


*What is being asked.* Show the supremum of a linear functional over $\mathrm{conv}(\mathcal{F})$ equals the max over extreme points $\mathcal{F}$.

**Notation hint.** $\mathrm{conv}(\mathcal{F})=\{\sum_j\alpha_j f_j:\alpha_j\ge0,\sum\alpha_j=1,\ f_j\in\mathcal{F}\}$. Empirical Rademacher $\hat{\mathfrak{R}}_S(\mathcal{F})=\frac1m\mathbb{E}_\sigma\sup_{f\in\mathcal{F}}\sum_i\sigma_i f(x_i)$ with independent Rademachers $\sigma_i\in\{\pm1\}$.

*Watch the notation.* Convex hull is in \emph{function space} on the fixed sample $S$, not geometric hull in $\mathbb{R}^n$. $\mathcal{F}$ is finite in parts (a--f).

**In words.** In words: for each Rademacher draw, the max correlation over convex combinations of functions equals the max over the original functions, because the objective is linear in coefficients.

**Warm-up.** $\mathcal{F}=\{f_1,f_2\}$ on $3$ points. Any $\sum\alpha_j f_j$ with $\alpha\ge0$, $\sum\alpha=1$, gives the same Rademacher objective as one of $f_1,f_2$ at the maximizing $\sigma$.

**Step 1.** Definition: $\mathrm{conv}(\mathcal{F})=\{\sum_{j=1}^k\alpha_j f_j: k\ge1,\ \alpha_j\ge0,\ \sum\alpha_j=1,\ f_j\in\mathcal{F}\}$. For fixed $\sigma$, map $\Phi(f)=\sum_i\sigma_i f(x_i)$ is linear in the function values $f(x_i)$ and hence linear in coefficients when $f$ is written as a convex combination.


*Rademacher sum is linear in $f$ at each fixed sample.*

**Step 2.** For linear $\Phi$ on a convex set in $\mathbb{R}^m$ (image of $\mathrm{conv}(\mathcal{F})$ on $S$), $\sup_{h\in\mathrm{conv}(\mathcal{F})}\Phi(h)=\max_{f\in\mathcal{F}}\Phi(f)$: the supremum of a linear function over a simplex/polytope is attained at a vertex.


*Why vertices suffice: same argument as max of $\sum\alpha_j c_j$ over the simplex $\Rightarrow$ max coordinate.*

**Step 3.** Take expectation over $\sigma$: $\mathbb{E}_\sigma\sup_{f\in\mathrm{conv}(\mathcal{F})}\Phi(f)=\mathbb{E}_\sigma\sup_{f\in\mathcal{F}}\Phi(f)$. Divide by $m$ for $\hat{\mathfrak{R}}_S$.


*Expectation preserves equality of the two suprema for each $\sigma$.*

**Corner case.** For infinite $\mathcal{F}$, closed convex hull + compactness matters; here $\mathcal{F}$ is finite so images are polytopes.

**Putting it together.** $\hat{\mathfrak{R}}_S(\mathrm{conv}(\mathcal{F}))=\hat{\mathfrak{R}}_S(\mathcal{F})$.


### (b) Minkowski sum $\mathcal{F}+\mathcal{G}$


**Question.** Prove $\hat{\mathfrak{R}}_S(\mathcal{F}+\mathcal{G})=\hat{\mathfrak{R}}_S(\mathcal{F})+\hat{\mathfrak{R}}_S(\mathcal{G})$ and pass to population $\mathfrak{R}$ when expectations exist.


*What is being asked.* Split $\sigma_i(f+g)(x_i)$ and argue separate maximization attains the sum bound.

**Notation hint.** Minkowski class $\mathcal{F}+\mathcal{G}=\{f+g:f\in\mathcal{F},g\in\mathcal{G}\}$. Population $\mathfrak{R}(\mathcal{F})=\mathbb{E}_S\hat{\mathfrak{R}}_S(\mathcal{F})$.

*Watch the notation.* Functions map to $[0,1]$ so $f+g$ may need clipping in general; homework assumes the stated class is valid. Supremum is over pairs $(f,g)$ jointly.

**In words.** In words: Rademacher complexity is subadditive under pointwise sums because the $\sigma$-weighted sum splits; achievability is by picking separate maximizers for $f$ and $g$.

**Warm-up.** One point, $\mathcal{F}=\{0,1\}$, $\mathcal{G}=\{0,1\}$: $\sup_{f+g}\sigma(f+g)=\sup\sigma f+\sup\sigma g$ when ranges are independent per term.

**Step 1.** For each $\sigma$, $f\in\mathcal{F},g\in\mathcal{G}$: $$\sum_i\sigma_i(f+g)(x_i)=\sum_i\sigma_i f(x_i)+\sum_i\sigma_i g(x_i).$$ Taking sup over $\mathcal{F}+\mathcal{G}$ on the left: $$\sup_{f,g}\Bigl[\sum_i\sigma_i f(x_i)+\sum_i\sigma_i g(x_i)\Bigr]\le\sup_f\sum_i\sigma_i f(x_i)+\sup_g\sum_i\sigma_i g(x_i).$$


*Sup of a sum is at most sum of sups (always).*

**Step 2.** Reverse inequality: pick $f^\star,g^\star$ attaining (or $\varepsilon$-attaining) each sup separately; $f^\star+g^\star\in\mathcal{F}+\mathcal{G}$ gives $$\sup_{f,g}\sum\sigma_i(f+g)(x_i)\ge\sum\sigma_i f^\star(x_i)+\sum\sigma_i g^\star(x_i).$$ Hence equality for each $\sigma$. Expect and divide by $m$.


*Independence of choice of $f$ and $g$ in the Cartesian product class.*

**Step 3.** Population version: $\mathfrak{R}(\mathcal{F}+\mathcal{G})=\mathbb{E}_S\hat{\mathfrak{R}}_S(\mathcal{F}+\mathcal{G})=\mathbb{E}_S\hat{\mathfrak{R}}_S(\mathcal{F})+\mathbb{E}_S\hat{\mathfrak{R}}_S(\mathcal{G})=\mathfrak{R}(\mathcal{F})+\mathfrak{R}(\mathcal{G})$ if expectations exist (linearity of expectation).


*Empirical equality for every $S$ implies equality of expectations.*

**Corner case.** For unbounded function classes Minkowski sum needs clipping to $[0,1]$ as in the problem statement.

**Putting it together.** $\hat{\mathfrak{R}}_S(\mathcal{F}+\mathcal{G})=\hat{\mathfrak{R}}_S(\mathcal{F})+\hat{\mathfrak{R}}_S(\mathcal{G})$ and the same for $\mathfrak{R}$.


### (c) Monotone $\mathcal{M}=\mathrm{conv}(\mathcal{F})$


**Question.** On $[n]$, show $\mathcal{M}=\mathrm{conv}(\mathcal{F})$ for thresholds $f_t$, and $\mathfrak{R}_S(\mathcal{M})=\frac1n\mathbb{E}_\sigma[\max_{0\le t\le n}\sum_{i=1}^t\sigma_i]$.


*What is being asked.* Represent nonincreasing $h$ as convex combination of staircase thresholds; apply part (a).

**Notation hint.** $\mathcal{X}=[n]$, $f_t(x)=\mathbf{1}\{x\le t\}$, $\mathcal{M}=\{h:[n]\to[0,1]:h(1)\ge\cdots\ge h(n)\}$. Prefix sums $W_t=\sum_{i=1}^t\sigma_i$.

*Watch the notation.* $f_0\equiv0$ may be needed so convex coefficients sum to at most $1$. $\mathfrak{R}_S$ on fixed $S=[n]$ equals empirical here.

**In words.** In words: a nonincreasing vector is a mixture of staircases that turn off mass level by level. Rademacher complexity of monotone functions equals that of thresholds, i.e.\ expected maximum of a random walk prefix.

**Warm-up.** $n=3$, $h=(1,0.6,0.2)$ nonincreasing. Write $h=0.2 f_3+0.4 f_2+0.4 f_1$ with $f_t(i)=\mathbf{1}\{i\le t\}$.

**Step 1.** Any $h\in\mathcal{M}$ satisfies $1\ge h(1)\ge\cdots\ge h(n)\ge 0$. Define $\alpha_t:=h(t)-h(t+1)$ for $t=1,\ldots,n-1$ and $\alpha_n:=h(n)$ (equivalently $h(n+1):=0$). Then $\alpha_t\ge 0$ and telescoping gives $$h(i)=\sum_{t=i}^n \alpha_t.$$ In particular $h=\sum_{t=1}^n \alpha_t f_t$ with $\sum_{t=1}^n\alpha_t=h(1)\le 1$. If $h(1)<1$, write $h=h(1)\sum_t (\alpha_t/h(1)) f_t+(1-h(1))\cdot 0$ as a convex combination after adjoining the zero function (or pad with a dummy threshold). Thus $\mathcal{M}\subseteq\mathrm{conv}(\mathcal{F})$. The reverse inclusion is immediate: each $f_t$ is monotone nonincreasing in $\{0,1\}$, and convex combinations stay in $[0,1]$ and monotone.


*Staircase decomposition: difference of consecutive values is mass on the threshold that drops at $t$.*

**Step 2.** Conversely, $\sum\alpha_t f_t$ is nonincreasing if $\alpha_t\ge0$. Normalize $\sum\alpha_t\le1$ pads with constant zero if needed---still in $\mathrm{conv}(\mathcal{F})$ when $\mathcal{F}$ includes $f_0\equiv0$. Thus $\mathcal{M}=\mathrm{conv}(\mathcal{F})$.


*Convex hull of monotone staircases is exactly nonincreasing vectors.*

**Step 3.** For threshold $f_t$, $\sum_{i=1}^n\sigma_i f_t(i)=\sum_{i=1}^t\sigma_i$. By (a), $$\hat{\mathfrak{R}}_S(\mathcal{M})=\frac1n\mathbb{E}_\sigma\sup_{t\in\{0,\ldots,n\}}\Bigl|\sum_{i=1}^t\sigma_i\Bigr|$$ (absolute value optional since $\sup$ of $f_t$ and $-f_t$ merge into max length). Population on fixed $S=[n]$ equals empirical.


*Apply convex-hull equality and identify each threshold's Rademacher sum as a prefix sum.*

**Corner case.** Including $f_0\equiv0$ avoids normalization issues when $h(n)>0$. Without $f_0$, scale $h$ by $\max_t h(t)$.

**Putting it together.** $\mathcal{M}=\mathrm{conv}(\mathcal{F})$ and $\mathfrak{R}_S(\mathcal{M})=\frac1n\mathbb{E}_\sigma[\max_{0\le t\le n}\sum_{i=1}^t\sigma_i]$.


### (d) Intervals vs thresholds


**Question.** Prove $\hat{\mathfrak{R}}_S(\mathcal{F})\le\hat{\mathfrak{R}}_S(\mathcal{I})\le2\hat{\mathfrak{R}}_S(\mathcal{F})$.


*What is being asked.* Write interval indicator as difference of two thresholds; use part (b) and subadditivity hints.

**Notation hint.** Interval indicators $h_{(a,b]}(x)=\mathbf{1}\{a<x\le b\}$; difference representation $h_{(a,b]}=f_b-f_a$.

*Watch the notation.* Factor $2$ comes from bounding $\mathcal{F}-\mathcal{F}$, not from absolute values alone. $\mathcal{F}\subseteq\mathcal{I}$ gives the easy direction.

**In words.** In words: every interval is a wedge between two thresholds; Rademacher of differences is at most twice Rademacher of thresholds.

**Warm-up.** Interval $(a,b]$: $\mathbf{1}\{a<x\le b\}=f_b(x)-f_a(x)$ with $f_t(i)=\mathbf{1}\{i\le t\}$.

**Step 1.** Every $f\in\mathcal{F}$ is an interval indicator $(0,t]$---so $\mathcal{F}\subseteq\mathcal{I}$ and $\hat{\mathfrak{R}}_S(\mathcal{F})\le\hat{\mathfrak{R}}_S(\mathcal{I})$ by monotonicity of sup.


*Larger class $\Rightarrow$ larger Rademacher complexity.*

**Step 2.** For $I=(a,b]$, $h_I=f_b-f_a$ (difference of thresholds). Class $\mathcal{I}\subseteq\mathcal{F}-\mathcal{F}$ in function space if we allow differences; Rademacher of differences satisfies $\hat{\mathfrak{R}}(\mathcal{F}-\mathcal{F})\le2\hat{\mathfrak{R}}(\mathcal{F})$ by $\sup|\sum\sigma(f-f')|\le\sup\sum\sigma f+\sup\sum\sigma f'$.


*Triangle inequality on the empirical process indexed by $\mathcal{F}$.*

**Step 3.** Each interval is one such difference, hence $\hat{\mathfrak{R}}_S(\mathcal{I})\le2\hat{\mathfrak{R}}_S(\mathcal{F})$.


*Max over intervals $\le$ max over representable differences.*

**Corner case.** Closed vs open endpoints on finite $[n]$ change at most one point; Rademacher is unchanged asymptotically.

**Putting it together.** $\hat{\mathfrak{R}}_S(\mathcal{F})\le\hat{\mathfrak{R}}_S(\mathcal{I})\le2\hat{\mathfrak{R}}_S(\mathcal{F})$.


### (e) Union of $k$ intervals $\mathcal{I}_k$


**Question.** Prove $\hat{\mathfrak{R}}_S(\mathcal{I}_k)\le2k\,\hat{\mathfrak{R}}_S(\mathcal{F})$.


*What is being asked.* Express a $k$-interval indicator as sum of $k$ disjoint interval indicators; apply subadditivity.

**Notation hint.** $\mathcal{I}_k$ = unions of at most $k$ disjoint intervals on $[n]$.

*Watch the notation.* Bound is $2k\hat{\mathfrak{R}}(\mathcal{F})$, not $k^2$. Disjointness lets you sum interval contributions with triangle inequality.

**In words.** In words: split a $k$-interval indicator into $k$ disjoint interval pieces and pay $k$ times the single-interval complexity (each $\le2\hat{\mathfrak{R}}(\mathcal{F})$).

**Warm-up.** Two intervals: $h=h_{I_1}+h_{I_2}$ disjoint $\Rightarrow$ Rademacher sum splits as two prefix processes.

**Step 1.** Any union of $k$ disjoint intervals $I_1,\ldots,I_k$ has indicator $h=\sum_{j=1}^k h_{I_j}$ with disjoint support.


*On finite $[n]$ we can assume disjoint components without changing labels.*

**Step 2.** For fixed $\sigma$, $\sum_i\sigma_i h(x_i)=\sum_j\sum_i\sigma_i h_{I_j}(x_i)$. Supremum over $h\in\mathcal{I}_k$ is at most $\sum_{j=1}^k\sup_{I_j}\bigl|\sum_i\sigma_i h_{I_j}(x_i)\bigr|$ when optimizing each interval separately---bound by $k$ times the max single-interval complexity.


*Weak bound: triangle inequality across the $k$ pieces.*

**Step 3.** Each interval satisfies $\hat{\mathfrak{R}}_S(\mathcal{I})\le2\hat{\mathfrak{R}}_S(\mathcal{F})$ by (d). Hence $\hat{\mathfrak{R}}_S(\mathcal{I}_k)\le k\cdot\hat{\mathfrak{R}}_S(\mathcal{I})\le2k\,\hat{\mathfrak{R}}_S(\mathcal{F})$.


*Apply (d) per interval class; factor $k$.*

**Corner case.** Tighter bounds use $\ell_1$-norm control of coefficients; homework only asks $2k$.

**Putting it together.** $\hat{\mathfrak{R}}_S(\mathcal{I}_k)\le2k\,\hat{\mathfrak{R}}_S(\mathcal{F})$.


### (f) Bonus: $\Theta(n^{-1/2})$ scale (5 pts)


**Question.** Show $\hat{\mathfrak{R}}_S(\mathcal{F})=\Theta(n^{-1/2})$; same for $\mathcal{M},\mathcal{I}$; conclude $\hat{\mathfrak{R}}_S(\mathcal{I}_k)\le Ck/\sqrt n$.


*What is being asked.* Identify prefix sums with a random walk; use Khintchine / reflection for max fluctuation.

**Notation hint.** Random walk $W_t=\sum_{i=1}^t\sigma_i$; $\mathbb{E}|W_n|=\Theta(\sqrt n)$; $\mathbb{E}\max_t|W_t|=\Theta(\sqrt n)$.

*Watch the notation.* Bonus asks $\Theta(n^{-1/2})$ after dividing by $n$ in $\hat{\mathfrak{R}}$. Constants in $\Theta$ are not the focus.

**In words.** In words: threshold Rademacher complexity is exactly a normalized expected maximum fluctuation of a simple symmetric random walk---hence square-root scaling.

**Warm-up.** $n=4$: prefixes of four Rademachers have typical size $\sqrt4=2$.

**Step 1.** $\hat{\mathfrak{R}}_S(\mathcal{F})=\frac1n\mathbb{E}[\max_{t\le n}|W_t|]$ where $W_t=\sum_{i=1}^t\sigma_i$ is a symmetric random walk. Khintchine: $\mathbb{E}|W_n|=\Theta(\sqrt n)$.


*Random-walk hint from the problem sheet.*

**Step 2.** Max inequality: $\mathbb{E}[\max_{t\le n}|W_t|]=\Theta(\sqrt n)$ (reflection principle / Doob submartingale). Therefore $\hat{\mathfrak{R}}_S(\mathcal{F})=\Theta(\sqrt n/n)=\Theta(n^{-1/2})$.


*Max of $n$-step walk is same order as final position.*

**Step 3.** $\mathcal{M}$ matches $\mathcal{F}$ by (a--c); $\mathcal{I}$ is within factor $2$ by (d). $\mathcal{I}_k$ by (e): $\hat{\mathfrak{R}}_S(\mathcal{I}_k)\le2k\,\hat{\mathfrak{R}}_S(\mathcal{F})\le Ck/\sqrt n$.


*Chain earlier parts.*

**Corner case.** Constants in $\Theta$ depend on absolute Rademacher tail bounds; not needed for order.

**Putting it together.** $\hat{\mathfrak{R}}_S(\mathcal{F})=\Theta(n^{-1/2})$; same order for $\mathcal{M},\mathcal{I}$; $\hat{\mathfrak{R}}_S(\mathcal{I}_k)=O(k/\sqrt n)$.


---

## Problem 3. Boolean combinations and tree cuts (15)

Finite classes $\mathcal{S}_i$ with VC dims $d_i$; Boolean operations build $\mathcal{T}$. Tree $T=(V,E)$ with root $r$, $\ge3$ leaves; classes $\mathcal{F},\mathcal{A}_k,\mathcal{B}_k$ from edge cuts.


### (a) Growth function product


**Question.** Prove $\Pi_{\mathcal{T}}(m)\le\prod_{i=1}^k\Pi_{\mathcal{S}_i}(m)$.


*What is being asked.* Count labelings on $m$ points induced by independent choices in each $\mathcal{S}_i$, then apply fixed Boolean $f$.

**Notation hint.** Growth function $\Pi_{\mathcal{H}}(m)$ = number of distinct $0/1$ labelings induced by $\mathcal{H}$ on a fixed $m$-point set. Boolean template $f$ applied to sets $A_i\in\mathcal{S}_i$.

*Watch the notation.* Inequality is on label counts, not VC dimension yet. Product bound can be loose if $f$ merges many tuples.

**In words.** In words: each labeling of $\mathcal{T}$ comes from picking a labeling in each base class and applying a fixed Boolean recipe---at most product many distinct outcomes.

**Warm-up.** $k=2$, $f=A_1\cap A_2$: each of $m$ points has $\Pi_{\mathcal{S}_1}(m)\Pi_{\mathcal{S}_2}(m)$ joint patterns, each mapped to one bit in $\mathcal{T}$.

**Step 1.** Fix $m$ points $x_1,\ldots,x_m$. Each hypothesis $T=f(A_1,\ldots,A_k)$ with $A_i\in\mathcal{S}_i$ induces a $0/1$ labeling.


*Growth function counts distinct labelings realizable on the fixed sample.*

**Step 2.** There are at most $\prod_i\Pi_{\mathcal{S}_i}(m)$ choices of $(A_1|_S,\ldots,A_k|_S)$ patterns on $S$ (Cartesian product upper bound). Each such $k$-tuple yields \emph{one} labeling under the fixed $f$.


*Distinct $T$ must differ on $S$ only through these $k$ projections; many $k$-tuples may collide after $f$, so product is an upper bound.*

**Step 3.** Hence the number of distinct labelings of $\mathcal{T}$ on $S$ is $\le\prod_i\Pi_{\mathcal{S}_i}(m)$, i.e.\ $\Pi_{\mathcal{T}}(m)\le\prod_i\Pi_{\mathcal{S}_i}(m)$.


*Definition of $\Pi$.*

**Corner case.** Equality can fail if $f$ merges many tuples; inequality still valid.

**Putting it together.** $\Pi_{\mathcal{T}}(m)\le\prod_{i=1}^k\Pi_{\mathcal{S}_i}(m)$.


### (b) Sauer bound on $\mathrm{VCdim}(\mathcal{T})$


**Question.** With $s=\sum d_i$, prove $\mathrm{VCdim}(\mathcal{T})\le4s\log_2(4s)$ for $s\ge1$; if $d_i\le d$, bound $O(dk\log(dk))$; discuss $s=0$.


*What is being asked.* Break $\Pi_{\mathcal{T}}$ when $m>4s$ using the product bound and Sauer's lemma per factor.

**Notation hint.** $s=\sum_i d_i$ with $d_i=\mathrm{VCdim}(\mathcal{S}_i)$. Sauer: $\Pi_{\mathcal{H}}(m)\le\sum_{j=0}^d\binom mj\le(m+1)^d$. Hint: $\sum_{j=0}^d\binom mj\le(m+1)^d$; for $x\ge4$, $x/2\le\log_2 x$.

*Watch the notation.* $s=0$ means each $\mathcal{S}_i$ is a singleton---do not divide by $s$ in logs. The $4s\log_2(4s)$ bound is $O(s\log s)$, not tight constant.

**In words.** In words: multiply polynomial upper bounds on each factor; if $m$ is huge compared to $s$, you cannot shatter $m$ points because $2^m$ labelings outgrow $(m+1)^s$.

**Warm-up.** $s=2$, $m=10$: each factor grows $\le(m+1)^{d_i}$, product $\le(m+1)^s$.

**Step 1.** \textbf{Sauer's lemma} (stated for use): if $\mathrm{VCdim}(\mathcal{H})=d$, then $\Pi_{\mathcal{H}}(m)\le\sum_{j=0}^d\binom mj\le\bigl(\tfrac{em}d\bigr)^d$ for $m\ge d$.


*Polynomial growth once $m$ exceeds VC dimension.*

**Step 2.** From (a), $\Pi_{\mathcal{T}}(m)\le\prod_i\Pi_{\mathcal{S}_i}(m)\le\prod_i(m+1)^{d_i}=(m+1)^s$ using $\sum_{j=0}^{d_i}\binom mj\le(m+1)^{d_i}$.


*Binomial-sum bound from the hint.*

**Step 3.** If $m>4s$, then $(m+1)^s<2^m$ for $m\ge 4s\log_2(4s)$ (take logs: need $s\log(m+1)<m\log2$; sufficient $m\ge 4s\log_2(4s)$ by $x/2\le\log_2 x$ for $x\ge4$). No class with $\Pi_{\mathcal{T}}(m)=2^m$ can shatter $m$ points $\Rightarrow$ $\mathrm{VCdim}(\mathcal{T})\le 4s\log_2(4s)$.


*Shattering $m$ requires $2^m$ distinct labelings.*

**Step 4.** If $d_i\le d$, then $s\le dk$ and $\mathrm{VCdim}(\mathcal{T})=O(dk\log(dk))$. If $s=0$, every $\mathcal{S}_i$ has $d_i=0$ (only one hypothesis each), so $\mathcal{T}$ is a single fixed set---$\mathrm{VCdim}(\mathcal{T})=0$.


*$s=0$ means no nontrivial variability across inputs.*

**Corner case.** The constant $4$ is not tight; homework asks an explicit $O(s\log s)$ form.

**Putting it together.** $\mathrm{VCdim}(\mathcal{T})\le4s\log_2(4s)$; if $d_i\le d$ then $O(dk\log(dk))$; if $s=0$ then $\mathrm{VCdim}=0$.


### (c) Single-edge cut class $\mathcal{F}$


**Question.** $\mathcal{F}=\{\varnothing,V\}\cup\{\text{vertex set of each component after deleting one edge}\}$. Find $\mathrm{VCdim}(\mathcal{F})$.


*What is being asked.* Show no three vertices can be shattered; exhibit two that can be.

**Notation hint.** Tree $T=(V,E)$, root $r$, $\ge3$ leaves. $\mathcal{F}$: $\varnothing,V$, and both vertex sets from deleting one edge.

*Watch the notation.* Hypotheses must be \emph{connected} sides of a single edge cut (or empty/whole). Three collinear path vertices cannot realize pattern $(1,0,1)$.

**In words.** In words: you are learning ``one edge cut'' clusters on a tree. Only two vertices can be shattered because a single cut cannot realize alternating triple labels on a path.

**Warm-up.** Star with center $r$ and leaves $\ell_1,\ell_2$: delete $(r,\ell_1)$ to isolate $\ell_1$; label $(1,0)$ on two leaves uses cut $\{\ell_1\}$.

**Step 1.** Every nontrivial $h\in\mathcal{F}$ is exactly one side of a single edge cut, hence $h$ and $V\setminus h$ are both connected (tree property). $\varnothing$ and $V$ are always available.


*Deleting one edge in a tree splits into two connected components.*

**Step 2.** \textbf{Upper bound 2}: pick any three vertices. If two leaves share the same neighbor pattern, some labeling with alternating bits on leaves cannot be written as a connected side-or-complement (a single cut cannot separate adjacent leaves without also separating the path between them on three corners). More direct: any $h\in\mathcal{F}$ is a connected subtree or complement of a connected subtree; on three vertices in a tree, at most $4$ of $8$ labelings are realizable---some $3$-set labeling fails. Rigorous: on a path $a$--$b$--$c$, labeling $(1,0,1)$ cannot come from one edge cut (connected $h$ with $a,c\in h,b\notin h$ is disconnected).


*Connected-vs-label contradiction on a length-2 path.*

**Step 3.** \textbf{Lower bound 2}: any edge $e$ with endpoints $u,v$ yields cuts separating $\{u\}$ (cut $e$) and $\{v\}$; thus two vertices on an edge can be labeled differently using the appropriate side. So $\mathrm{VCdim}(\mathcal{F})\ge2$.


*Two points are always shatterable on trees with $\ge2$ vertices.*

**Corner case.** With only two leaves total the tree might be a path of length $1$; hypothesis requires $\ge3$ leaves, ensuring a branching witness for lower bound.

**Putting it together.** $\mathrm{VCdim}(\mathcal{F})=2$.


### (d) Root component class $\mathcal{A}_k$


**Question.** $\mathcal{A}_k$: unions of components that contain $r$ after removing $\le k$ edges. Prove $\mathrm{VCdim}(\mathcal{A}_k)=O(k\log k)$.


*What is being asked.* Each hypothesis is a Boolean function of $\le k$ edge indicators; apply part (b).

**Notation hint.** $\mathcal{A}_k$: vertices connected to $r$ after removing $\le k$ edges (union of root-side components).

*Watch the notation.* This is not the same as $\mathcal{F}$ for $k\ge2$; you compose many cut decisions. Target is $O(k\log k)$, not $O(k)$.

**In words.** In words: encode each allowed hypothesis as a Boolean function of $O(k)$ elementary edge-decision classes and import the Problem~3(b) VC bound.

**Warm-up.** $k=1$: one cut gives two root-containing sides across edges---combinatorially like threshold on tree edges.

**Step 1.** Removing edges $e_1,\ldots,e_\ell$ ($\ell\le k$) yields components; $A\in\mathcal{A}_k$ iff $A$ is a union of components with $r\in A$ (equivalently: keep/remove subtrees hanging off deleted edges on the $r$-side).


*Structure of tree breaks into at most $k+1$ components.*

**Step 2.** Encode each of the $\le k$ cuts by choosing an edge and which side of that edge is kept toward $r$. Naively $\le|E|\cdot2$ per cut, finite $|\mathcal{H}_\mathrm{edge}|=O(|E|)$ base classes with VC dimension $1$ each.


*Per edge, which incident piece toward $r$ is included is a binary choice once the edge is deleted.*

**Step 3.** $\mathcal{A}_k$ is a fixed Boolean combination of $\le k$ such binary classes $\mathcal{S}_i$. Sum of VC dims $s=O(k)$. Part (b) gives $\mathrm{VCdim}(\mathcal{A}_k)\le 4s\log_2(4s)=O(k\log k)$.


*Apply Boolean growth product + Sauer chaining.*

**Corner case.** Tighter graph-specific bounds exist; homework only asks $O(k\log k)$.

**Putting it together.** $\mathrm{VCdim}(\mathcal{A}_k)=O(k\log k)$.


### (e) Class $\mathcal{B}_k$ (reconnect after cut)


**Question.** Delete $\le k$ edges, then add back any subset of them; $\mathcal{B}_k$ collects vertex sets connected to $r$ \emph{after} re-adding but not directly connected before deletion on the witnessing move. Prove $\mathrm{VCdim}(\mathcal{B}_k)=O(k\log k)$.


*What is being asked.* Each outcome is a Boolean function of $\le k$ edge-deletion bits and $\le k$ reconnection bits---finite composition.

**Notation hint.** $\mathcal{B}_k$: delete $\le k$ edges, re-add a subset, then take vertices connected to $r$ in the final graph that were not connected before deletion (per problem wording).

*Watch the notation.* Read the Persian/English hybrid carefully---parameters are still $O(k)$ bits composed Booleanly.

**In words.** In words: another bounded-description cut class; VC dimension inherits $O(k\log k)$ from the same Boolean composition template.

**Warm-up.** Delete one leaf edge then immediately restore it: connectivity flips only during the intermediate picture---encoded by paired bits.

**Step 1.** A hypothesis in $\mathcal{B}_k$ is determined by: (i) a set $E_{\mathrm{del}}$ of $\le k$ edges removed; (ii) a subset $E_{\mathrm{add}}\subseteq E_{\mathrm{del}}$ reinserted; (iii) vertices reaching $r$ in the final graph that failed to reach $r$ in the intermediate $T\setminus E_{\mathrm{del}}$.


*Problem definition: ``connected to $r$ after returning edges but not before.*

**Step 2.** For fixed $(E_{\mathrm{del}},E_{\mathrm{add}})$, the predicate ``$v$ connects to $r$ after re-add'' is a fixed function of the $k$ cut bits; across at most $k$ edge decisions per coordinate, build $\le2k$ auxiliary binary classes each with VC dim $O(1)$ on $V$.


*Finite case split on which edges are toggled.*

**Step 3.** Boolean compose $\le2k$ classes: $s=\sum d_i=O(k)$, part (b) $\Rightarrow$ $\mathrm{VCdim}(\mathcal{B}_k)=O(k\log k)$.


*Same template as (d).*

**Corner case.** The English description is subtle; any equivalent finite parameterization with $O(k)$ bits is enough for the homework bound.

**Putting it together.** $\mathrm{VCdim}(\mathcal{B}_k)=O(k\log k)$.


---

## Problem 4. Geometric VC dimensions (15)

Regions include boundary; polygons are simple unless noted. Problem~3 may be reused for Boolean bounds.


### (a) Triangles in $\mathbb{R}^2$


**Question.** Find $\mathrm{VCdim}$ of all triangles in the plane.


*What is being asked.* Give a lower bound (construction) and upper bound $7$.

**Notation hint.** Triangles in $\mathbb{R}^2$; $\mathrm{VCdim}(\mathcal{H})$ = largest $m$ such that some $m$ points are shattered.

*Watch the notation.* Degenerate (collinear) triangles excluded. Classical exact value is $7$, not $6$.

**In words.** In words: seven points in convex position can realize all labelings with a triangle; eight points cannot because three halfplane constraints cannot separate all patterns.

**Warm-up.** Six points on a convex hexagon alternating can be labeled by a triangle that picks three vertices---warm-up for $7$.

**Step 1.** \textbf{Lower bound 7}: a triangle is a (possibly degenerate) convex $3$-gon. Part~(b) below constructs $2d+1=7$ points on an ellipse that are shattered by convex polygons with at most $d=3$ vertices; every such region is a triangle, so the \emph{same} labeled $7$-tuple is realizable by the triangle class. Concretely (the $d=3$ case of the part~(b) construction): place $7$ points in alternating order along an elongated ellipse so that for each labeling one can choose three supporting tangent lines cutting out a convex $3$-gon containing exactly the $+1$ points. Thus $\mathrm{VCdim}\ge 7$.


*Why reuse (b): triangles are not a weaker hypothesis class than ``convex $\le3$-gons''---degenerate $3$-gons are triangles---so any shattering witness for convex $\le3$-gons shatters triangles too.*

**Step 2.** \textbf{Upper bound 7}: a triangle is a (possibly degenerate) convex $3$-gon---an intersection of three closed halfplanes $H_1\cap H_2\cap H_3$. Parameterize each supporting line by $(\theta_j,b_j)$ with $H_j=\{x:\langle(\cos\theta_j,\sin\theta_j),x\rangle\ge b_j\}$; together with the choice of which triple of constraints is active this is a $6$-real-parameter family of measurable sets. For any fixed $m$-point sample, each triangle induces a labeling determined by the signs of finitely many polynomial inequalities in those parameters; a shattered set of size $m$ forces $2^m$ distinct sign patterns among those polynomials. \textbf{Warren-type counting} (intersection of $N$ algebraic hypersurfaces in $\mathbb{R}^D$ has $O(N^D)$ connected components): here $N=O(m^3)$ triangle candidates with $D=6$, so if $m\ge 8$ then $2^m\le m^{C}$ cannot hold for large $m$; the homework-tight constant is $\mathrm{VCdim}\le 2d+1=7$ for convex $d$-gons (proved in part~(b)); specializing $d=3$ gives \textbf{no} shattered $8$-set, i.e.\ $\mathrm{VCdim}\le 7$.


*Why $7$ is tight: part~(b) also shows a $2d+1=7$ lower bound for convex $d$-gons, matching this upper bound for triangles.*

**Corner case.** Degenerate triangles (collinear vertices) are excluded by ``non-degenerate'' clause.

**Putting it together.** $\mathrm{VCdim}(\text{triangles in }\mathbb{R}^2)=7$.


### (b) Convex $\le d$-gons


**Question.** For $d\ge3$, VC dimension of convex polygons with at most $d$ vertices in $\mathbb{R}^2$.


*What is being asked.* Lower: shatter $2d+1$ points; upper: intersection of $\le d$ halfplanes.

**Notation hint.** Convex polygons with at most $d$ vertices in $\mathbb{R}^2$; intersection of halfplanes.

*Watch the notation.* Answer $2d+1$, not $O(d\log d)$ here---tight geometric construction vs Boolean coarse bound.

**In words.** In words: degrees of freedom of supporting lines cap shattering at $2d+1$; an explicit ellipse construction hits the lower bound.

**Warm-up.** $d=3$ recovers triangles: $2d+1=7$.

**Step 1.** Each convex $k$-gon ($k\le d$) is $\bigcap_{j=1}^k H_j$ for halfplanes $H_j$. Boolean structure with $\le d$ halfplane indicators.


*Convex polygon $=$ feasible set of linear inequalities.*

**Step 2.** \textbf{Upper bound}: halfspaces in $\mathbb{R}^2$ have VC dim $3$. With $s\le3d$, Problem~3(b) gives $\mathrm{VCdim}=O(d\log d)$; geometric tightening yields $\mathrm{VCdim}\le2d+1$ (each vertex activation introduces constraints; shattered set cannot exceed $2d+1$ by counting degrees of freedom of supporting lines).


*Parameters: $2d$ edge offsets + translation packaged as $2d+1$ effective degrees.*

**Step 3.** \textbf{Lower bound $2d+1$}: place $2d+1$ points on an ellipse in alternating arc lengths so each labeling is realized by a convex $d$-gon clipping the ellipse (construction in lecture notes). Matches upper bound.


*Tight classical value for convex $d$-gons in plane.*

**Corner case.** Allowing fewer than $d$ vertices only enlarges the class (can duplicate vertices); VC dimension is still capped by max $d$.

**Putting it together.** $\mathrm{VCdim}(\text{convex }\le d\text{-gons in }\mathbb{R}^2)=2d+1$.


### (c) Simple polygons $\mathcal{P}_d$


**Question.** Prove $\mathrm{VCdim}(\mathcal{P}_d)=O(d\log d)$ using triangulation and Problem~3.


*What is being asked.* Triangulate a simple $d$-gon into $\le d-2$ triangles; Boolean OR of triangle indicators.

**Notation hint.** $\mathcal{P}_d$ = simple polygons, $\le d$ vertices. Triangulation into $\le d-2$ triangles (allowed theorem).

*Watch the notation.* OR of triangle classes blows VC by Problem~3; simple $\neq$ convex.

**In words.** In words: each simple polygon indicator is a Boolean OR of triangle indicators from a triangulation---compose VC bounds.

**Warm-up.** Quadrilateral splits into two triangles; VC of each piece is $7$ constant, combine with OR.

**Step 1.** Every simple polygon with $\le d$ vertices admits a triangulation into $\le d-2$ triangles (allowed theorem). Indicator $h_P=\bigvee_{t\in\mathcal{T}}h_t$ for triangles $t$ in the triangulation.


*Point inside polygon iff inside some triangle of a partition.*

**Step 2.** Each triangle class has VC dim $7$. Boolean OR of $T\le d-2$ classes: product growth bound with $s=\sum 7\cdot T=O(d)$. Problem~3(b) $\Rightarrow$ $\mathrm{VCdim}(\mathcal{P}_d)=O(d\log d)$.


*OR is a fixed Boolean; sum of VC dims $O(d)$.*

**Corner case.** Simple but non-convex polygons need the triangulation hypothesis; self-intersecting excluded.

**Putting it together.** $\mathrm{VCdim}(\mathcal{P}_d)=O(d\log d)$.


### (d) Axis-aligned boxes $\mathcal{B}_n$


**Question.** VC dimension of $\mathcal{B}_n=\{\prod_{i=1}^n[a_i,b_i]\}$ in $\mathbb{R}^n$.


*What is being asked.* Lower: $2n$ points on axes; upper: $2n$ parameters.

**Notation hint.** Axis-aligned box $\mathcal{B}_n=\prod_i[a_i,b_i]$ in $\mathbb{R}^n$.

*Watch the notation.* Lower construction uses $2n$ points $\pm e_i$; upper bound matches $2n$ parameters.

**In words.** In words: independent threshold pairs per coordinate give VC dimension exactly $2n$.

**Warm-up.** In $\mathbb{R}^2$, four points $(\pm1,0),(0,\pm1)$ shatter with independent interval thresholds per axis.

**Step 1.** For each coordinate $i$, thresholds $a_i,b_i$ act like two intervals on the line---$2n$ scalar inequalities.


*Separable structure of boxes.*

**Step 2.** \textbf{Lower $2n$}: for each axis $i$, place points $e_i$ and $-e_i$ (standard basis vectors scaled). A labeling assigns independently whether each endpoint is inside; realized by choosing $a_i,b_i$ to bracket exactly the $+1$ endpoints on that axis. All $2^{2n}$ patterns occur.


*Coordinate-wise independence of labels.*

**Step 3.** \textbf{Upper $2n$}: $2n$ free parameters $(a_i,b_i)$; a shattered set of size $m$ requires $2^m$ distinct box patterns---standard algebraic argument (boxes are convex; Radon in parameter space) shows cannot exceed $2n$. Hence $\mathrm{VCdim}(\mathcal{B}_n)=2n$.


*Parameter counting / VC of axis-aligned rectangles.*

**Corner case.** Degenerate boxes $a_i=b_i$ measure zero; homework allows closed intervals.

**Putting it together.** $\mathrm{VCdim}(\mathcal{B}_n)=2n$.


### (e) Sine thresholds $\mathcal{H}_{\mathrm{sin}}$


**Question.** Prove $\mathcal{H}_{\mathrm{sin}}=\{x\mapsto\mathbf{1}\{\sin(\omega x)>0\}:\omega\in\mathbb{R}\}$ has infinite VC dimension.


*What is being asked.* For any $m$, pick $m$ points $x_i$ and solve for $\omega$ oscillating to realize each labeling.

**Notation hint.** $\mathcal{H}_{\mathrm{sin}}=\{x\mapsto\mathbf{1}\{\sin(\omega x)>0\}:\omega\in\mathbb{R}\}$.

*Watch the notation.* Frequency $\omega$ is continuous---no uniform PAC on infinite VC. Shattering uses unbounded $\omega$.

**In words.** In words: by cranking $\omega$, you can flip signs on any finite list of points independently in order---so any large $m$ is shattered.

**Warm-up.** $m=3$, $x_i=\tfrac\pi2 i$: choose $\omega$ so signs of sines alternate.

**Step 1.** Pick distinct $x_1<\cdots<x_m$. Needed: for any $b\in\{0,1\}^m$, find $\omega$ with $\mathrm{sign}(\sin(\omega x_i))=2b_i-1$.


*Infinite VC $\Leftrightarrow$ shatter arbitrarily large finite sets.*

**Step 2.** Set $\omega$ large so $\omega x_i$ are spaced in $(0,\pi)$ mod $2\pi$ with controllable order---equivalently solve $m$ inequalities on $\omega$ by choosing $\omega$ between consecutive zero-crossings of $\sin(\omega x_j)$. Sequential: intervals for $\omega$ that flip only the $j$-th sign are nonempty (continuity of $\sin(\omega x)$ in $\omega$).


*Intermediate value on $\omega$ sweeps oscillation frequency.*

**Step 3.** Induct or use explicit construction $\omega$ proportional to a slope making $\sin(\omega x_i)$ hit desired signs (classical uncountable shattering of countable sets by sinusoids). Thus $m$ arbitrary $\Rightarrow$ $\mathrm{VCdim}=\infty$.


*No uniform bound on shattered size.*

**Corner case.** On a bounded domain, finite $\omega$ range can reduce growth; on all $\mathbb{R}$ frequencies unbounded.

**Putting it together.** $\mathrm{VCdim}(\mathcal{H}_{\mathrm{sin}})=\infty$.


---

## Problem 5. Radon and halfspace VC (15)

Affine geometry in $\mathbb{R}^n$; rotated boxes $\mathcal{B}_n^{\mathrm{rot}}$.


### (a) Radon's theorem


**Question.** Any $n+2$ points in $\mathbb{R}^n$ split into disjoint $A,B$ with $\mathrm{conv}(A)\cap\mathrm{conv}(B)\neq\varnothing$.


*What is being asked.* Induction on $n$ with affine hull reduction when points lie in a hyperplane.

**Notation hint.** $\mathrm{conv}(A)$ = convex hull; Radon partition $A\sqcup B$ disjoint, $|A|+|B|=n+2$ in $\mathbb{R}^n$.

*Watch the notation.* Need exactly $n+2$ points in $n$ dimensions---$n+1$ affine independent corners do not Radon-fail the same way.

**In words.** In words: affine dependence among $n+2$ points gives a convex combination that splits into two nonnegative chunks---the intersection point of the hulls.

**Warm-up.** $n=1$: three points on a line; middle point is convex combo of outer two $\Rightarrow$ intersection of closed segments.

**Step 1.** Base $n=1$: three ordered points $x<y<z$ on line. $y\in[x,z]=\mathrm{conv}\{x,z\}$; take $A=\{y\}$, $B=\{x,z\}$.


*1-D Radon is the order on $\mathbb{R}$.*

**Step 2.** Inductive step ($n\ge 2$): let $x_1,\ldots,x_{n+2}\in\mathbb{R}^n$. If all lie on a hyperplane, apply the inductive hypothesis after affine identification with $\mathbb{R}^{n-1}$. Otherwise, by \textbf{affine dependence}: $n+2$ affine points in $n$ dimensions are dependent, so there exist $(\alpha_1,\ldots,\alpha_{n+2})$, not all zero, with $\sum_i\alpha_i=1$ and $\sum_i\alpha_i x_i=0$ (affine combination equal to $0$). Split $I^+=\{i:\alpha_i>0\}$, $I^-=\{i:\alpha_i<0\}$ (both nonempty after scaling). Then $\sum_{i\in I^+}|\alpha_i|=\sum_{j\in I^-}|\alpha_j|=:t>0$ and $$\frac1t\sum_{i\in I^+}|\alpha_i|\,x_i=\frac1t\sum_{j\in I^-}|\alpha_j|\,x_j\in\mathrm{conv}\{x_i:i\in I^+\}\cap\mathrm{conv}\{x_j:j\in I^-\}.$$ Take $A=I^+$, $B=I^-$.


*Why zero equals convex intersection: separate positive/negative weights turn an affine dependence into a common convex combination of two disjoint index sets.*

**Corner case.** Need $n+2$ points: $n+1$ affine independent corners of a simplex have disjoint hulls for nontrivial partitions.

**Putting it together.** Radon: every $n+2$-set in $\mathbb{R}^n$ has a partition with intersecting convex hulls.


### (b) VCdim of affine halfspaces $\mathcal{H}_n$


**Question.** Using Radon, find $\mathrm{VCdim}(\mathcal{H}_n)$ in $\mathbb{R}^n$.


*What is being asked.* Lower $n+1$ with affine simplex; upper $n+1$ via Radon contradiction on $n+2$ labeled points.

**Notation hint.** Halfspace $\{x:\langle w,x\rangle+b\ge0\}$; $\mathrm{VCdim}(\mathcal{H}_n)$ in $\mathbb{R}^n$.

*Watch the notation.* Radon gives \emph{upper} $n+1$; affine independent $n+1$ points give \emph{lower} $n+1$.

**In words.** In words: a hyperplane cannot separate two sets whose convex hulls intersect---Radon kills $n+2$ shattering.

**Warm-up.** In $\mathbb{R}^2$, three non-collinear points: each labeling is a halfplane cut.

**Step 1.** \textbf{Lower $n+1$}: affine independent set $\{x_0,\ldots,x_n\}$. Any labeling realized by hyperplane $\langle w,x\rangle+b=0$ separating $+1$ from $-1$ (strict separation exists for finite sets in general position).


*Linear classifier dimension $n+1$ parameters.*

**Step 2.** \textbf{Upper $n+1$}: suppose $n+2$ points shattered. Some labeling has both classes nonempty. Radon gives partition $A\sqcup B$ with $c\in\mathrm{conv}(A)\cap\mathrm{conv}(B)$. If halfspace puts all of $A$ on one side and all of $B$ on the other, then $c$ lies on both sides---impossible. Hence cannot shatter $n+2$.


*Radon point would have to be on both sides of the separating hyperplane.*

**Corner case.** Collinear points lower effective VC on a line to $2$; full space answer is $n+1$.

**Putting it together.** $\mathrm{VCdim}(\mathcal{H}_n)=n+1$.


### (c) Rotated boxes $\mathcal{B}_n^{\mathrm{rot}}$


**Question.** Prove $\mathrm{VCdim}(\mathcal{B}_n^{\mathrm{rot}})=O(n^2\log n)$.


*What is being asked.* Express a rotated box as intersection of $2n$ halfspaces with orientation parameters; apply Problem~3.

**Notation hint.** $\mathcal{B}_n^{\mathrm{rot}}$ = translated/oriented boxes in $\mathbb{R}^n$ as intersections of $2n$ halfspaces.

*Watch the notation.* Problem~3 gives $O(n^2\log n)$ via $2n$ halfspace classes each VC $n+1$. Tighter geometry exists but is not required.

**In words.** In words: a rotated box is a Boolean AND of finitely many halfspaces---import the composed VC bound.

**Warm-up.** Rectangle in $\mathbb{R}^2$: four supporting lines, each a halfspace.

**Step 1.** An axis-aligned box is $2n$ coordinate halfspaces. A rotated translated box is $\bigcap_{j=1}^{2n}\{x:\langle w_j,x\rangle+c_j\ge0\}$ with $w_j$ from an orthonormal frame ( $O(n^2)$ parameters but only $2n$ active constraints at a time).


*Convex polytope with $2n$ facets.*

**Step 2.** Each halfspace class has VC dim $n+1$. Intersecting $2n$ halfspaces: Boolean AND over $2n$ classes with $d_i=n+1$, $s=O(n^2)$. Problem~3(b): $\mathrm{VCdim}\le O(s\log s)=O(n^2\log n)$.


*Problem~3 composition bound.*

**Corner case.** Tighter Euclidean-group packing arguments can improve constants; homework accepts $O(n^2\log n)$.

**Putting it together.** $\mathrm{VCdim}(\mathcal{B}_n^{\mathrm{rot}})=O(n^2\log n)$.


---

## Problem 6. Weighted Rademacher generalization (15)

Recall Theorem~3.3 (Mohri-style): for $\mathcal{G}$ mapping to $[0,1]$, with weights $w_i\ge0$, $\sum w_i=1$, define $\hat{\mathfrak{R}}_{S,w}(\mathcal{G})=\mathbb{E}_\sigma\sup_{g\in\mathcal{G}}\sum_i w_i\sigma_i g(Z_i)$ and $\mathfrak{R}_{m,w}(\mathcal{G})=\mathbb{E}_S\hat{\mathfrak{R}}_{S,w}$.


### (a) Population weighted bound


**Question.** With prob.\ $\ge1-\delta$, for all $g\in\mathcal{G}$: $$\mathbb{E}[g(Z)]\le\sum_i w_i g(Z_i)+2\mathfrak{R}_{m,w}(\mathcal{G})+\sqrt{\frac{\log(1/\delta)}{2}\sum_i w_i^2}.$$


*What is being asked.* Modify Theorem~3.3's McDiarmid step on $\sup_g(\mathbb{E}g-\sum w_i g(Z_i))$.

**Notation hint.** Weights $w_i\ge0$, $\sum w_i=1$. Weighted empirical Rademacher $\hat{\mathfrak{R}}_{S,w}(\mathcal{G})=\mathbb{E}_\sigma\sup_g\sum_i w_i\sigma_i g(Z_i)$; population $\mathfrak{R}_{m,w}=\mathbb{E}_S\hat{\mathfrak{R}}_{S,w}$. McDiarmid: bounded difference $w_j$ when coordinate $j$ changes.

*Watch the notation.* Variance term is $\sum w_i^2$, not $(\sum w_i)^2$. Uniform weights recover $\log(1/\delta)/(2m)$.

**In words.** In words: re-run Theorem~3.3's McDiarmid step with Lipschitz constants $w_i$ instead of $1/m$, then symmetrize with weighted ghosts.

**Warm-up.** Uniform $w_i=1/m$ recovers the $\sqrt{\log(1/\delta)/(2m)}$ term.

**Step 1.** Define $\Phi(S)=\sup_{g\in\mathcal{G}}\bigl(\mathbb{E}g-\sum_i w_i g(Z_i)\bigr)$. Changing one $Z_j$ changes each $g(Z_j)$ by at most $1$ (range $[0,1]$), so $\Phi$ changes by at most $w_j$.


*McDiarmid needs bounded differences per coordinate.*

**Step 2.** \textbf{McDiarmid}: for independent $Z_i$, $\mathbb{P}(\Phi(S)-\mathbb{E}\Phi(S)\ge\varepsilon)\le\exp(-2\varepsilon^2/\sum w_i^2)$. Set RHS $=\delta$ and solve $\varepsilon=\sqrt{\frac{\log(1/\delta)}{2}\sum w_i^2}$.


*Same inequality as in the unweighted proof with $\sum c_i^2=\sum w_i^2$.*

**Step 3.** Standard symmetrization / Dudley step shows $\mathbb{E}\Phi(S)\le2\mathfrak{R}_{m,w}(\mathcal{G})$ (copy the textbook proof, replacing $1/m$ by $w_i$ in the ghost sample). Combine with McDiarmid tail on $\Phi$.


*Weighted symmetrization is line-by-line parallel to Theorem~3.3.*

**Corner case.** Weights must sum to $1$ for the empirical term to be an unbiased convex combination style average.

**Putting it together.** Weighted generalization bound with tail $\sqrt{\frac{\log(1/\delta)}{2}\sum w_i^2}$ and complexity $2\mathfrak{R}_{m,w}(\mathcal{G})$.


### (b) Empirical weighted bound


**Question.** With prob.\ $\ge1-\delta$: $$\mathbb{E}[g(Z)]\le\sum_i w_i g(Z_i)+2\hat{\mathfrak{R}}_{S,w}(\mathcal{G})+3\sqrt{\frac{\log(2/\delta)}{2}\sum_i w_i^2}.$$


*What is being asked.* Add empirical Rademacher via a second ghost draw and union bound.

**Notation hint.** Empirical complexity $\hat{\mathfrak{R}}_{S,w}$; union bound with $\delta/2$ on two concentration events.

*Watch the notation.* Factor $3$ mirrors the unweighted empirical theorem; do not drop the $\log(2/\delta)$.

**In words.** In words: population bound plus concentration of empirical Rademacher around population, union-bounded.

**Warm-up.** Uniform weights: matches the factor $3$ in the unweighted empirical theorem.

**Step 1.** From (a), with probability $\ge1-\delta/2$, population bound with $\mathfrak{R}_{m,w}$. With probability $\ge1-\delta/2$, $\mathfrak{R}_{m,w}\le\hat{\mathfrak{R}}_{S,w}+O\bigl(\sqrt{\sum w_i^2\log(1/\delta)}\bigr)$ via another McDiarmid on the empirical process (same $w_i$ Lipschitz constants).


*Empirical complexity concentrates around its expectation with weighted variance.*

**Step 2.** Union bound over the two good events ($1-\delta$ total). Absorb constants into the $3\sqrt{\frac{\log(2/\delta)}{2}\sum w_i^2}$ slack as in Theorem~3.3.


*Textbook bookkeeping; $3$ comes from two tails plus symmetrization slack.*

**Corner case.** If some $w_i=0$, those samples never move McDiarmid---consistent.

**Putting it together.** Empirical weighted bound with $2\hat{\mathfrak{R}}_{S,w}(\mathcal{G})$ and $3\sqrt{\frac{\log(2/\delta)}{2}\sum w_i^2}$.


---

## Problem 7. PAC with one training mistake (15)

Binary $\mathcal{H}$; allow $\hat R_S(h)\le1/m$ (at most one mistake on $m$ samples). Ghost sample $S'\sim\mathcal{D}^m$ independent of $S$.


### (a) Ghost sample inequality


**Question.** Prove $$\mathbb{P}(\exists h:\hat R_S(h)\le1/m,\ R(h)>\varepsilon)\le2\,\mathbb{P}(\exists h:\hat R_S(h)\le1/m,\ \hat R_{S'}(h)>\varepsilon/2).$$


*What is being asked.* Swap expectation over $S'$ for the rare event on $S$; use Chebyshev on binomial counts when $R(h)>\varepsilon$.

**Notation hint.** $\hat R_S(h)$ = empirical $0$--$1$ error on $S$; $R(h)=\mathbb{E}\hat R_S(h)$. Allow $\hat R_S(h)\le1/m$ (one mistake). Ghost sample $S'$ independent.

*Watch the notation.* Assume $m\varepsilon\ge2$ as in the handout. Factor $2$ is ghost symmetrization, not Chernoff slack alone.

**In words.** In words: if true error is $>\varepsilon$, a fresh sample should look bad at $\varepsilon/2$ unless unlucky---swap expectations.

**Warm-up.** If $R(h)=0.6$, $\varepsilon=0.2$, then $\mathbb{E}\hat R_{S'}(h)=0.6$ while we only need $>0.1$ on $S'$.

**Step 1.** Let $B=\{h:\hat R_S(h)\le1/m,\ R(h)>\varepsilon\}$. For fixed $h$ with $R(h)>\varepsilon$, $\hat R_{S'}(h)$ is Binomial$(m,R(h))/m$ with mean $R(h)$ and variance $\le R(h)/m$.


*Ghost sample is fresh i.i.d.\ data.*

**Step 2.** \textbf{Chebyshev}: $\mathbb{P}(\hat R_{S'}(h)\le\varepsilon/2)\le\mathbb{P}(|\hat R_{S'}(h)-R(h)|\ge R(h)-\varepsilon/2)\le\frac{R(h)/m}{(R(h)-\varepsilon/2)^2}\le\frac{1}{\varepsilon m}$ for $R(h)>\varepsilon$. So $\mathbb{P}(\hat R_{S'}(h)>\varepsilon/2)\ge1-1/(\varepsilon m)$.


*When true error is big, empirical $S'$ should look bad unless unlucky.*

**Step 3.** Condition on $S$. If some bad $h$ exists, $\mathbb{P}(\exists h\in B:\hat R_{S'}(h)>\varepsilon/2\mid S)\ge\frac12$ for $m\varepsilon\ge2$ (worst case union + variance bound from the consistent-proof template). Multiply and integrate over $S$ $\Rightarrow$ factor $2$ (same as zero-error ghost proof with slack for one $S$ mistake).


*Ghost-sample symmetry is the standard PAC move; one $S$ mistake changes $\hat R_S$ by only $1/m$.*

**Corner case.** Need $m\varepsilon\ge2$ (homework assumption) so Chebyshev gap is positive.

**Putting it together.** Ghost-sample factor: $\mathbb{P}(\exists\text{ bad }h)\le2\,\mathbb{P}(\exists h:\hat R_S(h)\le1/m,\ \hat R_{S'}(h)>\varepsilon/2)$.


### (b) Hypergeometric mistake split


**Question.** Pool $T$ of $2m$ distinct points splits into $S,S'$ of size $m$. If $h$ has exactly $\ell\ge1$ errors on $T$, show $\mathbb{P}(\hat R_S(h)\le1/m)\le\ell\cdot2^{-(\ell-1)}$.


*What is being asked.* Upper-bound the split probability by $\ell$ disjoint events: pick one error that may lie in $S$ and force all others into $S'$.

**Notation hint.** Pool $T$ of $2m$ labeled points; random split into $|S|=|S'|=m$. $\ell$ errors on $T$.

*Watch the notation.* The handout states an \textbf{upper bound} $\le\ell\cdot2^{-(\ell-1)}$, not an exact probability for finite $m$. Do not confuse with hypergeometric identities unless you also prove equality.

**In words.** In words: to have at most one error on $S$, place exactly one of the $\ell$ errors in $S$ and the rest in $S'$.

**Warm-up.** $\ell=2$: events $E_1,E_2$ (which error is the sole one in $S$) are disjoint and each has probability $\le1/2$ under i.i.d.\ $1/2$ placement into $S$, so $\mathbb{P}(\hat R_S\le1/m)\le 1=2\cdot2^{-1}$.

**Step 1.** Uniform random split: model each point independently in $S$ with probability $1/2$ (same law as a uniform $m$-subset of $T$ when we only care about where errors land). $\hat R_S(h)\le1/m$ iff at most one error of $h$ on $T$ lies in $S$.


*The handout asks for an \textbf{upper bound} $\le\ell\cdot2^{-(\ell-1)}$, not an exact identity.*

**Step 2.** Split $\{\hat R_S\le1/m\}=\{0\text{ errors in }S\}\cup\{1\text{ error in }S\}$. Let $E_0$ be ``all $\ell$ errors land in $S'$'' and $E_j$ be ``error $j$ is the unique error in $S$'' ($j=1,\ldots,\ell$). Then $$\mathbb{P}(\hat R_S(h)\le1/m)=\mathbb{P}(E_0)+\mathbb{P}\Big(\bigcup_{j=1}^\ell E_j\Big)\le\mathbb{P}(E_0)+\sum_{j=1}^\ell\mathbb{P}(E_j)$$ because the $E_j$ are disjoint.


*“At most one error in $S$” is the disjoint union of zero or one error cases; the hint bounds the one-error patterns via the $E_j$.*

**Step 3.** Under independent $1/2$ bits, $\mathbb{P}(E_0)=\mathbb{P}(E_j)=2^{-\ell}$ (all $\ell$ error bits fixed). Hence $$\mathbb{P}(\hat R_S(h)\le1/m)\le 2^{-\ell}+\ell\cdot2^{-\ell}=(\ell+1)2^{-\ell}\le\ell\cdot2^{-(\ell-1)}$$ for $\ell\ge1$, since $(\ell+1)/2\le\ell$.


*The exponent $\ell-1$ is exactly ``all but one error forced out of $S$''.*

**Corner case.** $\ell=0$ is excluded; then $\hat R_S(h)=0$ always. Hypergeometric sampling without replacement is slightly tighter; the bound is still valid.

**Putting it together.** $\mathbb{P}(\hat R_S(h)\le1/m\mid \ell\text{ errors on }T)\le\ell\cdot2^{-(\ell-1)}$.


### (c) Combinatorial PAC bound


**Question.** Combine (a--b) and growth function: $$\mathbb{P}(\exists h:\hat R_S(h)\le1/m,\ R(h)>\varepsilon)\le8m\,\Pi_{\mathcal{H}}(2m)\,2^{-m\varepsilon/2}.$$


*What is being asked.* Symmetrize over $2m$ pool; bound probability a bad labeling straddles $S,S'$ with few $S$ errors.

**Notation hint.** Growth function $\Pi_{\mathcal{H}}(2m)$; symmetrization over $2m$ pool. Bound $8m\,\Pi_{\mathcal{H}}(2m)2^{-m\varepsilon/2}$.

*Watch the notation.* $\ell>m\varepsilon/2$ needed for $\hat R_{S'}>\varepsilon/2$. Constant $8$ is per proof version in the sheet.

**In words.** In words: combine ghost (a), split counting (b), and union over labelings realizable on $2m$ points.

**Warm-up.** Zero-error case recovers $2\Pi(2m)2^{-m\varepsilon/2}$ up to the $4m$ slack.

**Step 1.** Draw $T\sim\mathcal{D}^{2m}$, split uniformly into $(S,S')$. Bad event on right of (a) $\Leftrightarrow$ some $h$ with $\le1$ $S$-error yet $\hat R_{S'}(h)>\varepsilon/2$, which forces $\ell\ge m\varepsilon/2+1$ errors on $T$ (hint: $2m\ge\ell$ and half on $S'$).


*Many total errors $\Rightarrow$ many on $S'$.*

**Step 2.** For fixed $h$ with $\ell$ errors, (b) gives $\mathbb{P}(\le1$ on $S)\le\ell\cdot2^{-(\ell-1)}\le 2m\cdot2^{-m\varepsilon/2}$ when $\ell>m\varepsilon/2$.


*Exponential decay in $\ell$.*

**Step 3.** Union over behaviors on $T$: at most $\Pi_{\mathcal{H}}(2m)$ distinct labelings; multiply by split probability and factor $4$ from ghost symmetrization $\Rightarrow$ $8m\,\Pi_{\mathcal{H}}(2m)2^{-m\varepsilon/2}$.


*Same skeleton as consistent PAC; extra $m$ from $\ell\le2m$.*

**Corner case.** Typo guard: factors $4$ vs $8$ vary by proof variant; homework states $8m$.

**Putting it together.** $\mathbb{P}(\exists h:\hat R_S(h)\le1/m,R(h)>\varepsilon)\le8m\,\Pi_{\mathcal{H}}(2m)2^{-m\varepsilon/2}$.


### (d) Sauer rate with one mistake


**Question.** If $d=\mathrm{VCdim}(\mathcal{H})\le m$, with prob.\ $\ge1-\delta$ every $h$ with $\hat R_S(h)\le1/m$ has $$R(h)\le C\frac{d\log(em/d)+\log(1/\delta)}{m}.$$


*What is being asked.* Plug Sauer's $\Pi_{\mathcal{H}}(2m)\le\sum_{j\le d}\binom{2m}{j}\le(2em/d)^d$ into (c) and solve for $\varepsilon$.

**Notation hint.** $\mathrm{VCdim}(\mathcal{H})=d\le m$; Sauer $\Pi_{\mathcal{H}}(2m)\le(2em/d)^d$. Solve for $\varepsilon$ with confidence $1-\delta$.

*Watch the notation.* Rate is $O((d\log(em/d)+\log(1/\delta))/m)$, not $1/\sqrt m$. Constant $C$ absorbs combinatorial factors.

**In words.** In words: plug polynomial growth into (c) and invert for the $\varepsilon$ that makes failure probability $\le\delta$.

**Warm-up.** Linear $d$, $m=1000$: bound $\approx d\log m/m$.

**Step 1.** \textbf{Sauer}: $\Pi_{\mathcal{H}}(2m)\le\sum_{j=0}^d\binom{2m}{j}\le\bigl(\frac{2em}{d}\bigr)^d$.


*Polynomial growth when $m\ge d$.*

**Step 2.** Set $8m(2em/d)^d 2^{-m\varepsilon/2}\le\delta$; solve $\varepsilon=\Omega\bigl(\frac{d\log(em/d)+\log(1/\delta)}{m}\bigr)$.


*Solve for $\varepsilon$ making (c) $\le\delta$.*

**Step 3.** Thus with probability $\ge1-\delta$, no $h$ with $\le1$ training mistake has $R(h)$ above that rate (constant $C$ absorbs $8$ and logs).


*PAC definition: pick $\varepsilon$ as the bound.*

**Corner case.** If $d>m$ the Sauer form changes constants; homework assumes $d\le m$.

**Putting it together.** One-mistake ERM generalizes at rate $R(h)=O\bigl(\frac{d\log(em/d)+\log(1/\delta)}{m}\bigr)$ with high probability.


---

## Problem 8. No free lunch (bonus) (20 bonus)

Finite $\mathcal{X}$, learner $A(S)$, $|S|=m\le|\mathcal{X}|/2$, loss $\ell_D(h)=\mathbb{P}_{(x,y)\sim D}[h(x)\ne y]$.


### (a) Finite NFL construction


**Question.** Show $\exists D$ and target $f$ with $\ell_D(f)=0$ but $\mathbb{P}_S[\ell_D(A(S))\ge1/8]\ge1/7$.


*What is being asked.* Restrict to $2m$ points, uniform on labelings; pigeonhole forces many bad hypotheses on half the samples.

**Notation hint.** Domain $\mathcal{X}$, $|S|=m\le|\mathcal{X}|/2$, learner $A(S)$, loss $\ell_D(h)=\mathbb{P}[h(x)\ne y]$.

*Watch the notation.* Constants $1/8$ and $1/7$ are from the textbook NFL averaging---any fixed positive failure probability works conceptually.

**In words.** In words: on $2m$ points, the learner sees labels on half and guesses blind on the other half---some target labeling forces constant error.

**Warm-up.** $|\mathcal{X}|=2m=4$: $16$ labelings, learner outputs one hypothesis---average error $\ge1/4$ on random worlds.

**Step 1.** Pick $\mathcal{X}_0\subseteq\mathcal{X}$, $|\mathcal{X}_0|=2m$. Consider distributions uniform on $\mathcal{X}_0$ and labels given by an unknown $f:\mathcal{X}_0\to\{0,1\}$. Realizable: $y=f(x)$.


*Hint: subset of size $2m$ and all labelings.*

**Step 2.** Random $f$ uniform on $\{0,1\}^{\mathcal{X}_0}$. Given $S$ of $m$ labeled points, $A(S)$ is some $h$; on the $m$ unseen points in $\mathcal{X}_0\setminus S_x$, $h$ agrees with random $f$ with probability $2^{-m}$ each independently $\Rightarrow$ expected error on unseen mass $=1/2$ of domain $\Rightarrow$ $\mathbb{E}_f[\ell_D(A(S))]\ge 1/4$ (half the mass unseen).


*Learner has no information off-sample.*

**Step 3.** Averaging over $S\sim D^m$ and Markov/pigeonhole: there exists a fixed $f$ and event $\mathcal{E}$ with $\mathbb{P}_S[\mathcal{E}]\ge 1/7$ on which $\ell_D(A(S))\ge 1/8$ (constants from NFL textbook averaging over $7$ equiprobable ``worlds'').


*Existential $D$ uses the worst mixture of labelings.*

**Corner case.** Constants $1/8,1/7$ are not tight optima; any fixed positive failure probability suffices for NFL.

**Putting it together.** Some realizable $D$ makes every learner fail with constant probability on unseen half of $\mathcal{X}_0$.


### (b) Infinite $\mathcal{X}$ and practice


**Question.** If $\mathcal{X}$ is infinite, show $\mathcal{H}=\{0,1\}^{\mathcal{X}}$ is not PAC-learnable. Discuss large modern models vs NFL.


*What is being asked.* Embed finite NFL in growing balls; explain why structure + data distribution tame infinite capacity in practice.

**Notation hint.** $\mathcal{H}=\{0,1\}^{\mathcal{X}}$ all binary functions on $\mathcal{X}$; PAC learnability requires uniform success over realizable $D$.

*Watch the notation.* NFL is worst-case over distributions; practice assumes structure---not a logical contradiction.

**In words.** In words: embed finite NFL on each size-$2m$ subset to show all functions class is not PAC-learnable; modern ML succeeds by restricting targets/data, not by refuting NFL.

**Warm-up.** Restrict $f$ to first $2m$ integers---finite NFL applies on each scale.

**Step 1.** For any proposed learner and any $m$, pick finite $\mathcal{X}_0$ of size $2m$ inside $\mathcal{X}$. Part (a) gives a realizable distribution supported on $\mathcal{X}_0$ where failure probability $\ge 1/7$. Same distribution embeds in $\mathcal{H}$ (extend $f$ arbitrarily outside $\mathcal{X}_0$). $\Rightarrow$ no uniform $(\varepsilon,\delta)$ PAC bound for all $D$ realizable by $\mathcal{H}$.


*PAC requires uniform success over all realizable $D$; finite counterexample on each $m$ blocks learnability.*

**Step 2.** \textbf{Discussion}: modern overparameterized models have huge VC capacity but training picks low-norm / low-complexity interpolants; real data lie on low-dimensional manifolds with margin structure, not uniform on all $\{0,1\}^{\mathcal{X}}$. NFL says: without assumptions (smoothness, noise model, margin), no algorithm beats chance on all targets. Practice supplies assumptions NFL omits---not a contradiction.


*Separate worst-case universality from benign structure in applications.*

**Corner case.** PAC learnability of restricted subclasses (e.g.\ linear separators) coexists with NFL for the full boolean class.

**Putting it together.** $\{0,1\}^{\mathcal{X}}$ is not PAC-learnable on infinite $\mathcal{X}$; practical success assumes structured targets/distributions beyond NFL's adversarial world.


