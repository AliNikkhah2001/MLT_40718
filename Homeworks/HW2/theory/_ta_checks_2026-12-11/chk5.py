import numpy as np
from scipy.optimize import linprog
rng=np.random.default_rng(3)
def build(X,y):
    pos=X[y==1];neg=X[y==0]
    A=[[-1,0,1],[0,-1,1]];b=[0,0]
    for p in pos: A.append([p[0],p[1],1]);b.append(1)
    for q in neg: A.append([-q[0],-q[1],1]);b.append(-1)
    return np.array(A,float),np.array(b,float)
def lex(A,b):
    bounds=[(0,None),(0,None),(None,1)]
    r=linprog([0,0,-1],A_ub=A,b_ub=b,bounds=bounds,method='highs'); g=r.x[2]
    A2=np.vstack([A,[0,0,-1]]);b2=np.append(b,-g+1e-10)
    r=linprog([1,0,0],A_ub=A2,b_ub=b2,bounds=bounds,method='highs'); u=r.x[0]
    A3=np.vstack([A2,[1,0,0]]);b3=np.append(b2,u+1e-10)
    r=linprog([0,1,0],A_ub=A3,b_ub=b3,bounds=bounds,method='highs')
    return r.x
a,b=3.0,4.0
mism=0;nb=[];tot=0
for trial in range(100):
    m=40
    X=rng.uniform(0,5,(m,2)); y=((X[:,0]/a+X[:,1]/b)<=1).astype(int)
    if y.sum()==0 or y.sum()==m: continue
    A,B=build(X,y); x=lex(A,B); tot+=1
    # greedy basis extraction: drop each sample constraint if solution unchanged
    keep=list(range(2,len(B)))
    for i in list(keep):
        k2=[j for j in keep if j!=i]
        idx=[0,1]+k2
        xx=lex(A[idx],B[idx])
        if np.linalg.norm(xx-x)<1e-5: keep=k2
    nb.append(len(keep))
    # consistency
    u,v,g=x
    if not (all(((X[:,0]*u+X[:,1]*v<=1)==(y==1))) and g>0): mism+=1
print("trials",tot,"inconsistent",mism,"min-basis sizes (sample constraints) max:",max(nb),"hist",np.bincount(nb))
