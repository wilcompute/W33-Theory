"""Rational differential of frame cubic on the 20-dimensional representation."""
import json,numpy as np
from pathlib import Path
from itertools import combinations
D=json.loads(Path(__file__).with_name("toe_20261217_e6_frame.json").read_text())
R=np.array(D['roots_in_ovoid_order'],dtype=np.int64)
G=3*(R@D['cartan']@R.T)**2-2
assert np.array_equal(G@G,18*G)
def piv(A,p):
    A=A.copy()%p
    ids=[]
    for j in range(A.shape[1]):
        i=len(ids)
        a=np.flatnonzero(A[i:,j])
        if not len(a):continue
        A[[i,i+a[0]]]=A[[i+a[0],i]]
        A[i]=A[i]*pow(int(A[i,j]),-1,p)%p
        A[i+1:]=(A[i+1:]-A[i+1:,j,None]*A[i])%p
        ids.append(j)
    return ids
rows=[]
for p in (101,1009):
    Z=G[:,piv(G,p)]
    assert Z.shape==(36,20)
    c=np.random.default_rng(672).integers(p,size=(230,20))
    s=c@Z.T%p
    # Delta s=(G_i G_j^T-G_j G_i^T)s for selected independent columns.
    def test(v):
        t=v@Z%p
        u=s@Z%p
        M=np.column_stack([t[:,i]*u[:,j]-t[:,j]*u[:,i] for i,j in combinations(range(20),2)])
        return len(piv(M,p))
    ranks=[test(s**k%p) for k in (1,2,3,4)]
    print(p,ranks,flush=True)
    rows.append(dict(prime=p,ranks=ranks))
Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2)+'\n')
