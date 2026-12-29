"""Finite quench. Infer binding from probe records with a certified bandwidth and tail error."""
import numpy as np,json
from response import ring

def readout(A,v,dt=.03,N=131071):
    e,U=np.linalg.eigh(A)
    p=abs(v@U)**2
    p=p/p.sum()
    W=e[-1]-e[0]
    assert p[0]>.5
    q=(1-p[0])/p[0]
    m=int(np.pi/(dt*W))
    acc=0.
    for start in range(1,N+1,4096):
        n=np.arange(start,min(start+4096,N+1),2)
        # Energy offset disappears from the visibility.
        visibility=abs(np.exp(-1j*np.outer(dt*n,e))@p)
        acc+=np.sum(-np.log(visibility)/n**2)
    estimated=4*acc/(np.pi*dt)
    actual=v@A@v-e[0]
    alias=W*q**(m+1)/(1-q)
    tail=4*(-np.log(2*p[0]-1))/(np.pi*dt*N)
    assert abs(estimated-actual)<=alias+tail+1.e-10
    return dict(p0=p[0],record=estimated,direct=actual,alias_bound=alias,tail_bound=tail)

def test():
    H,Z=ring()
    v=np.linalg.eigh(H)[1][:,0]
    g=.46
    single=readout(H-g*Z[0],v)
    rows=[]
    for r in (1,2,3):
        pair=readout(H-g*(Z[0]+Z[r]),v)
        values={k:pair[k]-2*single[k] for k in ('direct','record')}
        bound=sum(pair[k]+2*single[k] for k in ('alias_bound','tail_bound'))
        assert values['record']>bound
        rows.append(dict(distance=r,binding=values,bound=bound,pair=pair))
    # December 9 logical qutrit example. All laws have identical weak record curve.
    nonlinear=[]
    for E in (1,2,4,8):
        f=.25
        B=np.array([[0.,f,0.],[f,1.,f],[0.,f,E]])
        nonlinear.append(dict(E=E,**readout(B,np.eye(3)[0])))
    # All-time ambiguity outside the majority-ground class
    t=np.linspace(0,25,300)
    vis=lambda p:abs(p+(1-p)*np.exp(-1j*t))
    assert np.allclose(vis(.8),vis(.2))
    return dict(g=g,dt=.03,N=131071,single=single,pairs=rows,qutrit=nonlinear)
if __name__=='__main__':print(json.dumps(test(),indent=2))
