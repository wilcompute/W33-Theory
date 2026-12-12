"""Local flat multi-time canonical connection for interacting tensor+scalar comparator.
Exact Poisson identity and nonlinear lattice verification; not Einstein dynamics."""
import numpy as np
import sympy as sp
from itertools import product
import json

def symbolic():
    n=3
    q=sp.Matrix(sp.symbols('q:3'));p=sp.Matrix(sp.symbols('p:3'));t=sp.Matrix(sp.symbols('t:3'))
    V=[(q[(i+1)%n]-q[i])**2/2+q[i]**4/4 for i in range(n)]
    W=sum(t[i]*V[i] for i in range(n));r=p+sp.Matrix([sp.diff(W,z) for z in q])
    A=[V[i]+r[i]**2/2 for i in range(n)]
    def pb(f,g):return sum(sp.diff(f,q[i])*sp.diff(g,p[i])-sp.diff(f,p[i])*sp.diff(g,q[i]) for i in range(n))
    checks=[]
    for i,j in product(range(n),repeat=2):
        assert sp.expand(pb(A[i],A[j])-sp.diff(A[j],t[i])+sp.diff(A[i],t[j]))==0
        if i<j:checks.append(str(sp.expand(pb(A[i],A[j]))))
    # Pullback to invariant initial data: q0=q-t*r, p0=r.
    for i,j in product(range(n),repeat=2):
        for z in (q[i]-t[i]*r[i],r[i]):
            assert sp.expand(sp.diff(z,t[j])+pb(z,A[j]))==0
    return dict(exact_flat_pairs=9,nonzero_matter_bracket_example=checks[0],relational_invariant_checks=18)

def test(N):
    n=N**3;d=7*n
    coords=list(product(range(N),repeat=3));ix={x:i for i,x in enumerate(coords)}
    D=[]
    for a in range(3):
        Q=-np.eye(n)
        for i,x in enumerate(coords):
            y=list(x);y[a]=(y[a]+1)%N;Q[i,ix[tuple(y)]]=1
        D.append(Q)
    # symmetric tensor coordinates orthonormal wrt trace: offdiag basis /sqrt2.
    I=np.eye(3);basis=[np.outer(I[a],I[a]) for a in range(3)]+[(np.outer(I[a],I[b])+np.outer(I[b],I[a]))/np.sqrt(2) for a,b in ((0,1),(0,2),(1,2))]
    eps=np.zeros((3,3,3),int)
    for a,b,c in product(range(3),repeat=3):
        if len({a,b,c})==3:eps[a,b,c]=(-1)**((a>b)+(a>c)+(b>c))
    B=np.zeros((n,6,d));Grad=np.zeros((n,3,d))
    # double curl B_ab=epsilon_aij epsilon_bkl D_i D_k h_jl.
    for x,y,a,b in product(range(6),range(6),range(3),range(3)):
        z=np.einsum('ij,ip,jq,pq->',basis[x],eps[:,a,:],eps[:,b,:],basis[y])
        if abs(z)>1e-14:B[:,x,y*n:(y+1)*n]+=z*(D[a]@D[b])
    for a in range(3):Grad[:,a,6*n:]=D[a]
    rng=np.random.default_rng(20261212+N)
    # Gauge shift D_i xi_j+D_j xi_i must be annihilated by curvature.
    xi=rng.normal(size=(3,n));gauge=np.zeros((6,n))
    for j,b in enumerate(basis):
        for a,k in product(range(3),repeat=2):gauge[j]+=b[a,k]*(D[a]@xi[k]+D[k]@xi[a])
    assert np.max(abs(B@np.r_[gauge.ravel(),np.zeros(n)]))<1e-12
    # Local kinetic DeWitt quadratic + scalar kinetic.
    K=np.eye(7);K[:3,:3]-=.5
    q=rng.normal(scale=.2,size=d);p=rng.normal(scale=.2,size=d);tau=rng.normal(scale=.1,size=n)
    L=np.concatenate([B,Grad],axis=1)
    # local potential V_i = .5 |L_i q|²+.1/4 |L_i q|^4
    z=L@q;V=.5*(z*z).sum(1)+.025*(z**4).sum(1)
    grad=np.einsum('ird,ir->id',L,z+.1*z**3)
    Wgrad=tau@grad
    Hess=np.einsum('i,ir,ira,irb->ab',tau,1+.3*z*z,L,L,optimize=True)
    r=p+Wgrad
    Vp=np.zeros((n,d))
    for i in range(n):
        ids=np.arange(7)*n+i;Vp[i,ids]=K@r[ids]
    Vq=grad+Vp@Hess
    # A_i=V_i+1/2 r_i^T K r_i; d_tau_j A_i=Vp_i·grad V_j
    dt=Vp@grad.T;PB=Vq@Vp.T-Vp@Vq.T
    flat=PB-dt.T+dt
    assert np.max(abs(flat))<1e-10
    naive=np.zeros_like(Vp)
    for i in range(n):
        ids=np.arange(7)*n+i;naive[i,ids]=K@p[ids]
    naivepb=grad@naive.T-naive@grad.T
    assert np.max(abs(naivepb))>1e-5
    # Independent finite difference of time derivative at fixed phase point.
    def A(t):
        rr=p+t@grad
        return V+np.array([.5*rr[np.arange(7)*n+i]@K@rr[np.arange(7)*n+i] for i in range(n)])
    ep=1e-6;j=3;u=np.eye(n)[j];err=np.max(abs((A(tau+ep*u)-A(tau-ep*u))/(2*ep)-dt[:,j]))
    assert err<1e-8
    # Symplectic map from invariant variables (Q,P) via drift then potential kick.
    q0=q.copy();r0=r.copy()
    for i in range(n):
        ids=np.arange(7)*n+i;q0[ids]-=tau[i]*(K@r[ids])
    # reconstruct exactly
    qr=q0.copy()
    for i in range(n):
        ids=np.arange(7)*n+i;qr[ids]+=tau[i]*(K@r0[ids])
    pr=r0-Wgrad
    assert np.max(abs(qr-q))<1e-14 and np.max(abs(pr-p))<1e-14
    return dict(N=N,sites=n,canonical_field_pairs=d,flat_constraint_residual=float(np.max(abs(flat))),
        naive_constraint_defect=float(np.max(abs(naivepb))),time_derivative_error=float(err),
        gauge_double_curl_residual=float(np.max(abs(B@np.r_[gauge.ravel(),np.zeros(n)]))),
        Hessian_symmetry_residual=float(np.max(abs(Hess-Hess.T))))
if __name__=='__main__':print(json.dumps(dict(symbolic=symbolic(),lattice=[test(2),test(3),test(4)],
    scope='local flat canonical connection, arbitrary supplied split kinetic and curvature potential; pullback of physical constraints possible, not derivation of nonlinear Einstein dynamics or universal coupling'),indent=2))
