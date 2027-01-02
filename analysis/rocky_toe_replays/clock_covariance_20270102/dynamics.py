"""Continuum ordering and a finite difference falsifier."""
from pathlib import Path
import numpy as np, sympy as s,json
p=Path(__file__).parent
A,B,C,D,L=s.symbols('A B C D L',positive=True)
# Pair variation: (pi_ij-lambda pi delta_ij)(Hessian_ij - delta_ij Laplacian)
q=s.symbols('q:6')
P=s.Matrix([[q[0],q[3],q[4]],[q[3],q[1],q[5]],[q[4],q[5],q[2]]])
X=P-L*s.eye(3)*s.trace(P)
R=X-s.eye(3)*s.trace(X)
assert (R-P-(2*L-1)*s.eye(3)*s.trace(P)).applyfunc(s.expand)==s.zeros(3)
sol=s.solve([A*B*(2*L-1),A*B-C*D],[L,A],dict=True)[0]
# Transverse trace-free branch hdot=2 A pi, pidot= B/2 Lap h.
assert s.expand(sol[A]*B-C*D)==0
# The cubic grid's forward gradient staggered wave branch has two tensor components.
def evolve(n,dt):
    k=2*np.pi*np.array([1,2,1])/n
    w=2*np.sin(k/2);freq=np.linalg.norm(w)
    R=np.linalg.qr(np.stack([w,[1.,0.,0.],[0.,1.,0.]],axis=1))[0]
    a,b=R[:,1],R[:,2]
    h=np.outer(a,a)-np.outer(b,b)
    v=freq*(np.outer(a,b)+np.outer(b,a))
    init=v.copy()
    err=0
    for _ in range(500):
        v-=dt*freq**2*h/2
        h+=dt*v
        v-=dt*freq**2*h/2
        err=max(err,abs(np.trace(h)),np.linalg.norm(h@w))
    assert err<1.e-11
    return [float(freq/np.linalg.norm(k)),float(err)]
def anomaly(n):
    x=2*np.pi*np.arange(n)/n
    grad=lambda v:(np.roll(v,-1)-np.roll(v,1))*n/(4*np.pi)
    a=np.cos(2*x);b=np.sin(3*x);pi=np.sin(5*x)
    # continuum integration-by-parts reduction of the one-axis gravity bracket
    c=np.mean(pi*(a*grad(grad(b))-b*grad(grad(a))))
    ref=-np.mean(grad(pi)*(a*grad(b)-b*grad(a)))
    return float(abs(c-ref))
ns=[24,48,96,192,384]
out=dict(closure=str(sol),wave=[evolve(n,.1) for n in ns],error=[anomaly(n) for n in ns])
assert 0<out['error'][-1]<out['error'][0]/100
print(out)
(p/'dynamics.json').write_text(json.dumps(out,indent=1)+'\n')
