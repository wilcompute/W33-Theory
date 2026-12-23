"""Second-order neutral integer pair hopping on actual polar low components.
Projected distinct-cell pair model; gradient-only unperturbed energies."""
import numpy as np, json, math
from pathlib import Path
from scipy.sparse import coo_matrix
from collections import Counter
ns={'__file__':__file__}
exec(Path(__file__).with_name('augmented_hodge.py').read_text().split('# Sparse numerical')[0],ns)
C,F=ns['C'],ns['F'];nf,nc=len(F),len(C)
rr=[];cc=[]
for f,cs in enumerate(ns['CF']):
 for c in cs:rr.append(c);cc.append(f)
B=coo_matrix((np.ones(len(rr),dtype=np.int64),(rr,cc)),shape=(nc,nf)).tocsr()
assert np.all(np.asarray(B.sum(axis=1)).ravel()==9) and np.all(np.asarray(B.sum(axis=0)).ravel()==7)
S=(B@B.T).toarray();assert np.all(S.sum(axis=1)==63)
e=np.linalg.eigvalsh(S);counts=Counter(np.rint(e).astype(int));assert max(abs(e-np.rint(e)))<1e-8
# Exact integer characteristic annihilator on basis-vector orbit via transitivity or all columns.
# Use moments plus spectral residual as numerical corroboration; previous exact full frame spectrum.
# actual incidence spectrum reported prior: rank 1275, nullity300 on cells.
assert counts=={0:300,8:972,18:252,36:50,63:1}
# single local component subdivided K3,3, pair restricted to nonadjacent distinct vertices.
edges=[]
for a in range(3):
 for b in range(3,6):
  v=6+len(edges)//2;edges += [(a,v),(b,v)]
A=np.zeros((15,15),int)
for a,b in edges:A[a,b]=A[b,a]=1
v=np.linalg.eigvalsh(A);assert abs(v[-1]-math.sqrt(6))<1e-12
pairs=[(a,b) for a in range(15) for b in range(15) if a!=b and not A[a,b]]
ix={p:i for i,p in enumerate(pairs)};P=np.zeros((len(pairs),)*2,int)
for i,(a,b) in enumerate(pairs):
 for c in np.flatnonzero(A[a]):
  if (c,b) in ix:P[i,ix[c,b]]=1
 for c in np.flatnonzero(A[b]):
  if (a,c) in ix:P[i,ix[a,c]]=1
rho=np.linalg.eigvalsh(P)[-1];assert rho<2*math.sqrt(6)
# Equitable orbit quotient, exact via all 72 graph automorphisms.
import itertools,sympy as sy
lookup={frozenset([a,b]):6+3*a+(b-3) for a in range(3) for b in range(3,6)}
autos=[]
for left in itertools.permutations(range(3)):
 for right in itertools.permutations(range(3,6)):
  for flip in (False,True):
   perm=list(left+right) if not flip else [x+3 for x in left]+[x-3 for x in right]
   perm += [lookup[frozenset([perm[a],perm[b]])] for a in range(3) for b in range(3,6)]
   assert np.array_equal(A[np.ix_(perm,perm)],A);autos.append(perm)
todo=set(pairs);orbs=[]
while todo:
 a,b=min(todo);orb={(g[a],g[b]) for g in autos};todo-=orb;orbs.append(sorted(orb))
Q=np.zeros((len(orbs),len(orbs)),int)
for i,o in enumerate(orbs):
 for j,p in enumerate(orbs):
  sums={int(P[ix[x], [ix[y] for y in p]].sum()) for x in o};assert len(sums)==1;Q[i,j]=sums.pop()
cp=sy.Matrix(Q).charpoly().as_expr()
assert abs(max(np.linalg.eigvals(Q).real)-rho)<1e-10

# Perturbation H_mix=-h sum local transfer. gradient J*energy.
# distinct-cell low states have amplitudes 1/sqrt(18) on flags, 1/sqrt(12) on tris.
# positive C->C' via frame f: denom (10J) unless negative is its unique flag in D (prob 1/18).
normal=1/(18*10);shared=((17/18)/10+(1/18)/12)/18
assert abs(shared/normal-107/108)<1e-15
off=S.copy();np.fill_diagonal(off,0)
hist=Counter(off[np.triu_indices(nc,1)].tolist())
print(json.dumps({'cell_frames_shape':[nc,nf],'incidence_gram_spectrum':{int(k):int(v) for k,v in counts.items()},'cell_pair_common_frame_histogram':dict(hist),'single_component_adjacency_spectrum':v.tolist(),'same_cell_nonadjacent_ordered_pairs':len(pairs),'same_cell_pair_orbit_sizes':[len(o) for o in orbs],'same_cell_pair_quotient_charpolynomial':str(sy.factor(cp)),'same_cell_pair_quotient':Q.tolist(),'same_cell_pair_largest_eigenvalue':rho,'separate_cell_pair_largest_eigenvalue':2*math.sqrt(6),'same_cell_first_order_gap_in_units_h':2*math.sqrt(6)-rho,'separate_cell_ground_multiplicity':nc*(nc-1),'intercell_frame_hopping_normal_h2_over_J':normal,'intercell_hopping_shared_negative_h2_over_J':shared,'shared_to_normal_ratio':shared/normal,'isolated_probe_cell_gap_h2_over_J':27*normal,'scope':'leading degenerate perturbation; two-particle effective generator includes hard-core and shared-frame corrections; isolated probe gap not full pair gap'},indent=2))
