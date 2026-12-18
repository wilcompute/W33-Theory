"""Actual D12 Cech to Dolbeault descent. Quotient character zero."""
from pathlib import Path
from itertools import product,combinations
from collections import defaultdict
import numpy as np
import sympy as sp
import json
from toe_20261217_ty_balanced import generate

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
    A=hom(mult(top,L))
    B=hom(mult(top,G))
    eta=hom(sub(mult(A,G),mult(B,L)))
    assert all(all(t[4+i]>=0 for i in idx if i not in I) for I,t in eta)
    print('terms',len(eta),flush=True)
    S,W,F,w,x,y,U,V=map(np.array,zip(*generate(1100)))
    n=len(x)
    z=np.column_stack([x,y])
    assert abs(y).min()>1e-9
    forms=[]
    for power in [4,5,6,8]:
        rho=abs(y)**(2*power)
        rho/=rho.sum(1,keepdims=True)
        d=power*V.conj()/y.conj()[:,:,None]
        d-=np.einsum('ni,nij->nj',rho,d)[:,None,:]
        alpha=np.zeros((n,3,8),complex)
        for ((i,j),t),c in eta.items():
            r=rho[:,i]*rho[:,j]*np.prod(z**np.array(t),axis=1)
            alpha+=(r[:,None]*(d[:,j]-d[:,i]))[:,:,None]*np.array(c,float)
        forms.append(alpha)
    # Global polarization Hx+Hy reference for form comparison.
    # On unit representatives the split projective fiber metric is one.
    tr=slice(None,7200)
    te=slice(7200,None)
    def flat(A,t):return A[t].reshape(-1,8)
    a=flat(forms[0],tr)
    X=np.hstack([flat(v-forms[0],tr) for v in forms[1:]])
    coeff=np.linalg.lstsq(X,a,rcond=1e-9)[0]
    Y=flat(forms[0],te)
    Z=Y-np.hstack([flat(v-forms[0],te) for v in forms[1:]])@coeff
    gram=Z.conj().T@Z/len(x[te])
    print('held out',np.linalg.norm(Z)/np.linalg.norm(Y),np.linalg.eigvalsh(gram),flush=True)
    return dict(terms=[(I,list(map(int,t)),list(map(str,c))) for (I,t),c in eta.items()],
          basis=[list(map(int,v)) for v in basis],kernel=[[str(a) for a in row] for row in N.tolist()],
          rank=obstruction.rank(),ratio=np.linalg.norm(Z)/np.linalg.norm(Y),gram=gram.tolist(),coeff=coeff.tolist())
if __name__=='__main__':
    Path(__file__).with_suffix('.json').write_text(json.dumps(run(),indent=2,default=lambda z:[z.real,z.imag])+'\n')
