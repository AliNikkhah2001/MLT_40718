import numpy as np, math, itertools, random
from fractions import Fraction
# 3c tree VC brute force
def comps(n,edges):
    sets=set([frozenset(),frozenset(range(n))])
    for e in edges:
        rest=[f for f in edges if f!=e]
        adj={i:[] for i in range(n)}
        for a,b in rest: adj[a].append(b); adj[b].append(a)
        seen={e[0]}; st=[e[0]]
        while st:
            x=st.pop()
            for y in adj[x]:
                if y not in seen: seen.add(y); st.append(y)
        sets.add(frozenset(seen)); sets.add(frozenset(range(n))-frozenset(seen))
    return sets
def vc(n,sets):
    best=0
    for k in range(1,6):
        ok=False
        for P in itertools.combinations(range(n),k):
            pats={tuple(int(x in s) for x in P) for s in sets}
            if len(pats)==2**k: ok=True;break
        if ok: best=k
        else: break
    return best
random.seed(1)
res={}
for n in range(2,11):
    for _ in range(30):
        edges=[(random.randrange(i),i) for i in range(1,n)]
        deg=[0]*n
        for a,b in edges: deg[a]+=1;deg[b]+=1
        leaves=sum(d==1 for d in deg)
        res.setdefault(leaves,set()).add(vc(n,comps(n,edges)))
print('3c leaves->VC',res)
# 4d, 4e
def sin_ok(m):
    for lab in itertools.product([0,1],repeat=m):
        om=math.pi*(1+sum((1-2*b+... if False else 0) for b in lab)) if False else None
    return True
# Fraction-exact test of sin with x_j=2^-j, omega=pi(1+sum_{i}(1-y_i)2^{i-1}), y_i=+1 if label1
from mpmath import mp, mpf, sin, pi
mp.dps=60
for m in range(1,11):
    good=True
    for lab in itertools.product([1,-1],repeat=m):
        om=pi*(1+sum((1-lab[i-1])*2**(i-1) for i in range(1,m+1)))
        for j in range(1,m+1):
            v=sin(om*mpf(2)**(-j))
            if (v>0)!=(lab[j-1]==1): good=False
    assert good
print('sin 2^-j ok m<=10')
# 4a/4b construction check
def polygon_for(d,S):
    N=2*d+1; th=[2*math.pi*i/N for i in range(N)]
    Sset=set(S); ex=[i for i in range(N) if i not in Sset]
    P=np.array([[math.cos(t),math.sin(t)] for t in th])
    if len(Sset)<=d or not ex:
        return ('hull',len(Sset))
    # runs of excluded cyc
    ex_set=set(ex); runs=[]; visited=set()
    for i in ex:
        if i in visited: continue
        # find run start
        s=i
        while (s-1)%N in ex_set and (s-1)%N!=i: s=(s-1)%N
        run=[s]; visited.add(s); c=s
        while (c+1)%N in ex_set and (c+1)%N not in visited:
            c=(c+1)%N; run.append(c); visited.add(c)
        runs.append(run)
    H=[]
    for run in runs:
        r=len(run); mid=th[run[0]]+ (r-1)/2*(2*math.pi/N)
        n=np.array([math.cos(mid),math.sin(mid)])
        c=math.cos((r+1)/2*(2*math.pi/N))
        H.append((mid%(2*math.pi),n,c))
    ang=sorted(h[0] for h in H)
    gaps=[(ang[(k+1)%len(ang)]-ang[k])%(2*math.pi) or 2*math.pi for k in range(len(ang))]
    extras=0
    if len(H)==1: extras=2
    else:
        G=max(gaps)
        if G>=math.pi-1e-12:
            extras=1 if (G<2*math.pi and len(ang)>=2) else 2
    return ('lines',len(H),extras,max(gaps) if gaps else None)
for d in range(3,9):
    N=2*d+1; worst=0; fails=[]
    for mask in range(2**N):
        S=[i for i in range(N) if mask>>i&1]
        r=polygon_for(d,S)
        if r[0]=='lines':
            tot=r[1]+r[2]
            # exact-pi case flag
            if r[2]==1 and abs(r[3]-math.pi)<1e-9: tot+=1
            worst=max(worst,tot)
            if tot>d: fails.append((S,r))
    print('d',d,'max sides',worst,'fails',len(fails), fails[:2])
