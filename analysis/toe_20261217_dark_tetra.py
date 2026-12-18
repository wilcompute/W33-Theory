"""Tetrahedral qubit order on the point-clique incidence graph."""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
import json
import numpy as np
from pathlib import Path
from itertools import combinations
from scipy.optimize import linear_sum_assignment
from scipy.sparse.csgraph import connected_components
def run():
    code=json.loads(Path(__file__).with_name("toe_20261217_holocycle.json").read_text())["stats"]["phase_gate"]
    masks=list(code["triads"].values())
    def phase(v):return sum((u&v)==u for u in code["monomials"])%2
    A=np.array([[phase(x^y) for x in masks] for y in masks])
    lines=[c for c in combinations(range(40),4) if all(A[i,j] for i,j in combinations(c,2))]
    incidence=np.array([[int(i in c) for c in lines] for i in range(40)])
    assert np.array_equal(incidence@incidence.T,A+4*np.eye(40))
    tetra=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
    rng=np.random.default_rng(17)
    sample=[]
    for _ in range(100):
        live=incidence.copy()
        color=-np.ones_like(live)
        for h in range(4):
            i,j=linear_sum_assignment(2*(1-live)+rng.random(live.shape)/40)
            assert live[i,j].all()
            color[i,j]=h
            live[i,j]=0
        # Linearized tetrahedral rotation matching at each incidence
        ii,jj=np.where(incidence)
        E=np.eye(80)[ii]-np.eye(80)[40+jj]
        q=tetra[color[ii,jj]]
        projector=3*np.eye(3)-q[:,:,None]*q[:,None,:]
        R=(E[:,None,:,None]*projector[:,:,None,:]).reshape(-1,240)
        null=240-int(np.linalg.matrix_rank(R))
        cycles=[connected_components(np.isin(color,[a,b])@np.isin(color,[a,b]).T,directed=False)[0]
                for a,b in combinations(range(4),2)]
        sample.append([null,cycles])
        if len(sample)==1 or null<best:
            best=null
            cho=color.copy()
    print('nullity range',min(x[0] for x in sample),max(x[0] for x in sample),flush=True)
    V=np.zeros((40,40,3),int)
    for j,c in enumerate(lines):
        for a in c:
            for b in c:V[a,b]=tetra[cho[a,j]]-tetra[cho[b,j]]
    assert not V.sum(1).any()
    X=V.reshape(-1,3)
    assert np.array_equal(X.T@X,1280*np.eye(3))
    assert np.array_equal(V,-V.transpose(1,0,2))
    # Lift to the full 40+120 exchange graph and test its principal normalized band
    errors=[]
    for k in rng.normal(size=(40,3))*.035:
        M=A*np.exp(1j*(V@k))
        f=np.exp(1j*(tetra@k)).sum()
        assert np.allclose(M.sum(1),abs(f)**2-4)
        err=abs(np.linalg.svd(M,compute_uv=False)[0]-(abs(f)**2-4))
        errors.append(float(err))
    assert max(errors)<1e-10
    # Integer translation subgroup from cycle voltages
    from sympy import Matrix
    from sympy.matrices.normalforms import hermite_normal_form
    pot={0:np.zeros(3,int)}
    for i in range(40):
        for a in list(pot):
            for b in np.flatnonzero(A[a]):
                if b not in pot:pot[b]=pot[a]+V[a,b]
    Z=Matrix([list(V[a,b]+pot[a]-pot[b]) for a,b in zip(*np.where(A))])
    basis=hermite_normal_form(Z.T)
    print('periods',basis)
    return dict(lines=lines,assignment=cho.tolist(),rotation_nullity=best,samples=sample,
                gram=(X.T@X).tolist(),basis=np.array(basis,int).tolist(),max_error=max(errors))
if __name__=='__main__':
    Path(__file__).with_suffix('.json').write_text(json.dumps(run(),indent=2)+'\n')
