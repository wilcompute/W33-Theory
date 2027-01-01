"""Center symmetry removes local spin-structure twists on the actual Heawood torus."""
import itertools as it,json
from pathlib import Path
import numpy as np
P=Path(__file__).parent

def xor_basis(vectors):
 b={}
 for v in vectors:
  x=int(v)
  while x:
   j=x.bit_length()-1
   if j in b:x^=b[j]
   else:b[j]=x;break
 return b
def span(b):
 out=[0]
 for v in b.values():out += [x^v for x in out]
 return out

def nullspace(rows,m):
 B=xor_basis(rows);piv=set(B);out=[]
 for j in range(m):
  if j in piv:continue
  v=1<<j
  for k in sorted(B):
   if (v&B[k]).bit_count()%2:v^=1<<k
  assert all((v&r).bit_count()%2==0 for r in rows)
  out.append(v)
 return out

def heawood():
 E=[(a,7+b) for a in range(7) for b in range(7) if (a-b)%7 in [0,1,3]]
 n=14
 # Exact flat mask from same cyclic convention; enumerate until found.
 adj=[sorted(b if a==i else a for a,b in E if i in (a,b)) for i in range(n)]
 darts=[d for e in E for d in (e,e[::-1])]
 for mask in range(1<<n):
  S=set(darts);faces=[]
  while S:
   d=min(S);x=d;path=[]
   while x in S:
    S.remove(x);path.append(x);a,b=x;nb=adj[b];x=(b,nb[(nb.index(a)+(1 if not (mask>>b)&1 else -1))%3])
   assert x==d
   faces.append(path)
  if len(faces)==7 and all(len(f)==6 for f in faces):break
 F=[sum(1<<E.index(tuple(sorted(e))) for e in f) for f in faces]
 B=[sum(1<<j for j,e in enumerate(E) if v in e) for v in range(n)]
 return E,B,F,mask
def get_reps(full,sub):
 reps=[];B=xor_basis(sub)
 for v in full:
  if len(xor_basis([*B.values(),v]))>len(B):
   reps.append(v);B=xor_basis([*B.values(),v])
 return reps

def main():
 E,B,F,mask=heawood();m=len(E);n=len(B)
 H=nullspace(B,m);C=nullspace(F,m)
 co=get_reps(C,B);ho=get_reps(H,F);assert len(co)==len(ho)==2
 # Dualize winding representatives over GF2.
 winds=[]
 for i in range(2):
  cand=[x for x in span(xor_basis(ho)) if [((x&c).bit_count()%2) for c in co]==[int(i==j) for j in range(2)]]
  assert len(cand)==1;winds.append(cand[0])
 eta=span(xor_basis(co));assert len(eta)==4
 # Every vertex-parity pair and all 2^8 electric center flux classes.
 # Solve B e = n by a shortest graph path.
 adj=[[]for _ in range(n)]
 for j,(u,v) in enumerate(E):adj[u].append((v,j));adj[v].append((u,j))
 states=[];cycles=span(xor_basis(H))
 for u,v in it.combinations(range(n),2):
  todo=[(u,0)];seen={u};p=None
  for x,z in todo:
   if x==v:p=z;break
   for y,j in adj[x]:
    if y not in seen:seen.add(y);todo.append((y,z^(1<<j)))
  assert p is not None
  states += [(p^h,(u,v)) for h in cycles]
 assert len(states)==len({e for e,_ in states})==23296
 hop=face=0
 for e,occ in states:
  assert tuple(i for i,b in enumerate(B) if (e&b).bit_count()%2)==occ
  for j,(u,v) in enumerate(E):
   if (u in occ)==(v in occ):continue
   f=e^(1<<j)
   for a in eta:
    assert ((e&a).bit_count()+(f&a).bit_count())%2==(a>>j)&1
    hop+=1
  for p in F:
   f=e^p
   for a in eta:
    assert ((e&a).bit_count()+(f&a).bit_count())%2==0
    face+=1
 out=dict(vertices=n,edges=m,faces=len(F),rotation_mask=mask,gradient_rank=len(xor_basis(B)),face_rank=len(xor_basis(F)),flat_cocycle_dimension=len(C),homology_dimension=len(ho),spin_twist_representatives=eta,dual_winding_representatives=winds,twist_winding_signs=[[(-1)**((x&y).bit_count()%2) for y in winds]for x in eta],center_configurations=len(states),matter_twist_conjugation_checks=hop,face_twist_conjugation_checks=face)
 print(out);(P/'twist.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
