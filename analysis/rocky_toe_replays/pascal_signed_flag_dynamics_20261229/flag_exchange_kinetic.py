"""Finite seven-flag kinetic obstruction and controlled local polynomial synthesis."""
import numpy as np,itertools,json,math
from pathlib import Path
from scipy.linalg import expm
rng=np.random.default_rng(20261229)
D=3;n=7;eta=.12
B=[]
for i,j in itertools.combinations_with_replacement(range(3),2):
    a=np.zeros((3,3));a[i,j]=a[j,i]=1 if i==j else 1/np.sqrt(2);B.append(a)
B=np.array(B)
G=np.concatenate([(np.eye(3)-eta*B.sum(axis=0))[None,:,:],np.eye(3)[None,:,:]+eta*B])
L=np.einsum('aij,bij->ba',G[1:]-G[0],B)
def mat(P):return np.einsum('a,aij->ij',P,B)
def gmat(p):return np.einsum('a,aij->ij',p,G)
def kinetic(g,P):
    X=mat(P)@g
    return float(np.trace(X@X)-.5*np.trace(X)**2)
def Qform(g):
    return np.array([[np.trace(a@g@b@g)-.5*np.trace(a@g)*np.trace(b@g) for b in B] for a in B])
D0=np.linalg.inv(L.T)
def phase_form(g):return D0.T@Qform(g)@D0
# fixed chart centre: one-copy signed edge exchange plus stationarity
p0=np.ones(n)/n
q=phase_form(np.eye(3));W=np.zeros((n,n))
for a in range(1,n):
    W[0,a]=W[a,0]=q[a-1].sum()
    for b in range(a+1,n):W[a,b]=W[b,a]=-q[a-1,b-1]
JJ=W/np.sqrt(p0[:,None]*p0[None,:]);H=np.diag(JJ.sum(axis=1))-JJ
assert np.max(abs(H@np.sqrt(p0)))<1e-12
def f(p,phi,A=H):
    z=np.sqrt(p)*np.exp(1j*np.r_[0.,phi]);return np.vdot(z,A@z).real
def hessian(p,A):
    w=-A*np.sqrt(p[:,None]*p[None,:]);np.fill_diagonal(w,0)
    return (np.diag(w.sum(axis=1))-w)[1:,1:]
assert np.max(abs(hessian(p0,H)-q))<1e-10
eig=np.linalg.eigvalsh(H);assert sum(eig< -1e-6)==1 and sum(eig>1e-6)==5
def eval_synth(p,theta,m):
    # j_a/2 = sqrt(p0 pa) sin(theta_a)
    def sqinv(x):return sum(math.comb(2*k,k)/4**k*(1-x)**k for k in range(m+1))
    est=np.sqrt(p[0]*p[1:])*np.sin(theta)*sqinv(p[0])*np.array([sqinv(a) for a in p[1:]])
    return kinetic(gmat(p), D0@est)
# exact implementation for m=0 at 4 independent replicas by factorized expectations:
# use J_a=(|0><a|-|a><0|)/(2i), expectation sqrt(p0 pa) sin(theta_a)
# metric operator entries Ghat_ij diagonal with G_a, construct product polynomial of degree4.
jops=[]
for a in range(1,n):
    J=np.zeros((n,n),complex);J[0,a]=1/(2j);J[a,0]=-1/(2j);jops.append(J)
def moment(p,ph):
    z=np.sqrt(p)*np.exp(1j*np.r_[0,ph]);return z,[np.vdot(z,J@z).real for J in jops]
# Explicit 7^4 actual 2401-dimensional lifted operator at fixed g via factorized sum.
# Construct full polynomial kinetic H0 on four flags; use sparse Kronecker of two J linear combinations and two diagonal G's. Rather than full 2401² dense, apply each term directly.
Mops=np.einsum('ab,bij->aij',D0.T,B) # P as sum of s_b M_b; M_b=sum_i D0[i,b] B_i.
def exact_four_copy_expectation(p,theta):
    z,j=moment(p,theta)
    # First 2 copies index a,b currents; last 2 copies populations k,l.
    return sum(j[a]*j[b]*p[k]*p[l]*(np.trace(Mops[a]@G[k]@Mops[b]@G[l])-.5*np.trace(Mops[a]@G[k])*np.trace(Mops[b]@G[l])) for a in range(6) for b in range(6) for k in range(n) for l in range(n))
# Test actual low-degree tensor-product operator expectation via above factorization; factors are exact Hermitian.
rows=[]
for k in range(32):
    p=.08+(1-.08*n)*rng.dirichlet(np.full(n,3.))
    P=rng.normal(size=6);P/=np.linalg.norm(P);P*=.03
    theta=L.T@P
    z,j=moment(p,theta)
    assert max(abs(np.array(j)-np.sqrt(p[0]*p[1:])*np.sin(theta)))<1e-14
    target=kinetic(gmat(p),P)
    sin_target=kinetic(gmat(p),D0@np.sin(theta))
    errs=[abs(eval_synth(p,theta,m)-sin_target) for m in (0,4,12,32,64)]
    if k<4:assert abs(exact_four_copy_expectation(p,theta)-eval_synth(p,theta,0))<1e-15
    rows.append(dict(min_p=float(min(p)),target=target,sine_regularized=sin_target,synthesis_errors=errs,fixed_H_hessian_error=float(np.linalg.norm(hessian(p,H)-phase_form(gmat(p)))) ))
# boundary contradiction: all phase directions associated with absent flag disappear in fixed H; target nonzero row.
br=[]
for epsilon in (1e-1,1e-2,1e-3,1e-4,1e-6,1e-8):
    p=np.full(n,(1-epsilon)/(n-1));p[1]=epsilon
    aa=hessian(p,H);bb=phase_form(gmat(p))
    br.append(dict(epsilon=epsilon,finite_H_row=float(np.linalg.norm(aa[0])),ADM_row=float(np.linalg.norm(bb[0]))))
assert br[-1]['finite_H_row']<.01*br[-1]['ADM_row']
# exact center small-angle dispersion check actual one-copy quantum evolution.
traj=[]
for scale in [0.02,.01,.005,.0025]:
    v=rng.normal(size=6);v/=np.linalg.norm(v);theta=L.T@(scale*v)
    z=np.sqrt(p0)*np.exp(1j*np.r_[0.,theta])
    t=.003;z1=expm(-1j*t*H)@z
    exact=f(p0,theta);approx=kinetic(np.eye(3),scale*v)
    traj.append(dict(scale=scale,exact=exact,quadratic=approx,quartic_scaled_error=float(abs(exact-approx)/scale**4),unitarity=float(abs(np.vdot(z1,z1).real-1)),energy_drift=float(abs(np.vdot(z1,H@z1).real-exact))))
out=dict(center_eigenvalues=eig.tolist(),nonzero_edges=int(np.count_nonzero(np.triu(abs(W)>1e-10,1))),positive_edges=int(np.count_nonzero(np.triu(W>1e-10,1))),negative_edges=int(np.count_nonzero(np.triu(W< -1e-10,1))),max_center_error=float(np.max(abs(hessian(p0,H)-q))),theta_target_condition=float(np.linalg.cond(q)),tests=rows,boundary=br,trajectory=traj)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
