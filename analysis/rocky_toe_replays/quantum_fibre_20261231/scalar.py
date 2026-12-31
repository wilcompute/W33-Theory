"""Rational massless scalar action and the remaining inertial direction on the flat star."""
from spacetime import test,s,subsets,it,json
def compute():
    data=test(42)
    X=s.Matrix(data['vertices'])
    eta=s.diag(-1,1,1,1)
    def action(cell,Z):
        J=s.Matrix.vstack(*[Z.row(k)-Z.row(cell[0]) for k in cell[1:]])
        A=s.zeros(4,6)
        for i,k in enumerate(cell[1:]):A[i,k]=1;A[i,cell[0]]=-1
        return abs(J.det())/24*A.T*(J*eta*J.T).inv()*A
    coarse=action(range(5),X)
    cells=[[j for j in range(6) if i!=j] for i in range(5)]
    r=[]
    for weights in ([1,1,1,1,1],[2,1,1,1,1],[1,2,3,4,5]):
        w=s.Matrix(weights)/sum(weights)
        Z=X[:5,:].col_join(w.T*X[:5,:])
        A=sum((action(c,Z) for c in cells),s.zeros(6,6))
        b=(-w).col_join(s.ones(1,1))
        assert A-coarse==A[5,5]*b*b.T and A[5,5]!=0
        assert A[:5,:5]-A[:5,5]*A[5,:5]/A[5,5]==coarse[:5,:5]
        r.append(dict(weights=weights,pivot=str(A[5,5])))
    return r
if __name__=='__main__':print(json.dumps(compute(),indent=2))
