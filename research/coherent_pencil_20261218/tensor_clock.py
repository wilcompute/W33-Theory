"""Free propagation, a local TT-preserving nonlinear test, and explicit failure checks."""
import numpy as np
from itertools import permutations, product
from scipy.linalg import null_space
import json

def symbol(k):
    return (45*np.sin(k)-9*np.sin(2*k)+np.sin(3*k))/30

def cross(p):
    a,b,c=p
    return np.array([[0,-c,b],[c,0,-a],[-b,a,0]])

def double(p,H):
    A=cross(p)
    return A@H@A.T

def cotton(p,H):
    A=cross(p)
    D=double(p,H)
    return .5j*(A@D-D@A)

def tt(p,H):
    P=np.eye(3)-np.outer(p,p)/(p@p)
    return P@H@P-.5*np.trace(P@H)*P

def source(op,p,q,r,X,Y):
    S=op(p,X)@op(q,Y)
    return op(r,(S+S.T)/2)

def trial():
    K=np.array([[.4,0,0],[0,.4,0],[-.4,-.4,0]])
    p,q,r=symbol(K)
    rng=np.random.default_rng(142)
    def sym():
        a=rng.normal(size=(3,3))
        return (a+a.T)/2
    X,Y=tt(p,sym()),tt(q,sym())
    out={}
    for op in [double,cotton]:
        F=source(op,p,q,r,X,Y)
        out[op.__name__]=[np.linalg.norm(F),np.linalg.norm(r@F),abs(np.trace(F))]
    assert out['double'][2]>1e-8 and out['cotton'][0]>1e-9 and max(out['cotton'][1:])<1e-14
    errs=[]
    for _ in range(150):
        p=symbol(rng.uniform(-np.pi,np.pi,3))
        v=rng.normal(size=3)
        shift=np.outer(p,v)+np.outer(v,p)+np.eye(3)
        errs.append(np.linalg.norm(cotton(p,shift)))
        A=cross(p/np.linalg.norm(p))
        E=np.linalg.eigh(tt(p,sym()))[1][:,[0,2]]
        a,b=E.T
        U=np.stack([np.outer(a,a)-np.outer(b,b),np.outer(a,b)+np.outer(b,a)])/np.sqrt(2)
        J=np.einsum('aij,bij->ab',U,1j*(A@U-U@A))
        assert np.allclose(np.linalg.eigvalsh(J),[-2,2])
        assert np.allclose(np.einsum('aij,bij->ab',U,cotton(p,U))@np.einsum('aij,bij->ab',U,cotton(p,U)),(p@p)**3*np.eye(2))
    out['gauge_error']=max(errs)
    return out

def rotations():
    rows=[]
    for t in permutations(range(3)):
        for signs in product([-1,1],repeat=3):
            R=np.eye(3)[list(t)]*np.array(signs)[:,None]
            if np.linalg.det(R)<0:continue
            axes=2*sum(R[i,i]==1 for i in range(3))-1
            char=(np.trace(R)**2+np.trace(R@R))/2-1
            parity=round(np.linalg.det(abs(R)))
            assert parity*axes==char
            rows.append([int(axes),int(char),parity])
    return dict(proper=len(rows),untwisted_mismatches=sum(a!=b for a,b,s in rows))

def clock():
    I=np.eye(2);X=np.array([[0,1],[1,0]]);Z=np.diag([1,-1]);Y=1j*X@Z
    P=np.array([X,Y,Z])
    D=np.kron(Z,I)
    def H(k):
        return np.kron(Z,np.einsum('i,ijk->jk',symbol(k),P))+np.kron(X,I)*sum(1-np.cos(k))**2/8
    def U(h):
        return np.linalg.solve(np.eye(4)+.5j*h,np.eye(4)-.5j*h)
    rng=np.random.default_rng(41)
    dirs=rng.normal(size=(4096,3));dirs/=np.linalg.norm(dirs,axis=1)[:,None]
    dirs=np.vstack([dirs,np.eye(3),np.ones(3)/np.sqrt(3)])
    speeds=[]
    for t in [.4,.1,.01]:
        k=dirs*t
        p=symbol(k)
        m=np.sum(1-np.cos(k),axis=1)**2/8
        w=2*np.arctan(np.sqrt((p*p).sum(axis=1)+m*m)/2)/t
        h=H(k[0]);u=U(h)
        assert np.allclose(u.conj().T@u,np.eye(4)) and np.allclose(abs(np.angle(np.linalg.eigvals(u))),w[0]*t)
        speeds.append([t,w.min(),w.max(),np.ptp(w),np.linalg.norm(h@D-D@h,2)])
    corners=[np.array(c)*np.pi for c in product(range(2),repeat=3)]
    return dict(speeds=speeds,weyl_zeros=sum(int(np.linalg.norm(symbol(k))<1e-10) for k in corners),
                dirac_zeros=sum(int(np.linalg.norm(H(k))<1e-10) for k in corners))
if __name__=='__main__':print(json.dumps(dict(rotations=rotations(),clock=clock(),interaction=trial()),indent=2))
