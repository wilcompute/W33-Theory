"""Exact Ward identities for a plane derivative and an arbitrary coframe perturbation."""
from itertools import product
import sympy as s,json
I=range(4)
def invariants(h,k,g):
    T=lambda a,b,c:g[a]*(k[b]*h[a,c]-k[c]*h[a,b])
    l=m=n=0
    for a,b,c in product(I,repeat=3):
        w=g[a]*g[b]*g[c]
        l+=w*T(a,b,c)**2
        m+=w*T(a,b,c)*T(c,b,a)
    for c in I:n+=g[c]*sum(g[a]*T(a,a,c) for a in I)**2
    return s.Matrix([l,m,n])
def symbol(k,g):
    x=s.symbols('x:16')
    h=s.Matrix(4,4,x)
    Q=[s.hessian(z,x)/2 for z in invariants(h,k,g)]
    B=s.Matrix.vstack(*[s.Matrix.hstack(*(M*r for M in Q)) for r in rotations(g)])
    assert B.rank()==2 and B*s.Matrix([1,2,-4])==s.zeros(B.rows,1)
    A=Q[0]+2*Q[1]-4*Q[2]
    for a in I:
        v=s.Matrix([int(i==a)*k[j] for i,j in product(I,repeat=2)])
        assert A*v==s.zeros(16,1)
    return dict(k=k,signature=g,ward_rank=B.rank(),symbol_rank=A.rank(),kernel=16-A.rank())
def rotations(g):
    for i,j in product(I,repeat=2):
        if i<j:
            a=s.zeros(4)
            a[i,j]=g[i]
            a[j,i]=-g[j]
            yield a.reshape(16,1)
if __name__=='__main__':
    rows=[symbol(k,g) for g in [[1]*4,[-1,1,1,1]] for k in [[1,0,0,0],[1,1,0,0],[2,3,4,-1]]]
    assert [r['kernel'] for r in rows]==[10,10,10,10,12,10]
    print(json.dumps(rows))
