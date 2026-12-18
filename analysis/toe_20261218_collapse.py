"""Small-data spherical Einstein-scalar evolution in areal radius with central time."""
from scipy.integrate import cumulative_trapezoid
import numpy as np,json
from pathlib import Path
def run(n,amplitude=.05):
    r=np.linspace(0,10,n+1)
    h=10/n
    dt=.2*h
    def radial(phi):
        f=np.gradient(phi,h);f[0]=0
        return f
    def constraint(y):
        phi,p=y; f=radial(phi)
        density=f*f+p*p
        k=4*np.pi*r*density
        u=cumulative_trapezoid(k,r,initial=0.)
        m=cumulative_trapezoid(.5*r*k*np.exp(u),r,initial=0.)*np.exp(-u)
        A=np.ones_like(r)
        A[1:]-=2*m[1:]/r[1:]
        assert min(A)>.5
        return m,A,A*np.exp(u)
    def rhs(y):
        phi,p=y; f=radial(phi)
        m,A,c=constraint(y)
        df=c*p
        flux=((r[1:]+r[:-1])/2)**2*(c[1:]+c[:-1])/2*np.diff(phi)/h
        dp=np.zeros_like(phi)
        dp[1:-1]=np.diff(flux)/(h*(r[1:-1]**2+h*h/12))
        dp[0]=flux[0]/(h**3/24)
        # Outer point held fixed outside the pulse's causal domain.
        df[-1]=dp[-1]=0
        return np.stack([df,dp])
    y=np.stack([amplitude*np.exp(-r*r),np.zeros_like(r)])
    ini=constraint(y)[0][-1]
    peak=0;mom=0
    for _ in range(int(round(3/dt))):
        a=rhs(y);b=rhs(y+dt*a/2);d=rhs(y+dt*b/2);e=rhs(y+dt*d)
        m,A,c=constraint(y)
        new=y+dt*(a+2*b+2*d+e)/6
        m1=constraint(new)[0]
        phi,p=(new+y)/2; f=radial(phi)
        _,am,cm=constraint((new+y)/2)
        mom=max(mom,float(np.max(abs((m1-m)/dt-4*np.pi*r*r*am*cm*f*p))))
        peak=max(peak,1-A.min())
        y=new
    m,A,c=constraint(y)
    return dict(n=n,initial=ini,final=m[-1],drift=abs(m[-1]/ini-1),peak_compactness=peak,momentum_residual=mom,Pi0=y[1,0])
rows=[run(n) for n in [200,400,800,1600]]
print(rows)
assert all(t['momentum_residual']<s['momentum_residual']/3 for s,t in zip(rows,rows[1:]))
Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=1)+'\n')
