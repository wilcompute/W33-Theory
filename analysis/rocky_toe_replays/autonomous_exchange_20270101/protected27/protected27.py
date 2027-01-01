"""Exact modular certificate of physical logical control on S11 invariant four-replica memory.
Represent amplitudes in unnormalized orbit sums; all matrix entries integral.
A full traceless rank mod a prime is a rational and real/complex Lie-rank lower bound.
"""
import numpy as np
from itertools import product,combinations
from collections import Counter
import math,json
from fractions import Fraction
from scipy.sparse import coo_matrix
B=list(product(range(2),repeat=4));ixB={b:i for i,b in enumerate(B)}
def gen(n,ws,i=0):
 if i==15:
  if all(w==n*b for w,b in zip(ws,B[i])):yield (n,)
  return
 b=B[i];hi=min([n]+[w if v else n-w for w,v in zip(ws,b)])
 for r in range(hi+1):
  nw=tuple(w-r*v for w,v in zip(ws,b))
  if any(w<0 or w>n-r for w in nw):continue
  if any(w and not any(x[j] for x in B[i+1:]) for j,w in enumerate(nw)):continue
  if any(w!=n-r and all(x[j] for x in B[i+1:]) for j,w in enumerate(nw)):continue
  for tail in gen(n-r,nw,i+1):yield (r,)+tail
def partitions(n,lo=1):
 if n==0:yield ()
 for i in range(lo,n+1):
  for r in partitions(n-i,i):yield (i,)+r
def char(cyc):
 a=[1]+[0]*5
 for j in cyc:
  for k in range(5,j-1,-1):a[k]+=a[k-j]
 return a[5]-a[4]
def z(cyc):
 return math.prod(k**m*math.factorial(m) for k,m in Counter(cyc).items())
