"""Finite gauge dynamics, RK sum rule, cross-flip barrier, category and gauge-Higgs transfer.
NumPy only; run for JSON. Finite comparators, not a TOE derivation.
"""
import itertools as it, json, math, collections, heapq
import numpy as np

def s3_matter():
    G=list(it.permutations(range(3)))
    mul=lambda a,b:tuple(a[b[i]] for i in range(3))
    inv=lambda a:tuple(a.index(i) for i in range(3))
    states=[(a,b,c) for a,b,c in it.product(G,G,range(3)) if mul(a,b)==mul(b,a)]
    ix={x:i for i,x in enumerate(states)}; n=len(states)
    orbit=[]; unseen=set(states)
    while unseen:
        a,b,c=min(unseen); o={(mul(mul(g,a),inv(g)),mul(mul(g,b),inv(g)),g[c]) for g in G}
        orbit.append(sorted(o)); unseen-=o
    Q=np.zeros((n,len(orbit)))
    for j,o in enumerate(orbit):
        for x in o: Q[ix[x],j]=1/math.sqrt(len(o))
    assert np.allclose(Q.T@Q,np.eye(len(orbit)))
    M=np.diag([int(a[c]!=c)+int(b[c]!=c) for a,b,c in states])
    T=np.zeros((n,n)); L=np.zeros((n,n))
    for i,(a,b,c) in enumerate(states):
        for k in range(3):T[ix[a,b,k],i]+=1/3
        for g in G:
            for y in [(g,b,c),(a,g,c)]:
                if y in ix:L[ix[y],i]+=1/6
    for A in (M,T,L):
        assert np.allclose(A,A.T) and np.allclose(A@Q,Q@(Q.T@A@Q))
    A,B,C=(Q.T@x@Q for x in (M,T,L)); eye=np.eye(len(orbit))
    out=[]
    for J,t,h in [(0,1,0),(1,0,0),(1,.1,0),(1,.1,.05),(10,.1,.05),(100,.1,.05)]:
        E=np.linalg.eigvalsh(J*A+t*(eye-B)+h*(2*eye-C)); deg=int(np.sum(abs(E-E[0])<1e-9))
        out.append(dict(J=J,t=t,h=h,E0=float(E[0]),deg=deg,gap=float(E[deg]-E[0]) if deg<len(E) else None))
    assert out[0]['deg']==8 and out[1]['deg']==4 and out[3]['deg']==1
    return dict(flat_matter_configurations=n,gauge_orbits=len(orbit),spectra=out,scope='one-vertex two-loop torus; hard-flat projected Hamiltonian; no thermodynamic phase inference')

def category():
    X=list(it.product(range(3),repeat=2)); f=lambda a:((a[0]+a[1])%3,2*(a[0]-a[1])%3)
    q=lambda a:(2*a[0]**2+a[1]**2)%3; Q=lambda a:a[0]*a[1]%3
    add=lambda a,b:tuple((x+y)%3 for x,y in zip(a,b))
    assert len(set(map(f,X)))==9
    for a,b in it.product(X,repeat=2):
        assert q(a)==Q(f(a)) and f(add(a,b))==add(f(a),f(b))
        assert (q(add(a,b))-q(a)-q(b))%3==(Q(add(f(a),f(b)))-Q(f(a))-Q(f(b)))%3
    bosons=[a for a in X if q(a)==0]; lines=[[(0,0),a,add(a,a)] for a in bosons if a!=(0,0)]
    lag=sorted({tuple(sorted(l)) for l in lines}); assert len(lag)==2
    for l in lag:
        perp=[a for a in X if all((q(add(a,b))-q(a)-q(b))%3==0 for b in l)]
        assert set(perp)==set(l)
    return dict(map=[dict(exceptional=a,gauge=f(a),twist_exponent=q(a)) for a in X],fusion_and_braiding_pairs=81,lagrangians=lag,gauge_lagrangians=[[f(a) for a in l] for l in lag],local_module_count_each=1,chiral_c_difference=8)

