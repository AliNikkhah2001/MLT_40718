import numpy as np, itertools
rng=np.random.default_rng(0)
def labelings(d,npts,trials=4_000_000,batch=200000):
    ang=2*np.pi*np.arange(npts)/npts
    P=np.stack([np.cos(ang),np.sin(ang)],1)
    seen=set()
    for _ in range(trials//batch):
        # random convex polygons with <=d vertices: random vertices in disk radius 1.6, hull test via halfplanes of sorted-by-angle polygon; use d=3 only
        V=rng.uniform(-1.6,1.6,(batch,d,2))
        # triangle containment via barycentric signs
        A,B,C=V[:,0],V[:,1],V[:,2]
        def cross(o,a,b): return (a[:,0]-o[:,0])*(b[:,1]-o[:,1])-(a[:,1]-o[:,1])*(b[:,0]-o[:,0])
        lab=np.zeros((batch,npts),dtype=np.uint8)
        for j,p in enumerate(P):
            pp=np.broadcast_to(p,(batch,2))
            d1=cross(A,B,pp);d2=cross(B,C,pp);d3=cross(C,A,pp)
            neg=(d1<0)|(d2<0)|(d3<0);pos=(d1>0)|(d2>0)|(d3>0)
            lab[:,j]=~(neg&pos)
        codes=lab@(1<<np.arange(npts))
        seen|=set(np.unique(codes).tolist())
    return len(seen)
print("7 pts on circle, triangles seen labelings (need 128):",labelings(3,7))
print("8 pts on circle, triangles seen labelings (<256 expected):",labelings(3,8))
