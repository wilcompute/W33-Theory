"""Two-flip Lehmann measure on a ring and causal paths during a swap."""
import numpy as np,json
from soft_exchange import L,R,bond,E
from scipy.linalg import expm
H=(bond(L,L)+bond(R,R))/2
I=np.eye(16)
S=I.reshape(4,4,4,4).transpose(1,0,2,3).reshape(16,16)
P=(S-H)/4
assert np.allclose(P@P,P) and np.isclose(np.trace(P),1)
assert np.allclose(P,np.outer(E.ravel(),E.ravel())/4)
def sector(n,m,g):
    # Relative momentum p, total momentum k. Each antisymmetric bond has
    # single-flip vector (|j>-|j+1>)/sqrt(2). Both defects on same bond give rank one.
    p=2*np.pi*np.arange(n)/n;k=2*np.pi*m/n
    d=2-np.cos(p)-np.cos(k-p)
    v=(1-np.exp(1j*p))*(1-np.exp(1j*(k-p)))/(2*np.sqrt(n))
    A=np.diag(d)-g*np.outer(v,v.conj())
    u=np.ones(n)/np.sqrt(n)
    w,U=np.linalg.eigh(A);z=abs(U.conj().T@u)**2
    assert np.isclose(sum(z),1)
    if g==2:assert np.allclose(A@u,(1-np.cos(k))*u)
    if g==0:assert np.allclose(A@u,d*u)
    # group degenerate weights
    poles={}
    for e,a in zip(w,z):
        if a>1e-10:poles[round(float(e),10)]=poles.get(round(float(e),10),0)+float(a)
    return dict(n=n,m=m,g=g,count=len(poles),first=min(poles),first_weight=poles[min(poles)],largest=max(poles.values()))
def paths():
    # Three blocks. Pulse 12 then 23. Track a commutator from site 1 to site 3.
    a=np.kron(np.diag([1,1,-1,-1]),I)
    b=np.kron(I,np.kron(np.array([[0,1],[1,0]]),np.eye(2)))
    out=[]
    for M in [H,S]:
        row=[]
        for t in np.linspace(0,np.pi/2,9):
            U=expm(-1j*t*M)
            W=np.kron(E,U)@np.kron(U,E)
            A=W@a@W.conj().T
            row.append(float(np.linalg.norm(A@b-b@A)**2/256))
        out.append(row)
    assert np.allclose(np.array(out)[:,[0,-1]],[[0,1]]*2)
    return out
if __name__=='__main__':
    print(json.dumps(dict(sectors=[sector(n,m,g) for n in [16,32,64,128] for m in (0,1) for g in [0,1,1.9,2]],paths=paths()),indent=2))
