"""Weak-basis quark certificate and inverse construction for the proposed extra lepton term."""
import json,numpy as np
from pathlib import Path
from scipy.optimize import root
from scipy.spatial.transform import Rotation
from numpy.polynomial import Polynomial as Poly
I=np.eye(3)
def cross(a):
    x,y,z=a
    return np.array([[0,z,-y],[-z,0,x],[y,-x,0]])
def trace(A):return np.trace(A).real
def invariant(X,Y):
    x,y=[a-trace(a)*I/3 for a in (X,Y)]
    x/=np.linalg.norm(x)
    y-=trace(x@y)*x
    y/=np.linalg.norm(y)
    Z=x@x+y@y
    r,s=trace(x@Z),trace(y@Z)
    B=s*x-r*y
    if np.linalg.norm(B)<1e-12:return 0.
    B/=np.linalg.norm(B)
    return float(np.linalg.det(B).real)
def angles(V):
    A=abs(V)**2
    return np.array([A[0,1]/(1-A[0,2]),A[0,2],A[1,2]/(1-A[0,2])])
def delta(V):
    a,b,c=angles(V)
    J=(V[0,0]*V[1,1]*V[0,1].conjugate()*V[1,0].conjugate()).imag
    return np.degrees(np.arctan2(J/(1-b),(abs(V[1,0])**2-a*(1-c)-(1-a)*b*c)/2))%360
def shifts(d,inv):
    x,y,z=[Poly([t,1]) for t in d]
    r=7.49e-5/2.513e-3
    p=(x*x-y*y)*z*z-r*(x*x-z*z)*y*y if inv else y*y-x*x-r*(z*z-x*x)
    for b in p.trim(1e-12).roots():
        if abs(b.imag)>1e-9:continue
        q=(d+b.real)**(-1 if inv else 1)
        if np.all(np.diff(abs(q))>0):
            yield b.real,q*np.sqrt(2513/(q[2]**2-q[0]**2))
def solve(A,U,starts):
    target=np.array([.3039,.0224,.48])
    def rot(t):return Rotation.from_rotvec(t).as_matrix()
    def f(t):return angles(U.conj().T@rot(t))-target
    found=[];out=[]
    for t in starts:
        z=root(f,t,tol=1e-11)
        if np.max(abs(f(z.x)))>1e-9:continue
        O=rot(z.x)
        if any(np.linalg.norm(abs(O.T@v)-I)<1e-6 for v in found):continue
        found.append(O)
        F=(O.T@A@O)[:,[0,0,1],[1,2,2]].T
        _,s,v=np.linalg.svd(F)
        coeff=v[-1]
        M=np.einsum('a,aij->ij',coeff,A)
        d=np.diag(O.T@M@O)
        V=U.conj().T@O
        for inv in (0,1):
            for b,m in shifts(d,inv):
                T=M+b*I
                if inv:T=np.linalg.inv(T)
                w,B=np.linalg.eigh(T);ix=np.argsort(abs(w));w=w[ix];B=B[:,ix]
                check=U.conj().T@B
                assert np.max(abs(angles(check)-target))<2e-6
                assert abs((w[1]**2-w[0]**2)/(w[2]**2-w[0]**2)-74.9/2513)<2e-6
                out.append(dict(inverse=inv,delta=delta(V),mass=abs(m).sum(),mbb=abs((V[0]**2)@m),
                     signed_masses=m.tolist(),coeff=[float(b),*coeff.tolist()],conditioning=float(s[0]/s[-1]),
                     cancellation=float((abs(b)*np.sqrt(3)+sum(abs(t)*np.linalg.norm(L) for t,L in zip(coeff,A)))/np.linalg.norm(M+b*I))))
    return len(found),out
def main(folder):
    get=lambda f:json.load(open(folder/f'toe_pass13006_{f}.json'))
    x=np.array(get('seesaw_zero')['full'][0][1])**3
    D=np.array([x[0],x[1],1.]);a=x[2:5]
    X=np.diag(D)+1j*cross(a);Y=np.diag(D+x[5])+1j*x[6]*cross(a)
    err=invariant(X,Y)
    assert abs(err)<1e-9
    rng=np.random.default_rng(813)
    checks=[]
    for _ in range(80):
        U=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]
        assert abs(invariant(U@X@U.conj().T,U@Y@U.conj().T))<1e-9
        checks.append(abs(invariant(X,U@Y@U.conj().T)))
    S=np.diag(D/max(abs(D)));a=a/np.linalg.norm(a);P=np.outer(a,a)
    A=np.stack([S,P,S@S,S@P+P@S])
    rows=[]
    for i,(_,ie,mu,k,*rest) in enumerate(get('shared_lepton')):
        w,U=np.linalg.eigh(S+mu*I+1j*k*cross(a))
        U=U[:,np.argsort(abs(w)**(-1 if ie else 1))]
        n,r=solve(A,U,Rotation.random(100,random_state=rng).as_rotvec())
        rows.append(dict(index=i,charged_inverse=ie,rotations=n,solutions=r))
    return dict(invariant=err,random_median=float(np.median(checks)),rows=rows)
if __name__=='__main__':print(json.dumps(main(Path(__file__).resolve().parents[2]/'data'),indent=2))
