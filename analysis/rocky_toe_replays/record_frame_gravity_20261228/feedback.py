"""Does varying the record-selected clock preserve the full vacuum symbol?"""
import sympy as s,json
from itertools import combinations_with_replacement as pairs
from select_form import invariants
idx=list(pairs(range(4),2))
eta=s.diag(-1,1,1,1)
t=s.eye(4)[:,0]
def run(K):
    k=s.Matrix(K)
    x=s.symbols('x:10')
    B=s.zeros(4)
    for a,(i,j) in zip(x,idx):B[i,j]=B[j,i]=a
    def lift(W):
        # W = delta(sqrt(-g)g^-1), solve for metric variation, split symmetrically
        dg=eta*(eta*W).trace()/2-eta*W*eta
        return eta*dg/2
    def action(W):
        return s.hessian(invariants(lift(W),k,list(eta.diagonal())).dot(s.Matrix([1,2,-4])),x)
    def delta(d):
        u=B*t+d
        return B-2*(u*t.T+t*u.T-(B[0,0]+2*d[0])*t*t.T)
    fixed=delta(s.zeros(4,1))
    live=delta(-k*(k.dot(B*t)/k.dot(k)))
    P=s.Matrix([live[i,j] for i,j in idx]).jacobian(x)
    Q=action(B)
    assert P.T*Q*P==action(live)
    # rank of full gauge span and extra observable polarizations
    D=s.zeros(10,4)
    for i in range(4):
        v=s.eye(4)[:,i]
        W=eta*k.dot(v)-v*k.T*eta-eta*k*v.T
        D[:,i]=s.Matrix([W[a,b] for a,b in idx])
    assert Q*D==s.zeros(10,4)
    kin=P.T*Q*P
    reachable=P*s.Matrix.hstack(*kin.nullspace())
    physical=reachable.row_join(D).rank()-D.rank()
    source=s.Matrix([k[i]*t[j]+k[j]*t[i] for i,j in idx])
    # diagonal entry of k_(mu t_nu) is counted once
    source[0]=k[0]
    hidden=(P.T*source).is_zero_matrix
    if hidden:
        assert (D.T*source).is_zero_matrix and Q.row_join(source).rank()==Q.rank()
        assert (Q*P).row_join(source).rank()>(Q*P).rank()
    return dict(hidden_source=bool(hidden),k=K,map_rank=P.rank(),fixed=action(fixed).rank(),live=kin.rank(),
                metric_mod_gauge=physical,non_Einstein=(Q*reachable).rank())
if __name__=='__main__':
    out=[run(k) for k in ([1,0,0,0],[0,1,0,0],[2,3,4,1],[1,1,0,0],[5,3,4,0])]
    print(json.dumps(out,indent=2))
