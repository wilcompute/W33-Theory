"""Unitary flag frame test including nondiagonal harmonic metrics."""
from pathlib import Path
import json
from itertools import permutations
import numpy as np

def tensor(params):
    T=np.zeros((3,3,3),complex)
    for ijk,x in zip(['012','022','112','122','222'],[1,*params]):
        for p in permutations(ijk):T[tuple(map(int,p))]=x
    return T

def gamma(T):
    d,e,f,g=T[0,2,2],T[1,1,2],T[1,2,2],T[2,2,2]
    return g-1.5*d*f+.75*e*d*d

def canonical(T,K):
    S=np.linalg.inv(np.linalg.cholesky(K).conj().T)
    assert np.allclose(S.conj().T@K@S,np.eye(3))
    V=np.einsum('ijk,ia,jb,kc->abc',T,S,S,S)
    assert np.isclose(V[0,1,2],np.linalg.det(S))
    V/=V[0,1,2]
    pred=gamma(T)*np.linalg.det(K[:2,:2])**1.5/np.linalg.det(K)
    assert np.allclose(gamma(V),pred)
    return V

def run():
    rng=np.random.default_rng(20261217)
    def rand(shape):return rng.normal(size=shape)+1j*rng.normal(size=shape)
    for _ in range(512):
        T=tensor(rand(4))
        a=rand((3,3))
        K=np.eye(3)+a.conj().T@a
        V=canonical(T,K)
        H=V.reshape(3,-1)@V.reshape(3,-1).conj().T
        delta=(H[2,2]-H[0,0]).real
        d,e,f,g=V[0,2,2],V[1,1,2],V[1,2,2],V[2,2,2]
        assert np.isclose(delta,abs(d)**2+abs(e)**2+2*abs(f)**2+abs(g)**2)
        h=rand(3)
        m=np.linalg.svd(V@(h/np.linalg.norm(h)),compute_uv=False)
        D=abs(m[0]-sum(m[1:]))/np.linalg.norm(m)
        assert delta+1e-10>=2*D**2/9
        assert np.ptp(np.linalg.eigvalsh(H))/np.trace(H).real>=D**2/(27+3*D**2)-1e-10
    t=np.array([100,10,1])
    D=(t[0]-sum(t[1:]))/np.linalg.norm(t)
    return dict(cases=512,illustrative_target=t.tolist(),min_spread=D**2/(27+3*D**2),
                min_delta=2*D**2/9)
if __name__=='__main__':
    result=run()
    print(result)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
