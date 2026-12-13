"""Recover RG gradient metric and test a rigorous norm/trace stability certificate."""
from pathlib import Path
import sympy as s
import numpy as np
import json
from scipy.optimize import minimize
data=Path(__file__).resolve().parents[1]/'data'
j=json.loads((data/'toe_20261212_eight_invariant_rg_algebra.json').read_text(encoding='utf-8-sig'))
B=[list(map(s.Rational,v)) for v in j['beta_structure_constants']]
L=[s.Matrix(8,8,lambda k,l:B[8*i+l][k]) for i in range(8)]
g=s.symbols('g:36');G=s.zeros(8)
from itertools import combinations_with_replacement
for v,(a,b) in zip(g,combinations_with_replacement(range(8),2)):G[a,b]=G[b,a]=v
eq=[v for A in L for v in G*A-A.T*G]
ns=s.linear_eq_to_matrix(eq,g)[0].nullspace();print('metric solution dimension',len(ns),flush=True)
assert len(ns)==1
G=G.subs(dict(zip(g,ns[0])))
p=s.Matrix(list(map(s.Rational,j['fixed_points']['O120']['coefficients'])))
G=G*(s.Rational(3*120*122,128**2)/(p.T*G*p)[0])
assert all(v>0 for v in [G[:i,:i].det() for i in range(1,9)])
Ginv=G.inv()
# Fixed point equation <g,radial isotropic coupling> etc gives exact trace identities.
# Stable J requires each test vector q has q^T G(-I+2L(g))q >=0.
# Search convex dual certificate sum of normalized rank1 conditions.
Gn=np.array(G,float);ev,U=np.linalg.eigh(Gn);S=(U*np.sqrt(ev))@U.T;Si=(U/np.sqrt(ev))@U.T
Ls=np.array([S@np.array(A,float)@Si for A in L])
# Reparametrize g=Si y, norm(y)<=sqrt15.
M=np.einsum('ik,ijl->kjl',Si,Ls);M=(M+M.transpose(0,2,1))/2
def fun(y):return -np.linalg.eigvalsh(2*np.einsum('i,ijk->jk',y,M))[0]
sol=minimize(fun,np.zeros(8),constraints=[{'type':'ineq','fun':lambda y:15-y@y}],method='SLSQP',options={'maxiter':500,'ftol':1e-10})
# Simple trace criterion; bound on trace from universal fixed point norm.
t=s.Matrix([2*s.trace(A) for A in L]);trace_bound=(15*(t.T*Ginv*t)[0])
out=dict(metric=[[str(v) for v in G.row(i)] for i in range(8)],trace_bound_squared=str(trace_bound),
         max_min_eigenvalue_relaxation_estimate=float(-sol.fun),relaxation_success=bool(sol.success))
# Exact even subspace via linear/harmonic reflection: trace involution on symmetric cubic tensor
# use fixed-point Jacobian at decoupled to identify odd mixed invariant spaces (degree1 and3 in linear component).
# Full fixed point classification not claimed.
# Rychkov bound at actual candidates and exact isolation via Jacobian determinant.
for name,fp in j['fixed_points'].items():
    p=s.Matrix(list(map(s.Rational,fp['coefficients'])));J=-s.eye(8)+2*sum((p[i]*L[i] for i in range(8)),s.zeros(8))
    out.setdefault('exact_points',{})[name]={'norm_squared':str((p.T*G*p)[0]),'jacobian_det':str(J.det())}
# Rigorous classification in enlarged three-coupling subspace; nonzero w eliminates v.
u,w=s.symbols('u w');v=(1-10*u-4*w)/114
f=-u+16*u*u+112*w*w;h=-v+120*v*v+8*w*w
res=s.factor(s.resultant(f,h,u));out['restricted_resultant']=str(res)
pol=s.Poly(res,w);out['real_root_intervals']=[([str(x) for x in a],m) for a,m in pol.intervals(eps=s.Rational(1,10**8))]
print(out,flush=True)
(data/'toe_20261212_rg_gradient_certificate.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
