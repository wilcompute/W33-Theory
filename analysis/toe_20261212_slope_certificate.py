"""Rigorous real ample-cone slope-zero certificates via rational two-variable contraction."""
import json,io,contextlib
from pathlib import Path
from itertools import combinations
from fractions import Fraction as F
import numpy as np
import sympy as sp
from scipy.optimize import minimize
def run(root):
 ns={'__file__':str(root/'analysis/explore_pass12893d_vectorlike_box4.py'),'__name__':'audit'}
 with contextlib.redirect_stdout(io.StringIO()):
  exec(Path(ns['__file__']).read_text(encoding='utf-8-sig').split('curves = []')[0],ns)
 T,A,X,Y=[ns[k] for k in ('T','Acone','X','Y')]
 # Surface invariant lattice coordinates may be rational; reconstruct
 # exact small-denominator entries and verify reconstruction.
 def exact(a):
  b=np.array([F(float(v)).limit_denominator(10000) for v in a.flat],object).reshape(a.shape)
  assert np.max(abs(np.array(b,float)-a))<1e-10
  return b
 T=exact(T);A=exact(A);Af=np.array(A,float)
 rows=json.loads((root/'data/explore_pass12900b_vectorlike_singlet_lifting.json').read_text(encoding='utf-8-sig'))['rows']
 base=np.r_[X['H'],Y['H']];base=base/(Af@base).sum()*54
 rng=np.random.default_rng(12908);out=[]
 for row in rows:
  L=np.array(row['L'],int)
  M=np.array([sum(L[i,j]*T[j] for j in range(6)) for i in range(2)],object)
  Mf=np.array(M,float)
  fun=lambda x:np.einsum('i,kij,j->k',x,Mf,x)
  jac=lambda x:2*np.einsum('kij,j->ki',Mf,x)
  cons=[{'type':'eq','fun':fun,'jac':jac},{'type':'eq','fun':lambda x:(Af@x).sum()-54,'jac':lambda x:Af.sum(0)},
        {'type':'ineq','fun':lambda x:Af@x-.01,'jac':lambda x:Af}]
  for _ in range(20):
   b=base if _==0 else base+rng.normal(0,.3,6)
   res=minimize(lambda x:np.sum((x-base)**2),b,jac=lambda x:2*(x-base),constraints=cons,method='SLSQP',options={'ftol':1e-12,'maxiter':250})
   j=res.x
   if np.max(abs(fun(j)))<1e-8 and min(Af@j)>.009:break
  else:raise AssertionError(row['L'])
  # Pick best-conditioned 2x2 Jacobian minor.
  v=max(combinations(range(6),2),key=lambda c:abs(np.linalg.det(jac(j)[:,c])))
  u=np.array([F(round(float(z)*10**12),10**12) for z in j],object)
  f=np.array([u@K@u for K in M],object)
  D=np.array([[2*(K@u)[i] for i in v] for K in M],object)
  inv=np.array(sp.Matrix(D.tolist()).inv().tolist(),object)
  inv=np.vectorize(F,otypes=[object])(inv)
  r=F(1,10**7)
  # map x -> x - J0^-1 f(x), derivative deviation <= 2r||J0^-1||∞ max row of restricted Hessian sums.
  norm=max(sum(abs(z) for z in rr) for rr in inv)
  hess=max(sum(abs(K[i,j]) for i in v for j in v) for K in M)
  rate=2*r*norm*hess
  err=max(abs(z) for z in inv@f)
  margin=min((A@u)[k]-r*sum(abs(A[k,i]) for i in v) for k in range(len(A)))
  assert rate<1 and err+rate*r<r and margin>0
  # At exact slope zero, K=-log(volume), K_{i bar j}=1/4 d_i d_j K.
  # For extra generator flux q=-3 L_y (common normalization omitted),
  # q^T K q=-T(q,q,J)/(4 Vol) since q dot dVol=0.
  x=row['majorana_rescue_forced'][0]-1;c=row['third']-1;y=next(i-1 for i in row['pair_families'] if i-1!=x)
  charge=-3*L[y]
  vol=sum(u[i]*(u@T[i]@u) for i in range(6))/6
  dv=r*sum(abs(u@T[i]@u)/2 for i in v)+r*r*sum(abs(T[i,j]@u)/2 for i in v for j in v)+r**3*sum(abs(T[i,j,k])/6 for i in v for j in v for k in v)
  fnum=np.array([-charge@T[i]@charge for i in range(6)],object)
  num=fnum@u;dn=r*sum(abs(fnum[i]) for i in v)
  assert vol>dv and num>dn
  bound=((num-dn)/(4*(vol+dv)),(num+dn)/(4*(vol-dv)))
  out.append(dict(L=row['L'],J_center=list(map(str,u)),vary_coordinates=list(v),radius=str(r),
   residual_upper=str(err),contraction_upper=str(rate),ample_margin_lower=str(margin),
   extra_flux_Kahler_metric_interval=list(map(str,bound)),volume_interval=list(map(str,(vol-dv,vol+dv))),
   exact_slope_zero_exists=True))
 return dict(rows=out,number=len(out),max_contraction=float(max(F(z['contraction_upper']) for z in out)),
   min_ample_margin=float(min(F(z['ample_margin_lower']) for z in out)),
   extra_flux_Kahler_metric_range=[float(min(F(z['extra_flux_Kahler_metric_interval'][0]) for z in out)),float(max(F(z['extra_flux_Kahler_metric_interval'][1]) for z in out))],
   scope='tree-level ample classes on ambient product restricting to CY; rational certificate conditional on inherited intersection and line lattice data; no loop-corrected FI or Kähler moduli stabilization')
if __name__=='__main__':
 import sys
 print(json.dumps(run(Path(sys.argv[1])),indent=2))
