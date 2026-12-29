"""Finite obstruction to squared overlap on the Albert cone, plus an integral realization check."""
from fractions import Fraction as F
import numpy as np,json

def test(d):
    r=F(2,5)
    q=r**4
    # Squared Hilbert-Schmidt norm of average outer projector minus
    # (1-r^2) times the central projector, if these pure states existed.
    mean=(1-r*r)**2*((1+q)/(1-q)**2/d+(1-F(1,d))/(1+q))
    witness=mean-(1-r*r)**2
    Z=np.vstack([np.zeros(d),.4*np.eye(d),-.4*np.eye(d)])
    S=Z@Z.T
    R=np.diag(S)
    K=np.outer(1-R,1-R)/(1-2*S+np.outer(R,R))
    w=np.array([-float(1-r*r)]+[1/(2*d)]*(2*d))
    assert abs(w@K@w-float(witness))<1e-13
    return dict(d=d,witness=str(witness),lowest=np.linalg.eigvalsh(K)[0],power8=np.linalg.eigvalsh(K**8)[0])
def left(w):
    # Oriented Fano multiplication, columns are w times basis elements.
    A=w[0]*np.eye(8)
    A[1:,0]=w[1:]
    A[0,1:]=-w[1:]
    for i,j,k in [(1,2,3),(1,4,5),(1,7,6),(2,4,6),(2,5,7),(3,4,7),(3,6,5)]:
        for a,b,c in [(i,j,k),(j,k,i),(k,i,j)]:
            A[c,b]+=w[a];A[b,c]-=w[a]
    return A
def check():
    rng=np.random.default_rng(39)
    err=0
    for _ in range(100):
        a,b,c=rng.uniform(3,5,3)
        x,y,z=rng.normal(size=(3,8))*.28
        W=left(z)
        B=np.block([[b*np.eye(8),W],[W.T,c*np.eye(8)]])
        U=np.r_[x,y]
        delta=b*c-z@z
        N=a*delta-c*(x@x)-b*(y@y)+2*x@W@y
        assert delta>0 and N>0 and np.allclose(W.T@W,(z@z)*np.eye(8))
        val=np.linalg.det(B)**(-.5)*(a-U@np.linalg.solve(B,U))**(-4)
        err=max(err,abs(val*N**4-1))
    assert err<1e-12
    return err
if __name__=='__main__':
    rows=[test(d) for d in (2,3,5,9)]
    assert rows[-1]['lowest']<0
    print(json.dumps(dict(rows=rows,integral_relative_error=check()),indent=2))
