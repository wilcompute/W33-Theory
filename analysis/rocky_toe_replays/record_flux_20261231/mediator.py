"""Nonperturbative two-body dilation of the three-body selector."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'orientation_index_20261231'))
from selector import E,P,Q,code
import numpy as np


I = np.eye(10)
G = np.array([[np.array(E(i,j),float) for j in range(3)] for i in range(3)])
F = np.exp(2j*np.pi*np.outer(np.arange(3),np.arange(3))/3)/np.sqrt(3)
def axes(U):
    return np.einsum('ai,aj,ijmn->amn',U.conj(),U,G)
def indicator(A):
    return sum(N@(N-I)@(3*I-N)/2 for N in A)
A,B = axes(np.eye(3)),axes(F)
target = 2*I-np.array(P+Q,float)
def build(t,scale=1.):
    h = np.zeros((130,130),complex)
    V = np.zeros((130,10),complex)
    V[:10] = I
    for j,group in enumerate([A,B]):
        # positive t gives a positive cubic in the Schur complement
        a = (-1)**j*t
        g = np.sqrt(np.prod([1+k*a for k in (1,2,3)])/(2*abs(a)))
        for i,N in enumerate(group):
            ix = slice(10*(1+i+3*j),10*(2+i+3*j))
            D = I+a*N
            h[ix,ix] = D
            h[ix,:10] = h[:10,ix] = g*N
            V[ix] = -np.linalg.solve(D,g*N)
            # desired (-Q or +Q) plus self energy is quadratic on 0,1,2,3
            r = [(-1)**(j+1)*int(k==2)+g*g*k*k/(1+a*k) for k in range(4)]
            assert abs(r[3]-3*r[2]+3*r[1]-r[0])<1e-10
            b = (r[2]-2*r[1])/2
            assert b>0
            U = [np.eye(3),F][j]
            hop = np.einsum('a,b,abij->ij',U[(i+1)%3].conj(),U[i],G)
            ix2 = slice(10*(7+i+3*j),10*(8+i+3*j))
            h[ix2,ix2] = I
            h[ix2,:10] = np.sqrt(2*b)*hop
            h[:10,ix2] = h[ix2,:10].conj().T
            V[ix2] = -h[ix2,:10]
        h[:10,:10] += (3*r[1]+12*b)*I
    h[:10,:10] += I
    h[10:] *= np.sqrt(scale)
    h[:,10:] *= np.sqrt(scale)
    V[10:] /= np.sqrt(scale)
    return h,V

def test():
    assert np.allclose(indicator(A),np.array(Q,float))
    assert np.allclose(indicator(B),I-np.array(P,float))
    out = {}
    for scale in [1,100,10000,1000000]:
        t = .25
        h,V = build(t,scale)
        assert np.allclose((h@V)[:10],target) and np.allclose((h@V)[10:],0)
        e,W = np.linalg.eigh(h)
        assert max(abs(e[:2]))<1e-8 and e[2]>1e-6
        u = W[:10,:2]
        assert np.allclose(u@np.linalg.pinv(u),np.array(code,float))
        L = W[:,:2].reshape(13,10,2)
        env = np.einsum('aik,bil->abkl',L,L.conj())
        leak = np.linalg.norm(env[:,:,0,0]-env[:,:,1,1])**2+4*np.linalg.norm(env[:,:,0,1])**2
        out[scale] = [float(e[2]),*map(float,np.linalg.eigvalsh(u.conj().T@u)),float(leak)]
    return out
if __name__=='__main__':
    print(test())
