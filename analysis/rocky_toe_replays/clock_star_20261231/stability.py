"""Real amplitude linearization on the normalized Gauss manifold, reflecting ends."""
import numpy as np,json
from selfwall import profile,field,tick
from scipy.linalg import null_space

def test(g,N):
    z=profile(np.arange(-N,N+1),g,0).real
    z/=np.linalg.norm(z)
    m=field(z)
    s=g*m;c=np.sqrt(1-s*s)
    y,b=tick(z,m,g)
    Q=null_space(z.reshape(1,-1))
    def derivative(v):
        v=v.reshape(z.shape)
        w=tick(v,m,g)[0]
        da=4*g*np.cumsum((v*z).sum(1))[:-1]/c
        w[1:,0]-=y[:-1,1]*da
        w[:-1,1]+=y[1:,0]*da
        return w.ravel()
    J=Q.T@np.column_stack([derivative(v) for v in Q.T])
    ev=np.linalg.eigvals(J)
    if N==80:assert abs(np.linalg.slogdet(J)[1]+2*np.arctanh(g))<1e-9
    v=Q[:,3].reshape(z.shape)
    step=1e-6
    f=lambda u:tick(u,field(u),g)[0]
    assert np.linalg.norm(derivative(v)-(f(z+step*v)-f(z-step*v)).ravel()/(2*step))<1e-7
    return dict(N=N,g=g,stationary_error=float(np.linalg.norm(y-z)),radius=float(max(abs(ev))),
                unstable=int(sum(abs(ev)>1+1e-7)),volume_log=float(np.linalg.slogdet(J)[1]))
if __name__=='__main__':print(json.dumps([test(g,N) for N in (24,48,80) for g in (.2,.5,.8)],indent=2))
