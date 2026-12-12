"""Local staggered linearized ADM, physical two-polarization dispersion.
Exact algebraic constraint closure and finite-grid numerical checks."""
import json
import numpy as np
import sympy as sp
from itertools import product,combinations
def run():
 # Unnormalized symmetric matrix basis, dual canonical metric.
 E=[]
 for i in range(3):
  v=np.zeros((3,3));v[i,i]=1;E.append(v)
 for i,j in combinations(range(3),2):
  v=np.zeros((3,3));v[i,j]=v[j,i]=1/np.sqrt(2);E.append(v)
 E=np.array(E);tr=np.trace(E,axis1=1,axis2=2);Kp=2*np.eye(6)-np.outer(tr,tr)
 # Symbolic exact potential Hessian; q=(h11,h22,h33,h12,h13,h23).
 a,b,c=sp.symbols('a b c',real=True);d=sp.Matrix([a,b,c]);d2=d.dot(d)
 q=sp.symbols('q:6');h=sp.Matrix([[q[0],q[3],q[4]],[q[3],q[1],q[5]],[q[4],q[5],q[2]]])
 v=sp.Matrix(sp.symbols('v:3'));gauge=d*v.T+v*d.T
 pot=(d2*sp.trace(h*h)-2*(h*d).dot(h*d)+2*sp.trace(h)*d.dot(h*d)-d2*sp.trace(h)**2)/4
 variation=sum(sp.diff(pot,x)*gauge[i,j] for x,(i,j) in zip(q,[(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]))
 assert sp.expand(variation)==0
 assert (d*d.T-d2*sp.eye(3))*d==sp.zeros(3,1) or all(sp.expand(x)==0 for x in (d*d.T-d2*sp.eye(3))*d)
 P=sp.Matrix(3,3,lambda i,j:sp.Symbol('p'+str(min(i,j))+str(max(i,j))))
 assert sp.expand(sp.trace((d*d.T-d2*sp.eye(3))*(2*P-sp.trace(P)*sp.eye(3)))-2*d.dot(P*d))==0
 rows=[]
 for N in (4,6,9,16):
  nzero=0;centered_zero=0;maxerr=0;maxfreq=0;count=0
  for k in product(range(N),repeat=3):
   ang=2*np.pi*np.array(k)/N;d=2*np.sin(ang/2);d2=d@d
   if np.linalg.norm(np.sin(ang))<1e-10:centered_zero+=1
   if d2<1e-14:nzero+=1;continue
   H=np.einsum('aij,ij->a',E,np.outer(d,d)-d2*np.eye(3))
   D=np.einsum('aij,j->ia',E,d)
   C=np.block([[H[None,:],np.zeros((1,6))],[np.zeros((3,6)),D]])
   J=np.block([[np.zeros((6,6)),np.eye(6)],[-np.eye(6),np.zeros((6,6))]])
   assert np.linalg.matrix_rank(C,tol=1e-10)==4
   assert np.max(abs(C@J@C.T))<1e-10
   Hd=E@d;X=np.einsum('i,aij,j->a',d,E,d)
   Kq=(d2*np.eye(6)-2*Hd@Hd.T+np.outer(tr,X)+np.outer(X,tr)-d2*np.outer(tr,tr))/2
   assert np.max(abs(D@Kq))<1e-10 and np.max(abs(H@Kp-2*d@D))<1e-10
   T=np.eye(3)-np.outer(d,d)/d2
   F=np.einsum('ij,ajk,kl->ail',T,E,T)-np.einsum('a,ij->aij',np.einsum('aij,ij->a',E,T),T)/2
   Q=np.einsum('aij,bij->ab',E,F)
   err=max(np.max(abs(Q@Q-Q)),abs(np.trace(Q)-2),np.max(abs(Kq@Q-d2*Q/2)),np.max(abs(Kp@Q-2*Q)))
   assert err<1e-10
   maxerr=max(maxerr,float(err));maxfreq=max(maxfreq,float(np.sqrt(d2)));count+=1
  assert nzero==1 and centered_zero==(8 if N%2==0 else 1)
  rows.append(dict(N=N,physical_momentum_modes=count,staggered_zero_modes=nzero,centered_zero_modes=centered_zero,
   canonical_pairs_per_nonzero_momentum=2,max_constraint_dispersion_residual=maxerr,max_frequency=maxfreq))
 return dict(rows=rows,frequency='2 sqrt(sum_i sin²(k_i/2)) / lattice spacing',
  scope='linearized Lorentzian ADM on staggered component grids; exact symbol closure, nearest-neighbor centered-between-staggered-grid derivative; no nonlinear finite local gauge algebra')
if __name__=='__main__':print(json.dumps(run(),indent=2))
