"""Select one flux triplet by nine pinning points or two smooth gratings."""
import numpy as np,itertools,json
from level_twelve import X,Z
def modes(x,y):
    m=np.arange(-5,6)[:,None]+np.arange(12)[None,:]/12
    return (np.exp(-12*np.pi*(m+y)**2+24j*np.pi*(m+y/2)*x)).sum(0)*24**.25
def run():
    R=np.eye(12)[:,[(9*a+4*b)%12 for a,b in itertools.product(range(4),range(3))]]
    J=np.kron(np.outer([0,1,0,-1],[0,1,0,-1])/2,np.eye(3))
    odd=R@J@R.T
    rows=[]
    for x,y in [(0,0),(1/12,0),(1/6,1/6),(.032,.051)]:
        L=np.array([modes(x+i/3,y+j/3) for i,j in itertools.product(range(3),repeat=2)])
        H=L.conj().T@L/9
        s,U=np.linalg.eigh(H)
        P=U[:,:3]@U[:,:3].conj().T
        assert max(abs(s[:3]))<1.e-11 and s[3]>.001
        assert max(np.linalg.norm(H@q-q@H) for q in [np.linalg.matrix_power(t,4) for t in (X(12),Z(12))])<1.e-11
        rows.append(dict(offset=[x,y],eigen=s[::3].tolist(),odd_overlap=float(np.trace(odd@P).real/3)))
    hs=[]
    for n in [6,18]:
        a=np.exp(-np.pi*n*n/24)
        U=np.linalg.matrix_power(X(12),n).real
        V=np.linalg.matrix_power(Z(12),n).real
        assert np.allclose((np.eye(12)-U)@(np.eye(12)-V)/4,odd)
        hs.append(dict(n=n,gap=2*a,flatness=a))
    # Real space check including the mixed cosine with its minus sign.
    q=np.arange(60)/60
    x,y=np.meshgrid(q,q,indexing='ij')
    P=np.array([modes(i,j) for i,j in zip(x.ravel(),y.ravel())])
    b=np.exp(-1.5*np.pi)
    f=2+b*(np.cos(12*np.pi*x)+np.cos(12*np.pi*y))+np.cos(12*np.pi*(x+y))
    H=P.conj().T@(f.reshape(-1,1)*P)/len(P)
    expected=(2+b*b)*np.eye(12)-4*b*b*odd
    err=float(abs(H-expected).max())
    assert err<1.e-12
    return dict(pins=rows,gratings=hs,flat_excited_gap=4*b*b,error=err)
if __name__=='__main__':print(json.dumps(run(),indent=2))