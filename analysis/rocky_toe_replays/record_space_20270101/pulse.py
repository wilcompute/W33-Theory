"""Exact four-channel wave evolution on an internal counter. No continuum solver."""
import numpy as np,json
from pathlib import Path
from cone import coin,X
def run(L,amp,mirror=False):
    j=np.arange(L)
    k0=2*np.pi*round(L**.5*.7)/L
    p=(1+amp*np.cos(2*np.pi*j/L))/3
    if mirror:p[L//2]=0
    c=np.stack([coin([a,(1-a)/2,(1-a)/2]) for a in p])
    j0=L//4
    s=X[:,0]
    u=np.diag(np.exp(-1j*k0*s))@c[j0]
    y,v=np.linalg.eig(u)
    current=s@(abs(v)**2)
    v=v[:,np.argmax(current-2*(y.real<0))]
    psi=np.exp(-((j-j0)/(L**.55))**2+1j*j*k0)[:,None]*v
    psi/=np.linalg.norm(psi)
    if mirror:t=L
    else:t=round(sum(1/np.sqrt(p[j0:3*j0])))
    mx=0.
    for _ in range(t):
        h=np.einsum('ijk,ik->ij',c,psi)
        psi[1:,:2]=h[:-1,:2]
        psi[0,:2]=h[-1,:2]
        psi[:-1,2:]=h[1:,2:]
        psi[-1,2:]=h[0,2:]
        if mirror:mx=max(mx,float(np.sum(abs(psi[L//2+1:7*L//8])**2)))
    prob=(abs(psi)**2).sum(1)
    assert np.isclose(prob.sum(),1)
    err=abs(np.angle(np.exp(2j*np.pi*(j-3*j0)/L)@prob))/(2*np.pi)
    return [L,amp,t,float(err),float(prob[L//2+1:].sum()),mx]
out=[run(n,a) for n in (512,1024,2048,4096) for a in (0.,.6)]
print(out)
mirror=run(2048,0,True)
assert mirror[5]<.001
assert out[-1][3]<.01 and out[-1][4]>.95
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(runs=out,mirror=mirror),indent=1)+'\n')