assert math.comb(11,5)-math.comb(11,4)==132
dim_exact=sum(Fraction(char(cyc)**4,z(cyc)) for cyc in partitions(11))
assert dim_exact==27
assert sum(Fraction(char(cyc)**2,z(cyc)) for cyc in partitions(11))==1
A=list(gen(11,(5,)*4));ind={a:i for i,a in enumerate(A)}
def sz(a):return math.factorial(11)//math.prod(math.factorial(x) for x in a)
N=[sz(a) for a in A];DQs=[]
for k in range(4):
 ws=[5]*4;ws[k]=4
 E=list(gen(11,tuple(ws)));J={e:j for j,e in enumerate(E)};EN=[sz(e) for e in E]
 rows=[];cols=[];d=[];dt=[]
 for i,a in enumerate(A):
  for l,b in enumerate(B):
   if not b[k] or not a[l]:continue
   c=list(b);c[k]=0;m=ixB[tuple(c)];e=list(a);e[l]-=1;e[m]+=1;j=J[tuple(e)]
   q=a[l]*N[i];assert q%EN[j]==0
   rows.append(j);cols.append(i);d.append(q//EN[j]);dt.append(a[l])
 D=coo_matrix((d,(rows,cols)),shape=(len(E),len(A)),dtype=np.int64).tocsr()
 Dt=coo_matrix((dt,(cols,rows)),shape=(len(A),len(E)),dtype=np.int64).tocsr()
 DQs.append((D,Dt@D))
 print('D',k,len(E),D.nnz,flush=True)
def pair_matrix(ab):
 rows=[];cols=[];data=[]
 for i,a in enumerate(A):
  accum=Counter();non=[l for l,m in enumerate(a) if m]
  accum[i]=sum(math.comb(a[l],2) for l in non)
  for l,m in combinations(non,2):
   b=list(B[l]);c=list(B[m])
   for k in ab:b[k],c[k]=c[k],b[k]
   g,h=ixB[tuple(b)],ixB[tuple(c)];e=list(a)
   e[l]-=1;e[m]-=1;e[g]+=1;e[h]+=1;j=ind[tuple(e)]
   accum[j]+=a[l]*a[m]
  assert sum(accum.values())==55
  for j,v in accum.items():
   if v:
    q=v*N[i];assert q%N[j]==0
    rows.append(j);cols.append(i);data.append(q//N[j])
 return coo_matrix((data,(rows,cols)),shape=(len(A),len(A)),dtype=np.int64).tocsr()
pairs=[(0,1),(0,2),(0,3)]
Ms=[pair_matrix(ab) for ab in pairs]
for ab,M in zip(pairs,Ms):
 complement=tuple(k for k in range(4) if k not in ab)
 assert (M-pair_matrix(complement)).nnz==0
# Hermiticity in the unnormalized orbit basis, where Gram metric is diag(N).
for M in Ms:
 co=M.tocoo()
 # Every entry exactly satisfies Gram symmetry.
 R=M.T.tocsr()
 assert np.array_equal(co.data*np.asarray(N,dtype=np.int64)[co.row],
                        np.asarray(R[co.row,co.col]).ravel()*np.asarray(N,dtype=np.int64)[co.col])
def swap(ab):
 l,m=ab;ids=[]
 for a in A:
  c=[0]*16
  for b,x in zip(B,a):
   b=list(b);b[l],b[m]=b[m],b[l];c[ixB[tuple(b)]]=x
  ids.append(ind[tuple(c)])
 return np.array(ids)
Ss=[swap(ab) for ab in [(0,1),(1,2),(2,3)]]
# basis matrix over F_p: deterministic modular pivot; select independent rows
def pivotrows(X,p):
 V=X.copy();m,n=V.shape;idx=list(range(m));r=0
 for j in range(n):
  a=np.flatnonzero(V[r:,j]%p)
  if not len(a):continue
  k=r+int(a[0]);V[[k,r]]=V[[r,k]];idx[k],idx[r]=idx[r],idx[k]
  V[r]=V[r]*pow(int(V[r,j]),-1,p)%p
  V[r+1:]=(V[r+1:]-V[r+1:,j,None]*V[r])%p
  r+=1
  if r==m:break
 return idx[:r]
def inv(X,p):
 d=len(X);V=np.concatenate((X,np.eye(d,dtype=np.int64)),axis=1)
 for i in range(d):
  k=i+int(np.flatnonzero(V[i:,i])[0]);V[[k,i]]=V[[i,k]]
  V[i]=V[i]*pow(int(V[i,i]),-1,p)%p
  cs=V[:,i].copy();cs[i]=0;V=(V-cs[:,None]*V[i])%p
 assert np.array_equal(V[:,:d],np.eye(d,dtype=np.int64))
 return V[:,d:]
def rank_lie(G,p):
 d=len(G[0]);n=d*d
 # Keep pivot rows indexed in leading-index order. New products use original
 # Lie basis representatives; row-echelon basis is itself made of Lie words.
 V=np.zeros((n,n),np.int64);active=np.zeros(n,bool);todo=[]
 def add(A):
  v=A.ravel().copy()%p
  while True:
   zz=np.flatnonzero(v)
   if not len(zz):return
   i=int(zz[0]);c=v[i]
   if not active[i]:
    v=v*pow(int(c),-1,p)%p;V[i]=v;active[i]=True;todo.append(i)
    return
   v[i:]=(v[i:]-c*V[i,i:])%p
 G=[(X-np.trace(X)*pow(d,-1,p)*np.eye(d,dtype=np.int64))%p for X in G]
 for X in G:add(X)
 i=0
 while i<len(todo):
  A=V[todo[i]].reshape(d,d)
  for B in G:
   add((A@B-B@A)%p)
   if len(todo)==n-1:
    assert sum(bool(x) for x in active)==n-1
    return len(todo),i+1,todo
  i+=1
  if i%100==0:print('mod rank',p,i,len(todo),flush=True)
 return len(todo),i,todo
def main(p):
 rng=np.random.default_rng(2527)
 Y=rng.integers(0,p,(len(A),32),dtype=np.int64)
 for D,Q in DQs:
  for k in range(5,0,-1):Y=(Y-pow(k*(k+2),-1,p)*(Q@Y%p))%p
 c=pivotrows(Y.T,p);assert len(c)==27
 Y=Y[:,c];r=pivotrows(Y,p);assert len(r)==27
 Y=Y@inv(Y[r],p)%p
 assert np.array_equal(Y[r],np.eye(27,dtype=np.int64))
 assert all(not np.any(D@Y%p) for D,Q in DQs)
 G=[];T=[]
 for M in Ms:
  W=M@Y%p;X=W[r]
  assert not np.any((Y@X-W)%p);G.append(X)
 for ids in Ss:
  W=Y[ids];X=W[r]
  assert not np.any((Y@X-W)%p);T.append(X)
 print('basis',p,r,flush=True)
 rank,processed,piv=rank_lie(G,p)
 print('pair only rank',p,rank,processed,flush=True)
 if rank<728:
  rank2,processed2,piv2=rank_lie(G+T,p)
 else:rank2,processed2,piv2=rank,processed,piv
 print('all rank',p,rank2,processed2,flush=True)
 assert rank==rank2==728
 return dict(prime=p,orbit_count=len(A),basis_pivot_rows=list(map(int,r)),projector_rank=len(c),character_invariant_dimension=int(dim_exact),complementary_pair_exact_checks=3,verified_exact_intertwining=len(G)+len(T),pair_lie_rank=rank,commutator_queue_processed=processed,pair_rank_pivots=piv,pair_copy_lie_rank=rank2,pair_copy_queue_processed=processed2,logical_pair_matrices=[a.tolist() for a in G])
if __name__=='__main__':
 out=[main(p) for p in [257,509]]
 print(json.dumps(out,indent=2))
 with open('exact.json','w') as f:json.dump(out,f,indent=2)
