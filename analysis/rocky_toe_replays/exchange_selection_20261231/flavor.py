"""Three pairings of four vector indices give an independent shape qutrit."""
import sympy as s,numpy as np,json
from sympy.physics.wigner import wigner_6j
def run():
    D=s.diag(-2,-1,1)
    F=s.Matrix(3,3,lambda i,j:s.sqrt((2*i+1)*(2*j+1))*wigner_6j(1,1,i,1,1,j))
    B=s.simplify(F*D*F.T)
    assert F*F.T==s.eye(3)
    V=s.I*(D*B-B*D)
    assert V.eigenvals()=={-s.sqrt(3):1,0:1,s.sqrt(3):1}
    a,b=s.symbols('a b',real=True)
    H=B+a*B**2+b*V
    inv=s.factor(s.im(s.expand(H[0,1]*H[1,2]*H[2,0])))
    assert inv.subs(a,0)==0 and inv.subs(b,0)==0
    table=[]
    for x,y in [(0,1),(.5,0),(1,1),(-1,1),(-1,-1),(.1,.1)]:
        M=np.array(H.subs({a:x,b:y}),complex)
        e,U=np.linalg.eigh(M)
        J=float(np.imag(U[0,0]*U[1,1]*U[0,1].conj()*U[1,0].conj()))
        assert abs(abs(J*np.prod(np.diff(e))*(e[2]-e[0]))-abs(float(inv.subs({a:x,b:y}))))<1e-10
        table.append(dict(a=x,b=y,J=J,levels=e.tolist()))
    # Centralizer of color on the separate tensor product is the full shape algebra.
    G=[s.kronecker_product(s.eye(3)[:,i]*s.eye(3)[:,j].T,s.eye(3)) for i in range(3) for j in range(3)]
    Q=s.kronecker_product(s.eye(3),H)
    assert all(X*Q==Q*X for X in G)
    return dict(pair=str(B),orientation=str(inv),cases=table)
if __name__=='__main__':print(json.dumps(run(),indent=2))
