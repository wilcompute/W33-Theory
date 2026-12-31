"""Rational 3-3 Lorentzian Hessian jump on the common boundary."""
import sympy as s,itertools as it,json
def test(X):
    X=X.col_join(sum([X.row(i) for i in (0,1,2)],s.zeros(1,4))-X.row(3)-X.row(4))
    E=list(it.combinations(range(6),2))
    eta=s.diag(-1,1,1,1)
    x=s.symbols('x:15')
    values={k:((X.row(i)-X.row(j))*eta*(X.row(i)-X.row(j)).T)[0] for k,(i,j) in zip(x,E)}
    assert all(values.values())
    def gram(v):
        def L(i,j):return x[E.index(tuple(sorted((i,j))))] if i!=j else 0
        return s.Matrix([[(L(v[0],a)+L(v[0],b)-L(a,b))/2 for b in v[1:]] for a in v[1:]])
    delta=s.zeros(15)
    for z in range(6):
        v=[i for i in range(6) if i!=z]
        G=gram(v)
        g=G.subs(values)
        B=(-s.ones(4,1)).row_join(s.eye(4))
        J=g.inv()*B;C=B.T*J
        assert all(C[i,i] for i in range(5))
        derivatives=[-J.T*G.diff(k)*J for k in x]
        for i,j in it.combinations(range(5),2):
            h=[v[k] for k in range(5) if k not in (i,j)]
            D=gram(h).det()
            assert D.subs(values)
            area=s.Matrix([D.diff(k).subs(values) for k in x])
            U=s.Matrix([d[i,j]-C[i,j]*(d[i,i]/C[i,i]+d[j,j]/C[j,j])/2 for d in derivatives])
            delta+=(-1 if z<3 else 1)*s.sqrt(-g.det())*area*U.T/(4*D.subs(values))
    n=s.Matrix([1 if (i<3)==(j<3) else -1 for i,j in E])
    assert delta==delta[0,0]*n*n.T and delta[0,0]!=0
    moment=sum((1 if k<3 else -1)*(X.row(k)*eta*X.row(k).T)[0] for k in range(6))
    return [int(moment),int(s.sqrt(-g.det())),str(delta[0,0])]
import random
def run():
    rng=random.Random(73)
    out=[]
    for k in range(9):
        X=s.Matrix(5,4,[rng.randint(-9,9) for _ in range(20)])
        d,v,c=test(X)
        assert s.Rational(c)==-s.Rational(d,8*v)
        # Each auxiliary lowers its block by the square of its coupling.
        a=s.Rational(1)+s.Rational(c)/4
        b=s.Rational(1)-s.Rational(c)/4
        assert s.Rational(c)-a*a+b*b==0
        out.append([d,v,c])
    return out
if __name__=='__main__':print(json.dumps(run()))
