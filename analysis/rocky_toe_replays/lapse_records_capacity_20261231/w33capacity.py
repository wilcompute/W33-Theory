"""Projective point graph: quantum pure-loss degradability under fixed erasures."""
import itertools as it,json
import numpy as np
def unit(v,q):
    p=next(i for i,z in enumerate(v) if z%q)
    return tuple(int(z*pow(int(v[p]),-1,q)%q) for z in v)
def graph(q):
    pts=sorted(set(unit(v,q) for v in it.product(range(q),repeat=4) if any(v)))
    P=np.array(pts,dtype=np.int64)
    J=np.array([[0,1,0,0],[-1,0,0,0],[0,0,0,1],[0,0,-1,0]],dtype=int)
    A=((P@J@P.T)%q==0).astype(np.int64)-np.eye(len(P),dtype=np.int64)
    T=(q*q-1)*np.eye(len(P),dtype=np.int64)-(q+1)*A+np.ones_like(A)
    return pts,A,T,2*q*(q+1)
def classify(A,sites,q):
    B=A[np.ix_(sites,sites)]
    visited=set();c=0
    for v in range(len(sites)):
        if v in visited:continue
        C=set(np.flatnonzero(B[v]).tolist())|{v};visited|=C;c+=1
        for w in C:
            if (set(np.flatnonzero(B[w]).tolist())|{w})!=C:return False,False
    return c<=q+1,not B.any() and len(sites)<=q
def enumerate_safe(q,A):
    n=len(A);adj=[sum(1<<int(j) for j in np.flatnonzero(A[i])) for i in range(n)]
    cliques=[]
    def grow(prefix,cand):
        if prefix:
            mask=sum(1<<i for i in prefix); around=mask
            for i in prefix:around|=adj[i]
            cliques.append((tuple(prefix),mask,around))
        while cand:
            b=cand&-cand;cand^=b;i=b.bit_length()-1
            grow(prefix+[i],cand&adj[i])
    grow([], (1<<n)-1)
    # Each compatible clique collection gives one set, since cliques are connected components.
    cliques.sort(key=lambda x:(-len(x[0]),x[0]))
    comp=[]
    for i,(_,m,h) in enumerate(cliques):
        comp.append(sum(1<<j for j,(_,m2,h2) in enumerate(cliques) if j>i and not(h&m2)))
    counts={}; examples={}; max_strict=0
    def visit(size,nc,cand,mask):
        nonlocal max_strict
        counts[(size,nc)]=counts.get((size,nc),0)+1
        examples.setdefault((size,nc),mask)
        if nc==q+1:return
        while cand:
            b=cand&-cand;cand^=b;i=b.bit_length()-1;p,m,h=cliques[i]
            visit(size+len(p),nc+1,cand&comp[i],mask|m)
    visit(0,0,(1<<len(cliques))-1,0)
    mx=max(s for s,c in counts); maximum_counts=sum(n for (s,c),n in counts.items() if s==mx)
    return dict(cliques=len(cliques),max_weak_erasures=mx,max_weak_patterns=maximum_counts,max_examples=[dict(cliques=c,count=counts[(mx,c)],sites=[i for i in range(n) if (examples[(mx,c)]>>i)&1]) for s,c in counts if s==mx],histogram={f'{s},{c}':n for (s,c),n in sorted(counts.items())})
def run(q):
    pts,A,T,den=graph(q);n=len(pts); checks=0; counts={}
    rng=np.random.default_rng(333+q)
    subset=[t for d in range(1,4) for t in it.combinations(range(n),d)] if q<=3 else []
    subset += [tuple(rng.choice(n,int(rng.integers(1,min(n,12)+1)),replace=False)) for _ in range(1000)]
    for S in subset:
        weak,strict=classify(A,list(S),q)
        eta=float(np.linalg.eigvalsh(T[np.ix_(S,S)].astype(float)/den)[-1])
        assert weak==(eta<=.5+1e-10),(q,S,eta,weak)
        assert strict==(eta<.5-1e-10)
        checks+=1
    o=dict(q=q,n=n,rank=int(np.trace(T)//den),checks=checks,one_loss_eta=q/(2*(q+1)),single_channel_Q_bits=float(np.log2((q+2)/q)),strict_max=q)
    # Every center-neighborhood realizes the sharp cluster bound.
    for v in range(n):
        J=np.flatnonzero(A[v]); P=T[np.ix_(J,J)]
        assert len(J)==q*(q+1)
        assert classify(A,J.tolist(),q)==(True,False)
        assert np.array_equal(2*(P@P),den*P)
        assert 2*np.trace(P)==den*q*q
    assert len(set(tuple(np.flatnonzero(A[v])) for v in range(n)))==n
    o.update(proven_max_weak=q*(q+1),proven_max_patterns=n,half_transmission_modes=q*q,perfect_modes=o['rank']-q*q)
    if q<=3:
        o.update(enumerate_safe(q,A))
        assert o['max_weak_erasures']==o['proven_max_weak'] and o['max_weak_patterns']==n
    return o
def finite_squeeze(data,r=1.):
    nbar=np.sinh(r)**2
    def h(x):return (1+x)*np.log2(1+x)-x*np.log2(x) if x>0 else 0.
    def f(t):return (1+nbar*(1-np.sqrt(t)))**-2
    tau=1-data['one_loss_eta']; half=data['half_transmission_modes']; perfect=data['perfect_modes']
    return dict(r=r,mean_photons=float(nbar),one_end_uncorrected_bell_fidelity=float(f(tau)),one_end_coherent_information_bits=float(h(tau*nbar)-h((1-tau)*nbar)+(data['rank']-1)*h(nbar)),max_weak_uncorrected_joint_fidelity=float(f(.5)**half),max_weak_coherent_information_bits=float(perfect*h(nbar)))
out=[run(q) for q in (2,3,5,7)]
for d in out:d.update(finite_squeeze=finite_squeeze(d))
print(json.dumps(out,indent=2))
