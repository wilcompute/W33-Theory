import sympy as s
from itertools import combinations

G = s.eye(4)-s.ones(4)
X = s.zeros(4,1).row_join(s.eye(4)).row_join(s.Matrix([1,1,1,-1]))
c = s.Matrix([1,-1,-1,-1,1,1])


def check(x,g):
    def cell(m):
        v = [i for i in range(6) if i!=m]
        b = s.Matrix.hstack(*(s.eye(6)[:,i]-s.eye(6)[:,v[0]] for i in v[1:]))
        return abs((x*b).det()), (x*b).inv().T*b.T
    def side(indices):
        cells = [cell(m) for m in indices]
        volume = sum(w for w,p in cells)
        grad = sum((w*p for w,p in cells),s.zeros(4,6))/volume
        action = sum((w*p.T*g.inv()*p for w,p in cells),s.zeros(6))
        return volume,grad,action
    v,p,a = side([0,4,5])
    u,q,b = side([1,2,3])
    assert v==u and p==q
    k = v*p.T*g.inv()*p
    r = s.Matrix.vstack(s.ones(1,6),x).nullspace()[0]
    for h in (a,b):
        assert h-k == (h-k)[5,5]*r*r.T
    jac = []
    stress = []
    for i,j in combinations(range(6),2):
        jac.append(s.kronecker_product((s.eye(6)[:,i]-s.eye(6)[:,j]).T,
                                      2*(x[:,i]-x[:,j]).T*g))
        stress.append(r[i]*r[j])
    J = s.Matrix.vstack(*jac)
    assert J.rank()==14 and J.T*s.Matrix(stress)==s.zeros(24,1)
    assert k.rank()==4
    assert p*c==s.zeros(4,1)
    if x==X:
        assert r==c and k*c==s.zeros(6,1)
        assert 4*k==3*a+b and 3*(b-a)==8*c*c.T
        assert k.eigenvals()=={0:2,-3:1,1:1,3:2}
        # The adjacent cell omitted O is affected even by this shift.
        assert cell(0)[1]*c!=s.zeros(4,1)
    return list(map(str,[v,(a-k)[5,5],(b-k)[5,5],(p*r).norm()]))


def test():
    y = X.copy()
    y[:,5] += s.Matrix([1,2,-1,1])/10
    return [check(X,G),check(y,G+s.diag(1,2,3,4)/10)]

if __name__=='__main__':
    print(test())
