from collections import deque
from fractions import Fraction
from math import factorial, comb, sqrt, sin, pi
from itertools import product
import json

def cycle(n):
    # oriented edge i -> i+1. initial flux E_i = a-i.
    a=(n-1)//2
    E=tuple(a-i for i in range(n))
    assert all(E[i]-E[i-1]==(n-1 if i==0 else -1) for i in range(n))
    assert sum(map(abs,E))==n*n//4
    assert max(map(abs,E))==n//2
    cost=sum(x*x for x in E)
    assert cost==n*(n*n-1+(3 if n%2==0 else 0))//12
    for shift in range(-2*n,2*n+1):
        assert sum((x+shift)**2 for x in E)>=cost
        assert sum(abs(x+shift) for x in E)>=sum(map(abs,E))
    return E,cost

def paths(n):
    start,cost=cycle(n); end=(0,)*n
    # H0=sum E^2 - cost * number of A sites + M * number of intermediate sites
    M=cost+1
    def occup(E):return tuple(1+E[i]-E[i-1] for i in range(n))
    def energy(E):
        q=occup(E);return sum(x*x for x in E)-cost*q.count(n)+M*sum(1<x<n for x in q)
    assert energy(start)==energy(end)==0
    # Each move reduces exactly one absolute flux. A nonnegative q is required.
    # DP includes denominators for proper intermediate states only.
    states={start:(1,Fraction(1))}; total=0; sizes=[1]
    for _ in range(sum(map(abs,start))):
        nexts={}
        for E,(cnt,amp) in states.items():
            for i,x in enumerate(E):
                if x==0:continue
                F=E[:i]+(x-(1 if x>0 else -1),)+E[i+1:]
                q=occup(F)
                if min(q)<0 or max(q)>n:continue
                en=energy(F)
                if F!=end:assert en>0,(F,q,en)
                c,b=nexts.get(F,(0,Fraction(0)))
                nexts[F]=(c+cnt,b+amp/(en if F!=end else 1))
        states=nexts;sizes.append(len(states))
    cnt,amp=states[end]
    return dict(k=n,flux=start,energy=cost,order=sum(map(abs,start)),shortest_histories=cnt,coefficient=str(amp),coefficient_float=float(amp),layer_sizes=sizes,penalty=M)

def bfs(n):
    # independent full legal flux search, including nonmonotone moves, for small rings.
    E0,_=cycle(n);cap=n//2
    dist={E0:0};queue=deque([E0]);end=(0,)*n
    while queue:
        E=queue.popleft()
        if E==end:return dist[E],len(dist)
        for i in range(n):
            for d in (-1,1):
                F=E[:i]+(E[i]+d,)+E[i+1:]
                if abs(F[i])>cap or F in dist:continue
                if min(1+F[j]-F[j-1] for j in range(n))<0:continue
                dist[F]=dist[E]+1;queue.append(F)
    raise AssertionError('unreachable')

def tree(h):
    k=2**(h+1)-1
    levels=[(2**d,2**(h-d+1)-1) for d in range(1,h+1)]
    hops=sum(n*s for n,s in levels);energy=sum(n*s*s for n,s in levels)
    assert hops==(h-1)*2**(h+1)+2
    assert energy==2**(2*h+2)-(2*h+1)*2**(h+1)-2
    return dict(k=k,h=h,hops=hops,energy=energy,cap=levels[0][1])

