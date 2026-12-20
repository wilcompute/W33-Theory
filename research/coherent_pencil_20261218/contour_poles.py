"""Outgoing-wave poles on a bent contour. All masses in wall units."""
import numpy as np,json
from scipy.integrate import solve_ivp
from scipy.optimize import root
from scipy.special import hankel1e

def shoot(m,g,spin,angle=.75,cut=22,rtol=1e-9):
    k=2*g/9
    def geom(y):
        t=np.tanh(y)
        A=-g*(2*(y+np.log(1+np.exp(-2*y))-np.log(2))+t*t/2)/9
        a=-g*(t-t**3/3)/3
        b=-g*(1-t*t)**2/3
        if spin==0:U=2*(1+t*t)+g*(13*t**4-18*t*t+21)/18+g*g*(t*(3-t*t))**2/108
        else:
            c,d=(1.5*a,1.5*b) if spin==2 else (.5*a-2*t,.5*b-2*(1-t*t))
            U=d+c*c+a*c
        return A,a,U
    # Tail contour y = s+i angle/k, joined to real axis away from cosh zeros.
    end=max(1.6,(np.log(cut*k/abs(m))+g*(2*np.log(2)-.5)/9)/k)
    top=end+1j*angle/k
    A=geom(top)[0]
    nu={2:2,1:1+2/k,0:1+2/k}[spin]
    x=m*np.exp(-A)/k
    u=np.array([1,k*(.5-nu+x*hankel1e(nu-1,x)/hankel1e(nu,x))],complex)
    corners=[top,1.1+.25j*angle/k,0]
    for a,b in zip(corners,corners[1:]):
        def eq(t,u):
            A,d,U=geom(a+t*(b-a))
            return (b-a)*np.array([u[1],(U-m*m*np.exp(-2*A))*u[0]-d*u[1]])
        sol=solve_ivp(eq,[0,1],u,rtol=rtol,atol=rtol*1e-2,method='DOP853')
        assert sol.success
        u=sol.y[:,-1];u/=np.linalg.norm(u)
    return u
def pole(guess,g,spin,parity,angle=.75,cut=22):
    def fun(p):
        a,b=shoot(complex(*p),g,spin,angle,cut)
        z=a/b if parity=='odd' else b/a
        return [z.real,z.imag]
    r=root(fun,guess,tol=1e-9)
    return [*r.x,np.linalg.norm(r.fun)]

def run():
    rows=[]
    for g,s,p,m in [(.5,1,'odd',[1.65,-.03]),(1,1,'odd',[1.61,-.08]),(2,1,'odd',[1.65,-.16]),
                    (.5,0,'even',[1.72,-.04]),(1,0,'even',[1.72,-.08]),
                    (9,2,'odd',[2,-1]),(9,0,'even',[3,-1.2]),(9,1,'odd',[1.5,-.55])]:
        a=np.array(pole(m,g,s,p,1.1,25))
        b=np.array(pole(a[:2],g,s,p,1.25,34))
        assert np.linalg.norm(a-b)<1e-6 and max(a[2],b[2])<1e-7
        assert b[0]>0>b[1] and -np.angle(complex(*b[:2]))<1.1
        rows.append(dict(g=g,spin=s,parity=p,mass=b[0],width=-2*b[1],residual=b[2],drift=float(np.linalg.norm(a[:2]-b[:2]))))
    return rows
if __name__=='__main__':print(json.dumps(run(),indent=2))