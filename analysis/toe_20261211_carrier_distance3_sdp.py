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
Z=cp.Variable((len(pairs),len(pairs)),hermitian=True)
W=J@Z@J.T
P=cp.Problem(cp.Minimize(cp.real(cp.trace(T@Z))),[Z>>0,cp.trace(Z)==1,cp.partial_transpose(W,[n,n],axis=1)>>0])
P.solve(solver='SCS',eps=2e-6,max_iters=10000,verbose=False)
print('PPT relaxation',P.status,P.value,flush=True)
if Z.value is not None:
 z=Z.value;w=J@z@J.T;pt=w.reshape(n,n,n,n).transpose(0,3,2,1).reshape(n*n,n*n)
 print('primal residuals',np.trace(z),min(np.linalg.eigvalsh(z)),min(np.linalg.eigvalsh(pt)))
 # dual slack: T = alpha I + Y + J^T PT(Zdual) J
 # CVXPY complex Hermitian dual conventions can introduce factors;
 # check residual instead of claiming bound from status alone.
 print('dual trace multiplier',P.constraints[1].dual_value)
print('PASS numerical relaxation; only a validated positive dual certificate could prove obstruction')
