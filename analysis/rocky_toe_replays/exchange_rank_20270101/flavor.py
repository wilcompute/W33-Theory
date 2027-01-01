"""Compare against the rank pattern only of Pass 13203."""
from pencil import *
import sympy as s
from collections import Counter
I=s.eye(3)
P=I[[2,0,1],:]
w=(-1+s.sqrt(3)*s.I)/2
def test(a,b):
    A=s.diag(*a);B=s.diag(*b)
    results=[]
    for i,j in it.product([0,1],repeat=2):
        U=[A*(I-P),(I-P)*A][i]
        D=[B*(I-w*P),(I-w*P)*B][j]
        L=B*(I+w*P)
        assert [x.rank() for x in (U,D,L)]==[2,2,3]
        X,Y=[(x*x.H).expand() for x in (U,D)]
        z=s.symbols('z')
        assert s.factor(X.charpoly(z).as_expr())==s.factor(Y.charpoly(z).as_expr())
        det=s.expand((X*Y-Y*X).det())
        assert s.expand(det+det.conjugate())==0
        results.append(int(det/(s.I*s.sqrt(3))))
    return results
if __name__=='__main__':
    out={}
    for a in it.permutations((1,3,2)):
        b=tuple(4-x for x in a)
        out[str(a)]=test(a,b)
    print(out)
    x,y,z=s.symbols("x y z",real=True)
    A=s.diag(x,y,z)
    H=A*(I-P)*(I-P.T)*A
    h=x*x+y*y+z*z
    assert s.factor((H.charpoly().as_expr()-s.Symbol('lambda')*(s.Symbol('lambda')-h/2)*(s.Symbol('lambda')-3*h/2)).subs(z,x+y))==0
    W=(I-w*P)*s.diag(3,1,2)
    U=s.diag(1,3,2)*(I-P)
    def V(Q):
        M=np.array(Q*Q.H,complex)
        return np.linalg.eigh(M)[1]
    R=V(U).conj().T@V(W)
    J=float((R[0,0]*R[1,1]*R[0,1].conjugate()*R[1,0].conjugate()).imag)
    assert abs(abs(J)-51303*np.sqrt(3)/(2*(7*14*21)**2))<1e-12
    print(J,abs(R))
    (p/'flavor.json').write_text(json.dumps(dict(det_over_i_sqrt3=out,J=J,moduli=abs(R).tolist()),indent=1)+'\n')
