"""Exact Schur symbol at the identity quasiphase on the five-dimensional clock irrep."""
from sectors import np,t,C,X,group,p,it,json
import sympy as s
def pair(d,v):
    def R(j,i):
        P=t[j]@t[i]
        return P if d==5 else abs(next(R for R,Q in group if (P==Q).all()))
    A=s.Matrix(np.block([[int(C(v)[j,i].imag)*R(j,i) for i in range(4)] for j in range(4)]))
    B=s.kronecker_product(s.Matrix(C(v).imag.astype(int)),s.eye(d))
    return A,B
def matrices(d):
    A,B=pair(d,[1,1,1])
    M=A-B
    E=s.Matrix.hstack(*M.nullspace())
    F=E*(E.T*E).inv()*E.T
    P=F-s.kronecker_product(s.eye(4),s.ones(d)/d)
    G=(M+F).inv()-F
    assert G*M==s.eye(4*d)-F
    L=[-sum(pair(d,v),s.zeros(4*d)) for v in ([1,-1,0],[1,1,-2])]
    K=[]
    for r in X.T:
        D=s.kronecker_product(s.diag(*map(int,r)),s.eye(d))
        K.append(-P*(D*A+A*D)*B*P/6)
    return P,G,L,K,B
def expansion(P,G,L,n):
    z=[P]
    for i in range(1,n+1):
        y=[s.zeros(P.rows) for _ in range(i+1)]
        for j,r in enumerate(z):
            for k,l in enumerate(L):y[j+k]+=l*r
        yield [P*m for m in y]
        z=[-G*m for m in y]
def charge():
    P,G,L,K,B=matrices(6)
    assert P.rank()==4
    for i,T in enumerate(expansion(P,G,L,5),1):
        if i<5:assert all(m.is_zero_matrix for m in T)
    assert T[2]==-30*T[0] and T[4]==45*T[0]
    assert T[3]==-6*T[1] and T[5]*5==9*T[1]
    M=-s.I*T[0]*B/6
    N=-s.I*T[1]*B/30
    g=[*K,M,N]
    for i,a in enumerate(g):
        assert a.H==a
        for j,b in enumerate(g):
            if i!=j:assert (a*b+b*a).is_zero_matrix
    w=[s.trace(a*a)/4 for a in g]
    print(w)
    assert w==[s.Rational(1,27)]*3+[s.Rational(2,3)**5/1024,s.Rational(2,3)**5*3/1024]
    assert all(a*a==r*P for a,r in zip(g,w))
    chi=s.simplify(s.trace(s.prod(g))/(4*s.sqrt(s.prod(w))))
    assert chi in (1,-1)
    print('chirality',chi)
    return dict(squares=list(map(str,w)),charge=int(5*chi))
if __name__=='__main__':
    (p/'charge.json').write_text(json.dumps(charge(),indent=1)+'\n')
