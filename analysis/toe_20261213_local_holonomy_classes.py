"""Class-by-class pathwise obstruction for local exterior cancellation."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_order10_census.py').read_text().split('paths=list(rec')[0])
import json
# Search all S9 conjugacy classes via exact certified zero-voltage witnesses.
# Samples only establish existence; missing classes are not claimed impossible.
V=np.array([9*np.eye(9,dtype=np.int64)-np.outer(a,a) for a in R])
act=np.array(act,dtype=np.int16);rng=np.random.default_rng(2813)
def partition(p):
 seen=set();parts=[]
 for i in range(9):
  if i in seen:continue
  q=i;k=0
  while q not in seen:seen.add(q);q=int(p[q]);k+=1
  parts.append(k)
 return tuple(sorted(parts,reverse=True))
alltypes={partition(p) for p in it.permutations(range(9))}
assert len(alltypes)==30
def cert(seq):
 v=0;z=np.zeros(9,dtype=int);M=np.eye(9,dtype=np.int64)
 for r in seq:
  z+=int(X[v,r])*R[r];M=V[r]@M;v=int(perms[r,v])
 assert v==0 and not z.any()
 p=np.argmax(M,axis=0)
 assert np.array_equal(M,9**len(seq)*np.eye(9,dtype=np.int64)[:,p])
 return partition(p)
def sample(l,N):
 v=np.zeros(N,dtype=np.int32);z=np.zeros((N,9),dtype=np.int16);p=np.empty((N,l),dtype=np.uint8)
 for k in range(l):
  r=act[v,rng.integers(84,size=N)];p[:,k]=r;z+=X[v,r,None]*R[r];v=perms[r,v]
 return np.column_stack([v,z]),p
witness={tuple([1]*9):[]}
# Use concatenation of certified loops as a further source of class witnesses.
for rep in range(4):
 for l,m in [(2,2),(1,2),(2,3),(3,3),(3,4),(4,4),(4,5)]:
  N=200000 if l<4 else 600000
  a,p=sample(l,N);b,q=sample(m,N)
  key=np.vstack([a,b]);order=np.lexsort(key.T[::-1]);s=key[order]
  inds=np.flatnonzero(np.all(s[1:]==s[:-1],axis=1)&((order[1:]>=N)!=(order[:-1]>=N)))
  rng.shuffle(inds)
  for j in inds[:15000]:
   x,y=order[j:j+2]
   if x>=N:x,y=y,x
   seq=list(map(int,p[x]))+list(map(int,q[y-N,::-1]))
   c=cert(seq)
   if c not in witness or len(seq)<len(witness[c]):witness[c]=seq
  print('round',rep,l,m,'classes',len(witness),flush=True)
 if len(witness)==29:break
assert (9,) not in witness
# Constructive class support certificate. All found classes force character zero
# if demanding cancellation pathwise for arbitrary shared edge weights.
out=dict(total_S9_classes=len(alltypes),realized_classes_through9=len(witness),
 missing_classes=[list(x) for x in sorted(alltypes-set(witness))],
 witnesses=[dict(cycle_type=list(k),length=len(v),roots=v) for k,v in sorted(witness.items())],
 scope='Exact integer witnesses, randomized existence search not exhaustive for missing classes. Pathwise cancellation criterion is stronger than aggregate heat moment cancellation. If all non-9-cycle classes realized, virtual class function vanishing on each is proportional to exterior character.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_local_holonomy_classes.json').write_text(json.dumps(out,indent=2))
