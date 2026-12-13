"""Zero-voltage full-holonomy witness and Brillouin-local exterior moment bound."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261212_covariant_simplex_spectrum.py').read_text(encoding='utf-8').split('\nI9=')[0])
import json
# For closed quotient walk, holonomy in S9. Nonzero exterior character only
# 9-cycle. A length8 reflection product of rank8 has independent normals:
# a zero translation sum of signed normals would contradict independence.
# Odd reflection count cannot have 9-cycle holonomy. Diagonal stays cannot
# repair translation. Thus all integrated Laplacian moments <=9 vanish.
V=np.array([np.eye(9)-np.outer(a,a)/9 for a in R])
act=np.array([np.flatnonzero(x) for x in X],dtype=np.int16)
rng=np.random.default_rng(20261213)
def trace_path(seq):
 v=0;z=np.zeros(9,dtype=int);g=np.eye(9)
 for r in seq:
  r=int(r);sg=int(X[v,r]);assert sg
  z+=sg*R[r];g=V[r]@g;v=int(perms[r,v])
 return v,z,g
rows=[];witness=None
# Birthday search for paired paths with identical lift endpoint.
for length in [5,6,7,8]:
 if witness is not None:break
 N=300000
 v=np.zeros(N,dtype=np.int32);z=np.zeros((N,9),dtype=np.int16);p=np.zeros((N,length),dtype=np.uint8)
 for k in range(length):
  r=act[v,rng.integers(84,size=N)];p[:,k]=r
  z+=X[v,r,None]*R[r];v=perms[r,v]
 key=np.column_stack([v,z]);order=np.lexsort(key.T[::-1]);s=key[order]
 same=np.all(s[1:]==s[:-1],axis=1);inds=np.flatnonzero(same)
 # Check random adjacent collision pairs. Full witness verifies exactly.
 tested=0
 for j in inds[:30000]:
  a,b=order[j:j+2]
  if np.array_equal(p[a],p[b]):continue
  seq=list(map(int,p[a]))+list(map(int,p[b,::-1]))
  v0,z0,g=trace_path(seq);assert v0==0 and not z0.any()
  tested+=1
  gg=np.rint(g).astype(int)
  assert np.max(abs(g-gg))<1e-9 and np.array_equal(gg.T@gg,np.eye(9))
  # permutation must be single cycle
  perm=np.argmax(gg,axis=0);q=0;seen=set()
  while q not in seen:seen.add(q);q=int(perm[q])
  if len(seen)==9:
   witness=dict(length=2*length,root_indices=seq,permutation=perm.tolist(),translation=z0.tolist());break
 rows.append(dict(half_length=length,samples=N,adjacent_endpoint_collisions=int(len(inds)),tested_pairs=tested))
 print(rows[-1],witness,flush=True)
# Exact fallback: 8 zero-voltage triangles generate all transpositions.
if witness is None:
 base={int(perms[r,0]):r for r in np.flatnonzero(X[0])};trans={}
 for v,r in base.items():
  for s in np.flatnonzero(X[v]):
   w=int(perms[s,v])
   if w not in base:continue
   seq=[r,s,base[w]];v0,z0,g=trace_path(seq)
   gg=np.rint(g).astype(int);p=tuple(np.argmax(gg,axis=0))
   if not z0.any() and sum(i!=j for i,j in enumerate(p))==2:trans[p]=seq
 assert len(trans)==36
 seq=[]
 for i in range(8):
  p=list(range(9));p[i],p[i+1]=p[i+1],p[i];seq+=list(map(int,trans[tuple(p)]))
 v0,z0,g=trace_path(seq);assert v0==0 and not z0.any()
 witness=dict(length=24,root_indices=seq,permutation=np.argmax(g,axis=0).tolist(),translation=z0.tolist())
# Exact rational holonomy certificate for the ten-step witness.
assert witness['length']==10
M=np.eye(9,dtype=np.int64)
for r in witness['root_indices']:M=(9*np.eye(9,dtype=np.int64)-np.outer(R[r],R[r]))@M
assert np.array_equal(M,9**10*np.eye(9,dtype=np.int64)[:,witness['permutation']])
out=dict(real_space_supertrace_moments_vanish_through=9,first_nonzero_real_space_moment=10,exact_integer_holonomy_certificate=True,birthday_search=rows,zero_voltage_nine_cycle_witness=witness,
 scope='Exact vanishing for full Bloch integral, or diagonal real-space trace, through order9, all positive edge weights. Witness provides upper bound on first surviving order; randomized search cannot prove absence at intermediate lengths. Root displacement law supplied. Exterior virtual matter not physical field content.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_exterior_local_holonomy.json').write_text(json.dumps(out,indent=2))
