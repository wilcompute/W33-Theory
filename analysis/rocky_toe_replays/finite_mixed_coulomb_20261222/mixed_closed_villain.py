"""Finite mixed stiffness, hard relative-monopole constraint. Gaussian + compact diagonal.
Reconstruct actual fibre, evaluate Green diagonals and validate finite base Gaussian bounds."""
import itertools, json, numpy as np
from pathlib import Path
from scipy.sparse.linalg import cg
from scipy.sparse import eye, kron, coo_matrix
ns={'__file__':__file__}
exec(Path(__file__).with_name('augmented_hodge.py').read_text().split('# Sparse numerical')[0],ns)
N=ns['nv']; B1=ns['B1']; B2=ns['B2']; L=(B1@B1.T).astype(float)
assert N==27360 and (B1@B2).nnz==0
lam=.15 # analytic lower from preceding packet; not inferred from numerical calculation
# A posteriori Green diagonal intervals: solve Lx=b on zero-sum sector.
# b^T L^+ b = 2 b^T x - x^T L x + r^T L^+ r.
green={}
for kind in ['frame','cell','point','flag','tri']:
 u=ns[kind]; b=np.full(N,-1/N);b[u]+=1
 x,info=cg(L,b,rtol=1e-10,maxiter=1000);assert info==0
 r=b-L@x; lower=2*b@x-x@(L@x);upper=lower+r@r/lam
 green[kind]={'diagonal':float(lower),'residual_norm':float(np.linalg.norm(r)),'analytic_remainder_bound':float(r@r/lam),'perimeter_exponent_upper_kappa1':float(upper/2)}
# Tiny direct product test for Gaussian relative factor. 4D periodic base L=3.
# Fourier symbol on 1forms: curl^*curl=|d|² I-d d^*. source a rectangular cycle
# For each relative fibre eigenvalue, longitudinal projection zero for conserved J.
def source_fourier(Ls):
 J=np.zeros((Ls,)*4+(4,),float)
 x=(0,0,0,0)
 J[x+(0,)]+=1;J[(1,0,0,0,1)]+=1
 J[(0,1,0,0,0)]-=1;J[x+(1,)]-=1
 return np.fft.fftn(J,axes=(0,1,2,3),norm='ortho')
# Use actual spectrum only for Laplacian solves of shifted matrix; a loop in flag layer.
u=ns['flag'];b=np.full(N,-1/N);b[u]+=1
Lx=3; J=source_fourier(Lx);weights={}
for ind in np.ndindex((Lx,)*4):
 d=np.exp(2j*np.pi*np.array(ind)/Lx)-1
 j=J[ind];assert abs(np.vdot(d,j))<1e-12
 s=round(float(np.vdot(d,d).real),10);weights[s]=weights.get(s,0)+float(np.vdot(j,j).real)
assert abs(sum(weights.values())-4)<1e-10
rows=[]
for beta in [.001,.01,.1,1]:
 for kappa in [.2,1,5]:
  variance=0.;maxres=0.
  for s,w in weights.items():
   if w<1e-15:continue
   A=kappa*L+beta*s*eye(N)
   x,info=cg(A,b,rtol=1e-9,maxiter=1000);assert info==0
   variance+=w*(b@x);maxres=max(maxres,np.linalg.norm(A@x-b))
  ub=4*green['flag']['diagonal']/kappa
  assert variance<=ub+1e-7 and variance>0
  rows.append({'beta':beta,'kappa':kappa,'diagonal_beta':beta*N,'relative_loop_variance':variance,'relative_Wilson_factor':np.exp(-variance/2),'perimeter_lower':np.exp(-ub/2),'linear_residual':maxres})
print(json.dumps({'fiber_vertices':N,'edges':ns['ne'],'faces':ns['nf2'],'green_diagonal':green,'loop_tests':rows,'Guth_beta_threshold':1/.168/N,'scope':'relative monopole-free Villain model at finite mixed stiffness; not unrestricted compact Wilson'},indent=2))
