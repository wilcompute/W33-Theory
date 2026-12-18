"""Nine-mode optical mesh simulation, one axis of the separable 9^3 probe."""
import numpy as np,json
from pathlib import Path
N=9
k=2*np.pi*np.arange(N)/N
F=np.exp(-1j*np.outer(k,np.arange(N)))/3
def compile_mesh(M):
    R=M.copy()
    gates=[]
    for j in range(N):
        for b in range(N-1,j,-1):
            a=b-1
            x,y=R[[a,b],j]
            r=np.hypot(abs(x),abs(y))
            if r<1e-13:continue
            G=np.array([[x.conjugate(),y.conjugate()],[-y,x]])/r
            R[[a,b]]=G@R[[a,b]]
            gates.append((a,b,G.conj().T))
    assert np.allclose(R,np.diag(np.diag(R)))
    return np.angle(R.diagonal()),gates[::-1]
rng=np.random.default_rng(891)
def mesh(p,gates,sigma=0):
    R=np.diag(np.exp(1j*(p+sigma*rng.normal(size=N))))
    for a,b,G in gates:
        R[[a,b]]=np.exp(1j*sigma*rng.normal(size=(2,1)))*(G@R[[a,b]])
    return R
p,gates=compile_mesh(F)
assert np.allclose(mesh(p,gates),F)
rows=[]
# Balanced interferometer compares q=3 to q=0. Use integration time 167 cycles of the unperturbed gap.
t=167*2*np.pi/3
for eps in (0,.001):
    phases=-t*(2-2*np.cos(3*k)+eps*(2-2*np.cos(k)))
    v=F.conj().T[:,[0,3]].sum(axis=1)/np.sqrt(2)
    w=F.conj().T@np.array([1,0,0,-1,0,0,0,0,0])/np.sqrt(2)
    for sigma in (0,.001,.01,.03):
        prob=[]
        for _ in range(500 if sigma else 1):
            U=mesh(p,gates,sigma).conj().T@np.diag(np.exp(1j*(phases+sigma*rng.normal(size=N))))@mesh(p,gates,sigma)
            assert np.allclose(U.conj().T@U,np.eye(N))
            prob.append(abs(w.conj()@U@v)**2)
        if not sigma:assert abs(prob[0]-np.sin(3*eps*t/2)**2)<1e-10
        rows.append(dict(leak=eps,sigma=sigma,mean=np.mean(prob),q=np.quantile(prob,[.025,.975]).tolist()))
print(len(gates),rows)
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(time=t,diagonal=p.tolist(),gates=[[a,b,G.real.tolist(),G.imag.tolist()] for a,b,G in gates],results=rows),indent=2)+'\n')
