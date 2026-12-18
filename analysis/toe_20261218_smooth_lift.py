"""Exact homotopy for multiplication through the two-equation descent."""
from pathlib import Path
from itertools import product,combinations
from collections import defaultdict
import numpy as np
import sympy as sp
import json


def run():
    idx=range(4)
    zero=(0,)*8
    unit=np.eye(8,dtype=int)
    L=[(i+1,unit[i]+unit[4+j]) for i,j in enumerate([0,1,3,2])]
    G=[(1,3*unit[i+4]) for i in idx]
    def mult(P,F):
        Y=defaultdict(lambda:sp.zeros(1,cols))
        for (I,t),c in P.items():
            for h,m in F:
                u=np.array(t)+m
                if u[0]==3:
                    for i in [1,2,3]:Y[I,tuple(u-3*unit[0]+3*unit[i])]-=h*c
                else:Y[I,tuple(u)]+=h*c
        return clean(Y)
    def clean(P):return {k:v for k,v in P.items() if not v.is_zero_matrix}
    def sub(P,Q):
        return clean({k:P.get(k,sp.zeros(1,cols))-Q.get(k,sp.zeros(1,cols)) for k in set(P)|set(Q)})
    def delta(P):
        Y=defaultdict(lambda:sp.zeros(1,cols))
        for (I,t),c in P.items():
            for i in idx:
                if i not in I:
                    J=tuple(sorted(I+(i,)))
                    Y[J,t]+=(-1)**J.index(i)*c
        return clean(Y)
    def hom(P):
        Y=defaultdict(lambda:sp.zeros(1,cols))
        for (I,t),c in P.items():
            k=next(i for i in idx if t[4+i]>=0)
            if k in I:Y[tuple(i for i in I if i!=k),t]+=(-1)**I.index(k)*c
        Q=clean(Y)
        assert not sub(delta(Q),P)
        return Q
    degree=[a for a in product(range(3),repeat=4) if sum(a)==2]
    charge=np.array([0,0,1,2]*2)
    basis=[tuple(a)+tuple(-1-i for i in b) for a,b in product(degree,repeat=2)
           if charge@np.r_[a,-1-np.array(b)]%3==0]
    cols=len(basis)
    top={(tuple(idx),t):sp.eye(cols)[i,:] for i,t in enumerate(basis)}
    obstruction=sp.Matrix.vstack(*[v for (I,t),v in mult(top,L).items() if max(t[4:])<0])
    N=sp.Matrix.hstack(*obstruction.nullspace())
    cols=N.cols

    assert cols==8
    top=clean({k:v*N for k,v in top.items()})
    def descend(t):
        a,b=hom(mult(t,L)),hom(mult(t,G))
        return a,b,hom(sub(mult(a,G),mult(b,L)))
    a,b,eta=descend(top)
    def dump(P):
        return [[list(I),list(map(int,t)),list(map(str,v))] for (I,t),v in sorted(P.items())]
    result=[]
    for j in idx:
        y=[(1,unit[4+j])]
        W=mult(top,y)
        r={k:v for k,v in W.items() if max(k[1][4:])<0}
        u=hom(sub(W,r))
        ar,br,er=descend(r)
        v=hom(sub(sub(mult(a,y),mult(u,L)),ar))
        w=hom(sub(sub(mult(b,y),mult(u,G)),br))
        diff=sub(mult(eta,y),er)
        psi=hom(sub(diff,sub(mult(v,G),mult(w,L))))
        assert not sub(sub(diff,delta(psi)),sub(mult(v,G),mult(w,L)))
        for P in (er,psi):
            assert all(all(t[4+k]>=0 for k in idx if k not in I) for I,t in P)
            assert all(min(t[4:])>=-8 for I,t in P)
        result.append(dict(j=j,psi=dump(psi),contracted=dump(er)))
        print(j,len(r),len(psi),len(er))
    return result
if __name__=='__main__':
    Path(__file__).with_suffix('.json').write_text(json.dumps(run(),separators=(',',':'))+'\n')
