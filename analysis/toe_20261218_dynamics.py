from toe_20261218_schlafli_transport import H,P,E,W
from pathlib import Path
import numpy as np,json
from scipy.optimize import minimize
from scipy.sparse.linalg import eigsh,LinearOperator
from scipy.linalg import block_diag
def algebra():
    # Twice edge and complementary hopping compressed to the frame spaces.
    # Z acts by block projection P_i on arbitrary ambient vectors.
    # Compute in an orthonormal basis of their direct sum.
    F=np.linalg.eigh(H)[1][:,:,-5:].transpose(0,2,1).reshape(135,-1)
    b=F@F.T
    a=b*np.kron(E,np.ones((5,5)))
    c=b-np.eye(135)-a
    assert np.allclose(a@c,c@a)
    v=np.linalg.eigh(a+3*c)[1]
    pairs=np.stack([np.diag(v.T@m@v) for m in (a,c)],axis=1)
    d,n=np.unique(pairs.round(7),axis=0,return_counts=True)
    print(d,n)
    # Exact integer ambient certificate via block identities.
    # Use H_i/72 on the output only. Restrict the input to im H_j.
    B=~E & ~np.eye(27,dtype=bool)
    for i in range(27):
        for k in range(27):
            cross=H[i]@(H[E[i]&B[k]].sum(0)-H[B[i]&E[k]].sum(0))@H[k]
            assert not cross.any()
    return dict(pairs=d.tolist(),multiplicity=n.tolist())
Z=(H-P).reshape(27,-1)
basis=np.linalg.svd(Z,full_matrices=False)[2][:20].reshape(-1,40,40)
B=P/72
def matrix(x):return (x@basis.reshape(20,-1)).reshape(-1,40,40)
def proj(X):return X.reshape(-1,1600)@basis.reshape(20,-1).T
def solve(t,n,L):
    i=np.flatnonzero(W@W[0]==t)[0]
    v=proj(H[[0,i]]/72-B)
    step=2*L/n
    d=(H[i]-H[0])/72
    rate=np.linalg.norm(d@d)/np.linalg.norm(d)
    u=1/(1+np.exp(-np.linspace(-L,L,n+1)*rate))
    init=v[0]+u[:,None]*(v[1]-v[0])
    def chain(z):return np.vstack([v[0],z.reshape(-1,20),v[1]])
    def fun(z):
        x=chain(z)
        A=B+matrix(x[1:-1])
        R=A@A-A
        diff=np.diff(x,axis=0)
        return (np.sum(diff**2)/step+step*np.sum(R**2))/2,(-np.diff(diff,axis=0)/step+step*proj(2*A@R-R)).ravel()
    opt=minimize(fun,init[1:-1].ravel(),jac=True,method='L-BFGS-B',options=dict(ftol=1e-13,gtol=1e-8,maxiter=500))
    x=chain(opt.x)
    A=B+matrix(x[1:-1])
    R=A@A-A
    def hess(z):
        y=z.reshape(-1,20)
        D=matrix(y)
        T=A@D+D@A-D
        return ((2*y-np.roll(y,1,0)-np.roll(y,-1,0)+np.vstack([y[-1],np.zeros_like(y[1:-1]),y[0]]))/step**2+proj(A@T+T@A-T+D@R+R@D)).ravel()
    modes=eigsh(LinearOperator((opt.x.size,)*2,matvec=hess,dtype=float),k=3,which='SA',return_eigenvectors=False,v0=np.random.default_rng(44).normal(size=opt.x.size)) if n==80 else []
    eig=np.linalg.eigvalsh(A)
    row=dict(overlap=t,n=n,L=L,stationary=bool(opt.success),S=opt.fun,straight=np.linalg.norm(d)*np.linalg.norm(d@d)/6,
        residual=np.max(abs(opt.jac))/step,lowest=eig.min(),gap=np.min(eig[:,-5]-eig[:,-6]),modes=sorted(modes))
    print(row,flush=True)
    return row
out=dict(hopping=algebra(),paths=[solve(t,n,12) for t in (6,8) for n in (80,160,320)])
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
