"""Exact nonlinear coordinate test on the five parity-even metric gradient terms."""
from pathlib import Path
import json
import numpy as np
import sympy as sp

def run():
    rng=np.random.default_rng(614)
    I=np.eye(4,dtype=int)
    def mode():
        k=rng.integers(-2,3,4)
        M=rng.integers(-3,4,(4,4))
        return k,M+M.T
    # Q=k tensor M. Return the coefficient of the inhomogeneous
    # metric derivative change and its first variation in metric N.
    def test(k,M,p,N):
        def eval_at(t):
            G=I-t*N
            u=G@p
            a=(k@u)*(M@u)
            b=k*(u@M@u)
            q=k*np.trace(G@M)
            w=M@G@k
            return np.array([4*a,2*(a+b),4*p*(q@u),2*(p*(w@u)+w*(p@u)),
                             2*p*(w@u)+p*(q@u)+q*(p@u)])
        base=eval_at(0)
        return base.T,(np.trace(N)*base+eval_at(1)-eval_at(-1)).T
    linear=[]
    nonlinear=[]
    for _ in range(8):
        k,M=mode()
        r,N=mode()
        linear.extend(test(k,M,k,N)[0].tolist())
        nonlinear.extend((test(k,M,k+r,N)[1]+test(r,N,k+r,M)[1]).tolist())
    A=sp.Matrix(linear)
    B=sp.Matrix(linear+nonlinear)
    c=sp.Matrix([-1,2,1,0,-2])
    assert B*c==sp.zeros(B.rows,1)
    print(A.rank(),B.rank())
    assert A.rank()==3 and B.rank()==4
    rows=B.T.rref()[1]
    return dict(linear_rank=A.rank(),joint_rank=B.rank(),coeff=list(map(int,c)),shell=shell(),witness=np.array(B[list(rows),:].tolist(),int).tolist())
def shell():
    from itertools import permutations,product
    # Twice the unit quaternions in Z[phi], represented by pairs.
    h=[(2,0),(0,0),(0,0),(0,0)]
    points=set(permutations(h))
    points.update(permutations([(-2,0)]+h[1:]))
    points.update(tuple((x,0) for x in t) for t in product([-1,1],repeat=4))
    for p in permutations(range(4)):
        if sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2:continue
        for x,y,z in product([-1,1],repeat=3):
            w=[(0,0),(x,0),(0,y),(-z,z)]
            points.add(tuple(w[j] for j in p))
    assert len(points)==120
    a,b=np.array(sorted(points)).transpose(2,0,1)
    # Binary product with phi^2=phi+1
    for i,j,k,l in product(range(4),repeat=4):
        x,y=a[:,i],b[:,i]
        for t in (j,k,l):
            x,y=x*a[:,t]+y*b[:,t],x*b[:,t]+y*(a[:,t]+b[:,t])
        num=int(i==j and k==l)+int(i==k and j==l)+int(i==l and j==k)
        assert x.sum()==80*num and not y.sum()
    return len(points)

if __name__=='__main__':
    data=run()
    print(data)
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
