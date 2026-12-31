"""Spherical Hamiltonian from shell composition. Independent nonstationary canonical data."""
import numpy as np,json
def fields(r):
    theta=.42*np.exp(-r**2/4)
    phase=.15*r*r
    p=.12*r*r*np.exp(-r**2/3)
    q=.65*r*r*np.sin(theta)**2
    return np.array([theta,phase,p,q])
def H(y,r,full=False):
    dr=r[1]-r[0]
    t,f,p,q=y
    V=np.sin(t)**2
    dt=np.gradient(t,dr,edge_order=2);df=np.gradient(f,dr,edge_order=2)
    A=((p*p+q*q/V)/r**2+r**2*(dt*dt+V*df*df))/2
    B=r*r*V/2
    # Implicit midpoint linear update for m'=A+B-2Am/r
    b=A*dr/r
    step=(1-b)/(1+b)
    prod=np.cumprod(step)
    mass=prod*np.cumsum(dr*(A+B)/((1+b)*prod))
    if not full:return mass
    N=1-2*(np.r_[0,mass[:-1]]+mass)/(2*r)
    sigma=prod[-1]/prod/(1+b)
    assert min(N)>.5
    C=sigma*N
    # transpose of the difference stencil
    def adj(v):
        z=np.zeros_like(r)
        z[:-2]-=v[1:-1]/2;z[2:]+=v[1:-1]/2
        z[:3]+=v[0]*np.array([-1.5,2,-.5])
        z[-3:]+=v[-1]*np.array([.5,-2,1.5])
        return z/dr
    F=C*(p*dt+q*df)
    stress=N*F
    yt=np.array([C*p/r**2,C*q/(r**2*V),
        -adj(C*r**2*dt)-np.sin(t)*np.cos(t)*(C*(r*r*df*df-q*q/(r*r*V**2))+sigma*r*r),
        -adj(C*r*r*V*df)])
    # Replace the linear update by actual ordered thin shells.
    m=0.
    for x,a,d in zip(r,A,B):
        W=np.sqrt(1-2*m/x)
        e=dr*(W*a+d/W)
        m+=W*e-e*e/(2*x)
    return mass,yt,stress,m
def run():
    out=[]
    for n in (256,512,1024,2048):
        dr=8/n;r=(np.arange(n)+.5)*dr
        y=fields(r)
        M,Y,F,m=H(y,r,True)
        h=1e-5
        rate=(H(y+h*Y,r)-H(y-h*Y,r))/(2*h)
        mask=(r>.2)&(r<5)
        err=max(abs((rate[1:]+rate[:-1])/2-F[1:])[mask[1:]])
        assert abs(rate[-1])<1e-7 and abs(sum(Y[-1])*dr)<1e-10
        out.append(dict(n=n,mass=M[-1],shell_mass=m,flux_error=err,energy_rate=rate[-1]))
    assert out[-1]['flux_error']<out[0]['flux_error']/45
    return out
if __name__=='__main__':print(json.dumps(run(),indent=2))
