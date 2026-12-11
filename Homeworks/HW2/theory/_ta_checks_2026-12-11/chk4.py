import numpy as np
from scipy.optimize import linprog
rng=np.random.default_rng(3)
def learner(X,y):
    pos=X[y==1];neg=X[y==0]
    # vars u,v,g ; maximize g
    A=[];b=[]
    A.append([-1,0,1]);b.append(0)   # g-u<=0
    A.append([0,-1,1]);b.append(0)
    for p in pos: A.append([p[0],p[1],1]);b.append(1)         # u px+v py+g<=1
    for q in neg: A.append([-q[0],-q[1],1]);b.append(-1)      # -(u qx+v qy)+g<=-1
    r=linprog([0,0,-1],A_ub=A,b_ub=b,bounds=[(0,None),(0,None),(None,1)],method='highs')
    return r,np.array(A),np.array(b)
a,b=3.0,4.0
bad=0;maxbasis=0;errs=[]
for trial in range(200):
    m=60
    X=rng.uniform(0,5,(m,2)); y=((X[:,0]/a+X[:,1]/b)<=1).astype(int)
    if y.sum()==0 or y.sum()==m: continue
    r,A,B=learner(X,y)
    u,v,g=r.x
    ok=all(((X[:,0]*u+X[:,1]*v<=1)==(y==1))) and g>0
    if not ok: bad+=1
    # active sample constraints
    slack=B-A@r.x
    act=np.where(slack[2:]<1e-9)[0]
    maxbasis=max(maxbasis,len(act))
    # re-solve with only active sample constraints
    idx=np.array(list(act))
    r2,_,_=learner(X[idx],y[idx]) if len(idx)>0 else (None,None,None)
    if r2 is not None and np.linalg.norm(r2.x[:2]-r.x[:2])>1e-6: bad+=1000
    # error
    T=rng.uniform(0,5,(100000,2)); yt=((T[:,0]/a+T[:,1]/b)<=1); ht=(T[:,0]*u+T[:,1]*v<=1)
    errs.append((yt!=ht).mean())
print("bad:",bad,"max #active sample constraints:",maxbasis,"mean err m=60:",np.mean(errs),"max",np.max(errs))
