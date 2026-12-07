"""Non-selfconsistent order-U^2 derivative, spin-trace, from free Bloch orbitals."""
import json
import numpy as np
X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1])
f=np.sqrt([.25,.75])
P=np.outer(f,f)
fp=np.kron(np.eye(2),f[:,None])
def sample(L):
    ids=np.indices((L,L,L)).reshape(3,-1).T
    node=np.array([0,0,L//4])
    k=(ids+[.5,.5,0])*2*np.pi/L
    x,y,z=k.T
    H=1.25*np.kron(Z,np.diag([0,1]))+(
        1.6*np.sin(x)[:,None,None]*np.kron(X,P)+
        1.6*np.sin(y)[:,None,None]*np.kron(Y,P)+
        (2-np.cos(x)-np.cos(y)-np.cos(z))[:,None,None]*np.kron(Z,P))
    E,V=np.linalg.eigh(H)
    V=fp.T@V
    norm=np.sum(np.abs(V)**2,axis=1)
    a=np.zeros(2)
    total=N=len(E)
    for i,p in enumerate(ids):
        r=(ids+p-node)%L
        r=np.ravel_multi_index(r.T,(L,)*3)
        for channel,active in enumerate(((2,3),(0,1))):
            opposite=(0,1) if channel==0 else (2,3)
            for j in active:
                for l in active:
                    singlet=abs(V[i,0,j]*V[:,1,l]-V[i,1,j]*V[:,0,l])**2
                    for h in opposite:
                        energy=abs(E[i,j])+abs(E[:,l])+abs(E[r,h])
                        a[channel]+=np.dot(singlet,norm[r,h]/energy**2)
    # 1/2 for identical pair permutations; 1/2 for averaging external spin trace.
    a*=.25/N**2
    assert np.all(a>0)
    return dict(L=L,external_momentum=k[np.ravel_multi_index(node,(L,)*3)].tolist(),
                minus_trace_dSigma_over_2U2_channels=a.tolist(),total=float(sum(a)))
print(json.dumps([sample(L) for L in (6,10,14)],indent=2))
