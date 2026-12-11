#!/usr/bin/env python3
"""Semidefinite distance-three diagnostic in the selected 10D carrier space.
Numerical relaxation, not an exact dual certificate.
"""
import cvxpy as cp,numpy as np,itertools as it
from toe_20261211_all_frame_exact_carrier import A,F
n=10
rho=cp.Variable((n,n),hermitian=True)
a=A.reshape(len(A),n*n)
problem=cp.Problem(cp.Minimize(cp.sum_squares(cp.real(a@cp.reshape(cp.transpose(rho),(n*n,),order='C')))),[rho>>0,cp.trace(rho)==1])
problem.solve(solver='SCS',eps=1e-7,max_iters=10000)
print('first moment minimum',problem.status,problem.value,'eig',np.linalg.eigvalsh(rho.value),flush=True)
S=sum(np.kron(x,x) for x in A)
pairs=list(it.combinations_with_replacement(range(n),2));J=np.zeros((n*n,len(pairs)))
for j,(a,b) in enumerate(pairs):
 J[a*n+b,j]=1 if a==b else 1/np.sqrt(2)
 if a!=b:J[b*n+a,j]=1/np.sqrt(2)
T=J.T@S@J
print('two-copy symmetric spectrum',np.linalg.eigvalsh(T)[:10],flush=True)
# Explicit real-block SDP, avoiding complex partial_transpose
# canonicalization. The earlier unconstrained least-squares residual
# combined normalization penalty with the compression objective. It is
# NOT a normalized pure-state upper bound. Normalize explicitly below.
# Both complex and real-block PPT formulations agree near 4/3.
from scipy.sparse import coo_matrix
from scipy.optimize import least_squares
from toe_20261211_all_frame_exact_carrier import fun,jac
rng=np.random.default_rng(42);best=None
for _ in range(12):
 v=rng.normal(size=20);v/=np.linalg.norm(v)
 ans=least_squares(fun,v,jac=jac,max_nfev=250,ftol=1e-10,xtol=1e-10,gtol=1e-10)
 c=ans.x[:10]+1j*ans.x[10:];c/=np.linalg.norm(c)
 val=sum(float(np.vdot(c,x@c).real)**2 for x in A)
 if best is None or val<best[0]:best=(val,c)
upper,c=best;zz=J.T@np.kron(c,c);zz=np.outer(zz,zz.conj())
assert np.isclose(np.trace(T@zz).real,upper)
w=J@zz@J.T;pt=lambda w:w.reshape(n,n,n,n).transpose(0,3,2,1).reshape(n*n,n*n)
assert min(np.linalg.eigvalsh(pt(w)))>-1e-10
print('explicit pure PPT feasible upper bound',upper,flush=True)
m=len(pairs);D=n*n
rr=cp.Variable((m,m),symmetric=True);ii=cp.Variable((m,m))
lift=lambda r,i:cp.bmat([[r,-i],[i,r]])
WR=J@rr@J.T;WI=J@ii@J.T
ids=np.arange(D*D).reshape(n,n,n,n).transpose(0,3,2,1).ravel()
Pmat=coo_matrix((np.ones(D*D),(np.arange(D*D),ids)),shape=(D*D,D*D)).tocsr()
PT=lambda w:cp.reshape(Pmat@cp.reshape(w,(D*D,),order='C'),(D,D),order='C')
C1=lift(rr,ii)>>0;C2=lift(PT(WR),PT(WI))>>0
cons=[ii+ii.T==0,C1,C2,cp.trace(rr)==1]
obj=cp.sum(cp.multiply(T.real.T,rr))-cp.sum(cp.multiply(T.imag.T,ii))
P=cp.Problem(cp.Minimize(obj),cons)
# Assign feasible upper witness and inspect the actual constraint values.
rr.value=zz.real;ii.value=zz.imag
print('real-block witness objective',obj.value,'PSD violations',C1.violation(),C2.violation(),flush=True)
assert abs(obj.value-upper)<1e-9 and C1.violation()<1e-8 and C2.violation()<1e-8
P.solve(solver='SCS',eps=2e-6,max_iters=8000,verbose=False)
print('real-block PPT relaxation',P.status,P.value,flush=True)
assert P.value<=upper+1e-4
if rr.value is not None:
 z=rr.value+1j*ii.value;w=J@z@J.T
 print('primal residuals',np.trace(z),min(np.linalg.eigvalsh(z)),min(np.linalg.eigvalsh(pt(w))))
 # convert real-block dual into complex PSD multiplier
 D2=C2.dual_value
 Wd=D2[:D,:D]+D2[D:,D:]+1j*(D2[D:,:D]-D2[:D,D:])
 Wd=(Wd+Wd.conj().T)/2
 e,u=np.linalg.eigh(Wd);Wd=(u*np.maximum(e,0))@u.conj().T
 lower=min(np.linalg.eigvalsh(T-J.T@pt(Wd)@J))
 print('independently recomputed numerical dual lower bound',lower,'dual PSD min',min(np.linalg.eigvalsh(Wd)),flush=True)
 assert lower<=upper+1e-6
print('PASS numerical relaxation with pure feasible control; not exact algebraic dual certificate')
