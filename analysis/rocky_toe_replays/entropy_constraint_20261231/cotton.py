import sympy as s
from itertools import combinations_with_replacement
def test():
    k=s.Matrix(s.symbols('x y z'))
    G=4*s.eye(3)-s.ones(3)
    pairs=list(combinations_with_replacement(range(3),2))
    out=[]
    for n in range(4):
        mon=[s.prod(k[i] for i in p) for p in combinations_with_replacement(range(3),n)]
        u=s.symbols('a:'+str(6*len(mon)))
        M=s.zeros(3)
        for j,(i,l) in enumerate(pairs):
            M[i,l]=M[l,i]=sum(b*v for b,v in zip(u[j*len(mon):],mon))
        eq=[v for z in [*(M*k),s.trace(M*G)] for v in s.Poly(z,*k).coeffs()]
        A=s.linear_eq_to_matrix(eq,u)[0]
        out.append(len(u)-A.rank())
    assert out[:3]==[0]*3
    return out
if __name__=='__main__':print(test())
