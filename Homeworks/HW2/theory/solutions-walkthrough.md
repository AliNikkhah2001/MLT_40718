# MLT 40718 · Machine Learning Theory — Homework 2 theory solutions

*Fall 1405 · Sharif CE*

Homework 2 in full walkthrough form: PAC learning without VC machinery (Problem 1), empirical Rademacher complexity on thresholds and intervals (Problem 2), growth functions and tree-cut classes (Problem 3), geometric VC dimensions (Problem 4), Radon and halfspaces (Problem 5), weighted Rademacher bounds (Problem 6), one training mistake (Problem 7), and the no-free-lunch bonus (Problem 8). Each subpart orients first, warms up on a toy case, derives steps with italic reasons, checks a corner, and boxes the takeaway. Named tools (Sauer, McDiarmid, Chebyshev, reflection principle, ghost sample, etc.) are stated with their formula in the same step where they are used. Optional “Further” lines go beyond what is asked.


---

## Problem 1. PAC learning: disks, triangles, boxes, interval unions (10)

For each concept class $\mathcal{C}$ we must give a realizable PAC learner and a sample-size bound in $\varepsilon,\delta$. Restriction: **no VC-dimension arguments**. The tools used are the elementary ones: “a fixed region of mass $\ge\varepsilon$ must be hit” (probability $(1-\varepsilon)^m\le e^{-\varepsilon m}$), a union bound over finitely many fixed regions, and, for (b) and (d), a union bound over which few sample points the learner remembers (sample compression), never over a class that depends on the sample.


### (a) Origin-centered disks in $\mathbb{R}^2$


**Question.** Show $\mathcal{C}=\{B_r(0):r>0\}$ (closed disks about the origin) is PAC-learnable. Give algorithm and $m(\varepsilon,\delta)$.


*What is being asked.* Restate: the target is a closed disk $\{x:\|x\|\le R^\star\}$ about the origin with unknown radius $R^\star$. I see i.i.d. labeled points and must output a disk with error $\le\varepsilon$, with probability $\ge1-\delta$, from a number of samples I can write in $\varepsilon,\delta$. No VC allowed, so the argument has to be a direct one.

**Notation hint.** Disk $B_r(0)=\{x\in\mathbb{R}^2:\|x\|\le r\}$; hypothesis $h_r(x)=\mathbf{1}\{\|x\|\le r\}$. PAC parameters $\varepsilon\in(0,1)$ (target error), $\delta\in(0,1)$ (failure probability). $R(h)=\mathbb{P}_{x\sim D}(h(x)\ne y)$ is the true error. Realizable: labels come from some $C^\star\in\mathcal{C}$, here radius $R^\star$.

*Watch the notation.* $\hat r$ is the learned radius, $R^\star$ the true one—do not swap. “No VC” means no VC dimension, no Sauer, no growth function in Problem 1. The region we need the sample to hit is defined from $D$ and $R^\star$, never from the sample.

**In words.** In words: learn the radius of a circle about the origin from labeled points. The learner takes the farthest positive point. Any mistake is mass in the thin ring between $\hat r$ and the true radius, and the chance that $m$ random points all miss a ring of mass $\varepsilon$ is $(1-\varepsilon)^m$.

**Warm-up.** True radius $R^\star=5$. Sample positives at distances $3$ and $4$, a negative at distance $6$. The learner outputs $\hat r=4$. Every point with $\|x\|\le4$ is correct, every point beyond $5$ is correct, so the only possible mistakes are $+1$ points with $4<\|x\|\le5$: the thin ring the sample did not reach.

**Step 1.** Hypotheses $h_r(x)=\mathbf{1}\{\|x\|\le r\}$, target $h_{R^\star}$. **Learner:** $\hat r=\max\{\|x\|:(x,1)\in S\}$ (and $\hat r=0$ if no positive was drawn). Every positive lies in $B_{R^\star}$, so $\hat r\le R^\star$, i.e. $h_{\hat r}\subseteq h_{R^\star}$.


*Why the max over positives: it is the smallest disk still containing every positive I saw. And a disk inside the true disk can never call a true negative positive.*

**Step 2.** So $h_{\hat r}$ has no false positives, and its false negatives are exactly the ring $\{\hat r<\|x\|\le R^\star\}$: $$R(h_{\hat r})=\mathbb{P}\bigl(\hat r<\|X\|\le R^\star\bigr).$$


*I am just reading off where the two indicator functions differ.*

**Step 3.** **Missing a region.** If a fixed set $A$ has $\mathbb{P}(X\in A)\ge\varepsilon$, then all $m$ i.i.d. draws miss $A$ with probability $(1-\mathbb{P}(A))^m\le(1-\varepsilon)^m\le e^{-\varepsilon m}$. To use this, fix (using $D$ only, not the sample) $r_\varepsilon$ = the smallest radius with $\mathbb{P}(r_\varepsilon<\|X\|\le R^\star)\le\varepsilon$ (it exists: the ring mass is non-increasing and right-continuous in $r$). For $r<r_\varepsilon$ the ring has mass $>\varepsilon$, so letting $r\uparrow r_\varepsilon$ the set $A_\varepsilon=\{r_\varepsilon\le\|x\|\le R^\star\}$ has mass $\ge\varepsilon$.


*The sample is i.i.d., so “all $m$ miss $A$” is a product of $m$ independent events. $A_\varepsilon$ is fixed before sampling; that is what makes the product legal.*

**Step 4.** If $R(h_{\hat r})>\varepsilon$ then $\hat r<r_\varepsilon$ (for $\hat r\ge r_\varepsilon$ the ring mass is $\le\varepsilon$), so no positive landed in $A_\varepsilon\subseteq B_{R^\star}$, so no sample point at all landed in $A_\varepsilon$. Hence $$\mathbb{P}\bigl(R(h_{\hat r})>\varepsilon\bigr)\le e^{-\varepsilon m}\le\delta\quad\text{once}\quad m\ge\tfrac1\varepsilon\ln\tfrac1\delta.$$


*Bad $\Rightarrow$ the sample never reached the outer shell $A_\varepsilon$; that event is exponentially unlikely.*

**Corner case.** Without realizability (noisy labels) one outlier positive would inflate $\hat r$ and the argument dies, so realizability is exactly what gives $\hat r\le R^\star$. The bound does not care about $D$: atoms on a circle or a heavy ring are all fine, because $r_\varepsilon$ is defined from $D$ itself. Dependence on $\varepsilon$ is only $1/\varepsilon$.

**Putting it together.** Learner: $\hat r$ = largest norm among positive examples. $\mathbb{P}(R(h_{\hat r})>\varepsilon)\le e^{-\varepsilon m}$, so $m\ge\frac1\varepsilon\ln\frac1\delta$ samples give error $\le\varepsilon$ with probability $\ge1-\delta$.

**Further.** Same “a fixed region of mass $\ge\varepsilon$ must be hit” trick is the whole proof for boxes in (c); when the bad region is not unique we need a union bound over many candidate regions (compression, (b) and (d)).


### (b) Right triangles on the positive axes


**Question.** PAC-learn $\mathcal{C}=\{\Delta(a,b):a,b>0\}$ where $\Delta(a,b)$ is the triangle with vertices $(0,0),(a,0),(0,b)$ and legs on the $+$axes.


*What is being asked.* Restate: the target is a triangle with vertices $(0,0),(a^\star,0),(0,b^\star)$, i.e. the region of the first quadrant under a line with intercepts $a^\star,b^\star$ on the two axes. I need a learner (any rule I can describe) whose output has error $\le\varepsilon$ w.p. $\ge1-\delta$, again without VC. The catch: unlike disks and boxes there is no “tightest triangle” around the positives.

**Notation hint.** Triangle $\Delta(a,b)$ with vertices $(0,0),(a,0),(0,b)$; inside the first quadrant iff $x/a+y/b\le1$. I use $u=1/a$, $v=1/b$ so the test is the linear $ux+vy\le1$. $\gamma$ = margin in the LP. $c=|I|\le3$ = number of remembered sample points; $z=(\gamma,u,v)$ the LP variable; $\hat z$ its lexicographically best point (largest $\gamma$, then smallest $u$, then smallest $v$). Same $(\varepsilon,\delta)$ as (a).

*Watch the notation.* Legs lie on the *positive* axes only, right angle at the origin. The intersection of two such triangles is *not* a triangle, and coordinatewise maxima of positives need not even give a triangle containing them. Strict inequality for negatives vs. $\le$ for positives is deliberate.

**In words.** In words: in the $(u,v)$ plane every sample point is a linear constraint, so I can solve an LP for the “most central” consistent triangle. That LP optimum is determined by three sample points, and fresh points are an independent test of those three, which gives the $(m+1)^3(1-\varepsilon)^{m-3}$ bound.

**Warm-up.** Positives $(1,2)$ and $(2,1)$. A tempting rule takes coordinatewise maxima, $\hat a=\hat b=2$, but the triangle $x/2+y/2\le1$ does *not* contain $(1,2)$ ($1/2+1=1.5>1$). A triangle that does contain both needs e.g. $u=1/3.5,v=1/3.5$ i.e. $a=b=3.5$ (check: $1/3.5+2/3.5=0.857\le1$). Also: two such triangles $\Delta(3,1)$ and $\Delta(1,3)$ both contain $(0.5,0.5)$, yet their intersection is not a triangle, so “smallest consistent triangle” is not defined.

**Step 1.** Put $u=1/a,\ v=1/b$ and $T_\theta=\{(x,y):x,y\ge0,\ ux+vy\le1\}$ with $\theta=(u,v)\in(0,\infty)^2$; target $\theta^\star$. A sample is *consistent* with $\theta$ iff positives satisfy $ux+vy\le1$ and negatives *inside the quadrant* satisfy $ux+vy>1$. A negative outside the quadrant is labelled negative by every triangle, so it is automatically fine and gives no constraint at all. $\theta^\star$ is consistent, so the consistent set is nonempty.


*In $(u,v)$ the conditions are linear, so the set of consistent triangles is a convex region, even though the triangles themselves have no smallest member.*

**Step 2.** **Learner (max-margin LP).** Solve the 3-variable LP $$\max\ \gamma\quad\text{s.t.}\quad u\ge\gamma,\ v\ge\gamma,\ \gamma\le1,$$ $$ux+vy\le1-\gamma\ \ (\text{positives}),\qquad ux+vy\ge1+\gamma\ \ (\text{negatives in the quadrant}),$$ break ties by smallest $u$, then smallest $v$, and output $T_{\hat\theta}$. It is feasible with $\gamma>0$: take $\theta=(1-\eta)\theta^\star$ with $\eta>0$ so small that the finitely many negatives still have $ux+vy>1$; then every positive has $ux+vy\le(1-\eta)\cdot1$, so a margin $\gamma>0$ exists. So the output is *strictly* consistent (no sample point on the boundary) and has $\hat u,\hat v>0$.


*Why a margin: if the output were allowed to touch a negative, then a heavy atom on that boundary would never be sampled away. Strictness is what lets the union-bound step (step 7) work for arbitrary $D$.*

**Step 3.** **Claim: the output is pinned by $\le3$ sample points.** Write $z=(\gamma,u,v)\in\mathbb{R}^3$. Every sample point inside the quadrant gives one closed half-space $G_k$ (positive: $ux+vy+\gamma\le1$; negative: $ux+vy-\gamma\ge1$), and $F=\{u\ge\gamma,\ v\ge\gamma,\ \gamma\le1\}$ does not involve the sample. Let $P(S)=F\cap\bigcap_kG_k$ (nonempty by step 2) and let $\hat z(S)$ be its *lexicographically best* point: largest $\gamma$, then smallest $u$, then smallest $v$. It exists: $\gamma\le1$, and $u,v\ge\gamma$, so each of the three stages is a linear program that is bounded and attains its optimum on a closed polyhedron. The learner outputs $T_{\hat\theta}$ with $\hat\theta=(\hat u,\hat v)$ read off from $\hat z(S)$. **Claim:** there is an index set $I$, $|I|\le3$, with $\hat z(S_I)=\hat z(S)$, where $\hat z(S_I)$ is the same lexicographic optimum computed from the points of $I$ only. Then $\hat\theta=\rho(S_I)$ for a fixed deterministic map $\rho$ (“solve this LP on $\le3$ labelled points”). The proof is steps 4–6 below.


*This is a sample-compression property: three points “remember” the whole answer. The claim is a Helly-type statement (an LP in $\mathbb{R}^3$ is decided by $3$ constraints), and I do not want to quote it, so I prove it next.*

**Step 4.** **Helly's theorem in $\mathbb{R}^3$, proved from Radon (Problem 5(a)).** If $K_0,\dots,K_N$ are convex sets in $\mathbb{R}^3$, $N+1\ge4$, and every $4$ of them share a point, then all of them share a point. *Proof*, by induction on $N+1$. For exactly $4$ sets there is nothing to prove. For $N+1\ge5$ sets: for each $i$ the other $N$ sets still satisfy the hypothesis, so by induction there is a point $p_i\in\bigcap_{j\ne i}K_j$. The $N+1\ge5=3+2$ points $p_0,\dots,p_N$ have, by Radon, a split $A\sqcup B$ of the indices and a point $c\in\mathrm{conv}\{p_i\}_{i\in A}\cap\mathrm{conv}\{p_i\}_{i\in B}$. Take any $K_j$. If $j\notin A$, every $p_i$ with $i\in A$ lies in $K_j$ (it lies in every set except its own), so $c\in\mathrm{conv}\{p_i\}_A\subseteq K_j$ by convexity. If $j\in A$ then $j\notin B$ and the same argument with $B$ gives $c\in K_j$. So $c$ lies in all the sets. We use the contrapositive: if finitely many convex sets have empty intersection, then some $4$ of them already have empty intersection.


*The trick is that the point $p_i$ “misses only $K_i$”, so after Radon's split every $K_j$ is missed by at most one of the two groups, and the group that does not miss it has a convex hull inside $K_j$.*

**Step 5.** **The tie-break is a tiny linear objective.** For $\epsilon>0$ put $c_\epsilon\cdot z=-\gamma+\epsilon u+\epsilon^2v$. *Fact:* if $P$ is a nonempty polytope (a bounded intersection of finitely many closed half-spaces) with lexicographically best point $\hat z$, then for every small enough $\epsilon>0$ the point $\hat z$ minimizes $c_\epsilon\cdot z$ over $P$. *Reason:* a linear function on a polytope is minimized at one of the finitely many vertices $w_1,\dots,w_N$. For a vertex $w\ne\hat z$ the number $c_\epsilon\cdot(w-\hat z)=(-\Delta\gamma)+\epsilon\,\Delta u+\epsilon^2\Delta v$ (differences $w-\hat z$) has a first nonzero coefficient, in the order $(-\Delta\gamma,\Delta u,\Delta v)$, that is positive because $\hat z$ is lexicographically best; for small $\epsilon$ the lowest-order term dominates, so this number is positive. Take $\epsilon$ below the finitely many thresholds: then every vertex $w\ne\hat z$ is strictly worse than $\hat z\in P$, so the minimum over $P$ (attained at a vertex) is attained at $\hat z$.


*Lexicographic order is what you get as $\epsilon\to0$ of the weights $1,\epsilon,\epsilon^2$: the first coordinate that differs decides. Finitely many vertices is what makes “small enough $\epsilon$” uniform.*

**Step 6.** **Proof of the claim.** Fix $R$ so large that the box $B_R=[-R,R]^3$ contains $\hat z(S)$ and the lexicographic optimum $\hat z_J$ of $F\cap\bigcap_{k\in J}G_k$ for each of the finitely many sub-collections $J$ of the sample constraints (all exist by the argument in the claim). Intersecting with $B_R$ does not change any of these optima (each stays in the box and was best in the bigger set), and now all sets are polytopes. Pick $\epsilon$ below the Fact's threshold for $P=P(S)\cap B_R$, so $\hat z=\hat z(S)$ minimizes $c_\epsilon$ over $P$. Consider the convex sets $K_0=\{z\in F\cap B_R:\ c_\epsilon\cdot z<c_\epsilon\cdot\hat z\}$ and $K_k=G_k\cap F\cap B_R$. Their common intersection is empty, because $\hat z$ is a minimizer. By Helly (contrapositive) some $4$ of them have empty intersection. Any $4$ sets $K_k$ without $K_0$ all contain $\hat z$, so the four are $K_0$ and at most $3$ sets $K_k$, $k\in I$ (if there are fewer than $4$ sets in all, simply take $I$ = every sample constraint). Hence $\hat z$ also minimizes $c_\epsilon$ over $P_I=F\cap B_R\cap\bigcap_{k\in I}G_k$. This holds for every small $\epsilon$, with $I$ depending on $\epsilon$; there are finitely many $I$, so one fixed $I$ works for a sequence $\epsilon_n\downarrow0$. For these $\epsilon_n$ (small enough for $P_I$ as well) the lexicographic optimum $\hat z_I$ of $P_I$ also minimizes $c_{\epsilon_n}$ over $P_I$ (the Fact), so $c_{\epsilon_n}\cdot(\hat z-\hat z_I)=0$ for infinitely many $\epsilon_n$. That is a polynomial of degree $\le2$ in $\epsilon$ with infinitely many roots, so all three coefficients vanish: $\gamma,u,v$ of $\hat z$ and $\hat z_I$ agree. So $\hat z(S_I)=\hat z_I=\hat z(S)$.


*Why it is believable: in $\mathbb{R}^3$ an optimum is cornered by at most $3$ tight walls, and Helly says that if no $3$ sample walls can already stop a better point, then the whole family cannot. (Numerical check on random samples of Uniform$[0,5]^2$ with target $(3,4)$: $\le3$ points always reproduced $\hat\theta$.)*

**Step 7.** **Union bound over the $\le3$ points.** Fix an index set $I$, $|I|\le3$, and let $h_I=T_{\rho(S_I)}$. Condition on $S_I$: now $h_I$ is a fixed triangle, and the other $m-|I|$ points are still i.i.d. draws independent of it. If $\mathrm{err}(h_I)>\varepsilon$, each of them is classified correctly with probability $<1-\varepsilon$, so all are correct with probability $\le(1-\varepsilon)^{m-3}$. The learner's output is consistent with all points, so if its error exceeds $\varepsilon$ then some $h_I$ with error $>\varepsilon$ is correct on everything outside $I$. There are $\le(m+1)^3$ sets $I$ (a set of size $\le3$ is a triple over $\{0,1,\dots,m\}$ after padding with $0$). Therefore $$\mathbb{P}\bigl(\mathrm{err}(T_{\hat\theta})>\varepsilon\bigr)\le(m+1)^3(1-\varepsilon)^{m-3}\le(m+1)^3e^{-\varepsilon(m-3)}.$$


*Why this is not cheating: no ghost sample, no growth function. The only random objects are $\le3$ “remembered” points and independent leftovers.*

