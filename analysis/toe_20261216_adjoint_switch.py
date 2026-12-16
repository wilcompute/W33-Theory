"""A8-adapted compact adjoint couplers. Exact root Jacobi and floating optical checks."""
from itertools import combinations,permutations
from pathlib import Path
import json, numpy as np, sympy as s
from collections import Counter
A={tuple(3*((j==i)-(j==k)) for j in range(9)) for i,k in permutations(range(9),2)}
T={tuple(3*int(j in t)-1 for j in range(9)) for t in combinations(range(9),3)}
roots=sorted(A|T|{tuple(-x for x in r) for r in T})
R=np.array(roots,dtype=np.int64)
basis=s.Matrix([[3*((j==i)-(j==i+1)) for j in range(9)] for i in range(7)]+[[2]*3+[-1]*6])
G=basis*basis.T/9
assert G.det()==1
coords=s.Matrix(roots)[:,:8]*basis[:,:8].inv()
assert coords*basis==s.Matrix(roots) and all(x.is_Integer for x in coords)
C=np.array(coords,dtype=np.int64)
L=np.tril(np.array(G,dtype=np.int64),-1)+np.eye(8,dtype=np.int64)
eps=1-2*((C@L@C.T)%2)
dot=R@R.T//9
assert np.array_equal(9*dot,R@R.T)
assert np.all(eps.diagonal()==-1)
idx={v:i for i,v in enumerate(roots)}
opp=[idx[tuple(-r)] for r in R]
S=np.full((240,240),-1)
for a,b in zip(*np.where(dot==-1)):
    S[a,b]=idx[tuple(R[a]+R[b])]
    assert eps[a,b]==-eps[b,a]
assert np.all(eps[np.arange(240),opp]==-1)

def pair(i,j):
    if j==opp[i]:return [(240+l,-int(x)) for l,x in enumerate(R[i,:8]) if x]
    if S[i,j]>=0:return [(int(S[i,j]),int(eps[i,j]))]
    return []

def verify():
    # Nested bracket [[a,b],c]. Cartan vectors in ambient scaled coordinates.
    def add(d,i,j,k):
        if j==opp[i]:
            d[k]=d.get(k,0)-int(dot[i,k])
        elif S[i,j]>=0:
            for l,v in pair(S[i,j],k):d[l]=d.get(l,0)+int(eps[i,j])*v
    n=0
    for i,j,k in combinations(range(240),3):
        if S[i,j]<0 and S[j,k]<0 and S[k,i]<0 and j!=opp[i] and k!=opp[j] and i!=opp[k]:continue
        d={}
        add(d,i,j,k)
        add(d,j,k,i)
        add(d,k,i,j)
        assert not any(d.values())
        n+=1
    return n

def optical():
    # Orthonormal Cartan in sum-zero hyperplane.
    a=idx[(2,2,2,-1,-1,-1,-1,-1,-1)]
    Q=np.linalg.qr(np.column_stack((R[a],(np.eye(9)[:,:7]-np.eye(9)[:,8,None]))))[0]
    def ad(i):
        M=np.zeros((248,248))
        js=np.flatnonzero(S[i]>=0)
        M[S[i,js],js]=eps[i,js]
        M[240:,opp[i]]=M[i,240:]=-R[i]@Q/3
        return M
    for i in range(240):assert np.allclose(ad(i).T,-ad(opp[i]))
    a=idx[(2,2,2,-1,-1,-1,-1,-1,-1)]
    H=ad(a)-ad(opp[a])
    spec=np.linalg.eigvalsh(H)
    assert max(abs(spec-spec.round()))<1e-12
    links=[[int(i),int(j),float(H[i,j])] for i,j in zip(*np.where(np.triu(abs(H),1)>1e-14))]
    # Remove numerical roundoff from zero entries in the exported coupler.
    K=np.zeros_like(H)
    for i,j,w in links:K[i,j]=K[j,i]=w
    assert len(links)==58
    from scipy.linalg import expm
    U=expm(-.5j*np.pi*K)
    # Weyl reflection up to phases on root modes
    target=[idx[tuple(r-dot[i,a]*R[a])] for i,r in enumerate(R)]
    err=float(max(abs(abs(U[target,range(240)])-1)))
    assert err<1e-12 and target[a]==opp[a]
    return dict(weyl_error=err,extra_root=a,cartan_frame=Q.tolist(),real_links=links,spectrum=dict(Counter(map(int,spec.round()))))

def closure():
    # Complexification of compact control Lie algebra, using one Cartan to split a and -a.
    a=idx[(2,2,2,-1,-1,-1,-1,-1,-1)]
    J={idx[r] for r in A}|{a,opp[a]}
    size=[len(J)]
    while len(J)<240:
        J=J|{int(S[i,j]) for i,j in combinations(J,2) if S[i,j]>=0}
        assert len(J)>size[-1]
        size.append(len(J))
    return size
if __name__=='__main__':
    data=dict(nontrivial_candidates=verify(),closure=closure(),**optical())
    print(data['nontrivial_candidates'],data['closure'],data['spectrum'],len(data['real_links']))
    data.update(roots=roots,signed_pairs=[[int(i),int(j),int(S[i,j]),int(eps[i,j])] for i,j in zip(*np.where(np.triu(S>=0,1)))])
    Path(__file__).with_suffix('.json').write_text(json.dumps(data)+'\n')
