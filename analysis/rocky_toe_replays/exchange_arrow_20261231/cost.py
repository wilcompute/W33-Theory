"""Serial work accounting control. One extra tick per attempted order comparison."""
from feedback import *
def work(n,b):
    g=study(b)
    p=g['C'].max()/12
    c=contrast(b)
    a=(1+c)/2;d=1-a
    M=np.eye(2*n-1)-np.diag([a]*(2*n-2),1)-np.diag([d]*(2*n-2),-1)
    # Absorption times, first and second moment, and joint time/sign moment.
    rhs=np.zeros(2*n-1);rhs[0]=-d;rhs[-1]=a
    t=np.linalg.solve(M,np.ones(2*n-1))
    s=np.linalg.solve(M,rhs)
    t2=np.linalg.solve(M,2*t-1)
    ts=np.linalg.solve(M,s)
    k=n-1
    assert np.isclose(s[k],b) and np.isclose(ts[k],t[k]*s[k])
    h=t[k]/p;v=(t2[k]-t[k]**2+t[k]*(1-p))/p**2
    # Native long fraction 1/4. Independent geometric failures before each vote.
    L=8+h;r=.25;m=6*(1-r)+r*L
    drift=r*b/m
    temporal=(r-2*r*L*b*drift+drift**2*(36*(1-r)+r*(L*L+v)))/m
    spatial=(8-5*r)/(3*m)
    return dict(vote_attempts=h,sd_attempts=np.sqrt(v),mean_ticks=m,signed_drift=drift,spatial=spatial,temporal=temporal)
def test():
    return {str(n):work(n,branches(n)[1]) for n in (32,36,48)}
if __name__=='__main__':print(test())
