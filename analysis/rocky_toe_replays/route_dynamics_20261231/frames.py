"""Lie algebra normalizing the retained route algebra on six protected levels."""
import sympy as s,json
from itertools import product,combinations
def run():
    I=s.eye(6)
    basis=[I[:,i]*I[:,j].T for i,j in product(range(6),repeat=2)]
    def outside(M):
        return [v for a,b in product(range(3),repeat=2)
                for v in (M[2*a,2*b+1],M[2*a+1,2*b],M[2*a,2*b]-M[2*a+1,2*b+1])]
    R=[s.kronecker_product(s.eye(3)[:,i]*s.eye(3)[:,j].T,s.eye(2)) for i,j in product(range(3),repeat=2)]
    A=s.Matrix([[x for Q in R for x in outside(B*Q-Q*B)] for B in basis])
    assert 36-A.rank()==12
    out=[];T=s.zeros(3)
    for k in [0,2,4]:
        S=s.zeros(3)
        for J in combinations(range(5),k):
            u=[int(i in J) for i in range(5)]
            x=s.Matrix([s.Rational(u[0]-u[1],2),s.Rational(u[3]-u[4],2),
                        s.Rational(-2*sum(u[:3])+3*sum(u[3:]),6)])
            S+=x*x.T
        assert S==s.diag(1,1,s.Rational(5,3))*S[0,0]
        T+=S
        out.append([k,*map(str,S.diagonal())])
    assert T==s.diag(2,2,s.Rational(10,3))
    return dict(normalizer=36-A.rank(),by_degree=out)
if __name__=='__main__':print(json.dumps(run(),indent=2))