**Step 8.** Solve for $m$. Using $\ln y\le y-1$ with $y=\varepsilon(m+1)/6$ gives $\ln(m+1)\le\ln\frac6\varepsilon+\frac{\varepsilon(m+1)}6$. So $3\ln(m+1)+\ln\frac1\delta\le3\ln\frac6\varepsilon+\frac{\varepsilon(m+1)}2+\ln\frac1\delta$, and $(m+1)^3e^{-\varepsilon(m-3)}\le\delta$ as soon as $$m\ \ge\ 7+\frac6\varepsilon\ln\frac6\varepsilon+\frac2\varepsilon\ln\frac1\delta .$$


*Routine: the right side is $O(\frac1\varepsilon(\ln\frac1\varepsilon+\ln\frac1\delta))$.*

**Corner case.** (i) The coordinatewise-maxima rule from the warm-up is wrong, not just loose. (ii) If there are no negatives the LP still returns a finite triangle (the constraint $u\ge\gamma$ forces $\hat u>0$). (iii) Points outside the first quadrant are always negatives for every triangle, so they never hurt. (iv) For disks and boxes the learner is a “tightest set”, so a simple one-region argument suffices; here the consistent triangles are a 2-parameter family, so we pay $\ln m$ via the union bound over the remembered points.

**Putting it together.** Learner: max-margin triangle in the $(1/a,1/b)$-plane, strictly consistent and determined by $\le3$ sample points. $\mathbb{P}(\mathrm{err}>\varepsilon)\le(m+1)^3e^{-\varepsilon(m-3)}\le\delta$ for $m\ge7+\frac6\varepsilon\ln\frac6\varepsilon+\frac2\varepsilon\ln\frac1\delta$.

**Further.** This is the Littlestone–Warmuth sample-compression bound (compression size $c=3$): error $\lesssim\frac{c\ln m+\ln(1/\delta)}m$. The same template is reused for interval unions in (d) with $c=2p$.


### (c) Axis-aligned boxes in $\mathbb{R}^n$


**Question.** PAC-learn $\mathcal{C}=\{\prod_{i=1}^n[a_i,b_i]: a_i\le b_i\}$.


*What is being asked.* Restate: target is an unknown axis-parallel box $B^\star=\prod_i[a_i^\star,b_i^\star]$ in $\mathbb{R}^n$. Learn it from i.i.d. labeled points; the answer should say how $n$ enters.

**Notation hint.** Box $B=\prod_{i=1}^n[a_i,b_i]$; $h_{\mathbf a,\mathbf b}(x)=\mathbf{1}\{\forall i: a_i\le x_i\le b_i\}$. Learner: $\hat a_i=\min$ positive $x_i$, $\hat b_i=\max$ positive $x_i$. Faces: $2n$ of them (low/high in each coordinate).

*Watch the notation.* Dimension $n$ enters through the number $2n$ of faces: the per-face mass is $\varepsilon/(2n)$ *and* there is a factor $2n$ from the union bound. Empty positive set is a degenerate corner case.

**In words.** In words: each coordinate is an interval-learning problem glued together. A bad box means some face stayed too far inside, and then a slab of mass $\ge\varepsilon/(2n)$ next to that face had no positive sample.

**Warm-up.** $n=2$, true box $[0,4]\times[0,3]$, positives at $(1,1),(3,2),(2,2.5)$. The tightest box is $[1,3]\times[1,2.5]$. It sits inside the true box, so all its mistakes are positives in the four L-shaped strips between the boxes.

**Step 1.** $h_{\mathbf a,\mathbf b}(x)=\mathbf{1}\{\forall i:\ a_i\le x_i\le b_i\}$. **Learner:** $\hat a_i=\min\{x_i:(x,1)\in S\}$, $\hat b_i=\max\{x_i:(x,1)\in S\}$ (tightest box around the positives; output $\varnothing$ if no positive sample appears). All positives lie in $B^\star$, so $\hat B\subseteq B^\star$: $\hat B$ has no false positives and its errors are $B^\star\setminus\hat B$.


*It is the smallest box containing every positive I saw, and it is inside the truth because the positives are.*

**Step 2.** **Slabs.** For each of the $2n$ faces (coordinate $i$, lower or upper side) let the slab be the part of $B^\star$ between the true face and a moving cut, and let $t$ be the smallest cut position whose slab has mass $\ge\varepsilon/(2n)$. So each of these $2n$ “extreme” slabs $L_j$ has $\mathbb{P}(L_j)\ge\varepsilon/(2n)$, while the *strictly smaller* slab (everything cut strictly closer to the face than $t$) has mass $\le\varepsilon/(2n)$ (each slab shorter than $t$ has mass $<\varepsilon/(2n)$, and the union of this increasing family has mass at most the limit).


*Exactly the quantile trick from (a), done face by face. Taking the *smallest* cut with mass $\ge\varepsilon/(2n)$ is what makes the inner slab small even if $D$ has atoms.*

**Step 3.** If every one of the $2n$ slabs $L_j$ contains a positive sample, then each face of $\hat B$ lies at least as far out as the corresponding cut, so $B^\star\setminus\hat B$ is contained in the union of the $2n$ strictly smaller slabs, with mass $\le2n\cdot\frac\varepsilon{2n}=\varepsilon$. Hence $\mathrm{err}(\hat B)>\varepsilon$ forces some slab to be empty, and $$\mathbb{P}(\mathrm{err}>\varepsilon)\le\sum_{j=1}^{2n}(1-\mathbb{P}(L_j))^m\le2n\,e^{-\varepsilon m/(2n)}.$$


*The union bound over $2n$ faces costs the factor $2n$ in front of the exponential; forgetting it (as “one face” arguments do) under-counts the failure probability.*

**Step 4.** Set $2n\,e^{-\varepsilon m/(2n)}\le\delta$: $$m\ \ge\ \frac{2n}{\varepsilon}\ln\frac{2n}{\delta}.$$


*Just solving the exponential for $m$.*

**Corner case.** If $\mathbb{P}(B^\star)<\varepsilon$ the error is $\le\mathbb{P}(B^\star)<\varepsilon$ whatever I output, so assume $\mathbb{P}(B^\star)\ge\varepsilon$; then all slabs exist, and if no positive is drawn all slabs are empty (already counted in the failure event). $B^\star$ may be unbounded in the sense that $D$ puts mass far out; nothing changes, slabs are defined from $D$. $n$ enters linearly (times a log), consistent with VC dimension $2n$ in Problem 4(d).

**Putting it together.** Tightest box around the positives; $\mathbb{P}(\mathrm{err}>\varepsilon)\le2n\,e^{-\varepsilon m/(2n)}$, so $m\ge\frac{2n}\varepsilon\ln\frac{2n}\delta$ suffices.

**Further.** Compare with Problem 4(d): $\mathrm{VCdim}(\mathcal{B}_n)=2n$ and the VC route gives $O(\frac{n\ln(1/\varepsilon)+\ln(1/\delta)}\varepsilon)$; the direct bound is within a log factor.


### (d) Unions of $\le p$ closed intervals on $\mathbb{R}$


**Question.** PAC-learn $\mathcal{C}=\bigcup_{j=1}^p[a_j,b_j]$ with $a_j\le b_j$.


*What is being asked.* Restate: the target is a union of at most $p$ closed intervals on the line; learn it from i.i.d. labeled points, no VC. Here the learner can be a simple brute force search; the whole point is to prove the bound correctly without a growth function.

**Notation hint.** Union $\bigcup_{j=1}^p[a_j,b_j]$ with $a_j\le b_j$. Remembered points $I\subseteq\{1,\dots,m\}$, $|I|\le2p$; $\rho$ rebuilds the set from them; $S_I$ = the sub-sample indexed by $I$.

*Watch the notation.* $p$ is the *maximum* number of intervals. The family of candidate sets depends on the sample, so you cannot union-bound over $|\mathcal{H}_S|$ with the same sample; the correct trick is to union-bound over the *indices* $I$ and use the other points as an independent test.

**In words.** In words: the learner draws as few intervals as the data forces, anchored at positive points. That set is determined by $2p$ sample points; the remaining points are fresh evidence that it is accurate, and there are only polynomially many choices of the remembered points.

**Warm-up.** $p=2$, true set $[0,1]\cup[3,4]$. Positives at $0.2,0.9,3.1,3.5$; negatives at $2$ and $5$. The consistent choice with endpoints on positive samples: $[0.2,0.9]\cup[3.1,3.5]$. Merging into $[0.2,3.5]$ would swallow the negative at $2$, so that candidate is rejected.

**Step 1.** **Learner.** Among all unions of $\le p$ intervals whose endpoints are positive sample points, output any one consistent with the whole sample (all positives inside, all negatives outside). Such a union exists: for each component $[a_j^\star,b_j^\star]$ of the truth keep $[\min,\max]$ of the positives inside it; the result lies inside the truth (so no negative is covered) and covers every positive, and it has $\le p$ intervals.


*Shrinking an interval to the extreme positives it contains never uncovers a positive and never gains a negative.*

**Step 2.** **It is pinned by $\le2p$ sample points.** Sort the endpoints $z_1\le z_2\le\dots\le z_{2q}$ ($q\le p$); the intervals are $[z_1,z_2],[z_3,z_4],\dots$ (disjoint after merging; a single point is $[z,z]$). List the endpoints with repetition (a one-point interval $[z,z]$ lists $z$ twice), so the output is $\rho(S_I)$ with $I\in\{0,1,\dots,m\}^{2p}$ an ordered $2p$-tuple of sample indices allowing repeats (for singletons $[x_k,x_k]$, with $0$ for unused slots) and $\rho$ a fixed deterministic map (sort the listed points and pair them two by two).


*This is the compression property: knowing the $\le2p$ endpoints is enough to rebuild the hypothesis.*

**Step 3.** **Union bound.** Fix $I$ with $|I|\le2p$ and $h_I=\rho(S_I)$; condition on $S_I$. Then $h_I$ is a fixed set and the other $m-|I|$ points are i.i.d. independent of it. If $\mathrm{err}(h_I)>\varepsilon$, all of them are correct w.p. $\le(1-\varepsilon)^{m-2p}$. The learner's output is consistent with everything, so bad output $\Rightarrow$ some $h_I$ with error $>\varepsilon$ is correct off $I$. There are $\le(m+1)^{2p}$ index lists (sequences of length $2p$ over $\{0,1,\dots,m\}$, $0$ = unused), hence $$\mathbb{P}(\mathrm{err}>\varepsilon)\le(m+1)^{2p}(1-\varepsilon)^{m-2p}\le(m+1)^{2p}e^{-\varepsilon(m-2p)}.$$


*The hypothesis space depends on the sample, so I may *not* write $|\mathcal{H}_S|\cdot e^{-\varepsilon m}$ directly (that would reuse the same sample to choose and to test). Conditioning on the $\le2p$ remembered points and testing on the rest repairs it.*

**Step 4.** Solve: with $c=2p$ and $\ln(m+1)\le\ln\frac{2c}\varepsilon+\frac{\varepsilon(m+1)}{2c}$, the right side is $\le\delta$ once $$m\ \ge\ 4p+1+\frac{4p}\varepsilon\ln\frac{4p}\varepsilon+\frac2\varepsilon\ln\frac1\delta .$$


*Same bookkeeping as (b) with $c=2p$ instead of $3$.*

**Corner case.** $p$ is only an upper bound on the number of intervals; fewer is fine (unused endpoints just are not remembered). A negative *between* two positives of the same true interval cannot occur in the realizable case, so the endpoints truly can be put at positives. For $p=1$ this gives the single interval class and $m=O(\frac1\varepsilon(\ln\frac1\varepsilon+\ln\frac1\delta))$.

**Putting it together.** Brute-force consistent union of $\le p$ intervals with endpoints at positive samples (compression size $2p$). $\mathbb{P}(\mathrm{err}>\varepsilon)\le(m+1)^{2p}e^{-\varepsilon(m-2p)}$, so $m\ge4p+1+\frac{4p}\varepsilon\ln\frac{4p}\varepsilon+\frac2\varepsilon\ln\frac1\delta$.

**Further.** Problem 4-style comparison: the class has VC dimension $2p$, so VC bounds give $O(\frac{p\ln(1/\varepsilon)+\ln(1/\delta)}\varepsilon)$; the compression bound is the same up to constants.


---

## Problem 2. Rademacher complexity: thresholds, monotonicity, intervals (15 (+5 bonus))

Nonempty classes $\mathcal{F},\mathcal{G}$ on $\mathcal{X}$ with finite empirical Rademacher complexities; empirical Rademacher $\hat{\mathfrak{R}}_S(\mathcal{F})=\frac1m\mathbb{E}_\sigma\sup_{f\in\mathcal{F}}\sum_i\sigma_i f(x_i)$. On $\mathcal{X}=[n]$, $S=(1,\ldots,n)$, thresholds $f_t(x)=\mathbf{1}\{x\le t\}$, monotone $\mathcal{M}$, intervals $\mathcal{I},\mathcal{I}_k$.


### (a) Convex hull


**Question.** Prove $\hat{\mathfrak{R}}_S(\mathrm{conv}(\mathcal{F}))=\hat{\mathfrak{R}}_S(\mathcal{F})$.


*What is being asked.* Show the supremum of a linear functional over $\mathrm{conv}(\mathcal{F})$ equals the max over extreme points $\mathcal{F}$.

**Notation hint.** $\mathrm{conv}(\mathcal{F})=\{\sum_j\alpha_j f_j:\alpha_j\ge0,\sum\alpha_j=1,\ f_j\in\mathcal{F}\}$. Empirical Rademacher $\hat{\mathfrak{R}}_S(\mathcal{F})=\frac1m\mathbb{E}_\sigma\sup_{f\in\mathcal{F}}\sum_i\sigma_i f(x_i)$ with independent Rademachers $\sigma_i\in\{\pm1\}$.

*Watch the notation.* Convex hull is in *function space* on the fixed sample $S$, not geometric hull in $\mathbb{R}^n$. $\mathcal{F}$ is finite in parts (a–f).

**In words.** In words: for each Rademacher draw, the max correlation over convex combinations of functions equals the max over the original functions, because the objective is linear in coefficients.

**Warm-up.** $\mathcal{F}=\{f_1,f_2\}$ on $3$ points. Any $\sum\alpha_j f_j$ with $\alpha\ge0$, $\sum\alpha=1$, gives the same Rademacher objective as one of $f_1,f_2$ at the maximizing $\sigma$.

**Step 1.** Definition: $\mathrm{conv}(\mathcal{F})=\{\sum_{j=1}^k\alpha_j f_j: k\ge1,\ \alpha_j\ge0,\ \sum\alpha_j=1,\ f_j\in\mathcal{F}\}$. Fix $\sigma$ and write $\Phi(h)=\sum_i\sigma_i h(x_i)$. For $h=\sum_j\alpha_jf_j$ we get $\Phi(h)=\sum_j\alpha_j\Phi(f_j)$, because $h(x_i)=\sum_j\alpha_jf_j(x_i)$.


*The Rademacher sum is linear in the function values, so it passes through a convex combination.*

**Step 2.** A weighted average with nonnegative weights summing to $1$ is at most the largest term: $\Phi(h)=\sum_j\alpha_j\Phi(f_j)\le\max_j\Phi(f_j)\le\sup_{f\in\mathcal{F}}\Phi(f)$. So $\sup_{\mathrm{conv}(\mathcal{F})}\Phi\le\sup_{\mathcal{F}}\Phi$. The other direction is free: $\mathcal{F}\subseteq\mathrm{conv}(\mathcal{F})$ (take $\alpha=(1)$).


*No “vertex of a polytope” needed, and it works even if $\mathcal{F}$ is infinite.*

**Step 3.** So $\sup_{\mathrm{conv}(\mathcal{F})}\Phi=\sup_{\mathcal{F}}\Phi$ for every $\sigma$. Take $\mathbb{E}_\sigma$ of both sides and divide by $m$.


*Equal for every $\sigma$ $\Rightarrow$ equal expectations.*

**Corner case.** For infinite $\mathcal{F}$, closed convex hull + compactness matters; here $\mathcal{F}$ is finite so images are polytopes.

**Putting it together.** $\hat{\mathfrak{R}}_S(\mathrm{conv}(\mathcal{F}))=\hat{\mathfrak{R}}_S(\mathcal{F})$.

**Further.** This is why $\ell_1$-bounded combinations (boosting, ensembles) are no more complex than their base class; compare the monotone class $\mathcal{M}$ in (c).


### (b) Minkowski sum $\mathcal{F}+\mathcal{G}$


**Question.** Prove $\hat{\mathfrak{R}}_S(\mathcal{F}+\mathcal{G})=\hat{\mathfrak{R}}_S(\mathcal{F})+\hat{\mathfrak{R}}_S(\mathcal{G})$ and pass to population $\mathfrak{R}$ when expectations exist.


*What is being asked.* Split $\sigma_i(f+g)(x_i)$ and argue separate maximization attains the sum bound.

**Notation hint.** Minkowski class $\mathcal{F}+\mathcal{G}=\{f+g:f\in\mathcal{F},g\in\mathcal{G}\}$. Population $\mathfrak{R}(\mathcal{F})=\mathbb{E}_S\hat{\mathfrak{R}}_S(\mathcal{F})$.

*Watch the notation.* The supremum is over pairs $(f,g)$ jointly; the sum of the two separate maxima is attained because $f$ and $g$ are chosen independently. Equality, not just $\le$.

**In words.** In words: Rademacher complexity is subadditive under pointwise sums because the $\sigma$-weighted sum splits; achievability is by picking separate maximizers for $f$ and $g$.

**Warm-up.** One point, $\mathcal{F}=\{0,1\}$, $\mathcal{G}=\{0,1\}$: $\sup_{f+g}\sigma(f+g)=\sup\sigma f+\sup\sigma g$ when ranges are independent per term.

**Step 1.** For each $\sigma$, $f\in\mathcal{F},g\in\mathcal{G}$: $$\sum_i\sigma_i(f+g)(x_i)=\sum_i\sigma_i f(x_i)+\sum_i\sigma_i g(x_i).$$ Taking sup over $\mathcal{F}+\mathcal{G}$ on the left: $$\sup_{f,g}\Bigl[\sum_i\sigma_i f(x_i)+\sum_i\sigma_i g(x_i)\Bigr]\le\sup_f\sum_i\sigma_i f(x_i)+\sup_g\sum_i\sigma_i g(x_i).$$


*Sup of a sum is at most sum of sups (always).*

**Step 2.** Reverse inequality: for any $\eta>0$, choose $f_\eta\in\mathcal{F}$ and $g_\eta\in\mathcal{G}$ with $\sum_i\sigma_i f_\eta(x_i)\ge\sup_{f\in\mathcal{F}}\sum_i\sigma_i f(x_i)-\eta$ and $\sum_i\sigma_i g_\eta(x_i)\ge\sup_{g\in\mathcal{G}}\sum_i\sigma_i g(x_i)-\eta$. Since $f_\eta+g_\eta\in\mathcal{F}+\mathcal{G}$, $$\sup_{f,g}\sum_i\sigma_i(f+g)(x_i)\ge\sup_f\sum_i\sigma_i f(x_i)+\sup_g\sum_i\sigma_i g(x_i)-2\eta.$$ Letting $\eta\to0^+$ gives equality for every $\sigma$. Take $\mathbb{E}_\sigma$ of both sides and divide by $m$.


*Independence of choice of $f$ and $g$ in the Cartesian product class.*

