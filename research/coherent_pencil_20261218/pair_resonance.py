"""Convert an encoded scalar pair into a maximally entangled qutrit pair."""
from soft_exchange import bond,L,R,V,t,additive,E
from scipy.linalg import expm
import numpy as np, json

def run():
    H=(bond(L,L)+bond(R,R))/2
    s=np.ones(4)/2
    a=np.kron(s,s)
    b=H@a/np.sqrt(3)
    W=np.column_stack((a,b))
    assert np.allclose(W.conj().T@W,np.eye(2))
    rho=b.reshape(4,4)@b.reshape(4,4).conj().T
    assert np.allclose(rho,t/3)
    assert np.allclose(np.kron(t,t)@b,b)
    assert all(np.allclose(additive(v)@b,0) for v in V)
    sample=[]
    for delta in (-2,0,.5,1,1.5,2,4):
        B=H+delta*additive(t)
        M=np.array([[0,np.sqrt(3)],[np.sqrt(3),2*(delta-1)]])
        assert np.allclose(B@W,W@M)
        omega=np.sqrt(3+(delta-1)**2)
        time=np.pi/(2*omega)
        state=expm(-1j*time*B)@a
        prob=float(abs(b.conj()@state)**2)
        assert abs(prob-3/omega**2)<1e-12
        if delta==1:assert np.allclose(state,-1j*b)
        sample.append(dict(detuning=delta,time=time,peak=prob))
    # Same final exchange, completely different intermediate dynamics.
    swap=np.eye(16).reshape(4,4,4,4).transpose(1,0,2,3).reshape(16,16)
    assert np.allclose(expm(-1j*np.pi/2*swap),expm(-1j*np.pi/2*H))
    assert np.allclose(swap@a,a)
    # Two identical exchange pulses with a local triplet phase in between.
    tau=np.arcsin(np.sqrt(2/3))/2
    U=expm(-1j*tau*H)
    z=np.cos(2*tau)-.5j*np.sin(2*tau)
    phase=z*z/abs(z)**2
    kick=np.kron(E+(phase-1)*t,E)
    out=U@kick@U@a
    assert abs(abs(b.conj()@out)**2-1)<1e-12
    return dict(pulse=tau,triplet_phase=np.angle(phase),pulse_fidelity=float(abs(b.conj()@out)**2),reduced_spectrum=np.linalg.eigvalsh(rho).round(12).tolist(),samples=sample)

if __name__=='__main__':print(json.dumps(run(),indent=2))
