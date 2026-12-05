"""Exactly restrict the actual check Hamiltonian to the supplied 8-block sector."""
from pathlib import Path
import sys,json
from fractions import Fraction
from collections import Counter
from itertools import product
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh

def main():
    base=Path(sys.argv[1]);sys.path.insert(0,str(base))
    from orbit_activation import table
    V,O,A,B=table()
    rep={int(i):1 if int(k)==1 else -1 for i,k in
         (t.split(':') for t in (base/'min_weights.txt').read_text().splitlines()[0].split(';')[1].split())}
    checks=[[i for i in rep if (r>>i)&1] for r in A]
    graph={i:set() for i in rep}
    for c in checks:
        if len(c)==2:
            a,b=c;graph[a].add(b);graph[b].add(a)
    rest=set(rep);components=[]
    while rest:
        q=[min(rest)];rest.remove(q[0])
        for a in q:q.extend(sorted(graph[a]&rest));rest.difference_update(graph[a])
        components.append(q)
    assert len(components)==8 and {len(c) for c in components}=={8}
    Q=np.array([[sum(rep[i] for i in c if i in row) for c in components] for row in checks])
    Q=Q[np.any(Q%3,axis=1)]%3
    assert np.all(Q.sum(axis=1)%3==0)
    energies=[int(np.count_nonzero(Q@np.array([m>>i&1 for i in range(8)])%3)) for m in range(256)]
    f=[Fraction(1)]+[Fraction(0)]*255
    for m in range(1,256):
        f[m]=sum(f[m^(1<<i)] for i in range(8) if m>>i&1)
        if m<255:f[m]/=energies[m]
    assert f[255]==Fraction(19801,199065600)
    coords=np.array(list(product(range(3),repeat=7)))
    n=len(coords); radix=3**np.arange(6,-1,-1);ii=np.arange(n)
    E=np.count_nonzero(coords@Q[:,:7].T%3,axis=1)
    assert int(np.min(E[1:]))==8
    V=[]
    for charge in (0,1):
        vals=[];rows=[];cols=[]
        for i in range(8):
            y=coords.copy()
            if i<7:y[:,i]=(y[:,i]+1)%3
            else:y=(y-1)%3
            j=y@radix
            alpha=np.exp(2j*np.pi*charge/3) if i==7 else 1
            vals.extend([alpha]*n);rows.extend(j);cols.extend(ii)
        M=coo_matrix((vals,(rows,cols)),shape=(n,n)).tocsr()
        V.append(M+M.conj().T)
    res=[]
    for h in (.25,.5,.75,1):
        gs=[];leak=[];errors=[]
        for v in V:
            H=diags(E.astype(float))-h*v
            w,x=eigsh(H,k=1,which='SA',tol=1e-13,v0=np.ones(n))
            z=x[:,0];gs.append(float(w[0]));leak.append(float(1-abs(z[0])**2))
            errors.append(float(np.linalg.norm(H@z-w[0]*z)))
        delta=gs[1]-gs[0];target=3*float(f[255])*h**8
        assert max(errors)<1e-10 and delta>0
        res.append(dict(h=h, gap=round(delta,13), leading_ratio=round(delta/target,6),
                         eigenvector_leakage=[round(x,10) for x in leak]))
    print(json.dumps(dict(tagged_coefficient=str(f[255]), binary_subset_energies=sorted(Counter(energies).items()),
                         effective_dimension_per_logical_sector=n, active_charge_gap=8, numerical=res),indent=2))
if __name__=='__main__':main()
