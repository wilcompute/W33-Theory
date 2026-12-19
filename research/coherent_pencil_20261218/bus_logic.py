"""Pair-code entangler and a test of timing protection."""
import numpy as np,json
from scipy.linalg import orth,expm
from loop_logic import P,S,E,lie
a=np.kron(E.ravel(),E.ravel()).reshape([4]*4)/4
B=orth(np.column_stack([a.ravel(),a.transpose(0,2,1,3).ravel(),a.transpose(0,2,3,1).ravel()]))
# Any physical one-site operator projects to a scalar. Thus every
# instantaneous cross-register two-site Hamiltonian projects to a scalar.
for j in range(4):
    V=np.moveaxis(B.reshape(4,4,4,4,3),j,0).reshape(4,-1,3)
    assert np.allclose(np.einsum('ija,kjb->ikab',V.conj(),V),np.einsum('ik,ab->ikab',E,np.eye(3))/4)
A=B.conj().T@np.kron(P,np.eye(16))@B
assert np.allclose(A@A,A) and np.isclose(np.trace(A),1)
# Local permutations of a rank-one projector give diag(-1,0,1).
D=np.diag([-1.,0,1.])
x=np.kron(D,np.eye(3));y=np.kron(np.eye(3),D)
CZ=np.diag(np.exp(2j*np.pi/3*np.diag(x@y)))
# Unnormalized DFT over labels -1,0,1 supplies maximally entangled amplitude matrix.
state=(CZ@np.ones(9)/3).reshape(3,3)
assert np.allclose(state@state.conj().T,np.eye(3)/3)
def pulses(echo):
    if echo=='cycle':
        out=[];r=np.sqrt(np.pi/9)
        for i in range(3):
            d=np.diag(np.roll(D.diagonal(),i))
            u=r*np.kron(d,np.eye(3));v=1j*r*np.kron(np.eye(3),d)
            out.extend([u,v,-u,-v])
        return out
    r=np.sqrt(np.pi/(6 if echo else 3))
    rect=[r*x,1j*r*y,-r*x,-1j*r*y]
    return rect+[-z for z in rect] if echo else rect
def target(echo):
    if echo!='cycle':return CZ.diagonal()
    # delta_{ab} = 1-(a-b)^2 mod 3
    z=np.exp(-2j*np.pi/9)*np.exp(2j*np.pi/3*(x.diagonal()==y.diagonal()))
    corrected=z*np.exp(2j*np.pi/9)*np.exp(2j*np.pi/3*(x.diagonal()**2+y.diagonal()**2-1))
    assert np.allclose(corrected,CZ.diagonal().conj())
    return z
def path(echo,delta):
    pos=np.zeros(9,complex);phase=np.zeros(9)
    for j,z in enumerate(pulses(echo)):
        z=z.diagonal()*np.exp(1j*j*delta)
        phase+=np.imag(z*pos.conj())
        pos+=z
    ph=np.exp(1j*phase)/target(echo)
    return [float(max(abs(pos))),float(max(abs(ph/ph[0]-1)))]
def simulate(n,echo):
    b=np.diag(np.sqrt(np.arange(1,n)),1)
    worst=0.
    for i in range(9):
        U=np.eye(n,dtype=complex)
        for z in pulses(echo):
            a=z[i,i]
            U=expm(a*b.T-a.conjugate()*b)@U
        worst=max(worst,float(np.linalg.norm((U-target(echo)[i]*np.eye(n))[:,:3])))
    return worst
if __name__=='__main__':
    rows=[]
    for echo in [False,True,"cycle"]:
        assert max(path(echo,0))<1e-12
        rows.append(dict(echo=echo,detuning={d:path(echo,d) for d in (0,.01,.001)},cutoff={n:simulate(n,echo) for n in (16,32,48)}))
    print(json.dumps(rows,indent=2))