def rk_bound():
    # Only xy plaquette moves change E_y(q_x); each changes F by khat/sqrt(V).
    # At most two moves per plaquette, each rate <=1, so Dirichlet <= khat^2.
    out=[]
    for L in [8,12,16,32,64,128,256]:
        k=2*math.sin(math.pi/L); S0=.15
        out.append(dict(L=L,khat=k,S_assumed_lower=S0,mean_energy_upper=k*k/S0,weight_above_khat_upper=min(1,k/S0)))
    return dict(assumptions='reversible RK/SMF plaquette dynamics; unit bounded rates; connected fixed sector; variance >= S0; F centered',bound='mean <= khat^2/S; normalized spectral weight E>=v*khat <= khat/(v*S)',illustrative=out)

BOUND={(0,1),(0,2),(1,2)}
def edges(fs):
    e=collections.defaultdict(list)
    for f in fs:
        for a,b in it.combinations(f,2):e[a,b].append(f)
    return e
def defect(fs):return sum(a%3==b%3 for a,b in edges(fs))
def face(*v):return tuple(sorted(v))
def neighbors(fs):
    e=edges(fs); vs=set(it.chain.from_iterable(fs))
    for f in fs:
        for v in set(range(3,6))-vs:
            yield frozenset((fs-{f})|{face(a,b,v) for a,b in it.combinations(f,2)})
    for (a,b),f in e.items():
        if len(f)!=2:continue
        c=next(x for x in f[0] if x not in (a,b)); d=next(x for x in f[1] if x not in (a,b))
        if c==d or face(c,d) in e:continue
        yield frozenset((fs-set(f))|{face(a,c,d),face(b,c,d)})
    for v in vs-{0,1,2}:
        ff={f for f in fs if v in f}; nn=set(it.chain.from_iterable(ff))-{v}
        if len(ff)==3 and len(nn)==3 and face(*nn) not in fs:
            yield frozenset((fs-ff)|{face(*nn)})

def crossflip():
    start=frozenset({(0,1,2)}); goal=frozenset(face(*f) for f in it.product((0,3),(1,4),(2,5)) if f!=(0,1,2))
    ds={start:0}; graph={}; Q=collections.deque([start])
    while Q:
        s=Q.popleft(); ns=set(neighbors(s)); graph[s]=ns
        for t in ns:
            if t not in ds:ds[t]=ds[s]+1;Q.append(t)
    assert goal in ds and all(s in graph[t] for s in graph for t in graph[s])
    assert all({e for e,f in edges(s).items() if len(f)==1}==BOUND and all(len(f)<=2 for f in edges(s).values()) for s in graph)
    best={start:(0,0)}; hp=[(0,0,0,start)]; serial=0; pp={}
    while hp:
        b,d,_,s=heapq.heappop(hp)
        if (b,d)!=best[s]:continue
        for t in graph[s]:
            z=max(b,defect(t)),d+1
            if z<best.get(t,(999,999)):
                best[t]=z;pp[t]=s;serial+=1;heapq.heappush(hp,(*z,serial,t))
    path=[goal]
    while path[-1]!=start:path.append(pp[path[-1]])
    path.reverse()
    from fractions import Fraction
    weight={start:Fraction(1)}; count={start:1}
    for s in sorted(ds,key=ds.get):
        if s!=start and s!=goal and defect(s)==0:continue
        if s not in weight or s==goal:continue
        for t in graph[s]:
            if ds[t]!=ds[s]+1 or (t!=goal and defect(t)==0):continue
            weight[t]=weight.get(t,Fraction(0))+weight[s]/(1 if t==goal else defect(t))
            count[t]=count.get(t,0)+count[s]
    assert defect(start)==defect(goal)==0 and best[goal]==(1,4) and ds[goal]==4
    assert sum(defect(s)==0 for s in graph)==2 and weight[goal]==12
    interior=[s for s in graph if s not in (start,goal)]
    B=np.array([[int(t in graph[s]) for t in interior] for s in (start,goal)],float)
    C=np.array([[int(t in graph[s]) for t in interior] for s in interior],float)
    D=np.diag([defect(s) for s in interior]); second=-(B@np.linalg.solve(D,B.T))
    schur=[]
    for t in [.0001,.005,.01,.02,.04]:
        h=-t*t*B@np.linalg.solve(D-t*C,B.T); schur.append(dict(t=t,offdiag_over_t4=float(h[0,1]/t**4)))
    assert abs(schur[0]['offdiag_over_t4']+12)<.1
    return dict(states=len(ds),balanced_states=2,second_order_matrix=second.tolist(),schur=schur,shortest_moves=ds[goal],minimax_barrier=best[goal][0],minimax_path_moves=best[goal][1],path=[dict(faces=sorted(s),defects=defect(s)) for s in path],shortest_positive_intermediate_paths=count.get(goal,0),shortest_path_denominator_sum=str(weight.get(goal,0)),scope='fixed boundary, fixed six labeled vertices; Schur at E=0; not continuum gravity')

