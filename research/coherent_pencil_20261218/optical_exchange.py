"""Ideal heralded four-rail exchange and a separate postselected Bell source."""
import numpy as np,itertools,json,math
from scipy.linalg import expm
from exchange_spectrum import H,P,I
from soft_exchange import L,R,E,t
def perm(M):
    return sum(np.prod(M[np.arange(len(M)),p]) for p in itertools.permutations(range(len(M))))
def ns():
    # Complete a symmetric contraction to a lossless 3-port by reflection.
    A=np.array([[1-np.sqrt(2),2**(-.25)],[2**(-.25),.5]])
    w,V=np.linalg.eigh(A)
    x=V[:,0]*np.sqrt(1-w[0]**2)
    U=np.block([[A,x[:,None]],[x[None,:],np.array([[-w[0]]])]])
    assert np.allclose(U@U.T,np.eye(3))
    amp=[]
    for n in range(3):
        ix=[0]*n+[1]
        amp.append(perm(U[np.ix_(ix,ix)])/math.factorial(n))
    assert np.allclose(amp,[.5,.5,-.5])
    return U
def compile_gate():
    # Choose simultaneous Lz,-Rz axes and generate the other three columns.
    _,W=np.linalg.eigh(L[2]-R[2]);a=W[:,-1]
    B=np.column_stack([a,-R[0]@a,L[0]@a,-L[0]@R[0]@a])
    assert np.allclose(B.conj().T@B,E)
    h=np.array([[1,1],[1,-1]])/np.sqrt(2)
    F=np.kron(h,h)
    Q=np.kron(B,B)
    # Parallel bitwise CNOT via phase on every pair of rails with odd bit overlap.
    z=np.diag([(-1)**((i&j).bit_count()) for i in range(4) for j in range(4)])
    count=int(sum(z.diagonal()<0))
    C=np.kron(E,F)@z@np.kron(E,F)
    T=C@np.kron(F,E)
    D=T.T@Q.conj().T@H@Q@T
    assert np.allclose(D,np.diag(D.diagonal()))
    # Bell eigenvalues are +1/2 except -3/2 for each singlet.
    # The two binary control-target overlaps each require a controlled phase.
    # At arbitrary pulse angle use CNOT, target phase, CNOT and local corrections.
    tau=np.arcsin(np.sqrt(2/3))/2
    Z=np.diag([1,-1])
    def rotation(i):
        f=np.kron(h,np.eye(2)) if i==2 else np.kron(np.eye(2),h)
        z=np.diag([(-1)**int(bool(a&b&i)) for a in range(4) for b in range(4)])
        cx=np.kron(E,f)@z@np.kron(E,f)
        phase=np.diag([np.exp(1j*tau*bool(a&i)) for a in range(4)])
        return np.kron(phase,phase)@cx@np.kron(E,phase.conj())@cx
    diag=np.exp(-1j*tau)*rotation(1)@rotation(2)
    U=Q@T@diag@T.T@Q.conj().T
    assert np.allclose(U,expm(-1j*tau*H))
    phase=np.exp(-2j*np.arctan(.5*np.tan(2*tau)))
    state=U@np.kron(E+(phase-1)*t,E)@U@np.ones(16)/4
    assert np.isclose(abs(state@t.ravel())**2/3,1)
    cz=2*(2*count+16)
    return dict(cz=cz,ideal_success=16.**(-cz),error=float(np.linalg.norm(U-expm(-1j*tau*H))))
def source():
    # Three independent single photons enter columns 0..2 of this isometry.
    J=np.ones((3,3))/3;K=np.eye(3)-J
    W=np.vstack([K/np.sqrt(2)+J/2,-K/np.sqrt(2)+J/2,np.ones((1,3))/np.sqrt(6)])
    assert np.allclose(W.T@W,np.eye(3))
    # QR completion, then real Givens rotations for the full interferometer.
    U=np.column_stack([W,np.linalg.qr(W,mode='complete')[0][:,3:]])
    gates=[];M=U.copy()
    for j in range(7):
        for i in range(6,j,-1):
            theta=np.arctan2(M[i,j],M[i-1,j])
            c,s=np.cos(theta),np.sin(theta)
            M[[i-1,i]]=np.array([[c,s],[-s,c]])@M[[i-1,i]]
            gates.append([i-1,i,float(theta)])
    assert np.allclose(M,np.diag(M.diagonal()))
    def reconstruct(errors):
        V=np.diag(M.diagonal()).astype(complex)
        for (i,j,a),e in zip(gates[::-1],errors):
            c,s=np.cos(a),np.sin(a)
            V[[i,j]]=np.array([[c,-s],[s,c]])@V[[i,j]]
            V[i]*=np.exp(1j*e)
        return V[:,:3]
    assert np.allclose(reconstruct(np.zeros(21)),W)
    def score(V):
        X=np.array([[perm(V[[i,j,6]]) for j in range(3,6)] for i in range(3)])
        prob=float(np.linalg.norm(X)**2)
        return prob,float(abs(np.trace(X))**2/(3*prob))
    assert np.allclose(score(W),[1/8,1])
    rng=np.random.default_rng(811)
    data=[]
    for sigma in [0,.01,.05,.1]:
        values=np.array([score(reconstruct(rng.normal(0,sigma,21))) for _ in range(512)])
        p=values[:,0].mean()
        data.append(dict(sigma=sigma,accepted=p,recorded=p*(.9*.85)**3,
            fidelity=np.average(values[:,1],weights=values[:,0])))
    return dict(signs=np.sign(M.diagonal()).tolist(),elimination=gates,noise=data)
if __name__=='__main__':print(json.dumps(dict(ns=ns().tolist(),gate=compile_gate(),source=source()),indent=2))
