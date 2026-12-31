"""Classify private route factors and check full link effects."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'local_color_20261231'))
from bridge import sectors
import numpy as np,json
from itertools import combinations
from scipy.linalg import block_diag

def rows():
    by={}
    for a,b in combinations(range(1,6),2):
        t=(0,a,b)
        key=tuple(tuple(M) for M in sectors(t))
        by.setdefault(key,[]).append(t)
    assert list(map(len,by.values()))==[1,3,3,3]
    return [(v,np.array(k,float).reshape(4,2,2)) for k,v in by.items()]

def check():
    obj=rows()
    I=np.eye(3)
    rng=np.random.default_rng(3112)
    rand=lambda:np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]
    worst=0
    for _ in range(32):
        V=np.vstack([I,rand(),rand()])/np.sqrt(3)
        K=np.kron(V,np.eye(2))
        for i in range(4):
            E=block_diag(*[np.kron(I,e[i]) for _,e in obj[1:]])
            A=K.conj().T@E@K
            worst=max(worst,float(abs(A-np.trace(A)*np.eye(6)/6).max()))
    assert worst<1e-13
    return dict(classes=[v for v,_ in obj],residual=worst,
                bridge_weights=(0.5*np.mean([e for _,e in obj[1:]],0).trace(axis1=1,axis2=2)).tolist())
if __name__=='__main__':print(json.dumps(check(),indent=2))
