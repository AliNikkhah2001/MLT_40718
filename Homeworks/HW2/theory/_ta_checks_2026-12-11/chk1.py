import itertools, random, math
from fractions import Fraction
import numpy as np

# ---- 3(c): VC dim of tree-cut class F
def tree_class(n, edges):
    adj={i:[] for i in range(n)}
    for a,b in edges: adj[a].append(b); adj[b].append(a)
    sets={frozenset(),frozenset(range(n))}
    for a,b in edges:
        # component of a after deleting (a,b)
        seen={a}; st=[a]
        while st:
            u=st.pop()
            for v in adj[u]:
                if (u,v) in ((a,b),(b,a)): continue
                if v not in seen: seen.add(v); st.append(v)
        sets.add(frozenset(seen)); sets.add(frozenset(range(n))-frozenset(seen))
    return sets
def vc(sets,n):
    best=0
    for k in range(1,n+1):
        ok=False
        for P in itertools.combinations(range(n),k):
            pats={tuple(int(x in s) for x in P) for s in sets}
            if len(pats)==2**k: ok=True;break
        if ok: best=k
        else: break
    return best
random.seed(1)
res=set()
for trial in range(300):
    n=random.randint(4,10)
    edges=[(i,random.randrange(i)) for i in range(1,n)]
    deg=[0]*n
    for a,b in edges: deg[a]+=1;deg[b]+=1
    leaves=sum(d==1 for d in deg)
    res.add((leaves>=3, vc(tree_class(n,edges),n)))
print("3c (>=3 leaves?, VC):",sorted(res))

# ---- 4(e): sin construction exact
def check_sin(m):
    from math import pi
    ok=True
    for y in itertools.product([0,1],repeat=m):
        # omega = pi*(1+sum (1-y_j) 10^j) ; x_i=10^-i. angle_i/pi = 10^-i *(1+sum_j (1-y_j)10^j)
        num=1+sum((1-y[j-1])*10**j for j in range(1,m+1))
        for i in range(1,m+1):
            # theta/pi = num/10^i ; sin>0 iff floor(theta/pi) even and frac>0 ... compute exactly
            q=Fraction(num,10**i)
            fl=math.floor(q); fr=q-fl
            pos = (fl%2==0) and fr>0 
            if pos != bool(y[i-1]): ok=False
    return ok
print("4e sin x_i=10^-i shatters m=1..8:",[check_sin(m) for m in range(1,9)])

# ---- 7(b): hypergeometric split
from math import comb
def p_le1(m,l):
    # P(at most 1 of l errors lands in S), S uniform m-subset of 2m
    tot=comb(2*m,m)
    p0=comb(2*m-l,m)  # 0 errors in S
    p1=l*comb(2*m-l,m-1)
    return (p0+p1)/tot
for m,l in [(2,2),(3,2),(5,3),(10,4),(10,10),(20,7)]:
    print("7b m,l",m,l,"exact",round(p_le1(m,l),5),"(l+1)2^-l",round((l+1)/2**l,5),"l2^-(l-1)",round(l/2**(l-1),5))
# P(F_j): all errors except j in S'
for m,l in [(2,2),(5,3),(10,6),(50,20)]:
    pj=comb(2*m-(l-1),m)/comb(2*m,m)
    print("P(F_j)",pj,"<=2^-(l-1)=",2**-(l-1))

# ---- 3(b): inequality check
bad=0
for s in range(1,40):
    m0=4*s*math.log2(4*s)
    for m in range(int(m0)+1,int(m0)+3000):
        if (m+1)**s>=2**m: bad+=1; print("viol",s,m)
print("3b violations beyond 4s log2(4s):",bad)

# ---- 2(f): E max_{0<=t<=n} W_t, E max|W_t|, E|W_n|
def stats(n):
    from itertools import product
    emax=0;emaxa=0;ea=0
    for s in product([-1,1],repeat=n):
        w=0;mx=0;ma=0
        for x in s:
            w+=x; mx=max(mx,w); ma=max(ma,abs(w))
        emax+=mx; emaxa+=ma; ea+=abs(w)
    N=2**n
    return emax/N,emaxa/N,ea/N
for n in [4,8,12,16]:
    a,b,c=stats(n); print("n",n,"E max W",round(a,4),"E max|W|",round(b,4),"E|Wn|",round(c,4),"sqrt n",round(n**.5,3),"sqrt(n/3)/2",round((n/3)**.5/2,3))
