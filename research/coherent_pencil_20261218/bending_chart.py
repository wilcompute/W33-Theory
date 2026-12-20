"""Explicit local isometric R3 -> R9 chart with six independent second fundamental forms."""
import numpy as np,json
from itertools import product
def chart(x):
    e=np.eye(3);vs=np.vstack([e,e[0]+e[1],e[0]+e[2],e[1]+e[2]])
    D=e.copy();H=np.zeros((3,3,3))
    for v in vs:
        v=v/np.linalg.norm(v);v=np.pad(v,(0,len(x)-3))
        r=v@x;z=v@D
        T=np.vstack([np.eye(len(x))+(np.cos(r)-1)*np.outer(v,v),np.sin(r)*v])
        normal=np.r_[-np.sin(r)*v,np.cos(r)]
        H=np.einsum('ab,bij->aij',T,H)+normal[:,None,None]*np.outer(z,z)
        x=np.r_[x+(np.sin(r)-r)*v,1-np.cos(r)]
        D=T@D
    assert np.allclose(D.T@D,e,atol=1e-12) and abs(np.einsum('ai,ajk->ijk',D,H)).max()<1e-12
    gauss=np.einsum('aik,ajl->ijkl',H,H)
    assert np.max(abs(gauss-gauss.swapaxes(2,3)))<1e-12
    return np.linalg.svd(H[:,*np.triu_indices(3)],compute_uv=False)[-1]
def run():
    values=[chart(np.array(p)) for p in product(np.linspace(-.4,.4,9),repeat=3)]
    assert min(values)>.1
    return dict(points=len(values),minimum=float(min(values)),origin=float(chart(np.zeros(3))))
if __name__=='__main__':print(json.dumps(run(),indent=2))
