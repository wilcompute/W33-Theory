"""Exact selection of the linear spatial curl symbol on the real spin-two module."""
from itertools import permutations,product,combinations
import sympy as s
B=[s.diag(1,-1,0),s.diag(0,1,-1)]
for i,j in combinations(range(3),2):
    A=s.zeros(3)
    A[i,j]=A[j,i]=1
    B.append(A)
def coeff(T):return s.Matrix([T[0,0],-T[2,2],T[0,1],T[0,2],T[1,2]])
M=s.Matrix(5,5,lambda i,j:(B[i]*B[j]).trace())
def operator(f):return s.Matrix.hstack(*(coeff(f(b)) for b in B))
def rot(R):return operator(lambda T:R*T*R.T)
def act(p):
    a,b,c=p
    J=s.Matrix([[0,-c,b],[c,0,-a],[-b,a,0]])
    return operator(lambda T:J*T-T*J)
def symb(p,A):return sum((x*a for x,a in zip(p,A)),s.zeros(5))
def divergence(p):
    return s.Matrix.hstack(*(b*p for b in B))
def check():
    E=s.eye(3)
    K=[]
    for i,j in combinations(range(5),2):
        F=s.zeros(5)
        F[i,j]=1
        F[j,i]=-1
        K.append(M.inv()*F)
    basis=[[k if j==i else s.zeros(5) for j in range(3)] for i in range(3) for k in K]
    gen=[s.Matrix([[0,-1,0],[1,0,0],[0,0,1]]),s.Matrix([[0,0,1],[1,0,0],[0,1,0]])]
    def column(U):
        r=[]
        for R in gen:
            D=rot(R)
            for i in range(3):
                r.extend(D*U[i]-symb(R[:,i],U)*D)
        return s.Matrix(r)
    L=s.Matrix.hstack(*map(column,basis))
    ker=L.nullspace()
    assert len(ker)==2
    def tt(U,p):
        D=divergence(p)
        return (D*symb(p,U)*s.Matrix.hstack(*D.nullspace())).reshape(6,1)
    def rank(p):
        return s.Matrix.hstack(*(tt(A,p) for A in basis))*s.Matrix.hstack(*ker)
    points=[s.Matrix(v) for v in [(1,0,0),(1,1,0),(1,1,1),(1,2,3)]]
    ranks=[rank(p).rank() for p in points]
    A=[act(E[:,i]) for i in range(3)]
    assert column(A).is_zero_matrix and all((a.T*M+M*a).is_zero_matrix for a in A)
    for p in points:
        D=divergence(p);F=s.Matrix.hstack(*D.nullspace())
        assert D.rank()==3 and tt(A,p).is_zero_matrix
        assert (act(p)**2*F+4*p.dot(p)*F).is_zero_matrix
    assert max(ranks)==1
    return dict(unknowns=30,covariance_rank=L.rank(),allowed=2,additional_ranks=ranks,remaining=1)
if __name__=='__main__':
    import json
    print(json.dumps(check(),indent=2))
