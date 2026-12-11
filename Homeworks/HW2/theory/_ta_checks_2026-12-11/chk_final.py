from math import comb, sqrt
import itertools, random
# 7(b)
ok=True
for m in range(1,40):
    for l in range(1,2*m+1):
        tot=comb(2*m,m)
        # at most one error in S: j errors in S, j<=1
        p=sum(comb(l,j)*comb(2*m-l,m-j) for j in (0,1) if m-j>=0 and 2*m-l>=m-j)/tot
        if p>l*2**-(l-1)+1e-12: ok=False; print('7b fail',m,l,p)
print('7b ok',ok)
# 7(c)-step: x2^{-(x-1)} decreasing for x>=2 and l>mε/2>=4 bound
f=lambda x:x*2**-(x-1)
print('7c mono', all(f(x)>=f(x+0.1) for x in [2+0.1*i for i in range(200)]))
# 2(f)
import numpy as np
for n in [1,2,3,4,6,8,12,16]:
    tot=0
    for s in itertools.product([-1,1],repeat=n):
        w=0;M=0
        for x in s: w+=x;M=max(M,w)
        tot+=M
    EM=tot/2**n
    assert 0.5*sqrt(n/3)<=EM+1e-12 and EM<=sqrt(n)+1e-12,(n,EM)
print('2f ok')
# 8(a) NFL exact for random deterministic learners, |C|=2m
def nfl(m,seed):
    rnd=random.Random(seed); C=list(range(2*m))
    funcs=list(itertools.product([0,1],repeat=2*m))
    seqs=list(itertools.product(C,repeat=m))
    table={}
    def A(S):  # S tuple of (x,y) pairs -> hypothesis tuple
        if S not in table: table[S]=tuple(rnd.randint(0,1) for _ in C)
        return table[S]
    best=0
    for f in funcs:
        e=0
        for s in seqs:
            h=A(tuple((x,f[x]) for x in s))
            e+=sum(h[x]!=f[x] for x in C)/(2*m)
        best=max(best,e/len(seqs))
    return best
print('8a', [round(nfl(m,sd),3) for m in (1,2) for sd in (0,1,2)])
# 7(d) constants numeric: eps0 <= (10 d log2(em/d)+2log2(1/delta))/m
import math
bad=0
for d in range(1,60):
    for m in range(d,400,7):
        for delta in (0.5,0.1,1e-3,1e-9):
            e0=2/m*(d*math.log2(2*math.e*m/d)+math.log2(8*m/delta))
            ub=(10*d*math.log2(math.e*m/d)+2*math.log2(1/delta))/m
            if e0>ub+1e-12: bad+=1
print('7d bad',bad)
