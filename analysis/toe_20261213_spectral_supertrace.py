"""Native covariant spectral supertraces: short-loop cancellation and exterior alternative."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261212_pin_spinor_gap.py').read_text(encoding='utf-8').split('neighbors=')[0])
import json
from collections import defaultdict,Counter
import sympy as sp
# All two-step paths from base, grouped by endpoint. A^4 localized trace
# is sum of squared Frobenius norms of sums of two-link transports.
n=len(X); v0=0
V=[np.eye(9)-np.outer(a,a)/9 for a in R]
S=[k/np.sqrt(162) for k in K]
paths=defaultdict(list)
for r in np.flatnonzero(X[0]):
 v=int(perms[r,0])
 for s in np.flatnonzero(X[v]):
  w=int(perms[s,v]);paths[w].append((r,s,int(X[0,r])*int(X[v,s])))
mom=np.zeros((3,5),float);mom[:,0]=[1,8,16];mom[:,2]=84*mom[:,0]
mom[:,3]=[1512,9072,0]
for w,ps in paths.items():
 a=len(ps);v=sum((V[s]@V[r] for r,s,sign in ps),np.zeros((9,9)))
 s=sum((sign*S[s]@S[r] for r,s,sign in ps),np.zeros((16,16),complex))
 mom[:,4]+=[a*a,np.linalg.norm(v)**2-a*a,np.linalg.norm(s)**2]
assert np.max(abs(mom-np.rint(mom)))<1e-7
M=sp.Matrix(np.rint(mom).astype(int).tolist())
assert M[:,[0,3,4]].det()!=0
c=sp.Matrix([[48,-8,1]])
assert c*M[:,0]==sp.zeros(1,1) and c*M[:,3]==sp.zeros(1,1)
# Exterior virtual representation: supertrace holonomy det(I-g).
# A closed path at base fixes simplex, so its O8 holonomy in S9 standard.
# det(I-g) nonzero exactly for a single 9-cycle, where it equals9.
# Every product of fewer than8 reflections fixes a nonzero vector.
# Weighted Laplacian powers include diagonal stay steps; same argument.
# For heat kernel use L=D-A, D<=dmax; shifted adjacency dmax-D+A.
# Scalar coefficients nonnegative; every loop contribution >=0.
# Witness a length24 closed walk with 9-cycle holonomy, from 8 triangles.
base={int(perms[r,0]):r for r in np.flatnonzero(X[0])}
trans={}
for v,r in base.items():
 for s in np.flatnonzero(X[v]):
  w=int(perms[s,v])
  if w not in base:continue
  t=base[w];g=V[t]@V[s]@V[r]
  if np.max(abs(g-np.rint(g)))<1e-10:
   gg=np.rint(g).astype(int);p=tuple(np.argmax(gg,axis=0))
   if sum(i!=j for i,j in enumerate(p))==2:trans[p]=[int(r),int(s),int(t)]
assert len(trans)==36
hol=np.eye(9,dtype=int);witness=[]
for i in range(8):
 p=list(range(9));p[i],p[i+1]=p[i+1],p[i];witness+=trans[tuple(p)]
 hol=np.eye(9,dtype=int)[:,p]@hol
assert int(round(np.linalg.det(np.eye(9)-hol+np.ones((9,9))/9)))==9
out=dict(rooted_covariant_adjacency_moments_0_to_4={k:list(map(int,M[i,:])) for i,k in enumerate(['scalar','vector','Pin'])},
 virtual_48scalar_minus8vector_plusPin_moments=list(map(int,(c*M)[0,:])),
 rank=int(M.rank()),exterior_virtual_dimension=0,exterior_moments_vanish_through=7,
 exterior_positive_heat_trace_witness_length=len(witness),witness_root_indices=witness,
 scope='Exact integer short-loop moments (floating transport verified integral); no nontrivial constant linear combination of these three unweighted spectra cancels all moments. Exterior alternating character cancels all weighted short loops through degree7 and heat supertrace strictly positive for positive weights, but not proved to cancel shear or preserve Einstein curvature. Exterior fields are virtual comparator, not physical species.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_spectral_supertrace.json').write_text(json.dumps(out,indent=2))