def tableaux(a):
    # staircase partition (a,a-1,...,1), hook lengths 2(a-i-j)-1
    hooks=1
    for i in range(a):
        for j in range(a-i):hooks*=2*(a-i-j)-1
    return factorial(a*(a+1)//2)//hooks

def histories(k):
    a=(k-1)//2;b=k//2;A=a*(a+1)//2;B=b*(b+1)//2
    return comb(A+B,A)*tableaux(a)*tableaux(b)

def clocks():
    # Pell convergents; scalar ambiguity of one tick, relative phase of second.
    rows=[];p,q=1,1
    for _ in range(12):
        assert abs(p*p-2*q*q)==1
        t=1/(p+sqrt(2)*q)
        chord=2*abs(sin(pi*t))
        lower=4/(2*sqrt(2)*q+0.5)
        assert chord>=lower-1e-14
        rows.append(dict(p=p,q=q,short_tick=t,branch_chord=chord,scalar_lower=lower,log_noise_gain=2*(p+q)/t))
        p,q=p+2*q,p+q
    # independent finite-dimensional check, including noncommuting candidate generators
    import numpy as np
    rng=np.random.default_rng(20261207)
    def norm(a):return np.linalg.norm(a,2)
    def unitary(H,t):
        e,V=np.linalg.eigh(H);return (V*np.exp(-1j*t*e))@V.conj().T
    tests=[]
    for B in (1,4,16,64):
        p=q=1
        while 1/(p+sqrt(2)*q)>1/(2*B):p,q=p+2*q,p+q
        t=abs(q*sqrt(2)-p)
        ratios=[]
        for _ in range(30):
            A=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4));H=A+A.conj().T;H*=B/(2*norm(H))
            A=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4));K=H+0.001*(A+A.conj().T);assert norm(K)<=B
            eps=max(norm(unitary(H,1)-unitary(K,1)),norm(unitary(H,sqrt(2))-unitary(K,sqrt(2))))
            bound=2*(p+q)*eps/t
            ratios.append(norm(H-K)/bound)
        assert max(ratios)<=1
        tests.append(dict(B=B,p=p,q=q,max_ratio=max(ratios)))
    return dict(pell=rows,noncommuting_tests=tests)

def torus():
    import numpy as np
    import networkx as nx
    results=[]
    for d in (1,2,3):
        for L in (3,4,6,8,12,16):
            k=L**d;shape=(L,)*d
            lam=np.zeros(shape)
            for axis in range(d):
                v=2-2*np.cos(2*np.pi*np.arange(L)/L)
                sh=[1]*d;sh[axis]=L;lam+=v.reshape(sh)
            b=np.full(shape,-1.);b[(0,)*d]=k-1
            lam[(0,)*d]=1
            phi=np.fft.ifftn(np.fft.fftn(b)/lam).real
            exact_real=float(np.sum(b*phi))
            flows=[phi-np.roll(phi,-1,axis=i) for i in range(d)]
            assert abs(sum(float(np.sum(f*f)) for f in flows)-exact_real)<1e-6*max(1,exact_real)
            # integer rounding by integral capacitated flow (unit residual on each arc)
            G=nx.DiGraph();nodes=list(np.ndindex(shape));res={v:int(b[v]) for v in nodes};f0={}
            for v in nodes:
                for i in range(d):
                    w=list(v);w[i]=(w[i]+1)%L;w=tuple(w)
                    x=float(flows[i][v]);a=int(np.floor(x+1e-9));f0[v,w]=a;res[v]-=a;res[w]+=a
                    G.add_edge(v,w,capacity=1,weight=2*a+1)
            for v in nodes:G.nodes[v]['demand']=-res[v]
            _,inc=nx.network_simplex(G);F={e:a+inc[e[0]][e[1]] for e,a in f0.items()}
            check={v:0 for v in nodes}
            for (v,w),a in F.items():check[v]+=a;check[w]-=a
            assert all(check[v]==int(b[v]) for v in nodes)
            int_energy=sum(a*a for a in F.values());diff=int_energy-exact_real
            assert -1e-6<=diff<=d*k+1e-6
            assert int_energy+1e-6>=(k-1)**2/(2*d)
            results.append(dict(d=d,L=L,k=k,unit_hops=d*L**(d-1)*(L*L//4),real_energy=exact_real,integer_witness=int_energy,rounding_gap=diff,relative_energy=exact_real/k**2))
    return results

rows=[]
for m in range(2,7):
    k=(3**m+3)//2;E,cost=cycle(k)
    rows.append(dict(m=m,k=k,cap=max(map(abs,E)),hops=sum(map(abs,E)),cycle_energy=cost,path_hops=k*(k-1)//2,path_energy=k*(k-1)*(2*k-1)//6))
small=[paths(k) for k in range(3,9)]
for r in small:assert r['shortest_histories']==histories(r['k'])
for r in small[:4]:
    b,visited=bfs(r['k']);assert b==r['order'];r['bfs_visited']=visited
out=dict(rank_table=rows,small_ring_tunneling=small,tree=[tree(h) for h in range(1,9)],clock=clocks(),torus=torus())
print(json.dumps(out,indent=2))
