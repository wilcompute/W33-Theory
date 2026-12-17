"""Extensive family splitting via the SO(3) commutator determinant."""
import json
from pathlib import Path
from itertools import combinations
import numpy as np
import sympy as sp

def run():
    v=sp.symbols('a b c')
    X=sp.diag(*v)
    A=[]
    for i,j in combinations(range(3),2):
        t=sp.zeros(3)
        t[i,j],t[j,i]=1,-1
        A.append((t*X-X*t).reshape(9,1))
    B=sp.Matrix.hstack(*A)
    gram=B.T*B/2
    assert sp.simplify(gram-sp.diag(*[(a-b)**2 for a,b in combinations(v,2)]))==sp.zeros(3)
    u=sp.Symbol('u')
    out={}
    for h in [1,2,4,8]:
        # P^9 times the h-th power of the commutator determinant
        roots=sp.nroots(sp.assoc_laguerre(3,sp.Rational(9,h)-1,u))
        a=np.array(list(map(float,roots)))
        a=a/a.sum()
        H=np.diag(9/a**2)
        for i,j in combinations(range(3),2):
            w=np.eye(3)[i]-np.eye(3)[j]
            H+=2*h*np.outer(w,w)/(a[i]-a[j])**2
        D=np.array([[1,-1,0],[1,1,-2]])/np.sqrt([[2],[6]])
        assert np.linalg.eigvalsh(D@H@D.T).min()>9
        assert max(abs(9/x+sum(2*h/(x-y) for y in a if x!=y)-(27+6*h)) for x in a)<1e-8
        out[h]=dict(mode=a.tolist(),curvature=np.linalg.eigvalsh(D@H@D.T).tolist())
    # Uniform invariant locks remain split when the zero of each commutator
    # eigenvalue is regularized, by comparison with every collision.
    tests={}
    for h in [1,4]:
        a=np.array(out[h]['mode'])
        for r in [.001,.01,.05]:
            val=a.prod()**9*np.prod([(x-y)**2+r*r for x,y in combinations(a,2)])**h
            upper=(1/27)**9*(r*r*(1+r*r)**2)**h
            tests[f'{h}/{r}']=float(val/upper)
    assert tests['1/0.001']>1 and tests['4/0.01']>1
    return dict(modes=out,lower_ratio_to_collision_bound=tests)

if __name__=='__main__':
    data=run()
    print(data)
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
