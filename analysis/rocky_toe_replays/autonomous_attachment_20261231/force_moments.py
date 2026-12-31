#!/usr/bin/env python3
"""Certify static force susceptibility from finite exchange moments, and demonstrate exact infrared ambiguity."""
import json, itertools
from pathlib import Path
import numpy as np
import sympy as sp
from scipy.linalg import eigh
# Actual two-tetrahedron code shape matrices, orthonormalized from pairing Gram.
G=np.full((3,3),3.);np.fill_diagonal(G,9.)
AA=[np.array(x,float) for x in [[[-2,-1,-1],[0,0,1],[0,1,0]],[[0,0,1],[-1,-2,-1],[1,0,0]],[[0,1,0],[1,0,0],[-1,-1,-2]]]]
ev,u=eigh(G);M=(u*np.sqrt(ev))@u.T;A=[M@a@np.linalg.inv(M) for a in AA];I=np.eye(3)
Y=1j*(A[0]@A[1]-A[1]@A[0])/np.sqrt(3)
def op(n,i,a):
    v=np.array([[1.]])
    for j in range(n):v=np.kron(v,a if j==i else I)
    return v
n=4
H=sum((op(n,i,a)-op(n,i+1,a))@(op(n,i,a)-op(n,i+1,a))/6 for i in range(3) for a in A)
H=H+.04*op(n,1,Y)+.03*op(n,2,A[0]) # break accidental degeneracies, supplied fields
e,U=eigh(H);p=U[:,0];gap=e[1]-e[0];D=e[1:]-e[0]
assert gap>1e-6
probes=[op(n,0,A[0]),op(n,1,A[1]),op(n,2,Y),op(n,3,A[2])]
V=np.column_stack([U[:,1:].conj().T@a@p for a in probes])
exact=V.conj().T@(V/D[:,None])
metric=V.conj().T@(V/D[:,None]**2)
# Finite block moment Galerkin: K_r=span(V,DV,...,D^{r-1}V).
# Rescale D for well conditioned orthogonal Krylov generation.
Q=np.empty((len(D),0),complex);R=V.copy();results=[]
for r in range(1,19):
    R-=Q@(Q.conj().T@R);R-=Q@(Q.conj().T@R)
    q,sv,_=np.linalg.svd(R,full_matrices=False)
    q=q[:,sv>1e-11]
    if q.shape[1]==0:break
    Q=np.column_stack([Q,q])
    DQ=D[:,None]*Q
    X=Q@np.linalg.solve(Q.conj().T@DQ,Q.conj().T@V)
    low=V.conj().T@X;low=(low+low.conj().T)/2
    residual=V-D[:,None]*X
    upper=low+residual.conj().T@residual/gap
    assert np.linalg.eigvalsh(exact-low).min()>-1e-9
    assert np.linalg.eigvalsh(upper-exact).min()>-1e-9
    err=np.linalg.norm(exact-low);width=np.linalg.norm(upper-low)
    results.append(dict(round=r,rank=Q.shape[1],susceptibility_error=float(err),certified_width=float(width),max_metric_error=float(np.linalg.norm(metric-X.conj().T@X))))
    R=D[:,None]*q/D.max()
# exact static energy Hessian along normalized directions independent ED
rng=np.random.default_rng(82);errs=[]
for _ in range(12):
    x=rng.normal(size=4);x/=np.linalg.norm(x);W=sum(t*p for t,p in zip(x,probes))
    d=1e-4
    fd=(eigh(H+d*W,eigvals_only=True)[0]+eigh(H-d*W,eigvals_only=True)[0]-2*e[0])/d**2
    pred=-2*np.real(x@exact@x);errs.append(abs(fd-pred))
assert max(errs)<5e-4
# Exact indistinguishable inclusive moments up to degree m, moving very-low-energy pole.
# Use Lagrange interpolation evaluation at epsilon on nodes 1,...,m+1; signed
# perturbation dmu=delta_eps-sum_i l_i(eps) delta_i annihilates moments.
m=6;nodes=list(range(1,m+2));lam=sp.Symbol('z')
L=[sp.prod((lam-j)/sp.Integer(i-j) for j in nodes if i!=j) for i in nodes]
assert all(sp.expand(sum(i**k*l for i,l in zip(nodes,L))-lam**k)==0 for k in range(m+1))
# uniform bound |L_i(eps)| <= |L_i(0)|=binomial(m+1,i) on eps in [0,1].
# base weights |L_i(0)|+1 then add one fixed mass at epsilon with compensating subtraction.
base=[abs(l.subs(lam,0))+1 for l in L];N=sum(base)
orig=sum(w/sp.Integer(i) for i,w in zip(nodes,base))/N
amb=[]
for den in [10,100,1000,10000,1000000]:
    eps=sp.Rational(1,den);weights=[w-l.subs(lam,eps) for w,l in zip(base,L)]
    assert all(w>0 for w in weights)
    assert sum(weights)+1==N
    for k in range(m+1):assert sum(w*i**k for w,i in zip(weights,nodes))+eps**k==sum(w*i**k for w,i in zip(base,nodes))
    chi=(1/eps+sum(w/i for w,i in zip(weights,nodes)))/N
    g=(1/eps**2+sum(w/i**2 for w,i in zip(weights,nodes)))/N
    amb.append(dict(eps=str(eps),chi=float(chi),metric=float(g),chi_ratio=float(chi/orig)))
out=dict(model=dict(dimension=len(e),gap=float(gap),bandwidth=float(D[-1]),susceptibility_real=exact.real.tolist(),susceptibility_imag=exact.imag.tolist(),metric_real=metric.real.tolist(),metric_imag=metric.imag.tolist(),max_hessian_fd_residual=float(max(errs)),certificate=results),ambiguity=dict(matched_moments=m+1,total_weight=int(N),original_chi=str(orig),controls=amb))
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
