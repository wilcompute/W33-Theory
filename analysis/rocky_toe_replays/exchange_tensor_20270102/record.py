import sys,json
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path[:0]=[str(root.parent/n) for n in ('record_sector_20270101','exchange_hierarchy_20270101','return_gravity_20270101','clock_covariance_20270102')]
from sectors import X,step
from vacuum import coins
import numpy as np
import itertools as it
import sympy as s
# Tetrahedral ports with a signed branch label.
Y=np.array([[a,*x] for a in (-1,1) for x in X],float)
assert np.array_equal(Y.T@Y,8*np.eye(4))
def encode(h):
    return (1+Y@h@Y.T)/64
def decode(P):return Y.T@P@Y
def lift(P):
    # A hidden intermediate port avoids repeating adjacent letters.
    L=np.zeros((8,4,8))
    for a,b in it.product(range(8),repeat=2):
        j=[v for v in range(4) if v not in (a%4,b%4)]
        L[a,j,b]=P[a,b]/len(j)
    assert np.allclose(L.sum(1),P)
    return L
def run():
    rng=np.random.default_rng(4107)
    h=rng.normal(size=(4,4))*.013;h+=h.T
    P=encode(h)
    assert P.min()>0 and np.allclose(P.sum(1),1/8)
    assert np.allclose(decode(lift(P).sum(1)),h)
    # Original hollow symmetric joint frequencies, marginals fixed
    D=s.Matrix([[int(i in pair) for pair in it.combinations(range(4),2)] for i in range(4)])
    assert D.rank()==4
    # Endpoint retiming changes local frequencies but not the two-derivative defect.
    q=np.array([1,2,-3,1]);xi=np.array([1,0,0,0])*.02
    g=np.outer(q,xi)+np.outer(xi,q)
    def curvature(h):
        return np.array([q[a]*q[c]*h[b,d]+q[b]*q[d]*h[a,c]-q[a]*q[d]*h[b,c]-q[b]*q[c]*h[a,d] for a,b,c,d in it.product(range(4),repeat=4)])
    assert encode(h+g).min()>0 and np.allclose(curvature(h+g),curvature(h))
    tv=float(abs(encode(h+g)-P).sum()/2)
    # Ordering two different actual exchanges is observable
    K=np.array([.31,-.17,.11])
    U,V=[step(4,*coins(t,0),K) for t in [.3,.5]]
    scan=abs(abs(U@V)**2-abs(V@U)**2).sum(0)/2
    assert tv>0 and scan.max()>.01
    # Unforced tensor solutions in two transverse polarizations, on encoded records
    samples=[]
    for size in [12,24,48,96]:
        k=2*np.pi*np.array([1,2,3])/size
        d=2*np.sin(k/2)
        c2=1/3
        omega=2*np.arcsin(np.linalg.norm(d)*np.sqrt(c2)/2)
        _,e,f=np.linalg.qr(np.stack((d,[1,0,0],[0,1,0]),axis=1))[0].T
        def mode(t):
            H=np.zeros((4,4))
            H[1:,1:]=.05*((np.outer(e,e)-np.outer(f,f))*np.cos(omega*t)+(np.outer(e,f)+np.outer(f,e))*np.sin(omega*t))
            return H
        old,now=mode(-1),mode(0)
        err=0
        for t in range(1,101):
            new=(2-c2*(d@d))*now-old
            assert encode(new).min()>0
            old,now=now,decode(encode(new))
            err=max(err,float(np.linalg.norm(now-mode(t))))
        assert err<1.e-10
        samples.append([size,float(omega/np.linalg.norm(k)),err])
    # Four-momentum exchanged on links. Current conservation under arbitrary clock shifts.
    Inc=s.Matrix([[1,-1,0,0],[0,1,-1,0],[0,0,1,-1]])
    assert Inc.nullspace()==[s.ones(4,1)]
    return dict(local_tv=tv,order_tv=float(scan.max()),waves=samples)
if __name__=='__main__':
    out=run();print(out)
    (root/'record.json').write_text(json.dumps(out,indent=1)+'\n')
