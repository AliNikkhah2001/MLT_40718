import numpy as np
rng=np.random.default_rng(1)
def run(npts,d,N=3_000_000,batch=300000):
    ang=2*np.pi*np.arange(npts)/npts
    P=np.stack([np.cos(ang),np.sin(ang)],1)
    seen=set()
    for _ in range(N//batch):
        th=rng.uniform(0,2*np.pi,(batch,d)); r=rng.uniform(0.6,1.05,(batch,d))
        U=np.stack([np.cos(th),np.sin(th)],2)   # batch,d,2
        # bounded check: normals positively span <=> max angular gap < pi
        ths=np.sort(th,axis=1)
        gaps=np.diff(np.concatenate([ths,ths[:,:1]+2*np.pi],1),axis=1)
        bounded=gaps.max(1)<np.pi-1e-9
        proj=np.einsum('bkc,pc->bkp',U,P)   # batch,d,npts
        inside=(proj<=r[:,:,None]).all(1)
        inside=inside[bounded]
        codes=inside@(1<<np.arange(npts))
        seen|=set(np.unique(codes).tolist())
    return len(seen)
print("convex<=3-gon via 3 halfplanes, 7 pts:",run(7,3), "of 128")
print("8 pts:",run(8,3), "of 256")
print("d=4 9pts:",run(9,4,6_000_000),"of 512")
