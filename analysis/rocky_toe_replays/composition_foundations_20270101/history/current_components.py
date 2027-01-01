"""Exact phase-constraint rank on multi-current gauge components."""
import itertools,json, numpy as np
from collections import Counter

def rank(A,p=101):
 A=np.array(A,dtype=np.int64)%p;r=0
 for j in range(A.shape[1]):
  k=np.flatnonzero(A[r:,j])
  if not len(k):continue
  k+=r; i=int(k[0]);A[[i,r]]=A[[r,i]]
  A[r]=A[r]*pow(int(A[r,j]),-1,p)%p
  for i in np.flatnonzero(A[:,j]):
   if i!=r:A[i]=(A[i]-A[i,j]*A[r])%p
  r+=1
  if r==len(A):break
 return r
def comps(shifts):
 N=len(shifts[0]);parent=list(range(2*N))
 def find(i):
  while parent[i]!=i:parent[i]=parent[parent[i]];i=parent[i]
  return i
 for s in shifts:
  assert set(s)==set(range(N))
  for i,j in enumerate(s):
   p,q=find(i),find(N+j)
   if p!=q:parent[p]=q
 r=[find(i)for i in range(2*N)];ids={v:i for i,v in enumerate(sorted(set(r)))}
 c=[ids[v]for v in r];C=len(ids)
 # A row per conditional coherence: phi_minus - phi_plus - common_phi = -arg c_g.
 A=np.zeros((N,C+1),dtype=np.int64)
 for g in range(N):
  A[g,c[N+g]]+=1;A[g,c[g]]-=1;A[g,-1]=-1
 # Rank upper = C+1 minus connected component count of coherence graph
 # and modulo rank suffices for impossibility example over 101 roots.
 modrank=rank(A)
 pair=Counter(Counter(c).values())
 # exact left obstruction for prime-phase test if rank insufficient.
 # try basis target phase concentrated at one g; one e_i not in im(A) iff rank deficient.
 witness=None
 if modrank<N:
  for i in range(min(N,100)):
   z=np.zeros((N,1),dtype=int);z[i,0]=1
   if rank(np.c_[A,z])>modrank:witness=i;break
  assert witness is not None
 # Important modular obstruction does not automatically forbid real angles.
 # To prove a genuine U(1) obstruction find exact real left-null row vector
 # with integer coefficient and dot target !=0, not a modular-only relation.
 # Instead use analytic row equivalences: equal rows require equal phases.
 by={}
 duplicate=None
 for i,row in enumerate(A):
  t=tuple(row)
  if t in by:duplicate=(by[t],i);break
  by[t]=i
 # Also rank over real equals rank over GF for graph incidence extended by one vector unless
 # the nonzero cycle signed lengths are divisible by p. Use exact graph formula.
 edges=[(c[g],c[N+g])for g in range(N)]
 adj=[[]for i in range(C)]
 for a,b in edges:
  adj[a].append((b,1));adj[b].append((a,-1))
 # if integer common_phi gradient is impossible, column adds rank one
 visited={};k=0;inconsistent=False
 for root in range(C):
  if root in visited:continue
  k+=1;visited[root]=0;todo=[root]
  while todo:
   a=todo.pop()
   for b,s in adj[a]:
    desired=visited[a]+s
    if b in visited:
     inconsistent|=visited[b]!=desired
    else:
     visited[b]=desired;todo.append(b)
 exactrank=C-k+int(inconsistent)
 assert exactrank==modrank
 # Construct exact sparse integer left-null combination of cycle rows,
 # not relying on modular rank to rule out a continuous U(1) solution.
 parent2=list(range(C));tree_adj=[[]for _ in range(C)];nontree=[]
 def find2(i):
  while i!=parent2[i]:i=parent2[i]
  return i
 for i,(a,b) in enumerate(edges):
  ra,rb=find2(a),find2(b)
  if ra==rb:nontree.append(i)
  else:
   parent2[ra]=rb;tree_adj[a].append((b,i,1));tree_adj[b].append((a,i,-1))
 left=None;first=None
 for i in nontree:
  a,b=edges[i];vis={b:None};todo=[b]
  while todo and a not in vis:
   v=todo.pop()
   for u,j,sgn in tree_adj[v]:
    if u not in vis:vis[u]=(v,j,sgn);todo.append(u)
  assert a in vis
  cycle=np.zeros(N,dtype=np.int64);cycle[i]=1;v=a
  while v!=b:
   v,j,sgn=vis[v];cycle[j]=sgn
  assert np.max(abs(cycle@A[:,:-1]))==0
  length=int(cycle.sum())
  if length==0:left=cycle;break
  if first is None:first=(cycle,length)
  else:
   left=length*first[0]-first[1]*cycle;break
 data=None
 if exactrank<N:
  assert left is not None and np.any(left) and np.max(abs(left@A))==0
  j=int(np.flatnonzero(left)[0]);coeff=int(left[j])
  data=dict(nonzero_coherence_rows=int(np.count_nonzero(left)),witness_row=j,coefficient=coeff,
     phase_at_witness_in_units_pi=f'1/{2*abs(coeff)}',
     resulting_forbidden_cycle_phase_in_units_pi='.5' if coeff>0 else '-.5',
     integer_cycle=[(int(i),int(left[i]))for i in np.flatnonzero(left)])
 return dict(N=N,component_count=C,component_sizes={str(i):int(j)for i,j in sorted(pair.items())},
  independent_phase_directions=exactrank,unsolved_phase_directions=N-exactrank,
  repeated_consistency_rows=list(duplicate)if duplicate is not None else None,exact_U1_obstruction=data)
