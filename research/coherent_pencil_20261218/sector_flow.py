"""Conditional first-order domain-wall spectral flow on the regular ruling quotient."""
import json,numpy as np
from itertools import permutations
from regular_sector import run as regular
def run():
    d=regular()
    F=np.array(d['F']);G=F.reshape(-1,3,3)
    C=np.zeros((24,24),int)
    for m,v in zip(G,d['orientation']):
        if v==-1 and np.array_equal(m@m,np.eye(3)):
            for i,g in enumerate(G):C[i,np.where(np.all(G==m@g,axis=(1,2)))[0][0]]+=1
    P=F@F.T/8
    assert np.allclose(P@P,P)
    I=np.eye(24)
    n=lambda M:int((np.linalg.eigvalsh(M)<0).sum())
    rows=[]
    for A in (C/3,C-2*I,C+2*I):
        rows.append(n(A-I)-n(A+I))
    assert rows==[22,9,9]
    A=C-2*I
    w,V=np.linalg.eigh(A)
    assert np.allclose(V[:,abs(w)<.5]@V[:,abs(w)<.5].T,P)
    rng=np.random.default_rng(713)
    for _ in range(200):
        H=rng.normal(size=(24,24));H+=H.T;H*=.95/np.linalg.norm(H,2)
        assert n(A-I+H)-n(A+I+H)==9
    # For g>0 the decaying mode must also overcome the warp weight.
    return dict(indices=rows,opposite_kink=n(A+I)-n(A-I),gap=1,perturbations=200)
if __name__=='__main__':print(json.dumps(run(),indent=2))