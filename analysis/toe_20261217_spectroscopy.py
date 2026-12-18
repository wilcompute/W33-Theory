"""Finite-volume single test-charge tight binding, unit p-step hopping."""
from pathlib import Path
from math import gcd
import json,numpy as np
def run(p,L,eps):
    I=np.eye(L)
    T=np.roll(I,p,axis=0)
    S=np.roll(I,1,axis=0)
    K=2*I-T-T.T+eps*(2*I-S-S.T)
    k=np.arange(L)*2*np.pi/L
    levels=2*(1-np.cos(p*k))+2*eps*(1-np.cos(k))
    assert np.allclose(np.linalg.eigvalsh(K),np.sort(levels))
    E=sum(np.reshape(levels,[L if j==i else 1 for j in range(3)]) for i in range(3))
    deg=int((E<1e-10).sum())
    assert deg==(1 if eps else gcd(p,L)**3)
    return dict(p=p,L=L,leak=eps,multiplicity=deg,gap=float(E[E>1e-10].min()))
rows=[run(p,L,e) for p in (3,5,7) for L in (3*p,3*p+1) for e in (0,.001)]
print(rows[:4])
Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2)+'\n')
