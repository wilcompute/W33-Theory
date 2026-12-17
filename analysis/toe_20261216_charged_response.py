"""Charged internal kernel response for the minimal flux."""
from collections import Counter
from itertools import combinations,product
from pathlib import Path
import numpy as np
import json
import toe_20261216_adjoint_switch as e

def run():
    F=json.loads(Path(__file__).with_name('toe_20261216_marked_frames.json').read_text())['reference']
    def pair(t):
        i,j,_=t
        return [i,j if e.dot[i,j]==-1 else e.opp[j]]
    M=np.array(json.loads(Path(__file__).with_name('toe_20261216_flux_minimum.json').read_text())['sample'],dtype=int)
    h=e.dot[:,pair(F[3])]
    weights={(1,0):(1,0,0),(-1,1):(0,1,0),(0,-1):(0,0,1)}
    def key(x):return (x[0]-x[1],x[1]-x[2])
    for x in list(weights.values()):weights[key(-np.array(x))]=tuple(-np.array(x))
    for i,j in combinations(range(3),2):
        v=np.eye(3,dtype=int)[i]-np.eye(3,dtype=int)[j]
        for x in [v,-v]:weights[key(x)]=tuple(x)
    kernel=Counter()
    chiral=Counter()
    for t in h:
        if not t.any():continue
        w=weights[tuple(t)]
        a,b,c=np.einsum('i,ijk->jk',w,M)
        index=int(a@np.cross(b,c))
        kernel[w]+=abs(index)
        chiral[w]+=index
    assert sorted(kernel.values())==[9]*6+[27]*6
    assert all(chiral[w]==-chiral[tuple(-np.array(w))] for w in kernel)
    # Invariant comparison on the entire Cartan circle
    # Products are polynomial in the invariant y=(x1 x2 x3)^2.
    for i in range(3):
        A=M[i]
        B=M[(i+1)%3]
        W=A-B
        assert np.trace(W)==0 and np.trace(W@W)==18
        assert int(W[0]@np.cross(W[1],W[2]))**2==81
        C=M[(i+2)%3]
        assert np.array_equal(W@W,3*(4*np.eye(3,dtype=int)-C@C))
        assert any(np.array_equal(W@W,3*(2*np.eye(3,dtype=int)-u)) for u in M)
        x=np.linalg.eigvalsh(W)/np.sqrt(18)
        assert abs(x.prod()**2-1/72)<1e-12
        f=sum(n*np.log(abs(np.dot(w,x))) for w,n in kernel.items())
        assert abs(f-(27*np.log(1/72)+9*np.log(1/8)))<1e-10
    return dict(kernel={str(tuple(map(int,w))):n for w,n in kernel.items()},
                charged=sum(kernel.values()),square_spectrum=sorted((x*x).tolist()),
                discriminant='1/8',squared_product='1/72')
if __name__=='__main__':
    data=run()
    print(data)
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
