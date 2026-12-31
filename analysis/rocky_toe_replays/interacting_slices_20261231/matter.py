"""Lift the ten clock reflections to signed operators preserving the cubic."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'entropy_constraint_20261231'))
from clock import labels,branches
from incidence import edges
from itertools import combinations
from collections import defaultdict,Counter
import numpy as np
def solve(rows,n):
    piv={}
    for a,b in rows:
        while a:
            i=a.bit_length()-1
            if i not in piv:
                piv[i]=a,b;break
            r,c=piv[i];a^=r;b^=c
        if not a:assert b==0
    z=0
    for i,(a,b) in sorted(piv.items()):
        if b^((a&z).bit_count()%2):z|=1<<i
    assert all((a&z).bit_count()%2==b for a,b in rows)
    return len(piv),np.array([1-2*((z>>i)&1) for i in range(n)])
def lifts():
    P,C=labels()
    V=range(27)
    T=[a for a in combinations(V,3) if not np.any(C[list(a)].sum(axis=0))]
    assert len(T)==45
    adj=[[(1<<i,tuple(j for j in a if j!=k)) for i,a in enumerate(T) if k in a] for k in V]
    eq=[]
    for i in V:
        coeff=defaultdict(list)
        for a,(j,k) in adj[i]:
            for b,t in adj[j]:
                for d,u in adj[k]:
                    coeff[tuple(sorted(t+u))].append(a^b^d)
        for h,v in enumerate(T):
            # RHS terms are brought to the left with opposite sign
            key=tuple(sorted(v+(i,)))
            assert len(coeff[key])==1
            eq.append((coeff.pop(key)[0]^(1<<h),0))
        for terms in coeff.values():
            assert len(terms)==2
            eq.append((terms[0]^terms[1],1))
    rank,S=solve(eq,45)
    assert rank==24
    phases=[]
    for p in P:
        rows=[(sum(1<<i for i in t),int(S[j]!=S[T.index(tuple(sorted(int(p[i]) for i in t)))])) for j,t in enumerate(T)]
        rows.extend((1<<i,0) for i in V if p[i]==i)
        r,sg=solve(rows,27)
        assert r==26 and np.all(sg*sg[p]==np.where(p==np.arange(27),1,-1))
        phases.append(sg)
    return P,C,T,S,np.array(phases)
def test():
    P,C,T,S,D=lifts()
    U=np.eye(27)[P]*D[:,:,None]
    for i,j in combinations(range(10),2):
        if set(edges[i])&set(edges[j]):assert np.array_equal(U[i]@U[j],U[j]@U[i])
    sq=(C!=0).astype(int)
    assert len(set(map(tuple,sq)))==27
    r,_=solve([(sum(int(b)<<i for i,b in enumerate(row)),0) for row in sq.T],27)
    # Simultaneous orbits on ordered pairs and the signature of a rotation squared.
    unseen=set((i,j) for i in range(27) for j in range(27))
    orbits=[]
    while unseen:
        u=min(unseen);Q=[u];unseen.remove(u)
        for a,b in Q:
            for p in P:
                ij=(int(p[a]),int(p[b]))
                if ij in unseen:unseen.remove(ij);Q.append(ij)
        orbits.append(Q)
    assert sorted(map(len,orbits))==[27,270,432]
    probs=2.**(-branches()/2)
    # Lazy reversible channel averaged over both gate orientations.
    A=sum(w*(np.kron(g,g)+np.kron(g.T,g.T))*.5 for w,g in zip(probs,U))
    ev=np.linalg.eigvalsh((np.eye(len(A))+A)/2)
    assert abs(ev[-1]-1)<1e-11 and ev[-2]<.999
    return dict(cubic_terms=T,cubic_signs=S.tolist(),lifts=D.tolist(),pair_orbits=list(map(len,orbits)),square_rank=r,
                min_signature_distance=int(min(np.sum(a!=b) for a,b in combinations(sq,2))),
                lazy_gap=float(1-ev[-2]),contraction_100=float(ev[-2]**100))
if __name__=='__main__':
    print({k:v for k,v in test().items() if k not in ['cubic_terms','cubic_signs','lifts']})
