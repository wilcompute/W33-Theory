"""Five-carrier protected clock. Explicit one-bit physical fault sectors."""
from pathlib import Path
from itertools import product,combinations
from functools import reduce
import numpy as np,json,math
from scipy.linalg import expm
I=np.eye(2)
X=I[::-1]
Z=np.diag([1.,-1.])
P=dict(I=I,X=X,Y=1j*X@Z,Z=Z)
def pauli(word):return reduce(np.kron,[P[c] for c in word])
def frames():
    S=np.eye(32)
    for w in ['XZZXI','IXZZX','XIXZZ','ZXIXZ']:
        S=(S+pauli(w)@S)/2
    x=S[:,0]/np.linalg.norm(S[:,0])
    V=np.column_stack((x,pauli('XXXXX')@x))
    errors={'I':np.eye(32)}
    for j,k in product(range(5),'XYZ'):
        errors[k+str(j)]=pauli('I'*j+k+'I'*(4-j))
    sectors=[A@V for A in errors.values()]
    assert np.array_equal(np.hstack(sectors).conj().T@np.hstack(sectors),np.eye(32))
    return V,errors,sectors

def erase(L):
    # Maps to the surviving carriers in their original order.
    vals=[]
    for b in product(range(2),repeat=len(L)):
        idx=[i for i,u in enumerate(product(range(2),repeat=5)) if tuple(u[j] for j in L)==b]
        vals.append(np.eye(32)[idx])
    return vals

def demo():
    V,errors,sec=frames()
    # Length-three two-route clock with X on both final links.
    M=np.zeros((6,6));N=M.copy()
    for i,j,v in [(0,1,np.sqrt(1.5)),(0,2,np.sqrt(1.5)),(1,3,2),(2,4,2)]:M[i,j]=M[j,i]=v
    for j in (3,4):N[j,5]=N[5,j]=np.sqrt(1.5)
    H=np.kron(M,I)+np.kron(N,X)
    def encoded(F):
        return np.kron(M,np.eye(F[0].shape[0]))+np.kron(N,sum(f@X@f.conj().T for f in F))
    U=encoded(sec)
    def lift(A):return np.kron(np.eye(6),A)
    init=np.eye(6)[:,[0]]
    assert np.linalg.norm(expm(-1j*np.pi*H/2)@np.kron(init,I)-1j*np.kron(np.eye(6)[:,[5]],X))<1e-12
    residuals=[]
    for f in sec:
        residuals.append(float(np.linalg.norm(U@lift(f)-lift(f)@H)))
    assert max(residuals)<1e-12
    for k in [1,2]:
        for L in combinations(range(5),k):
            F=[2**(k/2)*A@V for A in erase(L)]
            B=np.hstack(F)
            assert np.allclose(B.T@B,np.eye(2*len(F)))
            Hlost=encoded(F)
            for f in F:residuals.append(float(np.linalg.norm(Hlost@lift(f)-lift(f)@H)))
    assert len(residuals)==66 and max(residuals)<1e-12
    timed=[]
    for t in [.13,.55,1.35]:
        Y=expm(-1j*t*U)@np.kron(init,V)
        F=[np.sqrt(2)*A@V for A in erase([2])]
        Y1=expm(-1j*(np.pi/2-t)*encoded(F))@lift(erase([2])[1])@Y
        timed.append(float(np.linalg.norm(Y1-1j*np.kron(np.eye(6)[:,[5]],F[1]@X/np.sqrt(2)))))
    assert max(timed)<1e-11
    # Uncorrectable two-site control. Identify a harmful Pauli pair.
    for w in ['Z'+'I'*j+'Z'+'I'*(3-j) for j in range(4)]:
        for j,f in enumerate(sec):
            D=f.conj().T@pauli(w)@V
            if np.linalg.norm(D)>1 and abs(D.trace())<1e-9:return dict(checks=len(residuals),residual=max(residuals),
                timed_errors=timed,harmful_double=w,misidentified_as=list(errors)[j])
    raise AssertionError
def coverage(loss,phase):
    clean=(1-loss)*(1-phase)
    # Disjoint guaranteed sets. No errors, one phase, or one/two losses without phase on survivors.
    good=clean**5+5*(1-loss)*phase*clean**4+5*loss*clean**4+10*loss**2*clean**3
    return [loss,phase,good,good**3,good**8]
if __name__=='__main__':
    result=dict(demo=demo(),coverage=[coverage(q,q/5) for q in [.001,.01,.03,.1]])
    print(result)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
