"""Exact S9-orbit compression of five-step native paths, local ten-loop census."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261212_covariant_simplex_spectrum.py').read_text(encoding='utf-8').split('\nI9=')[0])
import math,json,time
from collections import defaultdict,Counter
from scipy.sparse import csr_matrix
# Signed displacement root lookup, native state and transport.
act=[np.flatnonzero(x) for x in X]
signed=np.array([R[j]*s for j in range(120) for s in [1,-1]])
rt={tuple(a):j for j,a in enumerate(R)};rt.update({tuple(-a):j for j,a in enumerate(R)})
# Canonical next displacement under permutations of equal preceding columns:
# sorted inside each current block. Stabilizer then splits into equal values.
def rec(v,blocks,path,z,M):
 if len(path)==5:
  yield (tuple(path),v,z,M,math.prod(math.factorial(len(b)) for b in blocks));return
 for r in act[v]:
  a=X[v,r]*R[r]
  if any(any(a[i]>a[j] for i,j in zip(b,b[1:])) for b in blocks):continue
  bb=[]
  for b in blocks:
   for val in sorted(set(a[b])):bb.append([i for i in b if a[i]==val])
  yield from rec(int(perms[r,v]),bb,path+[int(r)],z+a,(9*np.eye(9,dtype=np.int64)-np.outer(a,a))@M)
paths=list(rec(0,[list(range(9))],[],np.zeros(9,dtype=int),np.eye(9,dtype=np.int64)))
assert sum(math.factorial(9)//p[4] for p in paths)==84**5
print('half path orbit count',len(paths),flush=True)
# Color refinement of 9x9 integer transport matrix under independent row
# and column permutations. Row initial color includes voltage.
def color(M,z):
 rr=[int(x) for x in z];cc=[0]*9
 for _ in range(6):
  a=[(rr[i],tuple(sorted((cc[j],int(M[i,j])) for j in range(9)))) for i in range(9)]
  b=[(cc[j],tuple(sorted((rr[i],int(M[i,j])) for i in range(9)))) for j in range(9)]
  ar={x:i for i,x in enumerate(sorted(set(a)))};br={x:i for i,x in enumerate(sorted(set(b)))}
  nr=[ar[x] for x in a];nc=[br[x] for x in b]
  if nr==rr and nc==cc:break
  rr,cc=nr,nc
 # signatures preserve actual matrix entries and voltages, not just color cardinalities.
 key=(tuple(sorted((rr[i],int(z[i]),tuple(sorted((cc[j],int(M[i,j])) for j in range(9)))) for i in range(9))),
 tuple(sorted((cc[j],tuple(sorted((rr[i],int(M[i,j])) for i in range(9)))) for j in range(9))))
 return key,rr
groups=defaultdict(list)
for i,p in enumerate(paths):
 k,c=color(p[3],p[2]);groups[k].append((i,c))
print('endpoint signature groups',len(groups),'largest',max(map(len,groups.values())),flush=True)
# Exact endpoint orbit + relative permutation histogram. Each endpoint representative
# receives |Stab(endpoint)|/|Stab(path)| paths from a canonical path orbit.
fac=math.factorial(9);den=9**10;pow9=9**np.arange(9,dtype=np.int64)
def key(M,z):return (tuple(map(int,z)),tuple(sorted(tuple(map(int,c)) for c in M.T)))
def candidates(ci,cj):
 sets=[[k for k in range(9) if ci[k]==c] for c in sorted(set(ci))]
 src=[[k for k in range(9) if cj[k]==c] for c in sorted(set(ci))]
 if list(map(len,sets))!=list(map(len,src)):return np.empty((0,9),dtype=np.int8)
 out=np.empty((math.prod(math.factorial(len(b)) for b in src),9),dtype=np.int8)
 for i,ps in enumerate(it.product(*(it.permutations(s) for s in src))):
  for b,p in zip(sets,ps):out[i,b]=p
 return out
def maps(M,z,N,y,rr,first=False):
 ans=[]
 for start in range(0,len(rr),2048):
  r=rr[start:start+2048];r=r[np.all(y[r]==z,axis=1)]
  T=M.T@N[r,:]
  good=np.all((T==0)|(T==den),axis=(1,2))&np.all(T.sum(axis=1)==den,axis=1)
  if good.any():
   if first:return r[good][0]
   ans.extend(r[good])
 return None if first else np.array(ans,dtype=np.int8)
sets=[list(it.combinations(range(9),p)) for p in range(5)]
lookup=[{sum(1<<j for j in s):i for i,s in enumerate(S)} for S in sets]
bitlookup=[np.array([l.get(i,-1) for i in range(512)],dtype=np.int64) for l in lookup]
def char_sum(hist):
 codes=np.array(list(hist),dtype=np.int64);wt=np.array(list(hist.values()),dtype=np.int64)
 pp=(codes[:,None]//pow9%9).astype(np.int8)
 # Relative permutations are even: dual exterior powers have same character.
 out=[]
 for p,S in enumerate(sets):
  D=len(S);A=np.zeros((D,D),dtype=np.int64)
  for i,s in enumerate(S):
   v=pp[:,s];mask=np.sum(1<<v.astype(np.int64),axis=1)
   inv=sum((v[:,a]>v[:,b]).astype(np.int64) for a in range(p) for b in range(a+1,p))
   inv=np.broadcast_to(inv,(len(pp),))
   sign=1-2*(inv%2)
   np.add.at(A[:,i],bitlookup[p][mask],wt*sign)
  out.append(sum(int(x)**2 for x in A.ravel()))
 return sum((-1)**p*(9-2*p)*val for p,val in enumerate(out))
counts=0;path_check=0;endpoint_groups=0;dist=Counter()
for group in groups.values():
 pending=group
 while pending:
  i,ci=pending[0];_,v,z,M,_=paths[i]
  rr=candidates(ci,ci);stabrows=maps(M,z,M,z,rr)
  K=len(stabrows);assert K and fac%K==0
  kappas=np.argmax(M.T@M[stabrows,:],axis=1)
  hist=Counter();orbit_cache={};mapcache={};remain=[];rrcache={}
  for j,cj in pending:
   pp,w,y,N,stq=paths[j];ky=key(N,y)
   if ky not in mapcache:
    ckey=tuple(cj)
    if ckey not in rrcache:rrcache[ckey]=candidates(ci,cj)
    mapcache[ky]=maps(M,z,N,y,rrcache[ckey],True)
   row=mapcache[ky]
   if row is None:remain.append((j,cj));continue
   T=M.T@N[row,:];tau=np.argmax(T,axis=0)[row]
   code=int(tau@pow9)
   if code not in orbit_cache:
    orbit=np.unique(np.sum(np.take_along_axis(kappas,tau[stabrows],axis=1)*pow9,axis=1))
    for c in orbit:orbit_cache[int(c)]=orbit
   orbit=orbit_cache[code]
   assert K%(stq*len(orbit))==0
   for c in orbit:hist[int(c)]+=K//(stq*len(orbit))
   path_check+=fac//stq
  # Check endpoint orbit multiplicity and positivity of exact virtual character.
  npath=sum(hist.values());val=char_sum(hist)
  assert val>=0 and val%9==0
  counts+=fac//K*(val//9);endpoint_groups+=1
  dist[str(K)]+=fac//K*(val//9)
  pending=remain
 assert not pending
 if endpoint_groups%10==0:print('endpoint groups',endpoint_groups,'count',counts,'path check',path_check,flush=True)
assert path_check==84**5 and counts>0
out=dict(half_path_orbits=len(paths),half_path_count=path_check,endpoint_signature_groups=len(groups),exact_endpoint_orbits=endpoint_groups,rooted_order10_local_nine_cycle_walks=counts,exterior_trace_order10_per_vertex=9*counts,endpoint_stabilizer_distribution=dict(dist),scope='Exact S9 canonical prefix enumeration, exact endpoint/voltage matching and relative permutation histograms. Exterior character derivative uses even relative permutations: 9 chi0-7 chi1+5 chi2-3 chi3+chi4. Unweighted native crystal.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_order10_census.json').write_text(json.dumps(out,indent=2))
