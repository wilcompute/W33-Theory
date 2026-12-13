"""Exact E8 simplex-state reflection graph, discrete holonomy and spin embeddings."""
import itertools as it,json
from collections import Counter,deque
import numpy as np
import sympy as sp
from fractions import Fraction
from functools import reduce
def orbit():
 R=[]
 for i,j in it.permutations(range(9),2):
  v=np.zeros(9,dtype=int);v[i]=3;v[j]=-3;R.append(tuple(v))
 for t in it.combinations(range(9),3):
  v=-np.ones(9,dtype=int);v[list(t)]=2;R.extend([tuple(v),tuple(-v)])
 R=np.array(sorted({max(r,tuple(-x for x in r)) for r in R}),dtype=np.int16)
 lookup={tuple(r):(i,1) for i,r in enumerate(R)};lookup.update({tuple(-r):(i,-1) for i,r in enumerate(R)})
 def action(a):
  q=[lookup[tuple(r)] for r in R-np.outer(R@a//9,a)]
  return np.array([i for i,s in q]),np.array([s for i,s in q],dtype=np.int8)
 refl=[action(a) for a in R];G=[]
 for i in range(8):
  a=np.zeros(9,dtype=int);a[i]=3;a[i+1]=-3;G.append(action(a))
 a=-np.ones(9,dtype=int);a[:3]=2;G.append(action(a))
 f=(np.sum(R.astype(int)**3,axis=1)//18).astype(np.int8)
 seen={f.tobytes():0};states=[f]
 for v in states:
  for p,s in G:
   w=v[p]*s;k=w.tobytes()
   if k not in seen:seen[k]=len(states);states.append(w)
 assert len(states)==1920
 X=np.array(states,dtype=np.int16);D=X@X.T;hist=Counter(map(int,D[0]))
 assert all(Counter(map(int,row))==hist for row in D)
 F=X.astype(np.int64).T@X.astype(np.int64);assert np.array_equal(F@F,1440*F) and np.trace(F)==112*1440
 A=(D==24).astype(np.int64);neighbors=set(np.flatnonzero(A[0]))
 root_for={seen[(f[p]*s).tobytes()]:i for i,(p,s) in enumerate(refl) if (f[p]*s).tobytes()!=f.tobytes()}
 assert set(root_for)==neighbors and len(neighbors)==84
 assert np.array_equal(A@X,24*X)
 vals=sorted(hist,reverse=True);groups=[np.flatnonzero(D[0]==v) for v in vals];quot=[]
 for g in groups:
  tab=np.stack([A[np.ix_(g,h)].sum(1) for h in groups],axis=1)
  assert np.all(tab==tab[0]);quot.append(tab[0].tolist())
 e=np.zeros(len(X),dtype=np.int64);e[0]=1
 eigs=[84,24,0,-6,-12]
 for z in eigs:e=A@e-z*e
 assert not np.any(e)
 # Transitivity means the polynomial annihilates every column, not just e0.
 v=np.zeros(len(X),dtype=np.int64);v[0]=1;mom=[];anti=[];opp=int(np.flatnonzero(D[0]==-84)[0])
 for k in range(5):mom.append(int(v[0])*len(X));anti.append(int(v[opp])*len(X));v=A@v
 V=sp.Matrix([[z**k for z in eigs] for k in range(5)]);mul=list(map(int,V.inv()*sp.Matrix(mom)));par=list(map(int,V.inv()*sp.Matrix(anti)))
 assert mul==[1,196,1100,448,175]
 # Antipodal odd 24-eigenspace has dimension 112, equal to image of X.
 evenodd=[[(m+p)//2,(m-p)//2] for m,p in zip(mul,par)];assert evenodd[1]==[84,112]
 hol=Counter();transpositions=set();I=np.eye(9,dtype=np.int64)*9
 for i in sorted(neighbors):
  ri=root_for[i];v=X[i]
  for rt,(p,s) in enumerate(refl):
   j=seen[(v[p]*s).astype(np.int8).tobytes()]
   if j not in neighbors or j<=i:continue
   rj=root_for[j];M=(I-np.outer(R[rj],R[rj]))@(I-np.outer(R[rt],R[rt]))@(I-np.outer(R[ri],R[ri]))
   assert np.all((M==0)|(M==729)) and np.all(M.sum(0)==729) and np.all(M.sum(1)==729)
   perm=np.argmax(M,axis=0);moved=tuple(k for k in range(9) if perm[k]!=k);hol[len(moved)]+=1
   if len(moved)==2:transpositions.add(moved)
 assert len(transpositions)==36 and hol=={2:756}
 dist=np.full(len(X),-1,int);dist[0]=0;q=deque([0])
 while q:
  i=q.popleft()
  for j in np.flatnonzero(A[i]):
   if dist[j]<0:dist[j]=dist[i]+1;q.append(j)
 # All links are orthogonal maps; loop holonomy is S9 and not a spacetime connection.
 return dict(states=len(X),frame_rank=112,frame_operator_eigenvalue=1440,overlap_counts={str(Fraction(k,84)):v for k,v in sorted(hist.items())},
 degree=84,nearest_overlap='2/7',equitable_quotient=quot,overlap_shell_order=vals,adjacency_spectrum=dict(zip(map(str,eigs),mul)),
 antipodal_even_odd_multiplicities=dict(zip(map(str,eigs),evenodd)),harmonic_cubic_exact_odd_eigenspace=True,
 triangle_holonomy_moved_points=dict(hol),triangle_transpositions=len(transpositions),holonomy='S9',graph_distances={str(k):v for k,v in Counter(map(int,dist)).items()},
 laplacian_gap=60,normalized_gap='5/7',scope='exact internal finite graph and holonomy; no spacetime curvature or gravitational dynamics')
def partitions(n,m=1):
 if n==0:yield ()
 for k in range(m,n+1):
  for rest in partitions(n-k,k):yield (k,)+rest
def char(ds):return Counter(w for d in ds for w in range(1-d,d,2))
def sym3(ds):
 w=list(char(ds).elements());return Counter(sum(w[i] for i in c) for c in it.combinations_with_replacement(range(len(w)),3))
def decomp(C):return {k:C[k]-C[k+2] for k in range(max(C),-1,-1) if C[k]-C[k+2]}
def susy(m):
 c=Counter(m);mult={}
 for k in range(max(c),0,-1):
  n=c[k]
  if n<0:return None
  if n:
   mult[k-1]=n;c[k]-=n;c[k-1]-=2*n
   if k>=2:c[k-2]-=n
 return mult if not any(c.values()) else None
def spin():
 allrows=[]
 for ds in partitions(8):
  if any(ds.count(d)%2 for d in set(ds) if d%2==0) or ds==(1,)*8:continue
  m=decomp(sym3(ds));assert sum((k+1)*v for k,v in m.items())==120
  even=sum((k+1)*v for k,v in m.items() if not k%2)
  allrows.append(dict(vector_dims=ds,spin_multiplicities=m,integer_half_integer=[even,120-even],massive_N1_superspin2_multiplicities=susy(m)))
 reps=[((0,0,1,1),2),((0,0,3,3),1),((1,1,0,0),2),((1,1,2,2),1),((2,2,1,1),1),((3,3,0,0),1)]
 def wc(k):return Counter(range(-k,k+1,2))
 def prod(a,b):return Counter({w:sum(n*b.get(w-v,0) for v,n in a.items()) for w in range(min(a)+min(b),max(a)+max(b)+1)})
 groups=[]
 for assign in it.product(range(4),repeat=3):
  ids=sorted(set(assign)-{0})
  if ids!=list(range(1,len(ids)+1)):continue
  blocks=tuple(tuple(i for i,k in enumerate(assign) if k==a) for a in ids)
  if tuple(sorted(blocks))!=blocks:continue
  chars=Counter()
  for (s,*ks),m in reps:
   for i,a in enumerate(assign):
    if a==0:m*=ks[i]+1
   dec=[list(decomp(reduce(prod,[wc(ks[i]) for i in b],Counter({0:1}))).items()) for b in blocks]
   for z in it.product(*dec):
    h=tuple(k for k,n in z);n=m
    for k,w in z:n*=w
    chars[s,h]+=n
  good={};bad={}
  for h in sorted({h for s,h in chars}):
   m={s:n for (s,k),n in chars.items() if h==k};sol=susy(m)
   if sol is None:bad[str(h)]=m
   else:good[str(h)]=sol
  groups.append(dict(diagonal_blocks=blocks,supersymmetry_possible=not bad,obstructions=bad,multiplets=good if not bad else None,
    joint_spin_internal_singlet_dim=chars[0,(0,)*len(blocks)]))
 assert len(allrows)==9 and len(groups)==15
 assert sum(x['massive_N1_superspin2_multiplicities'] is not None for x in allrows)==2
 assert [g['diagonal_blocks'] for g in groups if g['supersymmetry_possible']]==[(),((0,2),),((0,1),)]
 assert all(g['joint_spin_internal_singlet_dim']==0 for g in groups if g['supersymmetry_possible'] and g['diagonal_blocks'])
 return dict(real_orthogonal_embeddings=allrows,residual_diagonal_subgroups=groups,scope='real O8 conjugacy representation types; abstract massive N1; no physical rotation embedding, no supersymmetric action')
if __name__=='__main__':print(json.dumps(dict(orbit=orbit(),spin=spin()),indent=2))
