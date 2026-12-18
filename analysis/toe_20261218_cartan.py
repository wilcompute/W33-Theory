"""Four mode cuts at a Schlaefli edge and the quartic frame action."""
from toe_20261218_schlafli_transport import H,Q,R,P,D,rank,p
import numpy as np,json,sympy as sp
from pathlib import Path
from itertools import combinations
def gram(x):
    z=x.reshape(len(x),-1)
    return z@z.T
def frac(x):return pow(x,-1,p)
def check():
    # Unit Frobenius kinetic normalization on the affine 20-plane.
    Z=D.reshape(-1,40,40)
    U=H[0]@Z+Z@H[0]-72*Z
    C=sp.Matrix(gram(U).tolist())/31104
    lam=sp.Symbol('x')
    assert C.charpoly(lam).as_expr().expand()==(lam**16*(lam-1728)**10*(lam-5184)**10).expand()
    assert rank((H-P).reshape(27,-1))==20
    # 3/2 times differential of the top spectral projector, lower-left block.
    M=7776*P//24-Q
    B=(2*M+3*R)@H@Q
    B=B.reshape(27,-1)
    gcd=int(np.gcd.reduce(np.abs(B).ravel()))
    assert np.max(abs(B//gcd))<1000000
    S=sp.Matrix(gram(B//gcd).tolist())*sp.Rational(gcd,7776**2*72)**2
    I=sp.eye(27)
    spec={sp.Rational(81,4):1,sp.Integer(9):4,sp.Rational(40,9):5,sp.Rational(25,9):4,sp.Integer(0):13}
    assert S.eigenvals()==spec
    rows=[]
    for l,n in spec.items():
        if n!=4:continue
        eig=sp.Matrix.hstack(*(S-l*I).nullspace())
        # Integral basis of tangent directions, arbitrary nonzero overall scale.
        V=eig.T*sp.Matrix((B//gcd).tolist())
        V=V*sp.ilcm(*[x.q for x in V])
        V=V/sp.igcd(*list(V))
        G=V*V.T
        mats=[sp.Matrix(40,40,list(v)) for v in V.tolist()]
        pairs=list(combinations(range(4),2))
        cur=[mats[i].T*mats[j]-mats[j].T*mats[i] for i,j in pairs]
        C=sp.Matrix([list(x) for x in cur])
        wedge=sp.Matrix([[G[i,k]*G[j,h]-G[i,h]*G[j,k] for k,h in pairs] for i,j in pairs])
        scale=(C*C.T)[0,0]/wedge[0,0]
        assert C*C.T==scale*wedge
        basis=np.array([[int(x%p) for x in a] for a in cur],dtype=np.int64).reshape(6,40,40)
        br=np.stack([a@b-b@a for a,b in combinations(basis,2)])
        lie=rank(np.vstack((basis,br)).reshape(-1,1600))
        kernel=5-rank(basis.reshape(-1,40))
        print(l,scale,lie,kernel,flush=True)
        assert lie==10 and kernel==0
        rows.append(dict(eigenvalue=str(l),wedge_factor=str(scale),lie=lie,common_kernel=kernel))
    return dict(hessian={'1728':10,'5184':10},spectrum={str(k):v for k,v in spec.items()},cuts=rows)
if __name__=='__main__':
    Path(__file__).with_suffix('.json').write_text(json.dumps(check(),indent=2)+'\n')
