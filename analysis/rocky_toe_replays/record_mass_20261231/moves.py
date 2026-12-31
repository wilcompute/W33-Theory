"""Rational 3-3 Lorentzian Hessian jump on the common boundary."""
import sympy as s,itertools as it,json
def test():
    X=s.Matrix([[4,1,3,1],[0,2,1,4],[-2,0,4,1],[1,4,3,0],[3,-2,1,2]])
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
    return dict(points=X.tolist(),coefficient=str(delta[0,0]),rank=delta.rank())
if __name__=='__main__':print(json.dumps(test(),indent=2,default=int))
