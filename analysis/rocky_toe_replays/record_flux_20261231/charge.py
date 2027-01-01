import numpy as np
from itertools import product
from math import pi

def test():
    x = np.array([[0,1],[1,0]])
    y = np.array([[0,-1j],[1j,0]])
    z = np.diag([1,-1])
    I = np.eye(2)
    P = np.kron(z,I)
    C = np.kron(y,y)
    T = np.kron(I,1j*y)
    CPT = C@(P@T).conj()
    alpha = [np.kron(x,s) for s in [x,y,z]]
    def H(p,A,e,lapse=1.13):
        k = p-e*A
        return lapse*(sum(np.sin(a)*g for a,g in zip(k,alpha))+
                      (.4+sum(1-np.cos(k)))*P)+.23*e*np.eye(4)
    rng = np.random.default_rng(861)
    for _ in range(80):
        p,A = rng.normal(size=(2,3))
        h = H(p,A,1)
        assert np.allclose(C@h.conj()@C.conj().T,-H(-p,A,-1))
        assert np.allclose(T@h.conj()@T.conj().T,H(-p,-A,1))
        assert np.allclose(P@h@P,H(-p,-A,1))
        assert np.allclose(CPT@h@CPT.conj().T,-H(-p,A,-1))
        assert np.allclose(np.linalg.eigvalsh(h),-np.linalg.eigvalsh(H(-p,A,-1))[::-1])
    # Counterpropagating charge probes on a three-link loop with flux 2pi/3.
    phase = 2*pi/3
    response = []
    for e,q in product([1,-1],repeat=2):
        # Sample a nonzero momentum sector. Positive q runs forward in lab.
        k = 2*pi/3
        energy = -2*np.cos(k-e*phase/3)
        response.append([e,q,float(energy),float(q*energy)])
    # On the opposite orientation pair Q_R+Q_F=0
    diag = np.diag([0,0])
    axial = np.diag([2,-2])
    flip = x
    def twirl(g):
        return sum(np.linalg.matrix_power(g,i)@flip@np.linalg.matrix_power(g,-i) for i in range(3))/3
    assert np.allclose(twirl(np.diag(np.exp(1j*phase*diag.diagonal()))),flip)
    assert np.allclose(twirl(np.diag(np.exp(1j*phase*axial.diagonal()))),0)
    return dict(trials=80,ring=response)
if __name__=='__main__':
    print(test())
