# 8 points on a circle: which labelings are realized by intersections of 3 bounded half-planes? (expect: all but the 2 alternating ones)
import numpy as np
rng=np.random.default_rng(1)
npts,d=8,3
ang=2*np.pi*np.arange(npts)/npts
P=np.stack([np.cos(ang),np.sin(ang)],1)
seen=set()
for _ in range(20):
    th=rng.uniform(0,2*np.pi,(300000,d)); r=rng.uniform(0.6,1.05,(300000,d))
    U=np.stack([np.cos(th),np.sin(th)],2)
    ths=np.sort(th,axis=1); gaps=np.diff(np.concatenate([ths,ths[:,:1]+2*np.pi],1),axis=1)
    b=gaps.max(1)<np.pi-1e-9
    inside=(np.einsum('bkc,pc->bkp',U,P)<=r[:,:,None]).all(1)[b]
    seen|=set(np.unique(inside@(1<<np.arange(npts))).tolist())
print('missing codes:',sorted(set(range(256))-seen),'(85=01010101, 170=10101010)')
