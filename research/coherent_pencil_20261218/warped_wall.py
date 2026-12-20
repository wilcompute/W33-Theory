"""Exact backreacted continuation of the wall. Units set the inverse width to one."""
import numpy as np,json
from scipy.integrate import quad
from scipy.linalg import eigh_tridiagonal
from vacuum_landscape import geometry
import itertools

def run():
    _,_,_,C,chi=geometry()
    L=np.array([a@b for a,b in itertools.combinations(C,2)])
    pairs=[(a+1j*b)/np.sqrt(2) for a,b in itertools.combinations(np.eye(16),2)]
    a,b=[[z for z in pairs if np.allclose(chi@z,s*z) and np.isclose(np.linalg.norm((L@z)@z.conj())**2,2)] for s in (1,-1)]
    a=a[0];b=max(b,key=lambda w:np.linalg.norm((C@w)@a))
    out=[]
    for g in [.25,1,3,9]:
        err=[]
        for t in np.linspace(-1,1,81):
            z=((1-t)*a+(1+t)*b)/2
            v=(1-t*t)*(b-a)/2
            n=np.vdot(z,z).real;q=np.vdot(z,chi@z).real
            W=(n-1.5)*q-q**3/6
            gradW=q*z+(n-1.5-q*q/2)*(chi@z)
            m=L@z
            V=(n-1)**2+2*n*n-np.linalg.norm(m@z.conj())**2-2*g*W**2/3
            force=(6*n-2)*z-2*(m@z.conj()).conj()@m-4*g*W*gradW/3
            dy=-g*(t-t**3/3)/3
            ddy=-g*(1-t*t)**2/3
            f=2*np.linalg.norm((C@z)@z)**2
            err.extend([np.linalg.norm(gradW-v),np.linalg.norm(force-(-2*t+4*dy)*v),
                        abs(6*dy**2-g*(np.vdot(v,v).real-V)),abs(ddy+g*f/3)])
        assert max(err)<1e-10
        def A(x):return -g*(2*np.logaddexp(x,-x)-2*np.log(2)+.5*np.tanh(x)**2)/9
        norm=2*quad(lambda x:np.exp(2*A(x)),0,np.inf)[0]
        out.append(dict(g=g,residual=float(max(err)),tensor_norm=norm))
    def box(g,R,field):
        h=.025
        x=np.arange(-R+h/2,R,h)
        w=np.exp(-g*(4*np.log(np.cosh(x))+np.tanh(x)**2)/9)
        f={'tensor':w,'gauge':1/np.cosh(x)**4,'matched':np.exp(-np.tanh(x)**2)/np.cosh(x)**4}[field]
        p=w*f
        flux=2*p[:-1]*p[1:]/(p[:-1]+p[1:])/h**2
        d=(np.r_[flux,0]+np.r_[0,flux])/f
        e=-flux/np.sqrt(f[:-1]*f[1:])
        return float(eigh_tridiagonal(d,e,select='i',select_range=(1,1),eigvals_only=True)[0])
    boxes=[]
    for r in [4,6,8,10,12]:
        E=[box(1,r,j) for j in ['tensor','gauge']]
        boxes.append(dict(radius=r,tensor=E[0],gauge=E[1]))
    assert abs(box(9,2,'tensor')-box(9,2,'matched'))<1e-9
    return dict(continuation=out,boxes=boxes)
if __name__=='__main__':print(json.dumps(run(),indent=2))