**Step 3.** Population version: $\mathfrak{R}(\mathcal{F}+\mathcal{G})=\mathbb{E}_S\hat{\mathfrak{R}}_S(\mathcal{F}+\mathcal{G})=\mathbb{E}_S\hat{\mathfrak{R}}_S(\mathcal{F})+\mathbb{E}_S\hat{\mathfrak{R}}_S(\mathcal{G})=\mathfrak{R}(\mathcal{F})+\mathfrak{R}(\mathcal{G})$ if expectations exist (linearity of expectation).


*Empirical equality for every $S$ implies equality of expectations.*

**Corner case.** Because $\mathcal{F},\mathcal{G}$ are only assumed nonempty with finite empirical Rademacher complexities (not necessarily finite classes), the $\eta$-optimal argument avoids assuming the suprema are attained.

**Putting it together.** $\hat{\mathfrak{R}}_S(\mathcal{F}+\mathcal{G})=\hat{\mathfrak{R}}_S(\mathcal{F})+\hat{\mathfrak{R}}_S(\mathcal{G})$ and the same for $\mathfrak{R}$.

**Further.** Together with (a) this is the “Rademacher calculus” used for sums and mixtures of classes; (d) and (e) are the first uses.


### (c) Monotone $\mathcal{M}=\mathrm{conv}(\mathcal{F})$


**Question.** On $[n]$, show $\mathcal{M}=\mathrm{conv}(\mathcal{F})$ for thresholds $f_t$, and $\mathfrak{R}_S(\mathcal{M})=\frac1n\mathbb{E}_\sigma[\max_{0\le t\le n}\sum_{i=1}^t\sigma_i]$.


*What is being asked.* Represent nonincreasing $h$ as convex combination of staircase thresholds; apply part (a).

**Notation hint.** $\mathcal{X}=[n]$, $f_t(x)=\mathbf{1}\{x\le t\}$, $\mathcal{M}=\{h:[n]\to[0,1]:h(1)\ge\cdots\ge h(n)\}$. Prefix sums $W_t=\sum_{i=1}^t\sigma_i$.

*Watch the notation.* $f_0\equiv0$ is needed so the convex weights sum to exactly $1$. The maximum has *no* absolute value. $S=[n]$ is fixed here, so $\mathfrak R_S$ and $\hat{\mathfrak R}_S$ agree.

**In words.** In words: a nonincreasing vector is a mixture of staircases that turn off mass level by level. Rademacher complexity of monotone functions equals that of thresholds, i.e. expected maximum of a random walk prefix.

**Warm-up.** $n=3$, $h=(1,0.6,0.2)$ nonincreasing. Write $h=0.2 f_3+0.4 f_2+0.4 f_1$ with $f_t(i)=\mathbf{1}\{i\le t\}$.

**Step 1.** Any $h\in\mathcal{M}$ satisfies $1\ge h(1)\ge\cdots\ge h(n)\ge 0$. Put $h(n+1):=0$ and $\alpha_t:=h(t)-h(t+1)\ge0$ for $t=1,\ldots,n$. Telescoping: $$h(i)=\sum_{t=i}^n\alpha_t=\sum_{t=1}^n\alpha_tf_t(i)\qquad(f_t(i)=\mathbf 1\{i\le t\}).$$ Here $\sum_{t\ge1}\alpha_t=h(1)\le1$. Put the leftover weight $\alpha_0:=1-h(1)\ge0$ on $f_0\equiv0$ (this is a member of $\mathcal F$: $t=0$). Then $h=\sum_{t=0}^n\alpha_tf_t$ with $\alpha_t\ge0$, $\sum\alpha_t=1$, so $h\in\mathrm{conv}(\mathcal{F})$.


*Staircase decomposition: the drop $h(t)-h(t+1)$ is the amount of mass on the threshold that switches off after $t$. $f_0\equiv0$ absorbs the weight that is missing when $h(1)<1$.*

**Step 2.** Reverse inclusion: each $f_t$ is nonincreasing with values in $\{0,1\}$; a convex combination of nonincreasing functions is nonincreasing and stays in $[0,1]$. So $\mathrm{conv}(\mathcal{F})\subseteq\mathcal{M}$ and $\mathcal{M}=\mathrm{conv}(\mathcal{F})$.


*Both properties (monotone, in $[0,1]$) are preserved by nonnegative combinations with total weight $1$.*

**Step 3.** For the threshold $f_t$ on $S=(1,\dots,n)$: $\sum_{i=1}^n\sigma_if_t(i)=\sum_{i=1}^t\sigma_i$. By (a) the class $\mathcal{M}=\mathrm{conv}(\mathcal F)$ has the same empirical Rademacher complexity as $\mathcal F$, hence $$\hat{\mathfrak{R}}_S(\mathcal{M})=\frac1n\mathbb{E}_\sigma\Bigl[\max_{0\le t\le n}\sum_{i=1}^t\sigma_i\Bigr].$$ The sample is the fixed $S=(1,\dots,n)$, so the population quantity $\mathfrak R_S$ in the handout coincides with this.


*No absolute value: the class contains $f_t$ but not $-f_t$. The $t=0$ term gives value $0$, so the max is $\ge0$.*

**Corner case.** If I forgot $f_0$ I would need $h(1)=1$; scaling by $h(1)$ would then break convexity. A common slip is to write $\max_t|\sum_{i\le t}\sigma_i|$: that is the complexity of $\mathcal F\cup(-\mathcal F)$, which is strictly larger (for $n=16$: $\mathbb{E}\max_tW_t\approx2.74$, $\mathbb{E}\max_t|W_t|\approx4.56$, computed exactly by enumeration).

**Putting it together.** $\mathcal{M}=\mathrm{conv}(\mathcal{F})$ and $\mathfrak{R}_S(\mathcal{M})=\frac1n\mathbb{E}_\sigma[\max_{0\le t\le n}\sum_{i=1}^t\sigma_i]$.

**Further.** The same staircase argument shows that monotone functions are exactly the mixtures of thresholds; this is the reason isotonic regression has the same complexity as thresholds.


### (d) Intervals vs thresholds


**Question.** Prove $\hat{\mathfrak{R}}_S(\mathcal{F})\le\hat{\mathfrak{R}}_S(\mathcal{I})\le2\hat{\mathfrak{R}}_S(\mathcal{F})$.


*What is being asked.* Write interval indicator as difference of two thresholds; use part (b) and subadditivity hints.

**Notation hint.** Interval indicators $h_{(a,b]}(x)=\mathbf{1}\{a<x\le b\}$; difference representation $h_{(a,b]}=f_b-f_a$.

*Watch the notation.* The factor $2$ comes from $\mathcal F+(-\mathcal F)$ via (b) *and* the symmetry $\sigma\mapsto-\sigma$, not from absolute values. $\mathcal{F}\subseteq\mathcal{I}$ gives the easy direction.

**In words.** In words: every interval is a wedge between two thresholds; Rademacher of differences is at most twice Rademacher of thresholds.

**Warm-up.** Interval $(a,b]$: $\mathbf{1}\{a<x\le b\}=f_b(x)-f_a(x)$ with $f_t(i)=\mathbf{1}\{i\le t\}$.

**Step 1.** Every $f_t\in\mathcal{F}$ is the indicator of $\{x:0<x\le t\}$, i.e. the interval $(0,t]$ with $a=0$. So $\mathcal{F}\subseteq\mathcal{I}$, and a supremum over a bigger set is bigger: $\hat{\mathfrak{R}}_S(\mathcal{F})\le\hat{\mathfrak{R}}_S(\mathcal{I})$.


*Larger class $\Rightarrow$ larger (or equal) Rademacher complexity.*

**Step 2.** For $I=(a,b]$: $\mathbf 1\{a<x\le b\}=f_b(x)-f_a(x)$ (also $a=b$, the empty interval, gives $f_a-f_a=0$). So $\mathcal{I}\subseteq\mathcal{F}+(-\mathcal{F})=\{f-f':f,f'\in\mathcal F\}$, and $\hat{\mathfrak{R}}_S(\mathcal{I})\le\hat{\mathfrak{R}}_S(\mathcal{F}+(-\mathcal{F}))$.


*Again monotonicity under inclusion.*

**Step 3.** By (b), $\hat{\mathfrak{R}}_S(\mathcal{F}+(-\mathcal{F}))=\hat{\mathfrak{R}}_S(\mathcal{F})+\hat{\mathfrak{R}}_S(-\mathcal{F})$. And $\hat{\mathfrak{R}}_S(-\mathcal{F})=\frac1n\mathbb E_\sigma\sup_f\sum_i\sigma_i(-f(x_i))=\frac1n\mathbb E_\sigma\sup_f\sum_i(-\sigma_i)f(x_i)=\hat{\mathfrak{R}}_S(\mathcal{F})$, because $-\sigma$ has the same distribution as $\sigma$. Hence $\hat{\mathfrak{R}}_S(\mathcal{I})\le2\hat{\mathfrak{R}}_S(\mathcal{F})$.


*The symmetry $\sigma\mapsto-\sigma$ is the reason the minus sign is free; this is the step that is easy to skip.*

**Corner case.** For one fixed $\sigma$ the two suprema $\sup_f\sum\sigma_if(x_i)$ and $\sup_f\sum(-\sigma_i)f(x_i)$ differ in general; only after $\mathbb E_\sigma$ do they agree. On $[n]$ the interval $(a,b]$ is just $\{a+1,\dots,b\}$, so endpoint conventions do not matter.

**Putting it together.** $\hat{\mathfrak{R}}_S(\mathcal{F})\le\hat{\mathfrak{R}}_S(\mathcal{I})\le2\hat{\mathfrak{R}}_S(\mathcal{F})$.

**Further.** The factor $2$ is the cost of the “minus” term $-\mathcal F$; it is not removable in general.


### (e) Union of $k$ intervals $\mathcal{I}_k$


**Question.** Prove $\hat{\mathfrak{R}}_S(\mathcal{I}_k)\le2k\,\hat{\mathfrak{R}}_S(\mathcal{F})$.


*What is being asked.* Express a $k$-interval indicator as sum of $k$ disjoint interval indicators; apply subadditivity.

**Notation hint.** $\mathcal{I}_k$ = unions of at most $k$ disjoint intervals on $[n]$.

*Watch the notation.* Bound is $2k\hat{\mathfrak{R}}(\mathcal{F})$, not $k^2$. Disjointness lets you sum interval contributions with triangle inequality.

**In words.** In words: split a $k$-interval indicator into $k$ disjoint interval pieces and pay $k$ times the single-interval complexity (each $\le2\hat{\mathfrak{R}}(\mathcal{F})$).

**Warm-up.** Two intervals: $h=h_{I_1}+h_{I_2}$ disjoint $\Rightarrow$ Rademacher sum splits as two prefix processes.

**Step 1.** A member of $\mathcal I_k$ is the indicator of a union of at most $k$ pairwise disjoint intervals $I_1,\dots,I_\ell$ ($\ell\le k$). For disjoint sets the indicator of the union is the *sum* of the indicators: $h=\sum_{j\le\ell}h_{I_j}$. Pad with $h_{\varnothing}=0\in\mathcal I$ to get exactly $k$ terms.


*Disjointness is exactly what makes the union's indicator a sum (otherwise overlapping points would count twice).*

**Step 2.** So $\mathcal I_k\subseteq\underbrace{\mathcal I+\mathcal I+\cdots+\mathcal I}_{k}$. By (b) applied $k-1$ times (the Rademacher complexity of a Minkowski sum is the sum of the complexities), $\hat{\mathfrak R}_S(\mathcal I+\cdots+\mathcal I)=k\,\hat{\mathfrak R}_S(\mathcal I)$.


*Inclusion again gives $\le$; (b) gives the exact value of the sum class.*

**Step 3.** With (d): $\hat{\mathfrak R}_S(\mathcal I_k)\le k\,\hat{\mathfrak R}_S(\mathcal I)\le2k\,\hat{\mathfrak R}_S(\mathcal F)$.


*Chain the two earlier results.*

**Corner case.** The bound is $2k\hat{\mathfrak R}(\mathcal F)$, linear in $k$, not $k^2$. It is loose when $k\approx n/2$ (then $\mathcal I_k$ is almost everything and its complexity is $\approx1/2$, while $2k\hat{\mathfrak R}(\mathcal F)\gg1$): a bound, not an identity.

**Putting it together.** $\hat{\mathfrak{R}}_S(\mathcal{I}_k)\le2k\,\hat{\mathfrak{R}}_S(\mathcal{F})$.

**Further.** The linear dependence on $k$ matches VC-type bounds for unions of $k$ intervals ($\mathrm{VCdim}(\mathcal I_k)=2k$): both grow with $k$.


### (f) Bonus: $\Theta(n^{-1/2})$ scale (5 pts)


**Question.** Show $\hat{\mathfrak{R}}_S(\mathcal{F})=\Theta(n^{-1/2})$; same for $\mathcal{M},\mathcal{I}$; conclude $\hat{\mathfrak{R}}_S(\mathcal{I}_k)\le Ck/\sqrt n$.


*What is being asked.* Restate: show the threshold class has Rademacher complexity of order $n^{-1/2}$, carry that to $\mathcal M$ and $\mathcal I$, and conclude $\hat{\mathfrak R}_S(\mathcal I_k)\le Ck/\sqrt n$ with an absolute $C$. Hint: random walk.

**Notation hint.** Random walk $W_t=\sum_{i=1}^t\sigma_i$ ($W_0=0$), running max $M_n=\max_{0\le t\le n}W_t\ge0$. $\hat{\mathfrak R}_S(\mathcal F)=\frac1n\mathbb E M_n$ (no absolute value). $\mathbb E W_n^2=n$, $\mathbb E W_n^4=3n^2-2n$.

*Watch the notation.* Bonus asks $\Theta(n^{-1/2})$ *after* dividing by $n$. Do not replace $M_n$ by $\max_t|W_t|$. The $\Theta$ is about the order in $n$; the constants $\frac1{2\sqrt3}$ and $1$ are explicit.

**In words.** In words: threshold Rademacher complexity is exactly a normalized expected maximum fluctuation of a simple symmetric random walk—hence square-root scaling.

**Warm-up.** $n=4$: enumerating all $16$ sign sequences, $\mathbb{E}\max_{0\le t\le4}W_t=1.1875$, so $\hat{\mathfrak R}_S(\mathcal F)=1.1875/4\approx0.30$, compare $1/\sqrt n=0.5$.

**Step 1.** By (c), $\hat{\mathfrak R}_S(\mathcal F)=\frac1n\mathbb E[M_n]$ with $W_t=\sum_{i\le t}\sigma_i$ and $M_n=\max_{0\le t\le n}W_t\ (\ge0)$. So I need $\mathbb E M_n=\Theta(\sqrt n)$.


*Prefix sums of independent signs are a simple symmetric random walk.*

**Step 2.** **Lower bound.** $M_n\ge W_n$ and $M_n\ge0$, so $M_n\ge W_n^+$ and $\mathbb E M_n\ge\mathbb E W_n^+=\tfrac12\mathbb E|W_n|$ (symmetry of $W_n$). Now $\mathbb E W_n^2=n$ and $\mathbb E W_n^4=3n^2-2n\le3n^2$. To turn the two moments into a lower bound on $\mathbb E|W_n|$ I use an elementary inequality: for $a\ge0$ and $c>0$, with $s=ca$, $$a-\tfrac12\bigl(3ca^2-c^3a^4\bigr)=\tfrac a2\,(2-3s+s^3)=\tfrac a2\,(s-1)^2(s+2)\ \ge\ 0 .$$ Put $a=|W_n|$, take expectations, and choose $c=1/\sqrt{3n}$: $$\mathbb E|W_n|\ \ge\ \tfrac12\bigl(3c\,\mathbb E W_n^2-c^3\,\mathbb E W_n^4\bigr)\ \ge\ \tfrac12\Bigl(\sqrt{3n}-\sqrt{n/3}\Bigr)=\sqrt{n/3},$$ using $3cn=\sqrt{3n}$ and $c^3\cdot3n^2=\sqrt{n/3}$. So $\mathbb E M_n\ge\frac12\sqrt{n/3}$.


*I do not want to cite Khintchine or Hölder as a black box, so I derive the one inequality I need from the second and fourth moments of $W_n$ (fourth moment: only pairings $i=j,k=l$ etc. survive, $3n^2-2n$).*

**Step 3.** **Upper bound (reflection).** For an integer $a\ge1$ let $\tau$ be the first time $W_\tau=a$. On $\{M_n\ge a\}$, flip the signs of $\sigma_{\tau+1},\dots,\sigma_n$; this is a bijection of sign sequences (it keeps $\tau$) sending $W_n$ to $2a-W_n$. So $\mathbb P(M_n\ge a,\ W_n<a)=\mathbb P(M_n\ge a,\ W_n>a)=\mathbb P(W_n>a)$. Therefore $\mathbb P(M_n\ge a)=\mathbb P(W_n\ge a)+\mathbb P(W_n>a)\le2\,\mathbb P(W_n\ge a)$. Summing over $a\ge1$: $$\mathbb E M_n=\sum_{a\ge1}\mathbb P(M_n\ge a)\le2\,\mathbb E W_n^+=\mathbb E|W_n|\le\sqrt{\mathbb E W_n^2}=\sqrt n.$$


*Reflection principle, proved: after the walk first reaches $a$ it is equally likely to go up or down. The last step: $0\le\mathrm{Var}|W_n|=\mathbb E W_n^2-(\mathbb E|W_n|)^2$.*

**Step 4.** So $\frac1{2\sqrt3}\,n^{-1/2}\le\hat{\mathfrak R}_S(\mathcal F)\le n^{-1/2}$. By (c) $\mathcal M$ has the same complexity as $\mathcal F$; by (d) $\hat{\mathfrak R}_S(\mathcal F)\le\hat{\mathfrak R}_S(\mathcal I)\le2\hat{\mathfrak R}_S(\mathcal F)$, so $\mathcal I$ is also $\Theta(n^{-1/2})$. By (e) $$\hat{\mathfrak R}_S(\mathcal I_k)\le2k\,\hat{\mathfrak R}_S(\mathcal F)\le\frac{2k}{\sqrt n},$$ i.e. $C=2$.


*Chain the earlier parts; the constants come from the two bounds above.*

**Corner case.** Do not use $\max_t|W_t|$: that is a different (larger) quantity. Sanity check at the small end: $n=1$ gives $\hat{\mathfrak R}_S(\mathcal F)=\mathbb E\max(0,\sigma_1)=\frac12$, between $\frac1{2\sqrt3}\approx0.29$ and $1$; both bounds hold for every $n\ge1$ (the Hölder step needs no “large $n$”).

**Putting it together.** $\frac{1}{2\sqrt3}\,n^{-1/2}\le\hat{\mathfrak R}_S(\mathcal F)\le n^{-1/2}$, so $\Theta(n^{-1/2})$; same order for $\mathcal M,\mathcal I$; $\hat{\mathfrak R}_S(\mathcal I_k)\le2k/\sqrt n$.

