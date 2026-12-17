"""Soft-charge consistency and an independent scalar-force countertest."""
import json
from pathlib import Path
from itertools import permutations, combinations
from collections import Counter
import numpy as np

def run():
    root=Path(__file__)
    triples=json.loads(root.with_name('toe_20261216_switch_cubic.json').read_text())['triples']
    def graph(mixed=True):
        A=np.zeros((81,81),int)
        for tri in triples:
            for p in (permutations(tri) if mixed else [tri]):
                for i,j in combinations(range(3),2):
                    u,v=i*27+p[i],j*27+p[j]
                    A[u,v]+=1
                    A[v,u]+=1
        return A
    A=graph()
    assert A.max()==1 and (A.sum(axis=1)==20).all()
    eig=np.linalg.eigvalsh(20*np.eye(81)-A)
    assert np.allclose(eig,np.rint(eig))
    assert np.count_nonzero(eig<1e-7)==1 and abs(eig[1]-15)<1e-7
    # On a four-leg elastic scattering test two species exchange nonzero momentum.
    # The Ward residual is the transferred vector times the charge difference.
    # Deleting all terms through one internal coordinate isolates its copies.
    isolated=A.copy()
    isolated[::27,:]=0
    isolated[:,::27]=0
    alt=np.linalg.matrix_rank(np.diag(isolated.sum(axis=1))-isolated)
    # Traceless Cartan probe at the torus kernel extremum.
    a,b,c=np.array(json.loads(root.with_name('toe_20261216_flux_minimum.json').read_text())['sample'])
    x=np.linalg.eigvalsh(a-b)/np.sqrt(18)
    v=np.cross(np.ones(3)/np.sqrt(3),x)
    charges=v/x
    q=[(v[i]-v[j])/(x[i]-x[j]) for i,j in combinations(range(3),2)]
    assert abs(54*sum(charges)+18*sum(q))<1e-10
    assert abs(sum(charges**2)-9)<1e-7
    return dict(spectrum=dict(Counter(map(int,np.rint(eig)))),rank=80,
        removed_rank=int(alt),probe=x.tolist(),scalar_slopes=charges.tolist(),root_slopes=q)
if __name__=='__main__':
    data=run()
    print(data)
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
