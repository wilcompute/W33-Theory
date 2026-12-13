"""Exceptional crystal exact rigidity, stress space, and relaxed elastic metric response."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261212_covariant_simplex_spectrum.py').read_text(encoding='utf-8').split('roots=[-9')[0])
from scipy.sparse import csr_matrix
from fractions import Fraction as F
from collections import Counter
import sympy as sp
n=len(X);ri,vi=np.where(~fixed);wi=perms[ri,vi];E=len(ri)//2
A=csr_matrix((np.ones(len(ri),dtype=np.int64),(vi,wi)),shape=(n,n))
sa=[84,24,0,-6,-12];tv=[-9,-5,-3,3,9,13,15,21,33,45,63]
# Trace of joint A^a (9T)^b via localized standard fiber (Schur lemma).
bound=84**4*567**10
ps=[];rr=[];mod=1;p=1000003
while mod<=2*bound:
 v=I.copy();r=[]
 for b in range(11):
  w=v.copy();z=[]
  for a in range(5):
   z.append(int(w[0,0]-w[0,1])%p);w=(A@w)%p
  r.append(z);v=T9(v,p)
 ps.append(p);rr.append(r);mod*=p;p=int(nextprime(p))
mom=sp.Matrix(5,11,lambda a,b:int(crt(ps,[r[b][a] for r in rr],symmetric=True)[0])*n*4)
VA=sp.Matrix([[v**k for v in sa] for k in range(5)])
VT=sp.Matrix([[(9*v)**k for v in tv] for k in range(11)])
J=VA.inv()*mom*VT.T.inv()
assert all(x.is_Integer and x>=0 for x in J) and sum(J)==n*8
assert list(J*sp.ones(11,1))==[8,196*8,1100*8,448*8,175*8]
spec=Counter()
for i,a in enumerate(sa):
 for j,t in enumerate(tv):
  k=21-a+t
  if J[i,j]:
   assert k>=0
   spec[k]+=int(J[i,j])
rank=n*8-spec[0];stress=E-rank
# Rigidity operator exact: R_edge^T R_edge=21I-A+T in physical norm2 coords.
# All nonzero eigenvalues known. Affine strain relaxation source in A=24 sector.
def Traw(v):
 out=-243*v
 for a,p in zip(R,perms):
  w=v[p];out+=9*w-(w@a)[:,None]*a
 return out
# normalize strain by Frobenius norm; use integer tracefree examples.
e=np.eye(9,dtype=np.int64)
P=9*e-np.ones((9,9),dtype=np.int64)
u=e[0]-e[1];v=e[2]-e[3];w=e[0]-e[2]
strains=[P,np.outer(u,u)-np.outer(v,v),np.outer(u,v)+np.outer(v,u),np.outer(u,u)-np.outer(w,w)]
rows=[]
for F0 in strains:
 ex=np.einsum('ai,ij,aj->a',R,F0,R)
 b=X.astype(np.int64)@(ex[:,None]*R)
 assert not b.sum(0).any()
 raw=sp.Rational(int(np.sum((~fixed)*ex[:,None]**2)),4*81*n)
 norm=int(np.sum(F0**2));tr=int(np.trace(F0))
 if not b.any():
  corr=sp.Rational(0);components={}
 else:
  assert np.array_equal(A@b,24*b)
  # Localized rational spectral moments for T on b. Bound via T spectral norm.
  # Exact Python integer arithmetic to degree10 via sparse actions.
  bv=b.astype(object);z=bv.copy();tm=[]
  for k in range(11):
   tm.append(sum(int(x)*int(y) for x,y in zip(bv.flat,z.flat)))
   z=Traw(z)
  norms=VT.inv()*sp.Matrix(tm)
  assert all(x.is_Integer and x>=0 for x in norms)
  assert sum(norms)==int(np.sum(b*b))
  components={str(t):int(x) for t,x in zip(tv,norms) if x}
  assert all(x==0 for t,x in zip(tv,norms) if t<=3)
  corr=sum(sp.Rational(x,2*729*n*(t-3)) for t,x in zip(tv,norms) if x)
 rows.append(dict(trace=tr,norm_squared=norm,affine_energy_per_vertex=str(raw),relaxation_correction_per_vertex=str(corr),relaxed_energy_per_vertex=str(raw-corr),T_source_squared_norms=components,relaxed_per_norm=str((raw-corr)/norm)))
assert len({r['relaxed_per_norm'] for r in rows[1:]})==1
# direction-only conductances: drift constraint Gram =432(56I-A_nonorth).
D=R@R.T
C=(X.astype(np.int64).T@X.astype(np.int64))*D
NN=(abs(D)==9).astype(np.int64)
assert np.array_equal(C,432*(56*np.eye(120,dtype=np.int64)-NN))
assert np.linalg.matrix_rank(C)==119
out=dict(joint_scalar_vector_multiplicities=np.array(J,dtype=int).tolist(),scalar_eigenvalues=sa,vector_eigenvalues=tv,
 rigidity_spectrum={str(k):v for k,v in sorted(spec.items())},infinitesimal_periodic_mechanisms=spec[0],nontranslation_mechanisms=spec[0]-8,
 periodic_rigidity_rank=rank,stress_space_dimension=stress,edge_count=E,relaxed_strain_examples=rows,
 direction_only_zero_drift_weight_dimension=1,direction_weight_drift_gram_nonzero_eigenvalues=[20736,25920],
 exact_modular_primes=ps,scope='central-force springs supplied on native periodic cover; zero-momentum rigidity and relaxed static homogeneous strain. Not a gravitational action or dynamical metric. Anisotropic direction-only conductances cannot preserve local zero drift; general vertex-dependent conductance space is larger.')
print(json.dumps(out,indent=2,default=int))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_crystal_rigidity_elasticity.json').write_text(json.dumps(out,indent=2,default=int),encoding='utf-8')
