"""Sign-blind parallel propagation on End(spinor)."""
from toe_20261218_spin_cover import M,edges,g,rep
from itertools import combinations
import numpy as np,json
from pathlib import Path
def wedge(R):
    ij=list(combinations(range(5),2))
    return np.array([[R[i,k]*R[j,l]-R[i,l]*R[j,k] for k,l in ij] for i,j in ij])
def spectrum(d):
    H=np.zeros((27*d,27*d))
    for i,j,p in edges:
        S=M[tuple(p)]
        R=rep(p)
        a={1:np.ones((1,1)),5:R,10:wedge(R)}[d]
        if d==10:
            forms=np.array([g[i]@g[j] for i,j in combinations(range(5),2)])
            assert np.allclose(S@forms@S.conj().T,np.einsum('ij,ikl->jkl',a,forms))
        H[d*j:d*j+d,d*i:d*i+d]=-a
    assert np.allclose(H,H.T)
    x,n=np.unique(np.linalg.eigvalsh(H).round(8),return_counts=True)
    print(d,x,n)
    return [x.tolist(),n.tolist()]
rows={d:spectrum(d) for d in (1,5,10)}
Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2)+'\n')