def gauge(Lx,Ly,q):
 # Directed positive coordinate links, distinct even for cycles of length two.
 n=Lx*Ly
 def translate(v,k):
  x,y=divmod(v,Ly)
  return ((x+1)%Lx)*Ly+y if k==0 else x*Ly+(y+1)%Ly
 E=[(v,translate(v,k))for v in range(n)for k in range(2)]
 m=len(E);B=np.zeros((n,m),dtype=np.int64)
 for j,(a,b)in enumerate(E):B[a,j]-=1;B[b,j]+=1
 # enumerate only a fundamental cycle basis by solving spanning tree flux from chords
 tree=[];parent=list(range(n))
 def find(i):
  while parent[i]!=i:i=parent[i]
  return i
 for j,(a,b)in enumerate(E):
  a,b=find(a),find(b)
  if a!=b:parent[a]=b;tree.append(j)
 assert len(tree)==n-1
 chord=[j for j in range(m)if j not in tree]
 # exact unimodular incidence inverse
 T=B[:-1,tree];Ti=np.rint(np.linalg.inv(T)).astype(np.int64);assert np.array_equal(T@Ti,np.eye(n-1,dtype=int))
 C=B[:-1,chord];cf=np.array(list(itertools.product(range(q),repeat=len(chord))),dtype=np.int64)
 states=[]
 for x in range(n):
  b=np.zeros(n,dtype=np.int64);b[x]+=1;b[0]-=1
  treeflow=(b[:-1,None]-C@cf.T);tf=(Ti@treeflow).T%q
  F=np.empty((len(cf),m),dtype=np.int64);F[:,tree]=tf;F[:,chord]=cf
  assert np.max(abs((F@B.T-b)%q))==0
  states.extend((x,tuple(row))for row in F)
 idx={s:i for i,s in enumerate(states)};N=len(states)
 shifts=[]
 for k in [0,1]:
  S=[]
  for x,e in states:
   y=translate(x,k);f=list(e);f[2*x+k]=(f[2*x+k]+1)%q
   S.append(idx[(y,tuple(f))])
  shifts.append(np.array(S,dtype=int))
 return states,shifts
def main():
 a=[]
 for n in [7,9,15]:
  a.append(dict(label='ring',size=n,**comps([np.roll(np.arange(n),-1)])))
 for lx,ly in [(3,3),(3,5),(4,4)]:
  n=lx*ly; s=np.arange(n).reshape(lx,ly)
  a.append(dict(label='coordinate torus comparator',size=[lx,ly],**comps([np.roll(s,-1,axis=0).ravel(),np.roll(s,-1,axis=1).ravel()])))
 for lx,ly,q in [(2,2,2),(2,2,3),(2,3,2)]:
  states,ss=gauge(lx,ly,q)
  a.append(dict(label='quantum Gauss torus comparator',size=[lx,ly],q=q,**comps(ss)))
 return dict(cases=a)
if __name__=='__main__': print(json.dumps(main(),indent=2))
