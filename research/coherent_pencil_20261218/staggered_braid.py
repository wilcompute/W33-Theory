"""Autonomous oriented coin staggering on the infinite cover. Verify local parity and branches."""
import numpy as np,json
from itertools import product
from crystal_walk import steps
from conductance_metric import B,W,edges,homogenize

def check_chirality(L):
    # Construct basis for the integer translation lattice with parity one on every generator.
    T=np.array([L[0,i]+L[i,j]+L[j,0] for i,j in [(1,2),(2,3),(3,1)]])
    origin=L[0]
    labels=np.array([0,1,1,1])
    table=[]
    for i,j in edges:
        h=(origin[i]+L[i,j]-origin[j])@np.linalg.inv(T)
        assert np.allclose(h,np.round(h))
        h=np.rint(h).astype(int)
        assert (labels[j]-labels[i]+sum(h))%2==1
        table.append(h.tolist())
    return table

def check(c,q):
    d=(B**2).T@c
    arcs=[(i,j) for i,j in product(range(4),repeat=2) if i!=j]
    A=np.zeros((12,4))
    S=np.zeros((12,12),complex)
    L=steps()
    for a,(i,j) in enumerate(arcs):
        A[a,i]=np.sqrt(c[edges.index(tuple(sorted((i,j))))]/d[i])
        S[arcs.index((j,i)),a]=np.exp(1j*q@L[i,j])
    w=np.exp(2j*np.pi/3)
    C=np.eye(12)+(w-1)*A@A.T
    D=A.T@S@A
    assert np.allclose(C@C.conj().T,np.eye(12))
    U=S@C.conj().T@S@C
    assert np.allclose(A.T@(2*np.eye(12)-U-U.conj().T)@A,3*(np.eye(4)-D@D))
    x=np.linalg.eigvalsh(D)[-1]
    return float(np.arccos((3*x*x-1)/2)**2)
def main():
    parity=check_chirality(steps())
    data=[]
    for c in (np.ones(6),np.arange(1.,7),np.array([1.,3,2,2,4,2])):
        H,g=homogenize(c)
        q=np.array([1.,2,3])/np.sqrt(14)
        pred=6*(q@H@q)/(2*sum(c))
        actual=[check(c,z*q)/z**2 for z in [.1,.05,.025]]
        assert abs(actual[-1]-pred)<.002
        assert abs(check(c,q)-check(7*c,q))<1e-12
        data.append([pred,actual])
    print(json.dumps(dict(tree_offsets=parity,dispersion=data)))
if __name__=='__main__':main()
