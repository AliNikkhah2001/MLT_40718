import numpy as np, math, itertools, random
from fractions import Fraction
# 3b
bad=0
for s in range(1,400):
    m=1
    while m<=20*s*math.log2(4*s)+50:
        if m<=s*math.log2(m+1)+1e-12:   # 2^m<=(m+1)^s
            if m>4*s*math.log2(4*s): bad+=1
        m+=1
print('3b violations',bad)
# 2f exact via DP
def EM(n):
    # distribution of (S_t, running max)
    from collections import defaultdict
    d={(0,0):1.0}
    for t in range(n):
        nd=defaultdict(float)
        for (s,m),p in d.items():
            for e in (1,-1):
                s2=s+e; nd[(s2,max(m,s2))]+=p/2
        d=nd
    return sum(m*p for (s,m),p in d.items())
for n in (1,2,3,4,16,60,200):
    R=EM(n)/n; print(n,R, R*math.sqrt(n), 'lo',1/(2*math.sqrt(3)),'hi 1', (1/(2*math.sqrt(3))<=R*math.sqrt(n)<=1))
