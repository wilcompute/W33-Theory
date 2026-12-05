"""Integer CSS chain construction and weighted-homology exact distance replay."""
import heapq,json,sys
from pathlib import Path
from itertools import combinations,permutations,product
import numpy as np
V=[(i,) for i in range(15)]
E=list(combinations(range(15),2))
T=[tuple(sorted((r+x)%15 for x in (0,p[0],p[0]+p[1],7))) for r in range(15) for p in permutations((1,2,4))]
F=sorted({q for t in T for q in combinations(t,3)})
ei={e:i for i,e in enumerate(E)}
assert len(E)==105 and len(F)==180
def voltage(i,j):
 k=(j-i)%15
 if k>7:return tuple(-a for a in voltage(j,i))
 return ((k>>1)&1,(k>>2)&1,(i+k)//15)
def trace(c):
 sg=np.zeros(105,dtype=int)
 for a,b in zip(c,c[1:]+c[:1]):sg[ei[tuple(sorted((a,b)))]]+=1 if a<b else -1
 return sg
W=np.array([voltage(i,j) for i,j in E])
C=np.array([trace(t) for t in F],dtype=int)
assert not (C@W%3).any()
def rank(a):
 a=np.array(a)%3; r=0
 for j in range(a.shape[1]):
  x=np.flatnonzero(a[r:,j])
  if not len(x):continue
  k=r+x[0];a[[k,r]]=a[[r,k]];a[r]=a[r]*a[r,j]%3
  a[r+1:]=(a[r+1:]-a[r+1:,j,None]*a[r])%3;r+=1
  if r==len(a):break
 return r
M=np.array(list(product(range(3),repeat=3)))
ch=[e for e in M if any(e) and next(a for a in e if a)==1]
def code(z):
 counts=np.array(z,int); lens=counts+1; N=sum(lens); checksX=np.zeros((15+sum(z),N),dtype=np.int8)
 S=np.zeros((105,N),dtype=np.int8); start=0;nextv=15
 for k,((i,j),length) in enumerate(zip(E,lens)):
  verts=[i,*range(nextv,nextv+length-1),j]
  nextv+=length-1
  for l,(a,b) in enumerate(zip(verts,verts[1:])):
   checksX[a,start+l]=-1;checksX[b,start+l]=1;S[k,start+l]=1
  start+=length
 checksZ=C@S
 assert not (checksX@checksZ.T).any()
 assert rank(checksX)==14+sum(z) and rank(checksZ)==88
 assert N-rank(checksX)-rank(checksZ)==3
 # Witness cocycles via any minimum original X representative supported on one segment per edge.
 d=distances(lens)
 print('qudits',N,'rankX/Z',rank(checksX),rank(checksZ),'max check weights',*(np.count_nonzero(x,axis=1).max() for x in (checksX,checksZ)),
       'min closed-walk lengths by projective homology',[int(d[tuple(c)]) for c in ch],flush=True)
 return int(min(d[tuple(c)] for c in ch)),checksX,checksZ

def distances(lens):
 # 27-sheet cohomology cover. A shortest closed walk carrying a nonzero class
 # minimized over nonzero classes equals the CSS distance, by support-flow decomposition.
 Edges={u:[] for u in range(15)}
 for (a,b),l in zip(E,lens):
  for i,j in ((a,b),(b,a)):
   vv=np.array(voltage(i,j));Ed=(M+vv)%3
   Edges[i].append((j,l,Ed@np.array([9,3,1])))
 ds=np.full(27,999)
 for root in range(15):
  d=np.full((15,27),999);d[root,0]=0
  queue=[(0,root,0)]
  while queue:
   w,i,c=heapq.heappop(queue)
   if d[i,c]!=w:continue
   for j,l,new in Edges[i]:
    q=new[c]; k=w+l
    if k<d[j,q]:
     d[j,q]=k;heapq.heappush(queue,(k,j,q))
  ds=np.minimum(ds,d[root])
 return {tuple(c):w for c,w in zip(M,ds)}

cert=json.loads(Path(__file__).with_name('designs.json').read_text())
partition=cert['partition']
assert len(partition)==35
R=np.array([trace(tuple(t)) for t in partition])
assert np.all(np.sum(np.abs(R),axis=0)==1) and np.all(np.any(R@W%3,axis=1))
print('edge-partition certificate: 35 disjoint homologically nontrivial triangles')
def short_tri_types():
 a=set()
 for t in combinations(range(15),3):
  r=trace(t)
  if not np.any(r@W%3):continue
  a.add(tuple(sorted(min(j-i,15-j+i)-1 for i,j in combinations(t,2))))
 return a
Q=short_tri_types()
for d in (4,5,6):
 # Triangle constraints alone are a lower bound. Verify the minimizing
 # cyclic candidate against all walk lengths with the exact cover.
 b=min((sum(a),a) for a in product(range(d-2),repeat=7)
       if all(sum(a[i] for i in q)>=d-3 for q in Q))
 z=[b[1][min(j-i,15-j+i)-1] for i,j in E]
 print('cyclic target',d,'extra',sum(z),'step increments',b[1],flush=True)
 assert code(z)[0]>=d
for name,z in cert.items():
 if name=='partition':continue
 print(name,flush=True)
 d,x,y=code(z);assert d==int(name[-1])
 if '--matrices' in sys.argv:np.savez_compressed(name+'.npz',hx=x%3,hz=y%3,dual_hx=y%3,dual_hz=x%3)
print('balanced28: add eight segments to every edge of irregular4',flush=True)
balanced=np.array(cert['irregular4'])+8
d,x,y=code(balanced);assert d==28 and x.shape[1]==994
if '--matrices' in sys.argv:np.savez_compressed('balanced28.npz',hx=x%3,hz=y%3,dual_hx=y%3,dual_hz=x%3)
