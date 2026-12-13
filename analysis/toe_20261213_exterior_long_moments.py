"""Exact first surviving exterior-supertrace moments of native reflection graph."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261212_covariant_simplex_spectrum.py').read_text(encoding='utf-8').split('\nI9=')[0])
from scipy.sparse import csr_matrix
from math import comb
import json
n=len(X);rows=[]
for p in range(5):
 sets=list(it.combinations(range(9),p));idx={s:i for i,s in enumerate(sets)};D=len(sets)
 # Seed wedge(e_i-e_8), i=0,...,p-1, norm²=p+1.
 seed=np.zeros(D,dtype=np.int64);seed[idx[tuple(range(p))]]=1
 for i in range(p):
  t=tuple(j for j in range(p) if j!=i)+(8,)
  seed[idx[t]]=(-1)**(p-i)
 assert int(seed@seed)==p+1
 matrices=[]
 for a in R:
  rr=[];cc=[];vv=[]
  for j,S in enumerate(sets):
   val=9-sum(int(a[t])**2 for t in S)
   if val:rr.append(j);cc.append(j);vv.append(val)
   for pos,t in enumerate(S):
    if not a[t]:continue
    for z in range(9):
     if z in S or not a[z]:continue
     T=list(S);T[pos]=z
     inv=sum(T[i]>T[k] for i in range(p) for k in range(i+1,p))
     rr.append(idx[tuple(sorted(T))]);cc.append(j);vv.append(-int(a[t])*int(a[z])*(-1)**inv)
  M=csr_matrix((np.array(vv,dtype=np.int64),(rr,cc)),shape=(D,D))
  assert (M-M.T).nnz==0
  matrices.append(M)
 v=np.zeros((n,D),dtype=np.int64);v[0]=seed
 mom=[comb(8,p)]
 for j in range(1,6):
  out=np.zeros_like(v)
  for r,M in enumerate(matrices):
   z=v[perms[r]].copy();z[fixed[r]]=0
   out+=(M@z.T).T
  v=out
  # all values fit signed int64: norm bound (84*9)^5 sqrt(p+1).
  sq=sum(int(x)**2 for x in v.ravel())
  num=sq*comb(8,p);den=(p+1)*9**(2*j)
  assert num%den==0
  mom.append(num//den)
 assert mom[1]==84*comb(8,p)
 rows.append(mom);print('degree',p,mom,flush=True)
assert rows[0][2]==61992 and rows[1][2]==343224
supertrace=[sum((-1)**p*(1 if p==4 else 2)*rows[p][k] for p in range(5)) for k in range(6)]
assert supertrace[:4]==[0]*4
assert all(x>=0 and x%9==0 for x in supertrace)
out=dict(exterior_degree_0_to_4_even_moments=rows,moment_orders=list(range(0,11,2)),alternating_even_trace_per_vertex=supertrace,
 first_nonzero_observed_order=next((2*i for i,x in enumerate(supertrace) if x),None),
 nine_cycle_holonomy_walk_counts_per_vertex=[x//9 for x in supertrace],
 scope='Exact int64 matrix recurrence with bounded values and Python-integer norm squares. Local S9 exterior irreducibility and W(E8) transitivity give trace from one seed. Untwisted unweighted adjacency, not deformation coefficient. Odd supertrace moments vanish since odd reflection product cannot be 9-cycle.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_exterior_long_moments.json').write_text(json.dumps(out,indent=2))