**Further.** The true value is $\hat{\mathfrak R}_S(\mathcal F)\sim\sqrt{2/(\pi n)}\approx0.80\,n^{-1/2}$ (central limit theorem for $\mathbb E|W_n|$); the proof above gives the right order with explicit constants.


---

## Problem 3. Boolean combinations and tree cuts (15)

Nonempty classes $\mathcal{S}_i$ with finite VC dims $d_i$; Boolean operations build $\mathcal{T}$. Tree $T=(V,E)$ with root $r$, $\ge3$ leaves; classes $\mathcal{F},\mathcal{A}_k,\mathcal{B}_k$ from edge cuts.


### (a) Growth function product


**Question.** Prove $\Pi_{\mathcal{T}}(m)\le\prod_{i=1}^k\Pi_{\mathcal{S}_i}(m)$.


*What is being asked.* Count labelings on $m$ points induced by independent choices in each $\mathcal{S}_i$, then apply fixed Boolean $f$.

**Notation hint.** Growth function $\Pi_{\mathcal{H}}(m)$ = number of distinct $0/1$ labelings induced by $\mathcal{H}$ on a fixed $m$-point set. Boolean template $f$ applied to sets $A_i\in\mathcal{S}_i$.

*Watch the notation.* Inequality is on label counts, not VC dimension yet. Product bound can be loose if $f$ merges many tuples.

**In words.** In words: each labeling of $\mathcal{T}$ comes from picking a labeling in each base class and applying a fixed Boolean recipe—at most product many distinct outcomes.

**Warm-up.** $k=2$, $f=A_1\cap A_2$: each of $m$ points has $\Pi_{\mathcal{S}_1}(m)\Pi_{\mathcal{S}_2}(m)$ joint patterns, each mapped to one bit in $\mathcal{T}$.

**Step 1.** Fix $m$ points $x_1,\ldots,x_m$. Each hypothesis $T=f(A_1,\ldots,A_k)$ with $A_i\in\mathcal{S}_i$ induces a $0/1$ labeling.


*Growth function counts distinct labelings realizable on the fixed sample.*

**Step 2.** There are at most $\prod_i\Pi_{\mathcal{S}_i}(m)$ choices of $(A_1|_S,\ldots,A_k|_S)$ patterns on $S$ (Cartesian product upper bound). Each such $k$-tuple yields *one* labeling under the fixed $f$.


*Distinct $T$ must differ on $S$ only through these $k$ projections; many $k$-tuples may collide after $f$, so product is an upper bound.*

**Step 3.** Hence the number of distinct labelings of $\mathcal{T}$ on $S$ is $\le\prod_i\Pi_{\mathcal{S}_i}(m)$, i.e. $\Pi_{\mathcal{T}}(m)\le\prod_i\Pi_{\mathcal{S}_i}(m)$.


*Definition of $\Pi$.*

**Corner case.** Equality can fail if $f$ merges many tuples; inequality still valid.

**Putting it together.** $\Pi_{\mathcal{T}}(m)\le\prod_{i=1}^k\Pi_{\mathcal{S}_i}(m)$.

**Further.** This is the Boolean-closure lemma; (b) turns it into a VC bound, and Problems 3(d,e), 4(c) and 5(c) are all applications.


### (b) Sauer bound on $\mathrm{VCdim}(\mathcal{T})$


**Question.** With $s=\sum d_i$, prove $\mathrm{VCdim}(\mathcal{T})\le4s\log_2(4s)$ for $s\ge1$; if $d_i\le d$, bound $O(dk\log(dk))$; discuss $s=0$.


*What is being asked.* Restate: if each base class $\mathcal S_i$ has VC dimension $d_i$ and $\mathcal T$ is a fixed Boolean recipe applied to one member of each, show $\mathrm{VCdim}(\mathcal T)\le4s\log_2(4s)$ with $s=\sum d_i$, and read off what happens for $d_i\le d$ and for $s=0$.

**Notation hint.** $s=\sum_i d_i$ with $d_i=\mathrm{VCdim}(\mathcal S_i)$. Sauer: $\Pi_{\mathcal H}(m)\le\sum_{j=0}^d\binom mj\le(m+1)^d$. Hint: for $x\ge4$, $\log_2x\le x/2$.

*Watch the notation.* The hint inequality is $\log_2x\le x/2$, *not* $x/2\le\log_2x$. $s=0$ means each $\mathcal S_i$ is a single set—do not plug into $\log_2(4s)$. The $4s\log_2(4s)$ bound is $O(s\log s)$ and not tight.

**In words.** In words: multiply polynomial upper bounds on each factor; if $m$ is huge compared to $s$, you cannot shatter $m$ points because $2^m$ labelings outgrow $(m+1)^s$.

**Warm-up.** $k=1$, $\mathcal S_1$ = thresholds on $\mathbb R$ ($d_1=1$), $f$ = identity so $\mathcal T=\mathcal S_1$, $s=1$: the bound says $\mathrm{VCdim}\le4\log_2 4=8$, true value $1$. Fine: it is an upper bound with room.

**Step 1.** **Sauer's lemma** (statement): if $\mathrm{VCdim}(\mathcal H)=d<\infty$ then $\Pi_{\mathcal H}(m)\le\sum_{j=0}^d\binom mj$ for all $m$. *Proof* (induction on $m+d$; $\Phi_d(m):=\sum_{j\le d}\binom mj$, and a class of VC dimension $0$ induces one labeling): on points $x_1,\dots,x_m$ let $H$ be the set of labelings, $H'$ the labelings of $x_1,\dots,x_{m-1}$ obtained by forgetting $x_m$, and $H''\subseteq H'$ those that occur with *both* values at $x_m$. Then $|H|=|H'|+|H''|$. $H'$ has VC dimension $\le d$, and if $H''$ shattered a set $Y$ then $H$ shatters $Y\cup\{x_m\}$, so $H''$ has VC dimension $\le d-1$. By induction and Pascal's rule $|H|\le\Phi_d(m-1)+\Phi_{d-1}(m-1)=\Phi_d(m)$. It applies to each $\mathcal S_i$ since $d_i$ is finite. By the hint, $\sum_{j=0}^d\binom mj\le(m+1)^d$: a subset of $\{1,\dots,m\}$ of size $\le d$ is a $d$-tuple over $\{0,1,\dots,m\}$ (pad with $0$), so there are at most $(m+1)^d$ of them. Hence $\Pi_{\mathcal S_i}(m)\le(m+1)^{d_i}$.


*Polynomial growth of degree $d_i$ replaces $2^m$ once $m$ exceeds the VC dimension.*

**Step 2.** By (a): $\Pi_{\mathcal T}(m)\le\prod_i(m+1)^{d_i}=(m+1)^s$. If $\mathcal T$ shatters some $m$ points then $\Pi_{\mathcal T}(m)=2^m$, so $2^m\le(m+1)^s$, i.e. $m\le s\log_2(m+1)\le s\log_2(2m)$ (as $m\ge1$).


*Shattering means all $2^m$ labelings appear; the product bound says there are at most $(m+1)^s$.*

**Step 3.** **Solve $m\le s\log_2(2m)$.** Put $u=m/(2s)$, so $2m=4su$ and $\log_2(2m)=\log_2(4s)+\log_2u$. The inequality becomes $2u\le\log_2(4s)+\log_2u$. If $u\ge4$ use the hint $\log_2x\le x/2$ for $x\ge4$: $2u\le\log_2(4s)+u/2$, so $u\le\frac23\log_2(4s)$ and $m=2su\le\frac43s\log_2(4s)$. If $u<4$ then $m<8s\le4s\log_2(4s)$ because $\log_2(4s)\ge2$ for $s\ge1$. Either way $m\le4s\log_2(4s)$.


*Note the direction of the hint: $\log_2x\le x/2$ (the log grows slower than a line of slope $\frac12$ after $x=4$). This is what lets me absorb the $\log_2u$ term.*

**Step 4.** So $\mathrm{VCdim}(\mathcal T)\le4s\log_2(4s)$ for $s\ge1$. If every $d_i\le d$ then $s\le dk$, and $x\mapsto x\log_2x$ is increasing for $x\ge1$, so $\mathrm{VCdim}(\mathcal T)\le4dk\log_2(4dk)=O(dk\log(dk))$.


*Monotonicity of $x\log_2x$ lets me replace $s$ by its upper bound $dk$.*

**Step 5.** **$s=0$.** Then every $d_i=0$. A class (nonempty) with $d_i=0$ shatters no single point, so all its members agree at every point, i.e. it is a single set. Then $\mathcal T$ is a single set and shatters nothing: $\mathrm{VCdim}(\mathcal T)=0$. The formula $4s\log_2(4s)$ also tends to $0$ as $s\to0$, but it is not defined at $0$ and the case needs this separate argument.


*If two members differed at a point $x$, the point $\{x\}$ would be shattered and $d_i\ge1$.*

**Corner case.** The constant $4$ is not tight. Also the argument uses the sample of $m$ points being *any* $m$ points: the bound is on the largest shattered set, not on one particular sample.

**Putting it together.** $\mathrm{VCdim}(\mathcal T)\le4s\log_2(4s)$ for $s\ge1$; $d_i\le d\Rightarrow O(dk\log(dk))$; $s=0\Rightarrow\mathcal T$ is one set and $\mathrm{VCdim}(\mathcal T)=0$.

**Further.** Standard consequence: unions/intersections of $k$ classes of VC dimension $d$ have VC dimension $O(dk\log k)$; this is used in 3(d,e), 4(c), 5(c).


### (c) Single-edge cut class $\mathcal{F}$


**Question.** $\mathcal{F}=\{\varnothing,V\}\cup\{\text{vertex set of each component after deleting one edge}\}$. Find $\mathrm{VCdim}(\mathcal{F})$.


*What is being asked.* Restate: $\mathcal F$ has $\varnothing$, $V$, and, for every edge, the two vertex sets (components) obtained by deleting it. I must find the largest set of vertices that these sets can label in every one of the $2^m$ ways. The assumption of at least three leaves is a hint that the answer is not tiny.

**Notation hint.** Tree $T=(V,E)$ with $\ge3$ leaves. $\mathcal F=\{\varnothing,V\}\cup\{\text{both components of }T-e:e\in E\}$. A leaf is a vertex of degree $1$; its pendant edge isolates it.

*Watch the notation.* Both sides of every cut are in $\mathcal F$ (so a leaf can be labeled $1$ with the rest $0$, and the reverse). A path has only $2$ leaves; that is the case with answer $2$. The “$\ge3$ leaves” hypothesis exists for the lower bound.

**In words.** In words: three leaves can always be made “the odd one out” by one edge cut each, giving all $8$ patterns; four vertices would need two different $2$–$2$ splits, but two edge cuts of a tree can never produce two crossing splits.

**Warm-up.** Star with centre $c$ and leaves $\ell_1,\ell_2,\ell_3$. Deleting the edge $c\ell_i$ gives the sets $\{\ell_i\}$ and $V\setminus\{\ell_i\}$. On $(\ell_1,\ell_2,\ell_3)$ these give $100,\,011,\,010,\,101,\,001,\,110$, and $\varnothing,V$ give $000,\,111$: all $8$ patterns.

**Step 1.** **Lower bound $3$.** The tree has $\ge3$ leaves; take leaves $\ell_1,\ell_2,\ell_3$. The pendant edge at $\ell_i$ cuts $T$ into $\{\ell_i\}$ and $V\setminus\{\ell_i\}$, both in $\mathcal F$. On $\{\ell_1,\ell_2,\ell_3\}$ the sets $\varnothing,V,\{\ell_i\},V\setminus\{\ell_i\}$ ($i=1,2,3$) realize $000,111$, the three patterns with a single $1$ and the three with a single $0$: all $2^3=8$ patterns. So $\mathrm{VCdim}(\mathcal F)\ge3$.


*A leaf is separated from everything else by one edge, and both sides of a cut are in the class, so each leaf can be “the odd one out” with either sign.*

**Step 2.** **Upper bound $3$.** Suppose four vertices $a,b,c,d$ were shattered. The pattern “$a,b$ in, $c,d$ out” cannot come from $\varnothing$ or $V$, so it comes from one side $X$ of an edge $e$ with $X\cap\{a,b,c,d\}=\{a,b\}$. Likewise “$a,c$ in, $b,d$ out” comes from a side $Y$ of an edge $f$ with $Y\cap\{a,b,c,d\}=\{a,c\}$. We have $e\ne f$ (the two splits of the four points differ). Deleting two different edges leaves three components $C_1-C_2-C_3$ in a row ($C_2$ touches both edges); the sides of $e$ and $f$ are $\{C_1,\,C_2\cup C_3\}$ and $\{C_1\cup C_2,\,C_3\}$ (up to naming), and $C_1\cap C_3=\varnothing$. So among the four intersections $X\cap Y,\ X\cap Y^c,\ X^c\cap Y,\ X^c\cap Y^c$ one is empty (the one pairing the two outer components $C_1$ and $C_3$). But here these four intersections contain $a,\ b,\ c,\ d$ respectively, all nonempty. Contradiction, so no $4$ vertices are shattered and $\mathrm{VCdim}(\mathcal F)=3$.


*Tree splits are compatible: for two edges one of the four “quadrants” is empty. Two different $2$-$2$ splits of four points make all four quadrants nonempty.*

**Corner case.** If the tree has only two leaves it is a path and the answer drops to $2$: on $a-b-c$ the pattern $(1,0,1)$ is impossible. So “$\mathrm{VCdim}=2$” is the answer for a path, but with $\ge3$ leaves (the standing assumption) it is $3$. Computer check on small trees ($4$–$10$ vertices): $\ge3$ leaves always gave $3$, paths gave $2$.

**Putting it together.** $\mathrm{VCdim}(\mathcal F)=3$ (three leaves are shattered; no four vertices are).

**Further.** Same “compatible splits” idea shows laminar families have small VC dimension, which is the engine of 3(d).


### (d) Root component class $\mathcal{A}_k$


**Question.** $\mathcal{A}_k$: for every choice of at most $k$ edges, the vertex set of the component that contains the root $r$ after deleting those edges. Prove $\mathrm{VCdim}(\mathcal{A}_k)=O(k\log k)$.


*What is being asked.* Restate: a member of $\mathcal A_k$ is the *one* component containing $r$ (not a union of components). I want to write it as a fixed Boolean combination of $k$ sets from a simple class, find that class's VC dimension, and apply 3(b).

**Notation hint.** $D_e$ = vertices whose path to the root $r$ uses edge $e$ (the subtree below $e$). $\mathcal D=\{\varnothing\}\cup\{D_e\}$. $\mathcal A_k=\{V\setminus(D_1\cup\cdots\cup D_k)\}$: the root component after deleting $\le k$ edges.

*Watch the notation.* $\mathcal A_k$ is the single component containing $r$, not a union of components. The class $\mathcal D$ uses one side of a cut only; its VC dimension is $2$, not $1$. The target is $O(k\log k)$, not $O(k)$.

**In words.** In words: “$v$ is still connected to $r$” means “no deleted edge on $v$'s path”. That is the complement of a union of $k$ subtrees, so 3(b) applies with $s=O(k)$.

**Warm-up.** Path $r-v_1-v_2-v_3$, delete the edge $v_1v_2$: the root component is $\{r,v_1\}$. For each deleted edge $e$ let $D_e$ be the set of vertices whose path to $r$ uses $e$: here $D_{v_1v_2}=\{v_2,v_3\}$ and the answer is $V\setminus D_e$.

**Step 1.** For an edge $e$ let $D_e$ = vertices whose (unique) path to $r$ contains $e$ (the part of the tree hanging below $e$; it is the component of $T-e$ that does not contain $r$). Let $\mathcal D=\{\varnothing\}\cup\{D_e:e\in E\}$. After deleting $e_1,\dots,e_\ell$ ($\ell\le k$), $v$ is in $r$'s component iff its path to $r$ contains no deleted edge, i.e. $v\notin\bigcup_jD_{e_j}$. So every member of $\mathcal A_k$ is $V\setminus(D_1\cup\dots\cup D_k)$ with $D_j\in\mathcal D$ (pad with $\varnothing$).


*A vertex is cut off from $r$ exactly if some deleted edge lies on its path to $r$.*

**Step 2.** **$\mathrm{VCdim}(\mathcal D)\le2$.** If $D_e\cap D_f\ne\varnothing$, take $x$ in both; $x$'s path to $r$ contains $e$ and $f$, say $e$ first. Any $y\in D_e$ reaches $e$ and then follows the same route to $r$ as $x$ does after $e$, so it also passes $f$: $D_e\subseteq D_f$. So two members of $\mathcal D$ are nested or disjoint. Three vertices $a,b,c$ shattered would need $D_1$ with trace $\{a,b\}$ and $D_2$ with trace $\{a,c\}$; they share $a$, so are nested, but neither trace contains the other. Contradiction.


*Hanging-below sets form a laminar family; laminar families cannot realize two overlapping-but-not-nested patterns.*

**Step 3.** So $d_i\le2$ for the $k$ copies of $\mathcal D$, $s\le2k$, and $\mathcal A_k$ is the fixed Boolean combination $f(D_1,\dots,D_k)=V\setminus\bigcup_jD_j$. By 3(b): $\mathrm{VCdim}(\mathcal A_k)\le4\cdot2k\log_2(8k)=O(k\log k)$.


*3(b) needs only finite $d_i$ and a fixed Boolean recipe.*

**Corner case.** $k=1$: $\mathcal A_1=\{V\setminus D_e\}\cup\{V\}$, essentially the sets hanging below an edge. Note it is the *single* component containing $r$, not a union of components.

**Putting it together.** $\mathcal A_k=\{V\setminus\bigcup_{j\le k}D_j:D_j\in\mathcal D\}$, $\mathrm{VCdim}(\mathcal D)\le2$, so $\mathrm{VCdim}(\mathcal A_k)\le8k\log_2(8k)=O(k\log k)$.

**Further.** Compare 3(c): that class uses *both* sides of one cut (VC dimension $3$); here only the side away from $r$ is used (laminar, VC dimension $2$) but $k$ cuts are combined.


### (e) Class $\mathcal{B}_k$ (reconnect after cut)


**Question.** $\mathcal{B}_k$: delete at most $k$ edges, then put back any subset of the deleted edges; $\mathcal B_k$ is the set of vertices that are connected to $r$ after the edges are put back but were *not* connected to $r$ immediately before (i.e. right after the deletion). Prove $\mathrm{VCdim}(\mathcal{B}_k)=O(k\log k)$.


*What is being asked.* Restate: two root components, one after the deletion ($E_{\rm del}$ removed) and one after restoring a subset $R\subseteq E_{\rm del}$ (so $E_{\rm del}\setminus R$ removed); the class consists of the *difference* between the later and the earlier one.

**Notation hint.** $C(E')=V\setminus\bigcup_{e\in E'}D_e$ = vertices connected to $r$ after deleting $E'$. $E_{\rm del}$ deleted ($|E_{\rm del}|\le k$), $R\subseteq E_{\rm del}$ restored. $B=C(E_{\rm del}\setminus R)\setminus C(E_{\rm del})$.

*Watch the notation.* Read the sentence carefully: “before” means after the deletion and before the restoring. The recipe uses $2k$ subtree sets ($k$ from each graph), not two copies of $\mathcal A_k$.

