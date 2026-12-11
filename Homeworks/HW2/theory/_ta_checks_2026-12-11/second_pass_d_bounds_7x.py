import math, itertools
from math import comb, log, ceil
# 1b, 1d bound inequality
bad=0
for eps in (0.9,0.5,0.2,0.1,0.01,0.001):
  for dl in (0.5,0.1,1e-3,1e-9):
    for c,name in ((3,'1b'),):
      m=math.ceil(7+6/eps*log(6/eps)+2/eps*log(1/dl))
      for mm in (m,m+1,2*m):
        if 3*log(mm+1)-eps*(mm-3)>log(dl)+1e-12: bad+=1
    for p in (1,2,5,20):
      m=math.ceil(4*p+1+4*p/eps*log(4*p/eps)+2/eps*log(1/dl))
      for mm in (m,m+1,2*m):
        if 2*p*log(mm+1)-eps*(mm-2*p)>log(dl)+1e-12: bad+=1
print('1b/1d bound violations',bad)
# 7b exact
viol=0
for m in range(1,40):
    for l in range(1,2*m+1):
        tot=comb(2*m,m)
        p=(comb(2*m-l,m)+l*comb(2*m-l,m-1))/tot   # <=1 error in S (S has m slots)
        if p>l*2.0**(-(l-1))+1e-12: viol+=1
print('7b viol',viol, 'm=2,l=2 exact', (comb(2,2)+2*comb(2,1))/comb(4,2))
# 7d constant: eps0 <= C(d ln(em/d)+ln(1/delta))/m with C=10/ln2
import random
worst=0
for _ in range(200000):
    d=random.randint(1,200); m=random.randint(d,5000); dl=10**random.uniform(-12,-1e-3)
    e0=2/m*(d*math.log2(2*math.e*m/d)+math.log2(8*m/dl))
    if e0>=1: continue
    r=e0*m/(d*math.log(math.e*m/d)+math.log(1/dl)); worst=max(worst,r)
print('7d worst ratio',worst,'C=',10/math.log(2))
# 7a chebyshev numeric: exact binomial tail
from scipy.stats import binom
w=0
for m in (8,20,50,200):
    for eps in [8/m*k for k in (1,1.5,3) if 8/m*k<1]:
        for p in (eps*1.0001,eps*1.5,min(0.99,eps*4)):
            if p<=eps: continue
            P=binom.cdf(math.floor(m*eps/2),m,p); w=max(w,P)
print('7a worst P(X<=m eps/2)',w)
