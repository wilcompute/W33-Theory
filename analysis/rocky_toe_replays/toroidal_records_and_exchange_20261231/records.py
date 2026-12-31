"""Topological memory and record visibility under actual Csaszar x circle growth.
Independent reimplementation from parallel fa32c7a, not a dynamical metric."""
from itertools import combinations
from collections import defaultdict, deque, Counter
from math import acos,pi
from random import Random
import numpy as np, json
def sub(T,k):return combinations(sorted(T),k)
def edge(a,b):return tuple(sorted((a,b)))
def rank(rows):
 p={}
 for x in rows:
  while x:
   i=x.bit_length()-1
   if i in p:x^=p[i]
   else:p[i]=x;break
 return len(p)
def parity(x):return x.bit_count()&1
class Mesh:
 def __init__(self):
  faces={tuple(sorted((i,(i+1)%7,(i+j)%7))) for i in range(7) for j in (3,5)}
  self.cells=set();self.faces=defaultdict(set);self.edges=Counter();self.n=21
  for l in range(3):
   for f in sorted(faces):
    lo=[7*l+i for i in f];hi=[7*((l+1)%3)+i for i in f]
    for j in range(3):self.edit(lo[:j+1]+hi[j:],1)
  # Use the parallel integral winding cocycles, trivialized along a seed tree.
  D={0:(0,0),1:(1,0),2:(0,1),3:(1,1),4:(-1,-1),5:(0,-1),6:(-1,0)}
  disp={(i,j):np.array([*D[(j-i)%7],(j//7-i//7+1)%3-1])for i,j in self.edges}
  adj=defaultdict(list)
  for i,j in self.edges:adj[i].append((j,disp[i,j]));adj[j].append((i,-disp[i,j]))
  W={0:np.zeros(3,dtype=int)};q=deque([0])
  while q:
   i=q.popleft()
   for j,d in adj[i]:
    if j not in W:W[j]=W[i]+d;q.append(j)
  self.labels={}
  for i,j in self.edges:
   x,y,z=W[i]+disp[i,j]-W[j]
   assert (x+2*y)%7==0 and z%3==0
   self.labels[i,j]=int(((x+2*y)//7)%2)+2*int(y%2)+4*int((z//3)%2)
  self.seed=set(self.edges);self.records=[];self.moves=[]
 def edit(self,T,s):
  T=tuple(sorted(T))
  if s>0:assert T not in self.cells;self.cells.add(T)
  else:self.cells.remove(T)
  for e in sub(T,2):
   self.edges[e]+=s
   if not self.edges[e]:del self.edges[e]
  for f in sub(T,3):
   if s>0:self.faces[f].add(T)
   else:
    self.faces[f].remove(T)
    if not self.faces[f]:del self.faces[f]
 def neigh(self,T):return {f:next(iter(self.faces[f]-{T}))for f in sub(T,3)}
 def marked(self,T):return len({next(iter(set(U)-set(T)))for U in self.neigh(T).values()})==4
 def w(self,a,b):return 0 if a==b else self.labels[edge(a,b)]
 def record(self,V,root,pivot,controls):
  E=list(sub(V,2));assert len(E)==10
  fs=[tuple(sorted((root,a,b)))for a,b in sub(set(V)-{root},2)]
  assert all(f in self.faces for f in fs)
  C=Counter(e for f in fs for e in sub(f,2))
  assert {e for e,k in C.items()if k%2}==set(E)
  z=0
  for a,b in E:z^=self.w(a,b)
  assert z==0
  # Connection-basis X on record has plaquette syndrome.
  syndrome=sum(len(set(sub(f,2))&set(E))%2 for f in self.faces)
  assert syndrome>0
  self.records.append(set(E));self.moves.append((pivot,controls,syndrome))
 def block(self,T,omit,k):
  x=self.n;self.n+=1;ng=self.neigh(T);old=set(self.edges)
  self.edit(T,-1)
  for f in ng:self.edit((*f,x),1)
  for i in T:self.labels[i,x]=self.w(i,omit)
  assert old<=set(self.edges)
  # Prepare anchor edge |+>, other new edges |0>; 3 pairs of CNOTs.
  assert all(self.w(x,i)==self.w(x,omit)^self.w(omit,i)for i in T)
  self.record((*T,x),x,edge(omit,x),6)
  for f in [f for f in ng if omit in f][:k]:
   U=ng[f];y=next(iter(set(U)-set(f)));a=omit
   old=set(self.edges)
   assert edge(x,y) not in old
   self.labels[y,x]=self.w(y,a)^self.w(a,x)
   self.edit((*f,x),-1);self.edit(U,-1)
   for e in sub(f,2):self.edit((*e,x,y),1)
   assert old<=set(self.edges) and set(self.edges)-old=={edge(x,y)}
   assert self.w(x,y)==self.w(x,a)^self.w(a,y)
   self.record((*f,x,y),x,edge(x,y),2)
  child=tuple(sorted((set(T)-{omit})|{x}))
  assert self.marked(child);return child
 def stellar(self,T):
  x=self.n;self.n+=1;a=T[0];ng=self.neigh(T);self.edit(T,-1)
  for f in ng:self.edit((*f,x),1)
  for i in T:self.labels[i,x]=self.w(i,a)
  self.record((*T,x),x,edge(a,x),6)
 def check(self):
  assert self.seed<=set(self.edges)
  assert all(len(x)==2 for x in self.faces.values())
  assert all(self.w(a,b)^self.w(b,c)^self.w(a,c)==0 for a,b,c in self.faces)
  E=sorted(self.edges);ix={e:i for i,e in enumerate(E)}
  triangles=[sum(1<<ix[e]for e in sub(f,2))for f in self.faces]
  cycles=[sum(1<<ix[e]for e in rec)for rec in self.records]
  b=rank(triangles)
  assert len(E)-(self.n-1)-b==3
  assert rank(triangles+cycles)==b
  assert rank(cycles)==len(self.records)
  return b
 def systoles(self):
  adj=[[]for _ in range(self.n)]
  for i,j in self.edges:
   a=self.labels[i,j];adj[i].append((j,a));adj[j].append((i,a))
  best=[999999]*8
  for root in range(self.n):
   d=[-1]*(8*self.n);d[8*root]=0;q=deque([8*root])
   remaining=7
   while q and remaining:
    v,a=divmod(q.popleft(),8)
    for w,b in adj[v]:
     z=8*w+(a^b)
     if d[z]<0:
      d[z]=d[8*v+a]+1;q.append(z)
      if w==root and a^b:remaining-=1;best[a^b]=min(best[a^b],d[z])
  return best[1:]
def seed_cost(M):
 vals=np.arange(2**20,dtype=np.uint32)*2
 C=np.zeros((7,len(vals)),dtype=np.int16)
 for i,j in M.seed:
  t=(((vals>>i)^(vals>>j))&1).astype(np.int16);a=M.labels[i,j]
  for k in range(1,8):C[k-1]+=1-t if parity(a&k) else t
 return C, vals
def cosystoles(M,C,vals,extra=False):
 # Factor elimination on newly added vertices, exact in each of the 7 cohomology classes.
 factors=[];width=0
 for i,j in set(M.edges)-M.seed:
  a=M.labels[i,j];f=np.array([[parity(a&k),1^parity(a&k),1^parity(a&k),parity(a&k)]for k in range(1,8)],dtype=np.int16)
  factors.append(((i,j),f))
 for v in reversed(range(21,M.n)):
  active=[(s,f)for s,f in factors if v in s]
  factors=[(s,f)for s,f in factors if v not in s]
  if not active:continue
  scope=sorted(set().union(*(set(s)for s,f in active))-{v});width=max(width,len(scope))
  if len(scope)>19:return None,width
  x=np.arange(1<<len(scope),dtype=np.uint32)
  A=[]
  # v is last in local assignments.
  allscope=scope+[v];pos={a:i for i,a in enumerate(allscope)}
  for val in (0,1):
   y=x|(val<<len(scope));acc=np.zeros((7,len(x)),dtype=np.int16)
   for s,f in active:
    ix=sum(((y>>pos[w])&1)<<i for i,w in enumerate(s))
    acc+=f[:,ix]
   A.append(acc)
  factors.append((tuple(scope),np.minimum(*A)))
 full=C.copy()
 for s,f in factors:
  ix=sum(((vals>>w)&1)<<i for i,w in enumerate(s)) if s else 0
  if s:full+=f[:,ix]
  else:full+=f[:,0,None]
 best=full.min(axis=1)
 return (best.tolist(),width,(full-C).min(axis=1).tolist()) if extra else (best.tolist(),width)
def local_isometries():
 # Verify on all flat local basis assignments with arbitrary potential.
 # A: four old vertices 0..3, new vertex 4, anchor 0.
 A=0;B=0
 for m in range(16):
  p=[0]+[(m>>j)&1 for j in range(4)]
  bits={edge(i,j):p[i]^p[j]for i,j in combinations(range(4),2)}
  bits[0,4]=p[4]
  for i in range(1,4):
   bits[i,4]=0
   bits[i,4]^=bits[0,4]
   bits[i,4]^=bits[0,i]
  assert all(bits[i,j]==p[i]^p[j]for i,j in combinations(range(5),2))
  A+=1
  # B: missing diagonal between apices 3,4, use shared-face vertex 0
  bits={edge(i,j):p[i]^p[j]for i,j in combinations(range(5),2)if(i,j)!=(3,4)}
  bits[3,4]=bits[0,3]^bits[0,4]
  assert all(bits[i,j]==p[i]^p[j]for i,j in combinations(range(5),2))
  B+=1
 return {'A_flat_basis_checks':A,'B_flat_basis_checks':B,'A_CNOTs':6,'B_CNOTs':2}
def main():
 M=Mesh();C,v=seed_cost(M);a=M.check();z=M.systoles();x,_=cosystoles(M,C,v)
 print('seed',a,z,x,file=__import__('sys').stderr)
 out=[]
 theta=acos(1/3)/pi;c=3-6*theta;p,q=3*c-1,1-c
 for mode in ('pinned','rotate','spread'):
  M=Mesh();T=next(T for T in sorted(M.cells)if M.marked(T));r=0;R=Random(71);rows=[]
  for b in range(1,101):
   r+=p;k=int(r/q);r-=k*q
   if mode=='spread':
    poss=[t for t in R.sample(sorted(M.cells),12)if M.marked(t)]+[T]
    T=min(poss,key=lambda t:sum(M.edges[e]**2 for e in sub(t,2)))
   T=M.block(T,T[-1]if mode=='pinned'else T[0],k)
   if b in [1,3,10,30,100]:
    d=M.check();zz=M.systoles();xx,w=cosystoles(M,C,v)
    assert all(a<=b for a,b in zip(zz,z))
    if xx is not None:assert all(a>=b for a,b in zip(xx,x))
    row=dict(block=b,vertices=M.n,edges=len(M.edges),tetrahedra=len(M.cells),ticks=len(M.records),rank_boundaries=d,logical_qubits=3,record_rank_in_homology=0,Z_class_distances=zz,X_class_distances=xx,elimination_width=w,CNOT_count=sum(k for _,k,_ in M.moves),new_cycle_record_flux_min=min(s for _,_,s in M.moves),new_cycle_record_flux_max=max(s for _,_,s in M.moves))
    print(mode,row,file=__import__('sys').stderr);rows.append(row)
  out.append(dict(mode=mode,rows=rows))
 M=Mesh();rows=[]
 for depth in (1,2):
  for T in sorted(M.cells):M.stellar(T)
  d=M.check();zz=M.systoles();xx,w,extra=cosystoles(M,C,v,True)
  row=dict(depth=depth,vertices=M.n,edges=len(M.edges),tetrahedra=len(M.cells),ticks=len(M.records),rank_boundaries=d,Z_class_distances=zz,X_class_distances=xx,minimum_added_cost=extra,elimination_width=w)
  assert zz==z and xx==[3**depth*k for k in x] and extra==[(3**depth-1)*k for k in x]
  print('uniform',row,file=__import__('sys').stderr);rows.append(row)
 # Local tetrahedral boundary data with r vertices of label 1. Internal
 # added-edge optimum recurrence for uniform stellar depth l.
 F=[0]*5;rec=[]
 for l in range(1,13):
  G=[min((r if b==0 else 4-r)+(4-r)*F[r+b]+r*F[r-1+b] if 0<r<4 else (0 if b==r//4 else 4)+4*F[r-r//4+b] for b in (0,1)) for r in range(5)]
  assert G==[0,(3**l-1)//2,3**l-1,(3**l-1)//2,0]
  rec.append(G);F=G
 print(json.dumps(dict(stellar_cost_recurrence=rec,seed=dict(edges=len(Mesh().edges),vertices=21,boundary_rank=a,Z_class_distances=z,X_class_distances=x),histories=out,uniform_stellar=rows,local_isometries=local_isometries()),indent=2))
if __name__=='__main__':main()
