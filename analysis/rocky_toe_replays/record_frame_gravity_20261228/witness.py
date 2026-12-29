"""Reconstruct torsion contractions from coherently summed exchange records."""
import numpy as np,json
from bonds import response
from select_form import invariants
import sympy as sp

def witness(T,g):
    # Orthonormal frame. The input T has all three indices lowered.
    w=np.einsum('i,j,k->ijk',g,g,g)
    S=T.transpose(2,1,0)
    v=np.einsum('i,iij->j',g,T)
    terms=[np.sum(w*response(T)),np.sum(w*(response(T+S)-response(T-S)))/4,
           np.sum(g*response(v))]
    return np.dot([-.25,-.5,1],terms)
def test():
    rng=np.random.default_rng(16)
    error=[]
    for g in [[1]*4,[-1,1,1,1]]:
        for _ in range(12):
            H=rng.integers(-2,3,(4,4))
            k=rng.integers(-2,3,4)
            q=invariants(sp.Matrix(H.tolist()),k.tolist(),g)
            ref=float(q.dot(sp.Matrix([-1,-2,4])))/400
            a=np.einsum('i,j,ik->ijk',g,k,H)/10
            T=a-a.swapaxes(1,2)
            error.append(abs(ref-witness(T,np.array(g))))
    assert max(error)<1e-7
    print(json.dumps(dict(tests=len(error),peak=max(error))))
if __name__=='__main__':test()