**In words.** In words: the new vertices are those cut off from $r$ by some deleted edge but no longer cut off once the restored edges are back; that is an AND of a complement of a union with a union of subtrees.

**Warm-up.** Path $r-v_1-v_2-v_3$. Delete the edges $rv_1$ and $v_2v_3$, restore $rv_1$. Before: root component $\{r\}$. After: $\{r,v_1,v_2\}$. So the set in $\mathcal B_2$ is $\{v_1,v_2\}$.

**Step 1.** With $D_e$ as in (d): the root component with deleted set $E'$ is $C(E')=V\setminus\bigcup_{e\in E'}D_e$. Before restoring: $C(E_{\rm del})$; after: $C(E_{\rm del}\setminus R)$. Since $E_{\rm del}\setminus R\subseteq E_{\rm del}$ we have $C(E_{\rm del})\subseteq C(E_{\rm del}\setminus R)$, and $$B=C(E_{\rm del}\setminus R)\setminus C(E_{\rm del})=\Bigl(V\setminus\bigcup_{e\in E_{\rm del}\setminus R}D_e\Bigr)\cap\Bigl(\bigcup_{e\in E_{\rm del}}D_e\Bigr).$$


*Set difference $=$ “in the later set” AND “not in the earlier set”; “not in $V\setminus\bigcup D_e$” is “in $\bigcup D_e$”.*

**Step 2.** So $B=\neg(X_1\cup\dots\cup X_k)\cap(Y_1\cup\dots\cup Y_k)$ with $X_j,Y_j\in\mathcal D$ (the $X$'s come from $E_{\rm del}\setminus R$, the $Y$'s from $E_{\rm del}$; pad with $\varnothing$). This is a fixed Boolean recipe in $2k$ sets from $\mathcal D$, and $\mathrm{VCdim}(\mathcal D)\le2$ from (d), so $s\le4k$. By 3(b), $\mathrm{VCdim}(\mathcal B_k)\le4\cdot4k\log_2(16k)=O(k\log k)$.


*Using the $D$-sets directly (not the classes $\mathcal A_k$) keeps $s=O(k)$; composing two copies of $\mathcal A_k$ would give $s=O(k\log k)$ and an extra $\log$ factor.*

**Corner case.** I read “immediately before” as the graph right after the deletion and before restoring anything. If $R=\varnothing$ nothing changes and $B=\varnothing$; if $R=E_{\rm del}$ the tree is whole again and $B=V\setminus C(E_{\rm del})=\bigcup_{e\in E_{\rm del}}D_e$.

**Putting it together.** $B=\neg(X_1\cup\cdots\cup X_k)\cap(Y_1\cup\cdots\cup Y_k)$, $X_j,Y_j\in\mathcal D$, $s\le4k$, so $\mathrm{VCdim}(\mathcal B_k)\le16k\log_2(16k)=O(k\log k)$.

**Further.** If one only knew $\mathrm{VCdim}(\mathcal A_k)=O(k\log k)$ and composed, 3(b) would give $O(k\log^2k)$; staying at the level of subtrees avoids the extra $\log$.


---

## Problem 4. Geometric VC dimensions (15)

Regions include boundary; polygons are simple unless noted. Problem 3 may be reused for Boolean bounds.


### (a) Triangles in $\mathbb{R}^2$


**Question.** Find $\mathrm{VCdim}$ of all triangles in the plane.


*What is being asked.* Restate: find the largest number of points in the plane that closed, non-degenerate triangles (boundary included) can label in every possible way. Known answer: $7$. I show that $7$ points can be shattered and that no $8$ points can.

**Notation hint.** Triangle = closed non-degenerate triangle in $\mathbb R^2$ (interior and boundary). “Strictly convex position”: every point is a vertex of the hull and no three are collinear.

*Watch the notation.* The upper bound is *not* a parameter count (a triangle has $6$ parameters, but parameters do not bound the VC dimension). The proof is geometric: alternating labeling on $8$ convex-position points, each side excludes at most one negative.

**In words.** In words: points on a circle can be shattered because every point can be cut off by its own side; but a triangle has only three sides, so alternating labelings on $8$ points (four negatives) are out of reach.

**Warm-up.** Regular heptagon, positives $=$ four consecutive vertices, negatives $=$ the other three (also consecutive). One line separates the three negatives from the four positives; two far-away lines close the region into a triangle that still contains the four positives.

**Step 1.** **Lower bound 7.** Put $N=7$ points on a circle at equal angles (step $2\pi/N$). They are in strictly convex position (no point lies in the hull of the others, no three are collinear). Let $Q$ be the set to be labelled positive and $\mathcal N$ the rest. *Easy cases.* $Q=\varnothing$: a tiny triangle away from the circle. $\mathcal N=\varnothing$: one huge triangle. $1\le|Q|\le 3$: $\mathrm{conv}(Q)$ is a polygon with $\le 3$ vertices (a thin triangle around $Q$ if $|Q|\le2$), and by strict convexity it contains no other point. *Main case* $|Q|\ge 4$, so $1\le|\mathcal N|\le 3$. The negatives form $\rho\le|\mathcal N|$ runs of consecutive points. For each run take the chord through its two positive neighbours and push it a hair towards the run; this is a half-plane $H_j=\{x:\langle n_j,x\rangle\le c_j\}$ that contains $Q$ and no point of the run. All separations are strict, so a small tilt is harmless and I tilt so that no two boundary lines are parallel. The region $\bigcap_jH_j$ contains $Q$ and no negative (each negative sits in some run). Now I make it a polygon with $\le 3$ sides. *(i) Boundedness test.* If the region contained a ray $x_0+tr$ ($t\ge0$, $r\ne0$), then $\langle n_j,r\rangle\le0$ for all $j$, i.e. all normals would lie in the closed half-plane $\{n:\langle n,r\rangle\le0\}$. So if the normals are not contained in any closed half-plane through $0$ (consecutive normals less than $\pi$ apart), the region is bounded, hence a polygon with $\le\rho$ sides. *(ii) $\rho=3$.* Then $|\mathcal N|=3$, every run is a single point, and the $4$ positives sit in the $3$ gaps, so a gap has $\le2$ positives and consecutive negatives are $\le3$ steps apart, i.e. at most $3\cdot\frac{2\pi}{7}=\frac{6\pi}{7}<\pi$ (true as $7>6$). The normals point (up to the tiny tilt) at the negatives, so (i) gives a bounded region with $3$ sides. *(iii) $\rho=2$.* If bounded we are done. Otherwise the directions $r$ with all $\langle n_j,r\rangle\le0$ lie in the wedge $W$ cut out by two non-parallel boundary lines, an angle $<\pi$; let $b$ point along the bisector of $W$, so $\langle b,r\rangle>0$ for every $r\in W\setminus\{0\}$. Add one far-away half-plane $\{\langle b,x\rangle\le C\}$, $C$ huge so that $Q$ stays inside: no ray survives, the region is bounded with $\le\rho+1\le 3$ sides. *(iv) $\rho=1$.* A single half-plane. Add two far-away half-planes whose normals are at $\pm120^\circ$ from $n_1$; the three normals are not in a closed half-plane, so by (i) the result is a triangle ($3\le 3$ sides). So every labelling is realised and these $7$ points are shattered.


*Points on a circle are the hardest configuration for convex regions: each is an extreme point and can be cut off separately.*

**Step 2.** **Upper bound, no $8$ points.** Suppose a set $S$ of $8$ points is shattered. *(i) Strictly convex position.* If some $p\in\mathrm{conv}(S\setminus\{p\})$, the labelling “$p$ negative, all others positive” would need a convex region containing $S\setminus\{p\}$, hence containing $p$. So every point of $S$ is a vertex of the convex hull and no three are collinear; call them $v_1,v_2,\dots$ in cyclic order. *(ii) Alternating labelling.* Make $v_1,v_3,\dots$ positive ($4$ of them) and $v_2,v_4,\dots$ negative ($4$ of them). Let $P$ be a convex polygon with $\le 3$ vertices containing all positives and no negative. It has interior (it contains $4\ge4$ points in strictly convex position), so $P=\bigcap_eH_e$ over its $\le 3$ edges, closed half-planes $H_e$. Each negative lies outside $P$, hence in the open complement $U_e$ of some $H_e$. *(iii) Each $U_e$ holds at most one negative.* Suppose $U_e$ held two negatives $v_a,v_b$. Both arcs of the cycle between them contain a positive (labels alternate); call them $q,q'$. The points $v_a,q,v_b,q'$ appear in this cyclic order on a convex polygon, so the segments $v_av_b$ and $qq'$ cross at a point $x$. Now $x$ is a convex combination of $v_a,v_b\in U_e$, and $U_e$ is convex, so $x\in U_e$; but $x$ is also a convex combination of $q,q'\in P\subseteq H_e$, so $x\in H_e$. Contradiction. *(iv) Counting.* The $\le 3$ edges exclude at most $3$ negatives, but there are $4$. Contradiction, so no $8$ points are shattered.


*A triangle has three sides and each side excludes at most one of the alternating negatives; $8$ points have four negatives.*

**Corner case.** The lower-bound points must be in *strictly* convex position (three collinear points would make “outer two positive, middle negative” impossible). The upper-bound proof is geometric, not a parameter count: a triangle has $6$ parameters, but that does not by itself bound the VC dimension. Computer check: random search over intersections of $3$ half-planes realized all $128$ labelings of the regular heptagon, and none of the alternating labelings on $8$ points.

**Putting it together.** $\mathrm{VCdim}(\text{triangles})=7$.

**Further.** This is the case $d=3$ of (b). The proof is written once with a general $d$ in (b); (a) is read off by $d=3$.


### (b) Convex $\le d$-gons


**Question.** For $d\ge3$, VC dimension of convex polygons with at most $d$ vertices in $\mathbb{R}^2$.


*What is being asked.* Restate: same question for convex polygons with at most $d$ vertices ($d\ge3$). The answer should be $2d+1$ and the proof of (a) should generalize with $3\to d$.

**Notation hint.** Convex $\le d$-gon: bounded region $=\bigcap$ of $\le d$ closed half-planes. $2d+1$ points on a circle, in strictly convex position.

*Watch the notation.* Do the lower bound by cases $|Q|\le d$ (hull) vs $|Q|\ge d+1$ (cut off $\le d$ negatives). Do the upper bound with the *alternating* labeling on $2d+2$ convex-position points.

**In words.** In words: a $d$-gon has $d$ sides, each side can slice off one negative point sitting between positives, so $d$ negatives are fine but $d+1$ alternating negatives are not.

**Warm-up.** $d=3$: $2d+1=7$, the triangle case of (a). $d=4$: nine points on a circle; any $\le4$ positives are the hull of themselves; $\ge5$ positives leave $\le4$ negatives, each cut off by one side.

**Step 1.** **Lower bound 2d+1.** Put $N=2d+1$ points on a circle at equal angles (step $2\pi/N$). They are in strictly convex position (no point lies in the hull of the others, no three are collinear). Let $Q$ be the set to be labelled positive and $\mathcal N$ the rest. *Easy cases.* $Q=\varnothing$: a tiny triangle away from the circle. $\mathcal N=\varnothing$: one huge triangle. $1\le|Q|\le d$: $\mathrm{conv}(Q)$ is a polygon with $\le d$ vertices (a thin triangle around $Q$ if $|Q|\le2$), and by strict convexity it contains no other point. *Main case* $|Q|\ge d+1$, so $1\le|\mathcal N|\le d$. The negatives form $\rho\le|\mathcal N|$ runs of consecutive points. For each run take the chord through its two positive neighbours and push it a hair towards the run; this is a half-plane $H_j=\{x:\langle n_j,x\rangle\le c_j\}$ that contains $Q$ and no point of the run. All separations are strict, so a small tilt is harmless and I tilt so that no two boundary lines are parallel. The region $\bigcap_jH_j$ contains $Q$ and no negative (each negative sits in some run). Now I make it a polygon with $\le d$ sides. *(i) Boundedness test.* If the region contained a ray $x_0+tr$ ($t\ge0$, $r\ne0$), then $\langle n_j,r\rangle\le0$ for all $j$, i.e. all normals would lie in the closed half-plane $\{n:\langle n,r\rangle\le0\}$. So if the normals are not contained in any closed half-plane through $0$ (consecutive normals less than $\pi$ apart), the region is bounded, hence a polygon with $\le\rho$ sides. *(ii) $\rho=d$.* Then $|\mathcal N|=d$, every run is a single point, and the $d+1$ positives sit in the $d$ gaps, so a gap has $\le2$ positives and consecutive negatives are $\le3$ steps apart, i.e. at most $3\cdot\frac{2\pi}{2d+1}=\frac{6\pi}{2d+1}<\pi$ (true as $2d+1>6$). The normals point (up to the tiny tilt) at the negatives, so (i) gives a bounded region with $d$ sides. *(iii) $2\le\rho\le d-1$.* If bounded we are done. Otherwise the directions $r$ with all $\langle n_j,r\rangle\le0$ lie in the wedge $W$ cut out by two non-parallel boundary lines, an angle $<\pi$; let $b$ point along the bisector of $W$, so $\langle b,r\rangle>0$ for every $r\in W\setminus\{0\}$. Add one far-away half-plane $\{\langle b,x\rangle\le C\}$, $C$ huge so that $Q$ stays inside: no ray survives, the region is bounded with $\le\rho+1\le d$ sides. *(iv) $\rho=1$.* A single half-plane. Add two far-away half-planes whose normals are at $\pm120^\circ$ from $n_1$; the three normals are not in a closed half-plane, so by (i) the result is a triangle ($3\le d$ sides). So every labelling is realised and these $2d+1$ points are shattered.


*Same construction as in (a); the only count that matters is “$\le d$ sides”.*

**Step 2.** **Upper bound.** Suppose a set $S$ of $2d+2$ points is shattered. *(i) Strictly convex position.* If some $p\in\mathrm{conv}(S\setminus\{p\})$, the labelling “$p$ negative, all others positive” would need a convex region containing $S\setminus\{p\}$, hence containing $p$. So every point of $S$ is a vertex of the convex hull and no three are collinear; call them $v_1,v_2,\dots$ in cyclic order. *(ii) Alternating labelling.* Make $v_1,v_3,\dots$ positive ($d+1$ of them) and $v_2,v_4,\dots$ negative ($d+1$ of them). Let $P$ be a convex polygon with $\le d$ vertices containing all positives and no negative. It has interior (it contains $d+1\ge4$ points in strictly convex position), so $P=\bigcap_eH_e$ over its $\le d$ edges, closed half-planes $H_e$. Each negative lies outside $P$, hence in the open complement $U_e$ of some $H_e$. *(iii) Each $U_e$ holds at most one negative.* Suppose $U_e$ held two negatives $v_a,v_b$. Both arcs of the cycle between them contain a positive (labels alternate); call them $q,q'$. The points $v_a,q,v_b,q'$ appear in this cyclic order on a convex polygon, so the segments $v_av_b$ and $qq'$ cross at a point $x$. Now $x$ is a convex combination of $v_a,v_b\in U_e$, and $U_e$ is convex, so $x\in U_e$; but $x$ is also a convex combination of $q,q'\in P\subseteq H_e$, so $x\in H_e$. Contradiction. *(iv) Counting.* The $\le d$ edges exclude at most $d$ negatives, but there are $d+1$. Contradiction, so no $2d+2$ points are shattered.


*$d$ sides can exclude at most $d$ alternating negatives, but $2d+2$ points have $d+1$ of them.*

**Corner case.** For $d=3$ this is (a). The polygon is a convex region with at most $d$ vertices, so at most $d$ sides; if fewer sides suffice, the argument only gets easier.

**Putting it together.** $\mathrm{VCdim}(\text{convex }\le d\text{-gons})=2d+1$.

**Further.** Without the convexity restriction (simple polygons) the dimension grows like $d\log d$ at most, which is (c).


### (c) Simple polygons $\mathcal{P}_d$


**Question.** Prove $\mathrm{VCdim}(\mathcal{P}_d)=O(d\log d)$ using triangulation and Problem 3.


*What is being asked.* Restate: simple polygons (not necessarily convex) with at most $d$ vertices; show their VC dimension is $O(d\log d)$ by writing each polygon as a union of triangles and invoking 3(b) with the triangle class from (a).

**Notation hint.** $\mathcal T$ = triangles, $\mathrm{VCdim}(\mathcal T)=7$ by (a). $\mathcal P_d$ = simple polygons with $\le d$ vertices, triangulated into $\le d-2$ triangles.

*Watch the notation.* Union of $d-2$ triangles gives $s=7(d-2)$, not $7$; 3(b) then yields $O(d\log d)$ and the $\log$ factor is the price of the generic composition. Monotonicity: a subclass has smaller VC dimension.

**In words.** In words: each simple polygon indicator is a Boolean OR of triangle indicators from a triangulation—compose VC bounds.

**Warm-up.** Quadrilateral with a reflex corner: triangulate by one diagonal into $2$ triangles; the polygon is the union of the two triangles.

**Step 1.** A simple polygon with $\le d$ vertices can be triangulated into $\le d-2$ triangles (given theorem). The closed polygon region is the union of the closed triangles (drop degenerate triangles that arise from collinear consecutive vertices). Pad with repeats to exactly $k=d-2$ triangles. So $\mathcal P_d\subseteq\{t_1\cup\cdots\cup t_{d-2}:t_j\in\mathcal T\}$ with $\mathcal T$ the class of triangles.


*A point is in the polygon iff it lies in some triangle of the triangulation.*

**Step 2.** The union is a fixed Boolean combination of $k=d-2$ sets from classes with $d_i=\mathrm{VCdim}(\mathcal T)=7$ (by (a)), so $s=7(d-2)$. By 3(b): $\mathrm{VCdim}(\mathcal P_d)\le4s\log_2(4s)=28(d-2)\log_2(28(d-2))=O(d\log d)$.


*3(b) only needs finite $d_i$ and a fixed recipe.*

**Corner case.** The bound is only an upper bound; I do not claim it is tight. The class $\mathcal P_d$ is a subclass of the union class, and VC dimension is monotone under inclusion.

**Putting it together.** $\mathrm{VCdim}(\mathcal P_d)\le28(d-2)\log_2(28(d-2))=O(d\log d)$.

**Further.** A convex $d$-gon is the intersection of $d$ half-planes, a simple polygon the union of $d-2$ triangles; both Boolean routes go through 3(b), and the price is the $\log d$.


### (d) Axis-aligned boxes $\mathcal{B}_n$


**Question.** VC dimension of $\mathcal{B}_n=\{\prod_{i=1}^n[a_i,b_i]\}$ in $\mathbb{R}^n$.


*What is being asked.* Restate: axis-parallel boxes $\prod_i[a_i,b_i]$ in $\mathbb R^n$. Show $\mathrm{VCdim}=2n$: a set of $2n$ points that is shattered, and no set of $2n+1$ points is.

**Notation hint.** Box $B=\prod_i[a_i,b_i]$, $a_i\le b_i$. $e_i$ = standard basis vector. For the upper bound: for each coordinate pick a minimizer and a maximizer in $S$.

*Watch the notation.* In the lower bound all intervals must contain $0$ (coordinates of the other points). The upper bound is the extreme-point argument, not a parameter count: $2n$ parameters do not by themselves bound the VC dimension.

**In words.** In words: $2n$ points $\pm e_i$ each own one endpoint; with $2n+1$ points one point is never an extreme point in any coordinate, so any box containing the others contains it.

**Warm-up.** $n=2$, points $(\pm1,0),(0,\pm1)$. Label $(1,0)$ and $(0,1)$ positive, the other two negative: box $[-\tfrac12,1]\times[-\tfrac12,1]$ works.

**Step 1.** **Lower bound $2n$.** Take the $2n$ points $\pm e_1,\dots,\pm e_n$. Given a labeling, set for each coordinate $i$: $b_i=1$ if $+e_i$ is positive and $b_i=\tfrac12$ otherwise; $a_i=-1$ if $-e_i$ is positive and $a_i=-\tfrac12$ otherwise. Every interval $[a_i,b_i]$ contains $0$. A positive point $+e_i$ has coordinate $1\le b_i$ in axis $i$ and $0$ in all others, so it is in the box; a negative $+e_i$ has coordinate $1>b_i=\tfrac12$, so it is out. Same for $-e_i$. So all $2^{2n}$ labelings occur.


*A point $\pm e_i$ is $0$ in every coordinate except $i$, so the other intervals just have to contain $0$; each endpoint $a_i$, $b_i$ then controls exactly one point.*

**Step 2.** **Upper bound.** Let $S$ be any $2n+1$ points. For each coordinate $i$ pick one point of $S$ with the smallest $i$-th coordinate and one with the largest. This selects $\le2n$ points; since $|S|=2n+1$, some $p\in S$ is not selected. Any box that contains all selected points contains, in every coordinate, the full range $[\min_Sx_i,\max_Sx_i]$, hence contains $p$ too. So the labeling “$p$ negative, all others positive” is impossible: $S$ is not shattered.


*The box is determined by its extremes, so the $\le2n$ extreme points “force” everything else inside.*

**Corner case.** Degenerate boxes ($a_i=b_i$) are allowed by the definition and are not needed above. The earlier idea of counting the $2n$ parameters does not prove an upper bound by itself; the extreme-point argument does.

**Putting it together.** $\mathrm{VCdim}(\mathcal B_n)=2n$.

**Further.** For $n=1$ this is intervals (VC dimension $2$); (e) later shows that parameter count alone is meaningless (one parameter $\omega$ gives infinite VC dimension).


### (e) Sine thresholds $\mathcal{H}_{\mathrm{sin}}$


**Question.** Prove $\mathcal{H}_{\mathrm{sin}}=\{x\mapsto\mathbf{1}\{\sin(\omega x)>0\}:\omega\in\mathbb{R}\}$ has infinite VC dimension.


*What is being asked.* Restate: for every $m$ find $m$ real points that $\{x\mapsto\mathbf 1\{\sin(\omega x)>0\}\}$ shatters, with $\omega$ chosen per labeling. A single parameter, still infinite VC dimension.

**Notation hint.** $h_\omega(x)=\mathbf 1\{\sin(\omega x)>0\}$. Points $x_j=10^{-j}$. Reduce angles mod $2\pi$.

*Watch the notation.* The explicit $\omega$ matters: “IVT in $\omega$” is not a proof. Keep signs strict (never land on $\sin=0$).

**In words.** In words: choose $\omega$ so that, for each point, the part of $\omega x_j$ coming from larger indices is a multiple of $2\pi$ (invisible) and the part from smaller indices is a small positive angle; the digit $1-b_j$ then adds $0$ or $\pi$.

**Warm-up.** $m=2$, $x_1=\tfrac1{10},x_2=\tfrac1{100}$. Labeling $(b_1,b_2)=(0,1)$: $\omega=\pi(1+10)=11\pi$; $\omega x_1=1.1\pi$ ($\sin<0$), $\omega x_2=0.11\pi$ ($\sin>0$).

**Step 1.** Take $x_j=10^{-j}$ for $j=1,\dots,m$. Given $b\in\{0,1\}^m$ put $$\omega=\pi\Bigl(1+\sum_{i=1}^m(1-b_i)\,10^{i}\Bigr).$$


*Each point $x_j$ sees the terms with $i>j$ as full multiples of $2\pi$ and the terms with $i<j$ as small corrections.*

**Step 2.** Compute $\omega x_j=\pi\,10^{-j}+\pi\sum_{i<j}(1-b_i)10^{i-j}+\pi(1-b_j)+\pi\sum_{i>j}(1-b_i)10^{i-j}$. The last sum is $\pi$ times a multiple of $10$, i.e. a multiple of $2\pi$, and disappears mod $2\pi$. The first two terms equal $\theta_j:=\pi\bigl(10^{-j}+\sum_{i<j}(1-b_i)10^{i-j}\bigr)$; since $0<10^{-j}+\sum_{i=1}^{j-1}10^{i-j}=\sum_{r=1}^{j}10^{-r}<\tfrac19$, we have $\theta_j\in(0,\pi/9)\subset(0,\pi)$. So $\omega x_j\equiv\theta_j+\pi(1-b_j)\pmod{2\pi}$.


*$\sum_{i<j}10^{i-j}<\tfrac19$, so $\theta_j$ stays strictly inside $(0,\pi)$.*

**Step 3.** If $b_j=1$: $\omega x_j\equiv\theta_j\in(0,\pi)$, so $\sin>0$ and $h_\omega(x_j)=1$. If $b_j=0$: $\omega x_j\equiv\theta_j+\pi\in(\pi,2\pi)$, so $\sin<0$ and $h_\omega(x_j)=0$. Hence $h_\omega$ realizes $b$ on $x_1,\dots,x_m$. As $m$ is arbitrary, $\mathrm{VCdim}(\mathcal H_{\sin})=\infty$.


*Strict signs: $\theta_j>0$ is what keeps the sine away from $0$.*

**Corner case.** Any fixed finite set of $\omega$'s would give a finite class, so unbounded $\omega$ is essential. The earlier “intermediate value on $\omega$” sketch was not a proof; the explicit $\omega$ is. I verified the construction numerically for all $2^m$ labelings with $m\le8$ (exact rational arithmetic for the angles mod $2\pi$).

**Putting it together.** $\mathrm{VCdim}(\mathcal H_{\sin})=\infty$ ($x_j=10^{-j}$, $\omega=\pi(1+\sum_i(1-b_i)10^i)$).

**Further.** So VC dimension is not the number of parameters; the family is “unboundedly oscillatory”, and by the fundamental theorem of PAC learning it is not PAC learnable.


---

## Problem 5. Radon and halfspace VC (15)

Affine geometry in $\mathbb{R}^n$; rotated boxes $\mathcal{B}_n^{\mathrm{rot}}$.


### (a) Radon's theorem


**Question.** Any $n+2$ points in $\mathbb{R}^n$ split into disjoint $A,B$ with $\mathrm{conv}(A)\cap\mathrm{conv}(B)\neq\varnothing$.


*What is being asked.* Restate: among any $n+2$ points of $\mathbb R^n$ find a split into two disjoint groups whose convex hulls share a point (Radon).

**Notation hint.** Affine dependence: $\sum\alpha_ix_i=0$ and $\sum\alpha_i=0$ (not $1$), from linear dependence of $(x_i,1)\in\mathbb R^{n+1}$.

*Watch the notation.* The weights must sum to $0$ and then be normalized by $s=\sum_{\alpha_i>0}\alpha_i$. No induction is needed.

**In words.** In words: balance positive weights against negative ones; the common weighted average is a point in both hulls.

**Warm-up.** $n=1$: $3$ points $x_1<x_2<x_3$ on a line; $A=\{x_2\}$, $B=\{x_1,x_3\}$, and $x_2\in\mathrm{conv}(B)$. $n=2$: four points, either one lies in the triangle of the others, or two segments cross.

**Step 1.** Points $x_1,\dots,x_{n+2}\in\mathbb R^n$. The $n+2$ vectors $(x_i,1)\in\mathbb R^{n+1}$ are linearly dependent (more vectors than dimensions): there are $\alpha_i$, not all $0$, with $$\sum_i\alpha_ix_i=0,\qquad\sum_i\alpha_i=0.$$


*The extra coordinate $1$ forces $\sum\alpha_i=0$ (note: it is $0$, not $1$); this is the affine dependence.*

**Step 2.** Let $A=\{i:\alpha_i>0\}$ and $B=\{i:\alpha_i\le0\}$. Since $\sum\alpha_i=0$ and $\alpha\ne0$, $A\ne\varnothing$ and some $\alpha_i<0$; put $s=\sum_{i\in A}\alpha_i=\sum_{i\in B}(-\alpha_i)>0$.


*The positive and the negative weights balance, so both sides have the same positive total $s$.*

**Step 3.** Define $c=\sum_{i\in A}\frac{\alpha_i}{s}x_i$. By $\sum\alpha_ix_i=0$ also $c=\sum_{i\in B}\frac{-\alpha_i}{s}x_i$. Both are convex combinations (weights $\ge0$, total $1$), so $c\in\mathrm{conv}(A)\cap\mathrm{conv}(B)$, and $A,B$ are disjoint.


*Points with $\alpha_i=0$ can sit on either side; they get weight $0$.*

**Corner case.** If the points are in general position there is a unique Radon partition. $n+1$ affinely independent points have no such dependence, so $n+2$ is sharp.

**Putting it together.** Radon: $\alpha\ne0$, $\sum\alpha_ix_i=0$, $\sum\alpha_i=0$; $A=\{\alpha_i>0\}$, $B$ = rest; $c=\sum_A\frac{\alpha_i}sx_i\in\mathrm{conv}(A)\cap\mathrm{conv}(B)$.

**Further.** Radon is also the engine of Helly's theorem; here it is used for the upper bound in (b).


### (b) VCdim of affine halfspaces $\mathcal{H}_n$


**Question.** Using Radon, find $\mathrm{VCdim}(\mathcal{H}_n)$ in $\mathbb{R}^n$.


*What is being asked.* Restate: affine halfspaces $\{x:\langle w,x\rangle+b\ge0\}$ in $\mathbb R^n$. Show $\mathrm{VCdim}=n+1$: $n+1$ points can be shattered, $n+2$ never.

**Notation hint.** $f(x)=\langle w,x\rangle+b$ affine; halfspace $=\{f\ge0\}$. Affine function preserves convex combinations.

*Watch the notation.* Lower bound: solve $f(x_i)=y_i$ by affine independence (no “general position” hand-wave). Upper bound: use Radon with the labeling $A$ positive and $B$ negative.

**In words.** In words: $n+1$ affinely independent points can be given any $\pm1$ values by an affine function; $n+2$ points have two groups with a common convex-hull point, which a single affine function cannot put on both sides.

**Warm-up.** $n=2$: three non-collinear points are shattered by lines; four points are not (Radon: either a point is in the triangle of the others, or two segments cross).

**Step 1.** **Lower bound.** Take affinely independent points $x_0,\dots,x_n$ (e.g. $0,e_1,\dots,e_n$). For any prescribed values $y_i\in\{+1,-1\}$ there is an affine function $f(x)=\langle w,x\rangle+b$ with $f(x_i)=y_i$ for all $i$: the linear system in the $n+1$ unknowns $(w,b)$ has the invertible matrix with rows $(x_i,1)$, by affine independence. The halfspace $\{f\ge0\}$ then contains exactly the points with $y_i=+1$.


*Affine independence is exactly invertibility of the $(n+1)\times(n+1)$ matrix.*

**Step 2.** **Upper bound.** Let $x_1,\dots,x_{n+2}$ be any $n+2$ points. By (a) there is a partition $A\sqcup B$ and $c\in\mathrm{conv}(A)\cap\mathrm{conv}(B)$. Suppose a halfspace $\{f\ge0\}$ ($f$ affine) labeled $A$ positive and $B$ negative. Then $f\ge0$ on $A$, so $f(c)\ge0$ because $f$ is affine and $c$ is a convex combination of points of $A$; and $f<0$ on $B$, so $f(c)<0$ by the same argument. Contradiction. So the labeling “$A$ positive, $B$ negative” is not realized and no $n+2$ points are shattered.


*An affine function keeps convex combinations: $f(\sum\lambda_ix_i)=\sum\lambda_if(x_i)$.*

**Corner case.** Closed halfspaces $f\ge0$ with the zero function (if $w=0,b\ge0$ everything positive) are included; that is harmless. The lower-bound points must be affinely independent, not just “generic”.

**Putting it together.** $\mathrm{VCdim}(\mathcal H_n)=n+1$.

**Further.** This is the dimension used for each half-space in (c); homogeneous halfspaces ($b=0$) have dimension $n$.


### (c) Rotated boxes $\mathcal{B}_n^{\mathrm{rot}}$


**Question.** Prove $\mathrm{VCdim}(\mathcal{B}_n^{\mathrm{rot}})=O(n^2\log n)$.


*What is being asked.* Restate: arbitrarily rotated and translated boxes in $\mathbb R^n$; show $\mathrm{VCdim}=O(n^2\log n)$ by seeing a box as an intersection of $2n$ halfspaces and using 3(b) with (b).

**Notation hint.** $\mathcal B_n^{\rm rot}$: boxes in an arbitrary orthonormal frame, arbitrary centre. $\mathcal H_n$: halfspaces, $\mathrm{VCdim}=n+1$.

*Watch the notation.* Count: $2n$ halfspaces each of VC dimension $n+1$, so $s=2n(n+1)=O(n^2)$ and 3(b) gives $O(n^2\log n)$. No need to count rotation parameters.

**In words.** In words: a rotated box is an AND of $2n$ halfspaces; 3(b) turns that into $O(n^2\log n)$.

**Warm-up.** $n=2$: a tilted rectangle is the intersection of $4$ halfplanes; each halfplane class has VC dimension $3$, so $s=12$ and the bound is $4\cdot12\log_2(48)$.

**Step 1.** A rotated, translated box is $\{x:|\langle u_j,x-c\rangle|\le r_j,\ j=1,\dots,n\}$ for an orthonormal basis $u_1,\dots,u_n$. Each condition is two halfspaces, so the box is $\bigcap_{l=1}^{2n}\{x:\langle w_l,x\rangle+b_l\ge0\}$ with $w_l=\pm u_j$. Hence $\mathcal B_n^{\rm rot}\subseteq\{H_1\cap\cdots\cap H_{2n}:H_l\in\mathcal H_n\}$.


*Only the fact “a box is an intersection of $2n$ halfspaces” is needed; orthogonality of the basis plays no role in the bound.*

**Step 2.** By 5(b), $\mathrm{VCdim}(\mathcal H_n)=n+1$. The intersection is a fixed Boolean recipe in $k=2n$ classes with $d_i=n+1$, so $s=2n(n+1)$. By 3(b) $\mathrm{VCdim}(\mathcal B_n^{\rm rot})\le4s\log_2(4s)=8n(n+1)\log_2\bigl(8n(n+1)\bigr)=O(n^2\log n)$.


*Direct substitution into 3(b); $\log_2(8n(n+1))=O(\log n)$.*

**Corner case.** The bound is an upper bound by inclusion into a larger class; I do not claim it is tight. Subclass $\Rightarrow$ no larger VC dimension.

**Putting it together.** $\mathrm{VCdim}(\mathcal B_n^{\rm rot})\le8n(n+1)\log_2(8n(n+1))=O(n^2\log n)$.

**Further.** The axis-parallel case (4d) has dimension exactly $2n$; allowing rotation can only increase it and the generic bound is quadratic up to the $\log$.


---

## Problem 6. Weighted Rademacher generalization (15)

Recall Theorem 3.3 (Mohri-style): for $\mathcal{G}$ mapping to $[0,1]$, with weights $w_i\ge0$, $\sum w_i=1$, define $\hat{\mathfrak{R}}_{S,w}(\mathcal{G})=\mathbb{E}_\sigma\sup_{g\in\mathcal{G}}\sum_i w_i\sigma_i g(Z_i)$ and $\mathfrak{R}_{m,w}(\mathcal{G})=\mathbb{E}_S\hat{\mathfrak{R}}_{S,w}$.


### (a) Population weighted bound


**Question.** With prob. $\ge1-\delta$, for all $g\in\mathcal{G}$: $$\mathbb{E}[g(Z)]\le\sum_i w_i g(Z_i)+2\mathfrak{R}_{m,w}(\mathcal{G})+\sqrt{\frac{\log(1/\delta)}{2}\sum_i w_i^2}.$$


*What is being asked.* Restate: redo the proof of Theorem 3.3 with weights $w_i$ in place of $1/m$ (weights fixed, nonnegative, $\sum w_i=1$; $Z_i$ i.i.d.). Two ingredients: McDiarmid on $\Phi(S)=\sup_g(\mathbb Eg-\sum_iw_ig(Z_i))$, and symmetrization $\mathbb E\Phi\le2\mathfrak R_{m,w}(\mathcal G)$.

**Notation hint.** Weights $w_i\ge0$ fixed, $\sum w_i=1$; $\Phi(S)=\sup_g(\mathbb Eg-\sum w_ig(Z_i))$; $\hat{\mathfrak R}_{S,w}=\mathbb E_\sigma\sup_g\sum w_i\sigma_ig(Z_i)$, $\mathfrak R_{m,w}=\mathbb E_S\hat{\mathfrak R}_{S,w}$. McDiarmid: $\mathbb P(\Phi-\mathbb E\Phi\ge t)\le e^{-2t^2/\sum c_j^2}$.

*Watch the notation.* Variance term is $\sum w_i^2$, not $(\sum w_i)^2$. Symmetrization uses $\sum w_i=1$ to write $\mathbb Eg=\mathbb E_{S'}\sum w_ig(Z_i')$. The weights are fixed numbers: do not swap them.

**In words.** In words: McDiarmid with Lipschitz constants $w_i$ controls the fluctuation of the worst gap, and a ghost sample plus random swaps bounds its mean by twice the weighted Rademacher complexity.

**Warm-up.** $w_i=1/m$: bounded differences $c_i=1/m$, $\sum c_i^2=1/m$, the tail is $\sqrt{\log(1/\delta)/(2m)}$, the textbook term. Weights $(\tfrac12,\tfrac12)$ ($m=2$): $\sum w_i^2=\tfrac12$.

**Step 1.** **Bounded differences.** Let $\Phi(S)=\sup_{g\in\mathcal G}\bigl(\mathbb E g(Z)-\sum_iw_ig(Z_i)\bigr)$. Change only $Z_j$ to $Z_j'$. Each $g$ takes values in $[0,1]$, so the bracket changes by $w_j|g(Z_j')-g(Z_j)|\le w_j$ for every $g$; a supremum of functions each moved by $\le w_j$ moves by $\le w_j$. So $c_j=w_j$.


