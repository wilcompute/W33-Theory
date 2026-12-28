"""A rank-three, 27-amplitude local frame for a unit Schwarzschild radius."""
import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm
import json

L=4.
omega=3.
a,b=.6,.15
c=2/3
X=1j*np.array([[0,1,0],[1,0,0],[0,0,0]])
Y=np.array([[0.,1,0],[-1,0,0],[0,0,0]])
I=np.eye(3)
def bracket(x,y):
    return x@y-y@x

def params(r):
    A=1+1/r
    B=omega**2+c*a*a
    f=2*A/L**2/(B+np.sqrt(B**2-4*c*a*a*A/L**2))
    fp=-1/(r*r*L**2*(B-2*c*a*a*f))
    g=1-f-r*r/(3*L**2)
    gp=-fp-2*r/(3*L**2)
    rest=(1/A-1/3)/L**2-fp**2/(4*f)-gp**2/(4*g)-c*b*b*g*(1-g)
    assert f>0 and g>0 and rest>0
    return f,g,fp,gp,rest

def phase(r):
    f,g,fp,gp,rest=params(r)
    return np.sqrt(rest/g)

def frame(t,r,theta,phi):
    f,g,*_=params(r)
    T=t+quad(lambda x:np.sqrt(x)/(1+x),1,r)[0]
    z=quad(phase,1,r)[0]
    n=np.array([np.sin(theta)*np.cos(phi),np.sin(theta)*np.sin(phi),np.cos(theta)])
    Q=np.sqrt(1.5)*(np.outer(n,n)-I/3)
    V=np.array([(Q[0,0]-Q[1,1])/np.sqrt(2),np.sqrt(1.5)*Q[2,2],
                np.sqrt(2)*Q[0,1],np.sqrt(2)*Q[0,2],np.sqrt(2)*Q[1,2]])
    clock=expm(a*T*X)*np.sqrt(f)
    radial=expm(b*r*Y)*np.sqrt(g)
    return np.vstack([clock*np.cos(omega*T),clock*np.sin(omega*T),
                      radial*np.cos(z),radial*np.sin(z)]+[v*r/(np.sqrt(3)*L)*I for v in V])

def test(r):
    x=np.array([.3,r,1.1,.7])
    S=frame(*x)
    assert np.max(abs(S.conj().T@S-I))<1e-13
    J=np.array([(frame(*(x+d))-frame(*(x-d)))/2e-5 for d in np.eye(4)*1e-5])
    Q=np.einsum('aji,bjk->abik',J.conj(),(np.eye(27)-S@S.conj().T)@J)
    g=L**2*np.trace(Q,axis1=2,axis2=3).real/3
    g[0,0]-=2
    target=np.diag([1/r-1,1.,r*r,r*r*np.sin(x[2])**2])
    target[0,1]=target[1,0]=1/np.sqrt(r)
    f,h,fp,hp,rest=params(r)
    F=a*fp*X+a*b*h*f*bracket(Y,X)
    assert np.linalg.norm(F-(Q[1,0]-Q[0,1]))<1e-9
    comm=np.linalg.norm(bracket(F,bracket(a*f*X,F)))
    err=np.max(abs(g-target))
    assert err<1e-7 and comm>1e-14
    return dict(r=r,metric_error=float(err),noncommuting=float(comm),
                outgoing=1-1/np.sqrt(r),kretschmann=12/r**6)

if __name__=='__main__':
    print(json.dumps([test(r) for r in [.9,.99,1.,1.01,1.1,2.]],indent=2))
