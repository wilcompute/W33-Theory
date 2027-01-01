"""Global connection-volume amplitudes, no old-phase substitution."""
from itertools import product,combinations
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'exchange_volume_20261231'))
from growth import Mesh

LABEL = [(0,0),(1,0),(0,1),(1,1),(1,2),(2,0),(0,2)]
def exclusive(l):
    return [i for i,(x,y) in enumerate(LABEL[:l]) if ((-x)%3,(-y)%3) not in LABEL[:l]]

def torus(m):
    mesh = Mesh()
    t = min(t for t in mesh.cells if mesh.marked(t))
    stars = []
    for i in range(m):
        old = set(mesh.deg)
        t = mesh.block(t,min(t),2+i%2)
        stars.append(sorted(set(mesh.deg)-old))
    return mesh.vertices,sorted(mesh.deg),stars

def matrix(n,edges):
    B = np.zeros((n+len(edges),n))
    B[:n] = np.eye(n)
    for j,(u,v) in enumerate(edges,n):
        B[j,u],B[j,v] = 1,-1
    return B

def expand(n,edges,stars):
    # Columns of the incidence matrix are constant or pick ONE shifted entry.
    B = matrix(n,edges)
    words = list(product(*[range(len(st)) for st in stars]))
    rows = list(combinations(range(len(B)),n)) if n<=5 else None
    W = []
    for w in words:
        C = B.copy()
        for st,i in zip(stars,w):
            v = st[0][1]
            if i:
                C[:,v]=0
                C[n+edges.index(st[i]),v]=-1
            else:
                for e in st[1:]:
                    C[n+edges.index(e),v]=0
        if rows is None:
            W.append(float(np.linalg.det(C.T@C)))
        else:
            W.append(np.linalg.det(C[np.array(rows)]))
    return np.array(words),np.array(W)

def small():
    # Three old vertices and two sequential additions, including edge 3-4.
    # Use a four-spoke second block, verifying a nontrivial code by full transforms.
    n = 5
    stars = [[(i,j) for i in range(j)] for j in (3,4)]
    edges = [(0,1),(1,2)]+sum(stars,[])
    words,W = expand(n,edges,stars)
    B = matrix(n,edges)
    weights = np.sum(abs(W)**2,axis=1)
    assert (weights>0).all()
    rows = np.array(list(combinations(range(len(B)),n)))
    rng = np.random.default_rng(81)
    for _ in range(6):
        C = B.astype(complex)
        amps = np.ones(len(words),complex)
        for j,st in enumerate(stars):
            u = np.r_[1,np.exp(2j*np.pi*rng.integers(3,size=len(st)-1)/3)]
            for i,e in enumerate(st):
                C[n+edges.index(e),e[1]] *= u[i]
            amps *= u[words[:,j]]
        vec = amps@W
        assert np.allclose(vec,np.linalg.det(C[rows]))
        assert np.isclose(np.vdot(vec,vec),np.linalg.det(C.conj().T@C))
    return [len(rows),len(words),int(weights.sum())]

def distributions():
    out = []
    for m in range(1,5):
        n,edges,stars = torus(m)
        words,w = expand(n,edges,stars)
        weights = w.astype(float)
        p = weights/weights.sum()
        miss = np.ones(len(p),bool)
        bound = 1.
        for j,st in enumerate(stars):
            exc = exclusive(len(st))
            miss &= ~np.isin(words[:,j],exc)
            degree = sum(st[0][1] in e for e in edges)
            bound *= 1-len(exc)/(2*(1+degree))
        failure = float(p[miss].sum())
        assert failure<=bound<=np.exp(-m/15)+1e-12
        out.append([m,len(w),float(1-failure),float(bound)])
    return out

def test():
    return dict(expansion=small(),torus=distributions())
if __name__=='__main__':
    print(test())
