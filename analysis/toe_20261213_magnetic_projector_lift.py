"""Actual magnetic zero-mode projector and geometric C3 lift on primitive flux T4."""
import numpy as np,itertools as it,json
from pathlib import Path
from scipy.linalg import eigh,svd
F=np.array([[0,1,1,1],[-1,0,1,-1],[-1,-1,0,1],[-1,1,-1,0]])
C=np.eye(4,dtype=int)[:,[0,2,3,1]]
assert np.array_equal(C.T@F@C,F) and np.array_equal(F@F,-3*np.eye(4,dtype=int))
rng=np.random.default_rng(20261213)
seeds=rng.random((6,4))
shifts=np.array(list(it.product(range(-3,4),repeat=4)))
def parity(n):
 return (-1.)**(sum(F[i,j]*n[:,i]*n[:,j] for i in range(4) for j in range(i+1,4))%2)
# Landau lowest-level kernel periodization in symmetric gauge A=pi x^T F dx.
def sections(x,q,seeds,cut=shifts):
 n=np.floor(x+1e-12).astype(int);x=x-n
 phase=parity(n)**q*np.exp(1j*np.pi*q*np.einsum('ni,ij,nj->n',n,F,x))
 ans=[]
 for y in seeds:
  z=y+cut;keep=np.sum((np.maximum(0,-z)+np.maximum(0,z-1))**2,axis=1)<10
  z=z[keep];nn=cut[keep];zz=np.sum(z*z,axis=1)
  pref=parity(nn)**q*np.exp(1j*np.pi*q*(nn@F@y))
  values=[]
  for start in range(0,len(x),512):
   xx=x[start:start+512];r2=np.sum(xx*xx,axis=1)
   k=np.exp(-np.pi*np.sqrt(3)*q/2*(r2[:,None]+zz[None,:]-2*xx@z.T)+1j*np.pi*q*(xx@F.T@z.T))
   values.append(k@pref)
  ans.append(np.concatenate(values))
 return np.column_stack(ans)*phase[:,None]
# Test exact quasiperiodicity and C3 covariance before integration.
test=rng.random((12,4));raw=sections(test,1,seeds)
for n in np.eye(4,dtype=int):
 rhs=parity(n[None,:])[0]*np.exp(1j*np.pi*(test@F.T@n))[:,None]*raw
 assert np.max(abs(sections(test+n,1,seeds)-rhs))<1e-7
rows=[]
for N in [6,8,10]:
 x=np.array(list(it.product(np.arange(N)/N,repeat=4)))
 S=sections(x,1,seeds);G=S.conj().T@S/len(x)
 e,V=eigh(G);assert e[-4]<1e-10 and e[-3]>1e-5
 W=V[:,-3:]/np.sqrt(e[-3:]);P=S@W
 def action(z,phase=1):
  T=sections(z,1,seeds)@W
  if not np.isscalar(phase):T=T*phase[:,None]
  R=P.conj().T@T/len(x);res=np.linalg.norm(T-P@R)/np.sqrt(len(x))
  return R,res
 R,err=action(x@C)
 u=np.array([0,1,1,1]);v=np.array([1,0,2,1])
 # T_w = s(3w) e^-i pi w F x f(x+w)
 def trans(n):
  t=n/3
  return action(x+t,parity(n[None,:])[0]*np.exp(-1j*np.pi*(x@F.T@t)))
 Z,ez=trans(-u);X,ex=trans(v)
 omega=np.exp(2j*np.pi/3)
 assert np.linalg.norm(Z@X-omega*X@Z)<1e-6
 assert max(err,ez,ex)<1e-6
 assert np.linalg.norm(R@R@R-np.eye(3))<1e-6
 # Transform to X shift, Z clock basis via eigenvector with eigenvalue1.
 ev,Vz=np.linalg.eig(Z);z0=Vz[:,np.argmin(abs(ev-1))];z0/=np.linalg.norm(z0)
 B=np.column_stack([z0,X@z0,X@X@z0])
 assert np.max(abs(B.conj().T@B-np.eye(3)))<1e-6
 Rd=B.conj().T@R@B;P=P@B
 assert np.max(abs(Rd-np.diag(np.diag(Rd))))<1e-6
 # Products of charge1 zero modes are charge2 zero modes, gauge invariant coupling to conjugate charge2.
 # Full six product Gram, normalized symmetric tensor basis.
 pairs=list(it.combinations_with_replacement(range(3),2))
 PP=np.column_stack([P[:,i]*P[:,j]*np.sqrt(1+(i!=j)) for i,j in pairs])
 GG=PP.conj().T@PP/len(x);ee=eigh(GG,eigvals_only=True)
 assert ee[0]>1e-6
 # R acts on products: compare geometric phases and multiplicities.
 phases=[int(np.argmin(abs(np.diag(Rd)[i]*np.diag(Rd)[j]-omega**np.arange(3)))) for i,j in pairs]
 rows.append(dict(N=N,zero_mode_Gram_eigenvalues=e.tolist(),geometric_C3_eigenvalues=[[z.real,z.imag] for z in np.diag(Rd)],
 C3_exponents=[int(np.argmin(abs(z-omega**np.arange(3)))) for z in np.diag(Rd)],
 magnetic_operator_residual=max(err,ez,ex),product_Gram_eigenvalues=ee.tolist(),product_C3_exponents=phases))
 print(rows[-1],flush=True)
assert np.max(abs(np.array(rows[-1]['product_Gram_eigenvalues'])-rows[-2]['product_Gram_eigenvalues']))<1e-6
# Gauge anomaly example: 3 spinors16 with charge1, 6 vectors10 charge-1,
# 12 singlets charge1. Each charge±1 species gives 3 chiral copies.
fields=[(3,16,2,1),(6,10,1,-1),(12,1,0,1)]
anomaly=[sum(m*T*q for m,d,T,q in fields),sum(m*d*q for m,d,T,q in fields),sum(m*d*q**3 for m,d,T,q in fields)]
assert anomaly==[0,0,0]
out=dict(grid_rows=rows,charge2_zero_mode_dimension=12,product_map_rank=6,anomaly_example_fields=fields,anomaly_mixed_gravity_cubic=anomaly,
 scope='Actual continuum magnetic projector on horizontal Z4 torus, geometric C3 pullback in fixed symmetric gauge; common spin lift phase not computed. Gauge-invariant cubic uses charge -2 Higgs conjugate to 12 charge2 sections, not the prior 3 charge-one Higgs assumption. Gram supplies normalized overlap singular values but not physical Higgs VEVs. Anomaly example is supplied extra species, no mass/exotic lifting or local orbifold anomaly inflow derived.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_magnetic_projector_lift.json').write_text(json.dumps(out,indent=2))
