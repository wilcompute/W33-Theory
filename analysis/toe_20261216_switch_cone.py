"""Direct construction from the optical root switch. Speeds in model units."""
import numpy as np,json
from pathlib import Path
import toe_20261216_adjoint_switch as e
from itertools import combinations
from scipy.linalg import block_diag

def run():
    h=e.optical()
    a=h['extra_root']
    X=np.zeros((248,248),complex)
    for i,j,x in h["real_links"]:X[i,j]=X[j,i]=x
    Z=np.diag(np.r_[e.dot[a],np.zeros(8)]).astype(complex)
    Y=(Z@X-X@Z)/(2j)
    A=[X,Y,Z]
    for j in range(3):
        assert np.allclose(A[j]@A[j-2]-A[j-2]@A[j],2j*A[j-1])
    C=sum(t@t for t in A)
    assert np.allclose(C@(C-3*np.eye(248))@(C-8*np.eye(248)),0)
    active=np.flatnonzero(abs(e.dot[a])==1)
    P=C@(8*np.eye(248)-C)/15
    U2=np.eye(248)-2*P
    assert np.allclose(U2,np.diag((-1.)**np.diag(Z).real))
    assert len(active)==112
    b=[x[np.ix_(active,active)] for x in A]
    def defects(B):
        m=len(B[0]);D=[x@x-np.eye(m) for x in B]
        off=[x@y+y@x for x,y in combinations(B,2)]
        return float((np.linalg.norm(sum(D))**2+2*sum(np.linalg.norm(d)**2 for d in D)+sum(np.linalg.norm(o)**2 for o in off))/(15*m))
    assert defects(b)==0 and np.array_equal(-1j*b[0]@b[1]@b[2],np.eye(112))
    roots=np.flatnonzero(e.dot[a]==0)
    assert len(roots)==126
    assert all(np.count_nonzero(abs(row)==1)==112 for row in e.dot)
    # Explicit action on the 112 sector for every centralizer root.
    for r in roots:
        ad=np.zeros_like(b[0])
        loc={j:i for i,j in enumerate(active)}
        for j in active:
            if e.S[r,j]>=0:ad[loc[e.S[r,j]],loc[j]]=e.eps[r,j]
        assert all(np.array_equal(ad@t,t@ad) for t in b)
    scales=[1.25,.75]
    D=[block_diag(scales[0]*t,scales[1]*t)/np.sqrt(np.mean(np.square(scales))) for t in b]
    doubled=[block_diag(t,-t) for t in b]
    mass=np.kron([[0,1],[1,0]],np.eye(112))
    assert all(not np.any(mass@t+t@mass) for t in doubled)
    result=dict(casimir_multiplicities={str(k):int(np.sum(np.isclose(np.linalg.eigvalsh(C),k))) for k in [0,3,8]},
                centralizer_root_count=len(roots),active_roots=active.tolist(),chirality=int(np.trace(-1j*b[0]@b[1]@b[2]).real),
                residual_active=defects(b),residual_full_unscaled=defects(A),residual_two_speeds=defects(D),
                residual_opposite_pair=defects(doubled))
    return result
if __name__=='__main__':
    d=run()
    print({k:v for k,v in d.items() if k!='active_roots'})
    Path(__file__).with_suffix('.json').write_text(json.dumps(d,indent=2)+'\n')