def coeff(beta):
    a=math.exp(-1.5*beta);return np.array([1.,(1-a)/(1+2*a),(1-a)/(1+2*a)])
def gauge_transfer(W,H,beta,kappa,region=None,path_length=0):
    r=np.array(list(it.product(range(3),repeat=W)),dtype=np.int8); z=coeff(beta); t=coeff(kappa)
    intra=np.prod(t[(r[:,1:]-r[:,:-1])%3],axis=1)*t[r[:,0]]*t[r[:,-1]]
    M=np.prod(t[(r[:,None,:]-r[None,:,:])%3],axis=2)
    v=t[(r+np.array([int(x<path_length) for x in range(W)]))%3].prod(axis=1)
    for y in range(H):
        shift=np.zeros(W,dtype=int) if region is None else np.array([int(region[0]<=x<region[2] and region[1]<=y<region[3]) for x in range(W)])
        v=v*intra*np.prod(z[(r-shift)%3],axis=1)
        if y<H-1:v=v@M
    return float(v@t[r].prod(axis=1))
def direct_2x2(beta,kappa):
    n=np.arange(3**12,dtype=np.int64); a=np.array([(n//3**i)%3 for i in range(12)],dtype=np.int8).T
    cos=np.array([1.,-.5,-.5]); h=lambda x,y:2*y+x; v=lambda x,y:6+3*y+x
    P=np.array([a[:,h(x,y)]+a[:,v(x+1,y)]-a[:,h(x,y+1)]-a[:,v(x,y)] for y in range(2) for x in range(2)]).T%3
    w=np.exp(beta*cos[P].sum(axis=1)+kappa*cos[a].sum(axis=1)); Z=w.sum()
    return float(w@cos[P[:,0]]/Z),float(w@cos[P.sum(axis=1)%3]/Z),float(w@cos[(a[:,h(0,0)]+a[:,h(1,0)])%3]/Z)
def confinement():
    out=[]
    for W in [2,4,6]:
        for b,k in [(0,.5),(.8,0),(.8,.3),(.8,1.0),(2,.3)]:
            Z=gauge_transfer(W,W,b,k)
            vals={}
            for a,c in [(1,1),(1,2),(2,2),(W,W)]+([(1,3)] if W>=3 else []):
                val=gauge_transfer(W,W,b,k,(0,0,a,c))/Z;vals[f'{a}x{c}']=val
                if k==0:assert abs(val-coeff(b)[1]**(a*c))<1e-11
                if b==0:assert abs(val-coeff(k)[1]**(2*(a+c)))<1e-11
            paths={str(R):gauge_transfer(W,W,b,k,path_length=R)/Z for R in range(1,W+1)}
            if b==0: assert all(abs(v-coeff(k)[1]**int(R))<1e-11 for R,v in paths.items())
            if k==0: assert max(paths.values())==0
            if W==2: assert np.allclose(direct_2x2(b,k),[vals['1x1'],vals['2x2'],paths['2']],atol=1e-11)
            out.append(dict(L=W,beta=b,kappa=k,loops=vals,dressed_boundary_paths=paths))
    return dict(open_square_transfer=out,exact_pure_area='r(beta)^A',exact_beta0_perimeter='r(kappa)^P',exact_beta0_dressed_path='r(kappa)^R',direct_crosschecks=5,configurations_per_crosscheck=3**12,scope='2D Euclidean Z3 gauge-Higgs model, not 4D SU3 QCD')
def run():return dict(s3=s3_matter(),category=category(),rk=rk_bound(),crossflip=crossflip(),confinement=confinement())
if __name__=='__main__':print(json.dumps(run(),indent=2))
