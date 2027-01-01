"""Effective minor bosons, with three quanta in three modes."""
from itertools import product, permutations
import sympy as s

basis = [n for n in product(range(4),repeat=3) if sum(n)==3]
def rep(p):
    return s.Matrix(10,10,lambda i,j:int(basis[i]==tuple(basis[j][a] for a in p)))
C = rep([1,2,0])
P = (s.eye(10)+C+C.T)/3
Q = s.diag(*[int(sorted(n)==[0,1,2]) for n in basis])
code = P*Q
def E(i,j):
    h = s.zeros(10)
    for a,n in enumerate(basis):
        if n[j]:
            m = list(n)
            m[j] -= 1
            m[i] += 1
            h[basis.index(tuple(m)),a] = s.sqrt(n[j]*m[i])
    return h

def test():
    assert code.rank()==2 and code**2==code
    H = s.eye(10)-Q+s.eye(10)-P
    assert H.eigenvals()=={0:2,1:6,2:2}
    # ratio center / symmetric corner =12/sqrt(72)=sqrt(2)
    v = s.Matrix([s.sqrt(6) if n==(1,1,1) else int(max(n)==3) for n in basis])/3
    assert v.dot(v)==1 and code*v==s.zeros(10,1)
    G = [E(i,j) for i,j in product(range(3),repeat=2)]
    # Find a direct linear certificate without symmetry averaging
    W = s.Matrix.hstack(*[(a*b).reshape(100,1) for a,b in product(G,repeat=2)])
    ops = [w.reshape(10,10) for w in W.columnspace()]
    ker = s.Matrix.hstack(*[(w*code).reshape(100,1) for w in ops]).nullspace()
    for z in ker:
        h = sum((c*w for c,w in zip(z,ops)),s.zeros(10))
        assert (v.T*h*v)[0]==0
    return [len(ops),len(ker)]
if __name__=='__main__':
    print(test())
