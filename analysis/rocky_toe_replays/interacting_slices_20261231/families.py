import numpy as np
from itertools import product
def rays():
    a=np.eye(3)-np.ones((3,3))/3
    W=np.exp(2j*np.pi/3)
    for k,p,i,j in product(range(3),repeat=4):
        v=np.zeros((3,3),complex)
        v[p]=a[i]*W**(p*k)
        v[(p+1)%3]=-a[j]*W**((p+1)*k)
        yield v.flatten()
V=np.array(list(rays()))
G=V.conj()@V.T*.75
def test():
    ranks=[int(np.linalg.matrix_rank(G**d,tol=1e-7)) for d in range(1,7)]
    assert ranks==[6,21,44,66,78,81]
    assert all(np.allclose(X.T@X.conj(),6*np.eye(9)-2*np.kron(np.eye(3),np.ones((3,3)))) for X in np.split(V,3))
    # X_i Y_j Z_k. Cancel shared axes modulo 3 with phases (0,a,b).
    table={}
    for a,b in product(range(3),repeat=2):
        f=[0,a,b]
        triples=[(i,j,k) for i,j,k in product(range(3),repeat=3)
                 if (f[i]-f[k])%3==0 and (f[i]+i-f[j]-j)%3==0 and (f[j]+2*j-f[k]-2*k)%3==0]
        assert all((i,i,i) in triples for i in range(3))
        table[str((a,b))]=[t for t in triples if len(set(t))>1]
    assert sorted(map(len,table.values()))==[0]*3+[1]*6
    assert len({v[0] for v in table.values() if v})==6
    # Equal amplitude per matching phase assignment, with one phase per family.
    import sympy as s
    r=s.symbols('r',real=True)
    def Y(h):
        return s.Matrix(3,3,lambda i,j:h[(-i-j)%3]*(r if i==j else 1))
    A=Y([1,2,3]);B=Y([1,s.I,2])
    H=A*A.H;K=B*B.H
    D=s.factor((H*K-K*H).det())
    assert (H*K-K*H).subs(r,1)==s.zeros(3)
    assert D.subs(r,9)!=0
    return dict(ranks=ranks,mixed=table,example_commutator_det=str(D),at_nine=str(D.subs(r,9)))
if __name__=='__main__':print(test())
