"""Fixed boundary test. Exact reduction into F_p of rational and radical entries."""
import sympy as s
from spacetime import subsets,test,json

def fixed():
    X=s.Matrix(test(42)['vertices'])
    eta=s.diag(-1,1,1,1)
    E=subsets(range(6),2)
    H=[h for h in subsets(range(6),3) if 5 in h]
    u=s.symbols('u:5')
    d={(a,b):((X[a,:]-X[b,:])*eta*(X[a,:]-X[b,:]).T)[0]+(u[a] if b==5 else 0)
       for a,b in E}
    def gram(v):
        def g(a,b):return d[tuple(sorted((a,b)))] if a!=b else 0
        return s.Matrix([[(g(v[0],a)+g(v[0],b)-g(a,b))/2 for b in v[1:]] for a in v[1:]])
    origin=dict.fromkeys(u,0)
    point=dict.fromkeys(u,s.Rational(1,100))
    # Check the entire connecting interval by positive coefficients after t=x/(1+x)
    x=s.Symbol('x')
    for n in range(2,6):
        for v in subsets(range(6),n):
            assert gram(v).subs(point).det()!=0
            f=gram(v).subs(dict.fromkeys(u,x/(100*(1+x)))).det().cancel()
            num,den=f.as_numer_denom()
            for poly in (num,den):
                assert all(c*poly.subs(x,0)>0 for c in s.Poly(poly,x).all_coeffs() if c)
    cells=[tuple(k for k in range(6) if k!=i) for i in range(5)]
    T=[gram(v).subs(point).det() for v in cells]
    assert all(t<0 for t in T)
    def red(a):return int(s.numer(a))*pow(int(s.denom(a)),-1,p)%p
    for p in s.primerange(10000,50000):
        if all(pow(red(-t),(p-1)//2,p)==1 for t in T):break
    roots=[int(s.sqrt_mod(red(-t),p)) for t in T]
    D=[gram(h).det() for h in H]
    area=[s.Matrix([[f.diff(k).subs(point) for k in u]]) for f in D]
    turns=[[] for _ in H]
    for z,v in enumerate(cells):
        g=gram(v)
        J=g.subs(point).inv()*(-s.ones(4,1)).row_join(s.eye(4))
        C=(-s.ones(4,1)).row_join(s.eye(4)).T*J
        M=[-J.T*g.diff(k)*J for k in u]
        for i,j in subsets(range(5),2):
            h=tuple(v[k] for k in range(5) if k not in (i,j))
            if h not in H:continue
            U=s.Matrix([[m[i,j]-C[i,j]*(m[i,i]/C[i,i]+m[j,j]/C[j,j])/2 for m in M]])
            turns[H.index(h)].append((z,U))
    # Independence of square classes guarantees a consistent choice of root signs.
    import itertools
    for n in range(1,6):
        for t in itertools.combinations(T,n):
            assert not s.sqrt(abs(s.prod(t))).is_Rational
    b=[sum((-roots[i]*m for i,m in row),s.zeros(1,5)) for row in turns]
    R=[a.T*y/(4*f.subs(point)) for a,y,f in zip(area,b,D)]
    A=s.Matrix([[red(r[i,j]-r[j,i]) for r in R] for i,j in subsets(range(5),2)])
    assert all(v%p==0 for v in A*s.ones(10,1))
    def minor(M,n):
        for rows in subsets(range(M.rows),n):
            for cols in subsets(range(M.cols),n):
                v=int(M.extract(rows,cols).det())%p
                if v:return [rows,cols,v]
        raise ArithmeticError(n)
    curl=minor(A,9)
    pairs=[minor(s.Matrix.vstack(area[0],b[0],a,y).applyfunc(red),4) for a,y in zip(area[1:],b[1:])]
    return dict(offset='1/100',prime=p,roots=roots,volumes_squared=list(map(str,[-t for t in T])),curl=curl,pairs=pairs)
if __name__=='__main__':print(json.dumps(fixed(),indent=2))
