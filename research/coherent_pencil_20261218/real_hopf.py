"""A quaternionic completion of the graph color split, with Yang projector checks."""
import numpy as np,json,itertools
from color_transport import rays,geometry
from graph_flavor import symmetry,sub
from scipy.linalg import polar
def run():
    R=rays()
    _,H,S,C,chi=geometry()
    K=C[0]@C[1]
    d,V=np.linalg.eigh((np.eye(16)-chi)@(np.eye(16)+1j*K)/4)
    V=V[:,d>.5]
    J0=V.conj().T@C[0]@C[2]@V.conj()
    assert np.allclose(J0@J0.conj(),-np.eye(4))
    anti=abs(R.conj()@J0@R.conj().T)**2
    assert np.allclose((anti>.99).sum(1),1) and np.allclose(anti[:6,6:],0)
    U=np.column_stack([w for k in (0,6) for w in (R[k],-J0@R[k].conj())])
    ps=symmetry(H,S)[0]
    color=sub(ps,ps[:,:4,:4])[:,4:,4:]
    A=V.conj().T@color@V
    def rank(m):
        m=m.reshape(len(m),-1)
        return int(np.linalg.matrix_rank(np.c_[m.real,m.imag],tol=1e-9))
    compatible=15-rank(A@J0-J0@A.conj())
    assert rank(A)==15 and rank(A@J0-J0@A.conj())==5
    # Alternate real bivectors that flip the chosen weak polarization.
    for L in (C[0]@C[3],C[1]@C[2],C[1]@C[3]):
        B=V.conj().T@L@V.conj()
        assert np.isclose(abs(np.trace(B@J0.conj().T)),4)
    assert np.allclose(U.conj().T@U,np.eye(4))
    X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1]);I=np.eye(2)
    G=np.array([U@np.kron(a,b)@U.conj().T for a,b in [(X,I),(Y,X),(Y,Y),(Y,Z),(Z,I)]])
    assert np.allclose(G[:,None]@G+G@G[:,None],2*np.eye(5)[:,:,None,None]*np.eye(4))
    volume=np.trace(np.linalg.multi_dot(list(G)))/4
    assert np.isclose(abs(volume),1)
    J=U@np.kron(I,1j*Y)@U.T
    assert np.allclose(J,J0) and np.allclose(J@J.conj(),-np.eye(4)) and np.allclose(G@J,J@G.conj())
    rng=np.random.default_rng(713)
    def point(z):return ((G@z)@z.conj()).real
    def proj(n):return (np.eye(4)+np.einsum('i,ijk->jk',n,G))/2
    for z in rng.normal(size=(300,4))+1j*rng.normal(size=(300,4)):
        z/=np.linalg.norm(z)
        P=proj(point(z));W=np.stack([z,J@z.conj()],1)
        assert np.allclose(P,W@W.conj().T) and np.isclose(np.linalg.norm(point(z)),1)
        assert np.allclose(point(W@np.array([.6,.8j])),point(z))
    assert np.allclose([point(z)[4] for z in R],[1]*6+[-1]*6)
    # At the north pole evaluate tr(P dP^4) on the oriented tangent frame.
    P=proj(np.eye(5)[4])
    value=0j
    for p in itertools.permutations(range(4)):
        sign=np.linalg.det(np.eye(4)[list(p)])
        value+=sign*np.trace(P@np.linalg.multi_dot(list(G[list(p)]/2)))
    charge=value.real*(8*np.pi**2/3)/(8*np.pi**2)
    assert np.isclose(abs(charge),1)
    def loop(i,j,h):
        basis=U[:,:2]
        for a,b in [(h,0),(h,h),(0,h),(0,0)]:
            x=np.eye(5)[4]+a*np.eye(5)[i]+b*np.eye(5)[j]
            basis=polar(proj(x/np.linalg.norm(x))@basis)[0]
        return U[:,:2].conj().T@basis
    data=[]
    for h in [.5,.25,.125,.0625]:
        A=loop(0,1,h);B=loop(0,2,h)
        assert np.allclose(np.linalg.det(A),1)
        data.append([h,float(np.linalg.norm(A@B-B@A)/h**4)])
    assert abs(data[-1][1]-1/np.sqrt(2))<.02
    return dict(color_compatible=compatible,antipodes=anti.argmax(1).tolist(),oriented_trace=float(value.real),charge_convention_plus=float(charge),commutator_over_area_squared=data)
if __name__=='__main__':print(json.dumps(run(),indent=2))