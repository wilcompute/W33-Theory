"""G162 from the level-12 phase. Resolve the conjugate tensor square and test multiplication."""
from level_twelve import X,Z,closure,key
import numpy as np,itertools,json
def run():
    I=np.eye(3);D=np.diag(np.exp(2j*np.pi*np.arange(3)**2/3));J=I[:,[0,2,1]]
    R=np.eye(12)[:,[(9*a+4*b)%12 for a,b in itertools.product(range(4),range(3))]]
    T=np.diag(np.exp(1j*np.pi*np.arange(12)**2/12))
    assert np.allclose(R.T@np.linalg.matrix_power(T,8)@R,np.kron(np.eye(4),D))
    assert np.allclose(R.T@np.eye(12)[:,5*np.arange(12)%12]@R,np.kron(np.eye(4),J))
    G=closure([X(3),Z(3),J,D])
    assert len(G)==162
    basis=[]
    for sign in [0,1,-1]:
        for i in range(3):
            j,k=(i+1)%3,(i+2)%3
            basis.append(np.kron(I[i],I[i]) if not sign else
                (np.kron(I[j],I[k])+sign*np.kron(I[k],I[j]))/np.sqrt(2))
    B=np.array(basis).T
    e=0;mult=np.zeros(3,complex)
    for g in G:
        s=round(np.linalg.det(abs(g)))
        c=s/np.linalg.det(g)
        actual=B.T@np.kron(g.conj(),g.conj())@B
        wanted=np.kron(np.diag([1,c,s*c]),g)
        e=max(e,float(abs(actual-wanted).max()))
        mult+=np.trace(g)**3*np.array([1,c,s*c])
    assert e<1e-11 and np.allclose(mult/len(G),1)
    # scalar multiplication of two lowest Landau wavefunctions on rectangular tori
    rows=[]
    x,y=np.meshgrid(np.arange(96)/96,np.arange(96)/96)
    for t in [1,1.5,2,3,4,6,8,12,16]:
        V=np.array([sum(np.exp(-3*np.pi*t*(k+a/3+y)**2+6j*np.pi*(k+a/3+y/2)*x)
                        for k in range(-7,8)) for a in range(3)]).reshape(3,-1).T*(6*t)**.25
        P=np.einsum('ni,nj->nij',V,V).reshape(-1,9)@B[:,:6]
        H=P.conj().T@P/len(P)
        w=np.linalg.eigvalsh(H)
        corr=abs(H[0,3])/np.sqrt(H[0,0].real*H[3,3].real)
        U=np.kron(np.diag([1,np.exp(4j*np.pi/3)]),D.conj())
        H0=sum(np.linalg.matrix_power(U,i).conj().T@H@np.linalg.matrix_power(U,i) for i in range(3))/3
        assert abs(H0[:3,3:]).max()<1e-12
        rows.append(dict(aspect=t,normalized_cross=corr,condition=float(np.sqrt(w[-1]/w[0])),
            diagonal=H[0,0].real,distinct=H[3,3].real,twirled=float(abs(H0[:3,3:]).max())))
    return dict(order=len(G),error=e,invariants=(mult.real/len(G)).tolist(),metrics=rows)
if __name__=='__main__':print(json.dumps(run(),indent=2))