import numpy as np, math, itertools, random
random.seed(0)
def bounded(normals):
    a=sorted(math.atan2(n[1],n[0])%(2*math.pi) for n in normals)
    if len(a)<3: return False
    gaps=[(a[(k+1)%len(a)]-a[k])%(2*math.pi) for k in range(len(a))]
    if len(a)>0 and sum(gaps)<1e-9: return False
    return max(gaps)<math.pi-1e-9
def test(d):
    N=2*d+1; th=[2*math.pi*i/N for i in range(N)]
    P=np.array([[math.cos(t),math.sin(t)] for t in th]); step=2*math.pi/N
    worst=0
    for mask in range(1,2**N-1):
        Q=[i for i in range(N) if mask>>i&1]; ex=[i for i in range(N) if not mask>>i&1]
        if len(Q)<=d: continue
        exs=set(ex); runs=[]
        starts=[i for i in ex if (i-1)%N not in exs]
        for s in starts:
            r=[s]; c=s
            while (c+1)%N in exs: c=(c+1)%N; r.append(c)
            runs.append(r)
        H=[]
        for r in runs:
            mid=th[r[0]]+(len(r)-1)/2*step + random.uniform(-0.05,0.05)*step  # tilt a hair
            n=np.array([math.cos(mid),math.sin(mid)]); 
            # offset: put line strictly between run and neighbours: use max over non-run pts + margin
            others=[i for i in range(N) if i not in r]; mn=max(P[others]@n); mx=min(P[r]@n)
            assert mn<mx, (mn,mx)
            H.append((n,(mn+mx)/2))
        normals=[h[0] for h in H]
        extra=0
        if not bounded(normals):
            found=False
            for k in (1,2):
                for cand in itertools.combinations(np.linspace(0,2*math.pi,73)[:-1],k):
                    nn=normals+[np.array([math.cos(c),math.sin(c)]) for c in cand]
                    if bounded(nn): found=True;extra=k;break
                if found:break
            assert found
        tot=len(H)+extra; worst=max(worst,tot)
        for n,c in H:
            assert all(P[q]@n<=c for q in Q)
        assert all(any(P[e]@n>c for n,c in H) for e in ex)
        assert tot<=d,(d,Q,len(H),extra)
        if len(H)>=2: assert extra<=1
    return worst
for d in (3,4,5,6,7): print(d,test(d))