*Same argument as the unweighted proof, with $1/m$ replaced by the weight of the changed coordinate.*

**Step 2.** **McDiarmid** (statement): if $\Phi(Z_1,\dots,Z_m)$ of independent variables changes by $\le c_j$ when only $Z_j$ changes, then $\mathbb P(\Phi-\mathbb E\Phi\ge t)\le\exp(-2t^2/\sum_jc_j^2)$. With $c_j=w_j$ and the right side set equal to $\delta$: $t=\sqrt{\tfrac{\log(1/\delta)}{2}\sum_iw_i^2}$. So with probability $\ge1-\delta$: $\Phi(S)\le\mathbb E\Phi+\sqrt{\tfrac{\log(1/\delta)}2\sum_iw_i^2}$.


*Solve $e^{-2t^2/\sum w_i^2}=\delta$ for $t$.*

**Step 3.** **Symmetrization.** Let $S'=(Z_1',\dots,Z_m')$ be an independent copy. Because $\sum w_i=1$, $\mathbb Eg(Z)=\mathbb E_{S'}\sum_iw_ig(Z_i')$. Hence $$\mathbb E\Phi=\mathbb E_S\sup_g\mathbb E_{S'}\sum_iw_i\bigl(g(Z_i')-g(Z_i)\bigr)\le\mathbb E_{S,S'}\sup_g\sum_iw_i\bigl(g(Z_i')-g(Z_i)\bigr),$$ since the supremum of an expectation is at most the expectation of the supremum.


*Here $\sum w_i=1$ is used (so the weighted average of $g(Z_i')$ is an unbiased estimate of $\mathbb Eg$).*

**Step 4.** Swapping $Z_i\leftrightarrow Z_i'$ does not change the law of $(S,S')$ (i.i.d.) and flips the sign of the $i$-th term; the weights are fixed numbers and stay put. So for any signs $\sigma$ the expectation is unchanged when we insert $\sigma_i$: $$\mathbb E\sup_g\sum_iw_i\sigma_i\bigl(g(Z_i')-g(Z_i)\bigr).$$ Split: $\sup(a+b)\le\sup a+\sup b$, and $-\sigma\overset d=\sigma$: $$\le\mathbb E\sup_g\sum_iw_i\sigma_ig(Z_i')+\mathbb E\sup_g\sum_iw_i(-\sigma_i)g(Z_i)=2\,\mathfrak R_{m,w}(\mathcal G).$$


*The Rademacher signs are exactly the effect of randomly swapping the ghost and the real sample point by point.*

**Step 5.** Together, with probability $\ge1-\delta$, simultaneously for all $g\in\mathcal G$: $$\mathbb E g(Z)\le\sum_iw_ig(Z_i)+2\mathfrak R_{m,w}(\mathcal G)+\sqrt{\tfrac{\log(1/\delta)}2\sum_iw_i^2}.$$


*$\Phi$ is the supremum, so the bound for $\Phi$ holds for every $g$ at once.*

**Corner case.** The tail uses $\sum w_i^2$, not $(\sum w_i)^2=1$; by Cauchy–Schwarz $\sum w_i^2\ge1/m$ with equality exactly at uniform weights, so uniform weights give the best tail. The weights must be non-random (they cannot depend on $S$); otherwise the swap step breaks.

**Putting it together.** With probability $\ge1-\delta$, for all $g$: $\mathbb Eg\le\sum_iw_ig(Z_i)+2\mathfrak R_{m,w}(\mathcal G)+\sqrt{\tfrac{\log(1/\delta)}2\sum_iw_i^2}$.

**Further.** Non-uniform weights arise for importance weighting and for data with unequal reliability; the price is the larger tail $\sqrt{\sum w_i^2}$.


### (b) Empirical weighted bound


**Question.** With prob. $\ge1-\delta$: $$\mathbb{E}[g(Z)]\le\sum_i w_i g(Z_i)+2\hat{\mathfrak{R}}_{S,w}(\mathcal{G})+3\sqrt{\frac{\log(2/\delta)}{2}\sum_i w_i^2}.$$


*What is being asked.* Restate: replace the population complexity $\mathfrak R_{m,w}$ by the data-dependent $\hat{\mathfrak R}_{S,w}$ at the price of one more McDiarmid and a union bound; the claim has $2\hat{\mathfrak R}_{S,w}+3\sqrt{\frac{\log(2/\delta)}2\sum w_i^2}$.

**Notation hint.** $\hat{\mathfrak R}_{S,w}$ changes by $\le w_j$ when $Z_j$ changes. Failure probabilities: $\delta/2$ for (a) and $\delta/2$ for the McDiarmid step on $\hat{\mathfrak R}_{S,w}$.

*Watch the notation.* Use $\log(2/\delta)$ in both tails; the count $2+1=3$ comes from the factor $2$ in front of $\mathfrak R_{m,w}$.

**In words.** In words: population bound, plus “the empirical complexity is within a McDiarmid tail of the population one”, union-bounded.

**Warm-up.** Uniform weights recover the unweighted bound with $3\sqrt{\log(2/\delta)/(2m)}$.

**Step 1.** Apply (a) with confidence $\delta/2$: with probability $\ge1-\delta/2$, for all $g$, $\mathbb Eg\le\sum w_ig(Z_i)+2\mathfrak R_{m,w}(\mathcal G)+\sqrt{\tfrac{\log(2/\delta)}2\sum w_i^2}$.


*Spend half of the failure probability here.*

**Step 2.** **Concentration of $\hat{\mathfrak R}_{S,w}$.** Changing $Z_j$ changes $\hat{\mathfrak R}_{S,w}=\mathbb E_\sigma\sup_g\sum_iw_i\sigma_ig(Z_i)$ by $\le w_j$ (inside the sup the $j$-th term moves by $w_j|\sigma_j||g(Z_j')-g(Z_j)|\le w_j$; the sup and $\mathbb E_\sigma$ keep that). McDiarmid for $-\hat{\mathfrak R}_{S,w}$ with $c_j=w_j$ and failure probability $\delta/2$: with probability $\ge1-\delta/2$, $\mathfrak R_{m,w}\le\hat{\mathfrak R}_{S,w}+\sqrt{\tfrac{\log(2/\delta)}2\sum w_i^2}$.


*Same McDiarmid, now on the empirical Rademacher complexity.*

**Step 3.** Union bound: both events hold with probability $\ge1-\delta$. Insert the second bound into the first: $$\mathbb Eg\le\sum w_ig(Z_i)+2\hat{\mathfrak R}_{S,w}+2\sqrt{\cdot}+\sqrt{\cdot}=\sum w_ig(Z_i)+2\hat{\mathfrak R}_{S,w}(\mathcal G)+3\sqrt{\tfrac{\log(2/\delta)}2\sum w_i^2}.$$


*Count: the factor $2$ in front of $\mathfrak R_{m,w}$ doubles one tail, plus the tail from (a): $2+1=3$.*

**Corner case.** Note the $\log(2/\delta)$ (not $\log(1/\delta)$): each of the two events gets $\delta/2$. If some $w_i=0$, that point neither enters the bound nor the tail.

**Putting it together.** W.p. $\ge1-\delta$ for all $g$: $\mathbb Eg\le\sum w_ig(Z_i)+2\hat{\mathfrak R}_{S,w}(\mathcal G)+3\sqrt{\tfrac{\log(2/\delta)}2\sum w_i^2}$.

**Further.** This is the form one actually uses, because $\hat{\mathfrak R}_{S,w}$ can be computed or bounded from the sample.


---

## Problem 7. PAC with one training mistake (15)

Binary $\mathcal{H}$; allow $\hat R_S(h)\le1/m$ (at most one mistake on $m$ samples). Ghost sample $S'\sim\mathcal{D}^m$ independent of $S$.


### (a) Ghost sample inequality


**Question.** Prove $$\mathbb{P}(\exists h:\hat R_S(h)\le1/m,\ R(h)>\varepsilon)\le2\,\mathbb{P}(\exists h:\hat R_S(h)\le1/m,\ \hat R_{S'}(h)>\varepsilon/2).$$


*What is being asked.* Restate: the textbook ghost-sample step, adapted to “at most one mistake on $S$”: the probability that some hypothesis looks nearly perfect on $S$ yet has true error $>\varepsilon$ is at most twice the probability that some nearly-perfect-on-$S$ hypothesis has more than $\varepsilon m/2$ mistakes on the ghost sample $S'$. Needs $m\varepsilon\ge8$.

**Notation hint.** $h_S$: a fixed-rule choice of a bad hypothesis depending only on $S$. $X=m\hat R_{S'}(h_S)\sim\mathrm{Bin}(m,R(h_S))$ given $S$. Chebyshev: $\mathbb P(|X-\mu|\ge a)\le\mathrm{Var}X/a^2$.

*Watch the notation.* The condition is $m\varepsilon\ge8$ (not $2$): $4/(m\varepsilon)\le1/2$. The hypothesis must be chosen from $S$ alone before looking at $S'$.

**In words.** In words: if a bad hypothesis exists, a fresh sample reveals it as bad (more than $\varepsilon m/2$ errors) with probability at least $\tfrac12$.

**Warm-up.** $m=100$, $\varepsilon=0.2$ ($m\varepsilon=20\ge8$), $R(h)=0.6$: $m\hat R_{S'}(h)\sim\mathrm{Bin}(100,0.6)$ has mean $60$, and we only ask for more than $\varepsilon m/2=10$ errors; Chebyshev says that fails with probability $\le4/(m\varepsilon)=0.2$.

**Step 1.** Let $A$ be the event $\{\exists h:\hat R_S(h)\le1/m,\ R(h)>\varepsilon\}$ and $B=\{\exists h:\hat R_S(h)\le1/m,\ \hat R_{S'}(h)>\varepsilon/2\}$. On $A$ pick (by a fixed rule, as a function of $S$) one such $h=h_S$. $S'$ is independent of $S$, so given $S$ the count $X=m\hat R_{S'}(h_S)$ is $\mathrm{Bin}(m,p)$ with $p=R(h_S)>\varepsilon$.


*Fix the hypothesis using only $S$; then the ghost sample is a fresh sample for that fixed $h_S$.*

**Step 2.** **Chebyshev** (statement): $\mathbb P(|X-\mu|\ge a)\le\mathrm{Var}(X)/a^2$. Here $\mu=mp>m\varepsilon$ and $\mathrm{Var}(X)=mp(1-p)\le\mu$. The event $X\le m\varepsilon/2$ implies $X\le\mu/2$ (since $m\varepsilon/2<\mu/2$), i.e. $|X-\mu|\ge\mu/2$. So $\mathbb P(X\le m\varepsilon/2\mid S)\le\frac{\mu}{(\mu/2)^2}=\frac4\mu<\frac4{m\varepsilon}\le\frac12$, using $m\varepsilon\ge8$.


*This is where $m\varepsilon\ge8$ is used: it makes the failure probability at most $\tfrac12$ (with $m\varepsilon\ge2$ only, one would get $4/(m\varepsilon)\le2$, which is useless).*

**Step 3.** Hence $\mathbb P(\hat R_{S'}(h_S)>\varepsilon/2\mid S)\ge\tfrac12$ on $A$, and $B\supseteq A\cap\{\hat R_{S'}(h_S)>\varepsilon/2\}$. Taking expectation over $S$: $\mathbb P(B)\ge\tfrac12\mathbb P(A)$, i.e. $\mathbb P(A)\le2\,\mathbb P(B)$.


*Condition on $S$, use the conditional bound, integrate.*

**Corner case.** Must have $\hat R_S(h)\le1/m$ (not $=0$): the same $h_S$ works for both events. Sanity check of Chebyshev when $R(h)$ is just above $\varepsilon$: $p=\varepsilon$, $\mu=m\varepsilon$; the bound $4/(m\varepsilon)$ is the worst case.

**Putting it together.** $\mathbb P(\exists h:\hat R_S(h)\le\tfrac1m,R(h)>\varepsilon)\le2\,\mathbb P(\exists h:\hat R_S(h)\le\tfrac1m,\hat R_{S'}(h)>\tfrac\varepsilon2)$ for $m\varepsilon\ge8$.

**Further.** The constant $8$ is the one that makes Chebyshev give $\tfrac12$; it is also why the theorem is stated for $m\varepsilon\ge8$.


### (b) Hypergeometric mistake split


**Question.** A pool $T$ of $2m$ examples is split uniformly at random into $S,S'$ of size $m$ each. Fix $h$ with exactly $\ell\ge1$ errors on $T$. Show $\mathbb P(h\text{ has at most one error on }S)\le\ell\,2^{-(\ell-1)}$.


*What is being asked.* Restate: the split is a uniformly random choice of which $m$ of the $2m$ slots go to $S$. “At most one error on $S$” means all but at most one of the $\ell$ erroneous slots land in $S'$. Hint: choose the one allowed error and force all others into $S'$.

**Notation hint.** Slots $1,\dots,2m$; $S$ = uniformly random $m$-subset of slots; $e_1,\dots,e_\ell$ the error slots of $h$ on $T$. $F_j$: all errors except $e_j$ are in $S'$.

*Watch the notation.* The split is a uniform $m$-subset (hypergeometric), not i.i.d. coins: each step is $\frac{m-i}{2m-i}\le\frac12$. The union has $\ell$ events, so the factor is $\ell$ (not $\ell+1$).

**In words.** In words: at most one error in $S$ means some error is “excused” and all the rest sit in $S'$; each choice of excused error costs at most $2^{-(\ell-1)}$.

**Warm-up.** $m=2$, $\ell=2$ (four slots, two errors): $\binom42=6$ splits; both errors in $S'$: $1$ split; exactly one in $S$: $4$ splits; so $\mathbb P(\le1\text{ error})=5/6\le2\cdot2^{-1}=1$. ($\ell2^{-(\ell-1)}$ may exceed $1$ for small $\ell$; the bound is then trivial.)

**Step 1.** Let $e_1,\dots,e_\ell$ be the erroneous slots. The event $E=\{$at most one $e_i$ lies in $S\}$ is the union over $j=1,\dots,\ell$ of $F_j=\{$all $e_i$, $i\ne j$, lie in $S'\}$: if no error is in $S$, every $F_j$ holds; if exactly one, $e_j$, is in $S$, then $F_j$ holds. So $\mathbb P(E)\le\sum_j\mathbb P(F_j)$.


*Union bound over the choice of the “one allowed” error; the events overlap, so only $\le$.*

**Step 2.** Compute $\mathbb P(F_j)$ for $\ell-1$ fixed slots. Place them one at a time: the first lies in $S'$ with probability $\frac m{2m}$, the second (given the first) with $\frac{m-1}{2m-1}$, and so on: $$\mathbb P(F_j)=\prod_{i=0}^{\ell-2}\frac{m-i}{2m-i}\le\Bigl(\frac12\Bigr)^{\ell-1},$$ since $\frac{m-i}{2m-i}\le\frac12$ for $i\ge0$ (cross-multiply: $2m-2i\le2m-i$). (If $\ell>m+1$, at least $\ell-m\ge2$ errors must fall in $S$, so $\mathbb P(E)=0\le\ell\,2^{-(\ell-1)}$ trivially.)


*Sampling without replacement: each placement is at most as likely as a fair coin. This is exactly what is wrong with the i.i.d.-coin chain $(\ell+1)2^{-\ell}$ one sometimes sees: the split is a uniform $m$-subset, not independent coins.*

**Step 3.** So $\mathbb P(\text{at most one error on }S)\le\ell\cdot2^{-(\ell-1)}$.


*$\ell$ events, each $\le2^{-(\ell-1)}$.*

**Corner case.** $\ell=1$: the bound is $1$ (trivial: one error can always be the single allowed one). $\ell=2$, $m=2$: exact $5/6$ against bound $1$. Do not use independent fair coins for each slot: that changes the model (not equal-size halves) and the chain $\ell\,2^{-(\ell-1)}\to(\ell+1)2^{-\ell}$ is false for the uniform split (the example gives $5/6>3/4$).

**Putting it together.** $\mathbb P(\text{at most one error of }h\text{ in }S\mid\ell\text{ errors in }T)\le\ell\,2^{-(\ell-1)}$.

**Further.** The exact probability is hypergeometric, but any bound of the form $\mathrm{poly}(\ell)\,2^{-\ell}$ would be enough for (c); the factor $\ell$ here is the price of allowing one mistake.


### (c) Combinatorial PAC bound


**Question.** Combine (a–b) and growth function: $$\mathbb{P}(\exists h:\hat R_S(h)\le1/m,\ R(h)>\varepsilon)\le8m\,\Pi_{\mathcal{H}}(2m)\,2^{-m\varepsilon/2}.$$


*What is being asked.* Restate: combine the ghost sample (a), the exchangeable split (b) and the growth function to get $\mathbb P(\exists h:\hat R_S(h)\le1/m,R(h)>\varepsilon)\le8m\Pi_{\mathcal H}(2m)2^{-m\varepsilon/2}$, for $m\varepsilon\ge8$.

**Notation hint.** $T$ = pooled $2m$ slots, split uniformly; $h|_T$ = error pattern; $\Pi_{\mathcal H}(2m)$ bounds the number of patterns. $g(x)=x2^{-(x-1)}$ decreasing for $x\ge2$.

*Watch the notation.* Use $\ell>m\varepsilon/2\ge4$ so $g$ is decreasing and the worst case is the smallest $\ell$. The result $2m\Pi2^{-m\varepsilon/2}$ is within the requested $8m$.

**In words.** In words: ghost sample reduces to a random split of $2m$ points; there are only $\Pi(2m)$ patterns, and each bad pattern has too many errors to hide all but one of them in $S'$ by luck.

**Warm-up.** $m=100$, $\varepsilon=0.2$: $m\varepsilon/2=10$, so a bad hypothesis has $\ell>10$ errors on $T$; $\ell2^{-(\ell-1)}\le11\cdot2^{-10}$ at $\ell=11$ (the maximum over $\ell\ge11$), roughly $0.011$ per labeling.

**Step 1.** By (a), the probability is at most $2\mathbb P(B)$, $B=\{\exists h:\hat R_S(h)\le1/m,\hat R_{S'}(h)>\varepsilon/2\}$. Since $S,S'$ are i.i.d., $(S,S')$ has the same law as: draw $T$ of size $2m$, then split it uniformly at random into two halves. So $\mathbb P(B)=\mathbb E_T\bigl[\mathbb P_{\text{split}}(B\mid T)\bigr]$.


*Exchangeability: the union of two i.i.d. samples, randomly re-split, is distributed as before.*

**Step 2.** Fix $T$. The hypothesis class acts on $T$ through at most $\Pi_{\mathcal H}(2m)$ distinct error patterns. If $B$ happens for $h$ then $\hat R_{S'}(h)>\varepsilon/2$ gives more than $m\varepsilon/2$ errors on $S'$, so $\ell>m\varepsilon/2\ (\ge4)$ errors on $T$, and $h$ has $\le1$ error on $S$. By (b), for a given pattern with $\ell$ errors, that has probability $\le\ell2^{-(\ell-1)}$. The function $x\mapsto x2^{-(x-1)}$ is decreasing for $x\ge2$ (derivative $2^{-(x-1)}(1-x\ln2)<0$ for $x>1.44$), and $\ell>m\varepsilon/2\ge4$, so $$\ell2^{-(\ell-1)}\le\frac{m\varepsilon}2\,2^{-(m\varepsilon/2-1)}=m\varepsilon\,2^{-m\varepsilon/2}\le m\,2^{-m\varepsilon/2}.$$


*Monotonicity lets me plug in the smallest allowed $\ell$; $\varepsilon<1$ gives the last step.*

**Step 3.** Union bound over the $\le\Pi_{\mathcal H}(2m)$ patterns: $\mathbb P(B\mid T)\le\Pi_{\mathcal H}(2m)\,m\,2^{-m\varepsilon/2}$. Hence $$\mathbb P(\exists h:\hat R_S(h)\le\tfrac1m,R(h)>\varepsilon)\le2\mathbb P(B)\le2m\,\Pi_{\mathcal H}(2m)\,2^{-m\varepsilon/2}\le8m\,\Pi_{\mathcal H}(2m)\,2^{-m\varepsilon/2}.$$


*The derived constant $2m$ is stronger than the requested $8m$ and implies it.*

**Corner case.** Conditioning is on $T$ (as a multiset of slots with their labels), and the randomness is only the split; $\Pi_{\mathcal H}(2m)$ counts patterns on this fixed $T$, so it is a bound on the number of distinct $h|_T$. If the same $x$ occurs twice, slots (not values) are split; nothing changes.

**Putting it together.** $\mathbb P(\exists h:\hat R_S(h)\le\tfrac1m,R(h)>\varepsilon)\le2m\Pi_{\mathcal H}(2m)2^{-m\varepsilon/2}\le8m\Pi_{\mathcal H}(2m)2^{-m\varepsilon/2}$.

**Further.** In the realizable case $\hat R_S(h)=0$ the same argument gives $2\Pi_{\mathcal H}(2m)2^{-m\varepsilon/2}$ (all $\ell$ errors must lie in $S'$: probability $\le2^{-\ell}$).


### (d) Sauer rate with one mistake


**Question.** If $d=\mathrm{VCdim}(\mathcal{H})\le m$, with prob. $\ge1-\delta$ every $h$ with $\hat R_S(h)\le1/m$ has $$R(h)\le C\frac{d\log(em/d)+\log(1/\delta)}{m}.$$


*What is being asked.* Restate: with $d=\mathrm{VCdim}(\mathcal H)\le m$, find $\varepsilon$ such that the right side of (c) is $\le\delta$, and show this $\varepsilon$ is $C\frac{d\log(em/d)+\log(1/\delta)}m$. Take $d\ge1$ (else $\mathcal H$ is one function) and $0<\delta<1$; $\log$ natural.

**Notation hint.** Sauer: $\Pi_{\mathcal H}(2m)\le(2em/d)^d$ for $d\le2m$. Take $\varepsilon_0=\frac2m(d\log_2\frac{2em}d+\log_2\frac{8m}\delta)$.

*Watch the notation.* Check $m\varepsilon_0\ge8$ and $\varepsilon_0<1$ (else trivial). Absorb $\log_2(8m)$ using $d\ge1$: $d\ln(em/d)\ge\ln(em)$. State $d\ge1$.

**In words.** In words: choose $\varepsilon_0$ so that $8m(2em/d)^d2^{-m\varepsilon_0/2}=\delta$, then clean up the logs into the clean $C\,\frac{d\log(em/d)+\log(1/\delta)}m$ form.

**Warm-up.** $d=10$, $m=1000$, $\delta=0.05$: $d\log_2(2em/d)=10\log_2(543.7)\approx90.9$ and $\log_2(8m/\delta)=\log_2(160000)\approx17.3$, so $\varepsilon_0\approx2(90.9+17.3)/1000\approx0.22$.

**Step 1.** **Sauer** (statement, proved in 3(b)): $\Pi_{\mathcal H}(2m)\le\sum_{j\le d}\binom{2m}j$. For $n=2m\ge d$ the sum is at most $(en/d)^d$: since $(d/n)^d\le(d/n)^j$ for $j\le d$, $(\tfrac dn)^d\sum_{j\le d}\binom nj\le\sum_{j\le d}\binom nj(\tfrac dn)^j\le(1+\tfrac dn)^n\le e^d$. So $\Pi_{\mathcal H}(2m)\le(2em/d)^d$. Define $$\varepsilon_0=\frac2m\Bigl(d\log_2\frac{2em}d+\log_2\frac{8m}\delta\Bigr).$$ Then $2^{-m\varepsilon_0/2}=(2em/d)^{-d}\cdot\frac\delta{8m}$, so $8m\,\Pi_{\mathcal H}(2m)2^{-m\varepsilon_0/2}\le\delta$.


*Choose $\varepsilon_0$ so that the exponent cancels the growth function and leaves exactly $\delta$.*

**Step 2.** If $\varepsilon_0\ge1$, then trivially $R(h)\le1\le\varepsilon_0$. Otherwise $\varepsilon_0<1$ and $m\varepsilon_0\ge2(d\log_2(2e)+3)\ge8$ (since $d\ge1$, $\log_2(2e)>2.4$, $\log_2(8m)\ge3$), so (c) applies with $\varepsilon=\varepsilon_0$: with probability $\ge1-\delta$ no $h$ has $\hat R_S(h)\le1/m$ and $R(h)>\varepsilon_0$. So with probability $\ge1-\delta$ every $h$ with at most one mistake has $R(h)\le\varepsilon_0$.


*Both conditions of (c), $m\varepsilon\ge8$ and $\varepsilon<1$, are checked.*

**Step 3.** **Simplify.** $\log_2\frac{2em}d=1+\log_2\frac{em}d\le2\log_2\frac{em}d$ because $\frac{em}d\ge e>2$. Also $f(d)=d\ln(em/d)$ is increasing for $d\le m$ ($f'=\ln(m/d)\ge0$), so $d\ln\frac{em}d\ge\ln(em)$ and $\log_2(8m)=3+\log_2m\le3\log_2(em)\le3d\log_2\frac{em}d$. Hence $$\varepsilon_0\le\frac2m\Bigl(2d\log_2\tfrac{em}d+3d\log_2\tfrac{em}d+\log_2\tfrac1\delta\Bigr)\le\frac{10\,d\log_2(em/d)+2\log_2(1/\delta)}m.$$ With $\log_2x=\ln x/\ln2$ and $\frac{2}{\ln2}\le\frac{10}{\ln2}$: $\varepsilon_0\le\frac{10\,d\log_2(em/d)+2\log_2(1/\delta)}m\le C\,\frac{d\log(em/d)+\log(1/\delta)}m$ with $C=10/\ln2<15$, giving $R(h)\le C\,\frac{d\log(em/d)+\log(1/\delta)}m$.


*Absorb the $\log m$ from the factor $8m$ into $d\log(em/d)$ (possible because $d\ge1$).*

**Corner case.** Need $d\ge1$ and $d\le m$ (so Sauer's $(2em/d)^d$ form is valid: $2m\ge d$). The factor $8m$ in (c) costs only $\log m\lesssim d\log(em/d)$, so it does not change the rate. $\delta$ close to $1$ is harmless: $d\log(em/d)\ge1$ keeps the right side positive.

**Putting it together.** With probability $\ge1-\delta$, every $h$ with $\hat R_S(h)\le1/m$ has $R(h)\le C\,\frac{d\log(em/d)+\log(1/\delta)}m$, $C<15$.

**Further.** Same rate as the realizable case up to the constant: allowing one training mistake costs nothing in the rate; allowing $k$ mistakes would cost a factor $\sim k$ in the sample complexity.


---

## Problem 8. No free lunch (bonus) (20 bonus)

Finite $\mathcal{X}$, learner $A(S)$, $|S|=m\le|\mathcal{X}|/2$, loss $\ell_D(h)=\mathbb{P}_{(x,y)\sim D}[h(x)\ne y]$.


### (a) Finite NFL construction


**Question.** $A$ is any learner (deterministic map from training sets to $\{0,1\}^{\mathcal X}$), $|\mathcal X|\ge2m$, $\ell_D(h)=\mathbb P_{(x,y)\sim D}[h(x)\ne y]$. Show there is a distribution $D$ over $\mathcal X\times\{0,1\}$ such that (1) some $f$ has $\ell_D(f)=0$, and (2) $\mathbb P_{S\sim D^m}[\ell_D(A(S))\ge1/8]\ge1/7$.


*What is being asked.* Restate: whatever the learner does, there is a world (a realizable $D$) where it fails with constant probability. Use a $2m$-point subset $C$ and all $2^{2m}$ labelings of it; average over the worlds; then convert an average error $\ge\tfrac14$ into a probability statement.

**Notation hint.** $C$: $2m$ points; $f_1,\dots,f_T$, $T=2^{2m}$, all labelings of $C$; $D_i$ uniform over $\{(x,f_i(x))\}$. $v_1..v_p$: points of $C$ unseen in a given training sequence, $p\ge m$.

*Watch the notation.* The denominator is $2m$ (all of $C$) but only the $p\ge m$ unseen points are counted, so $\ge\frac1{2p}\cdot$. Reverse Markov: $\mathbb P(Z\ge a)\ge(\mathbb EZ-a)/(1-a)$, which gives $1/7$ at $a=1/8$.

**In words.** In words: among $2^{2m}$ equally plausible target labelings, at each point the learner has not seen it guesses wrong in half of them; averaging gives error $\ge\tfrac14$, and an error that large on average cannot be rare.

**Warm-up.** $m=1$, $C=\{1,2\}$: four worlds $f_{00},f_{01},f_{10},f_{11}$ ($D_i$ uniform on $\{(x,f_i(x))\}$). After seeing one labeled example, say $x=1$, the learner must guess $f(2)$; the worlds $f_{i0}$ and $f_{i1}$ look the same, so it is wrong on one of them: average error over worlds on the unseen point $\ge\frac12$, i.e. $\ge\frac14$ overall on $C$.

**Step 1.** Pick $C\subseteq\mathcal X$ with $|C|=2m$ and enumerate the $T=2^{2m}$ functions $f_1,\dots,f_T:C\to\{0,1\}$. Let $D_i$ be uniform over the pairs $(x,f_i(x))$, $x\in C$. Then $\ell_{D_i}(f_i)=0$ (this is part (1)) and $\ell_{D_i}(h)=\frac1{2m}\sum_{x\in C}\mathbf 1\{h(x)\ne f_i(x)\}$.


*Each world has a perfect target, but the target is one of $2^{2m}$ equally plausible labelings.*

**Step 2.** Sequences of $m$ points of $C$: there are $k=(2m)^m$, $S_1,\dots,S_k$. For world $i$ the training set is $S_j^i=\bigl((x,f_i(x))\bigr)_{x\in S_j}$. Show $\max_i\mathbb E_{S\sim D_i^m}\ell_{D_i}(A(S))\ge\tfrac14$. Indeed $\max_i\ge\frac1T\sum_i$ and $\mathbb E_{S\sim D_i^m}=\frac1k\sum_j$, so $\max_i\mathbb E\ge\frac1k\sum_j\frac1T\sum_i\ell_{D_i}(A(S_j^i))\ge\min_j\frac1T\sum_i\ell_{D_i}(A(S_j^i))$.


*max $\ge$ average over worlds, and average over $j$ of a quantity is $\ge$ its minimum.*

**Step 3.** Fix $j$ and let $v_1,\dots,v_p$ be the points of $C$ not occurring in $S_j$; $p\ge m$ (at most $m$ points occur). For every $h$: $\ell_{D_i}(h)\ge\frac1{2m}\sum_{r\le p}\mathbf 1\{h(v_r)\ne f_i(v_r)\}\ge\frac1{2p}\sum_{r\le p}\mathbf 1\{h(v_r)\ne f_i(v_r)\}$, using $p\ge m$. Now pair worlds: $f_i$ and $f_{i'}$ differing only at $v_r$ give the *same* training set $S_j^i=S_j^{i'}$, hence the same output $A(S_j^i)$, which therefore errs on $v_r$ in exactly one of the two. So for each $r$, over the $T$ worlds, $A(S_j^i)$ errs at $v_r$ in exactly $T/2$ of them: $\frac1T\sum_i\mathbf 1\{A(S_j^i)(v_r)\ne f_i(v_r)\}=\tfrac12$. Therefore $\frac1T\sum_i\ell_{D_i}(A(S_j^i))\ge\frac1{2p}\cdot p\cdot\frac12=\tfrac14$.


*The learner cannot know the labels of the points it has not seen; half of the worlds make its guess wrong at each unseen point.*

**Step 4.** Fix a world $D=D_i$ achieving $\mathbb E_S\,\ell_D(A(S))\ge\tfrac14$. The loss $Z=\ell_D(A(S))\in[0,1]$. **Reverse Markov:** $\mathbb E Z\le\mathbb P(Z\ge a)\cdot1+a\cdot\mathbb P(Z<a)\le\mathbb P(Z\ge a)+a$. With $a=\tfrac18$: $\mathbb P(Z\ge\tfrac18)\ge\tfrac14-\tfrac18=\tfrac18$. Sharper: $\mathbb EZ\le\mathbb P(Z\ge a)+a(1-\mathbb P(Z\ge a))$ gives $\mathbb P(Z\ge a)\ge\frac{\mathbb EZ-a}{1-a}=\frac{1/4-1/8}{7/8}=\frac17$.


*Use the sharper form to get exactly the requested $\tfrac17$.*

**Corner case.** If $A$ is randomized, condition on its coins and argue as above for each fixed outcome (or average inside the first expectation). The assumption $m\le|\mathcal X|/2$ is what guarantees $2m$ points exist; and $p\ge m$ is what makes at least half of $C$ unseen.

**Putting it together.** There is a realizable $D$ with $\mathbb P_S[\ell_D(A(S))\ge\tfrac18]\ge\tfrac17$ (average error over worlds $\ge\tfrac14$, then reverse Markov).

**Further.** This is the finite-$\mathcal X$ no-free-lunch theorem; restricting the learner to a class $\mathcal H$ of bounded VC dimension is exactly what breaks the adversary's freedom to label unseen points.


### (b) Infinite $\mathcal{X}$ and practice


**Question.** $\mathcal X$ infinite. Use (a) to show $\mathcal H=\{0,1\}^{\mathcal X}$ is not PAC-learnable. Then explain why very large, flexible models (neural networks, with a huge capacity that approximates almost any function) still work well in practice, and whether this contradicts the no-free-lunch theorem.


*What is being asked.* Restate: (i) a PAC learner would give, for every $D$ with a perfect target, error $\le\varepsilon$ with probability $\ge1-\delta$ from $m(\varepsilon,\delta)$ samples. (ii) Compare: NFL is a worst-case-over-targets statement; practice is not worst-case.

**Notation hint.** PAC-learnable: $\exists A,m(\varepsilon,\delta)$: for all realizable $D$, $\mathbb P_S[\ell_D(A(S))>\varepsilon]\le\delta$. Take any $\varepsilon<1/8$ and $\delta<1/7$ (say both $1/10$): the event $\ell_D\ge1/8$ then sits inside $\ell_D>\varepsilon$.

*Watch the notation.* Use (a) with $m=m(\varepsilon,\delta)$; it applies for every $m$ because $\mathcal X$ is infinite. Mind strict vs. non-strict: (a) gives $\ell_D\ge\frac18$, PAC bounds $\ell_D>\varepsilon$, so need $\varepsilon<\frac18$. Answer both halves: the proof and the discussion (no contradiction, with reasons).

**In words.** In words: for every sample size there is a world defeating the learner; practice works because the world is not adversarial and the model has a bias.

**Warm-up.** Take $\varepsilon=\tfrac1{10}$ and $\delta=\tfrac1{10}$ (any $\varepsilon<\tfrac18$, $\delta<\tfrac17$ works): a learner with sample size $m$ would need $\mathbb P[\ell_D(A(S))>\varepsilon]\le\delta$ for all realizable $D$. But $\{\ell_D\ge\tfrac18\}\subseteq\{\ell_D>\varepsilon\}$ has probability $\ge\tfrac17>\delta$ by (a), for every $m$.

**Step 1.** **Not PAC-learnable.** Suppose some algorithm $A$ PAC-learns $\{0,1\}^{\mathcal X}$ with sample size $m_0=m(\varepsilon,\delta)$, where $\varepsilon=\tfrac1{10}<\tfrac18$ and $\delta=\tfrac1{10}<\tfrac17$. Since $\mathcal X$ is infinite, pick a finite subset $C\subseteq\mathcal X$ of size $|C|=2m_0$. Applying (a) on $C$ (with $m=m_0$, assigning zero probability outside $C$ and extending the target $f$ arbitrarily to $\mathcal X$) yields a realizable distribution $D$ on $\mathcal X\times\{0,1\}$ with $\mathbb P_S[\ell_D(A(S))\ge\tfrac18]\ge\tfrac17$. The event $\{\ell_D(A(S))\ge\tfrac18\}$ is contained in $\{\ell_D(A(S))>\varepsilon\}$ (as $\tfrac18>\varepsilon$), and PAC-learnability requires the latter to have probability $\le\delta<\tfrac17$. So $\tfrac17\le\mathbb P[\ell_D\ge\tfrac18]\le\delta<\tfrac17$. Contradiction; so no algorithm learns $\{0,1\}^{\mathcal X}$, whatever the sample size. (Equivalent to $\mathrm{VCdim}=\infty$ by the fundamental theorem.)


*PAC learnability asks for a finite $m(\varepsilon,\delta)$ working for all $D$; NFL gives for each $m$ a $D$ that defeats it; infinite $\mathcal X$ makes the condition $m\le|\mathcal X|/2$ hold for every $m$.*

**Step 2.** **Practice.** NFL says no learner succeeds for *all* targets and distributions. It does not say a particular learner fails on the problems we actually meet. A network is not “all of $\{0,1\}^{\mathcal X}$”: (i) the architecture, the optimizer (e.g. SGD's implicit bias toward simple/low-norm solutions), regularization and data augmentation form an inductive bias that prefers some functions; (ii) real distributions are structured (smooth, compositional, low-intrinsic-dimension), so the effective hypothesis space is small relative to its capacity; (iii) capacity-based (VC) bounds are vacuous for such models, but norm-, margin-, PAC-Bayes- and stability-based bounds depend on the learned function, not on the nominal capacity. So there is no contradiction: success is evidence about the data-generating process and the bias, not a refutation of NFL.


*NFL is a theorem about the worst case over all $(D,f)$; generalization in practice is about a restricted, structured set of $(D,f)$ together with a matching bias.*

**Corner case.** Non-learnability with $m(\varepsilon,\delta)$ needs the learner not to depend on $D$; a learner that knows the structure (prior) is allowed to succeed on a subclass. With a countable $\mathcal X$ one can even restrict to a subclass with finite VC dimension (e.g. thresholds) and PAC-learn it: the issue is the full class, not infinite $\mathcal X$ itself.

**Putting it together.** $\{0,1\}^{\mathcal X}$ is not PAC-learnable for infinite $\mathcal X$ (by (a): any $\varepsilon<\tfrac18$, $\delta<\tfrac17$ fails for every $m$); modern models do not contradict NFL because they rely on an inductive bias and structured data, not on learning arbitrary targets.

**Further.** The hypothesis class is fixed before seeing data; what practice adds is a *prior* over functions that makes a tiny fraction of them likely, which is exactly the assumption NFL says is necessary.


