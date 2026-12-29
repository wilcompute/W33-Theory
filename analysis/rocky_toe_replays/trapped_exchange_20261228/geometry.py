"""Exact drift-free volume and a compact E6 subgroup orbit."""
import sympy as s
import numpy as np,json
from itertools import combinations
from math import prod

def simplex(d):
    P=[s.Matrix([(i+2)**(j+1)+j-7 for j in range(d)]) for i in range(d+3)]
    w=[s.Rational(i+1,sum(range(1,len(P)+1))) for i in range(len(P))]
    mean=sum((a*x for a,x in zip(w,P)),s.zeros(d,1))
    cov=sum((a*(x-mean)*(x-mean).T for a,x in zip(w,P)),s.zeros(d))
    def moment(indices):
        return sum(prod(w[i] for i in I)*s.Matrix([[1]+[P[i][j] for j in indices] for i in I]).det()**2 for I in combinations(range(len(P)),len(indices)+1))
    assert moment(range(d))==cov.det()>0
    # reconstruct inverse from signed complementary minors
    rows=[s.Matrix([[1]+list(P[i]) for i in I]) for I in combinations(range(len(P)),d)]
    A=s.zeros(d)
    for I,B in zip(combinations(range(len(P)),d),rows):
        u=s.Matrix([(-1)**j*B[:,[k for k in range(d+1) if k!=j+1]].det() for j in range(d)])
        A+=prod(w[i] for i in I)*u*u.T
    assert A*cov==s.eye(d)*cov.det()
    return str(cov.det())

def cubic(y):
    a,b,c=y.reshape(3,3,3)
    return sum(np.linalg.det(t) for t in (a,b,c))-np.trace(a@b@c)
def orbit():
    I=np.eye(3)
    R=[np.outer(I[i-2],I[i-1]) for i in range(3)]
    F=np.array([np.kron([1,2,3],(.8*r-.6*r.T).flatten()) for r in R]).T/np.sqrt(14)
    assert np.allclose(F.T@F,I)
    Z=np.zeros((3,3))
    generators=[(r-r.T,Z,Z) for r in R]+[(Z,1j*np.diag([1,-1,0]),Z)]
    def action(y,g,finite=False):
        a,b,c=y.reshape(3,3,3)
        u,v,w=g
        if finite:return np.array([u@a@v.conj().T,v@b@w.conj().T,w@c@u.conj().T]).flatten()
        return np.array([u@a-a@v,v@b-b@w,w@c-c@u]).flatten()
    H=np.array([(np.eye(27)-F@F.T)@np.array([action(y,g) for y in F.T]).T for g in generators])
    Q=np.einsum('aki,bkj->abij',H.conj(),H)
    G=np.trace(Q,axis1=2,axis2=3).real/3
    T=np.array([Q[i,j]-Q[j,i] for i,j in combinations(range(4),2)])
    C=np.vstack([np.kron(I,t)-np.kron(t.T,I) for t in T])
    assert np.linalg.matrix_rank(C)==8 and np.linalg.eigvalsh(G)[0]>.001
    def expm(g):
        w,v=np.linalg.eigh(1j*g)
        return (v*np.exp(-1j*w))@v.conj().T
    x=np.array([1,2,3])
    y=F@x
    for g in generators:y=action(y,list(map(expm,g)),True)
    assert abs(cubic(y)-18*(.8**3-.6**3)*6/14**1.5)<1.e-12
    defect=max(abs(sum((t@x)/x)*cubic(F@x)) for t in T)
    assert defect>.001
    return dict(metric_eigenvalues=np.linalg.eigvalsh(G).tolist(),commutant_dimension=9-int(np.linalg.matrix_rank(C)),cubic_derivative=defect,cubic=cubic(y).real)
def order():
    A=s.Matrix([[1,1],[0,1]])
    B=s.diag(2,1)
    def cov(M):return (s.eye(2)+M*M.T)/2
    return [str(cov(M).det()) for M in (A*B,B*A)]
if __name__=='__main__':
    print(json.dumps(dict(simplex=[simplex(i) for i in range(1,6)],order=order(),orbit=orbit()),indent=2))
