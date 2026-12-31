"""Complementary binary quartic factorization codes from actual winding tags."""
import numpy as np
from itertools import combinations, combinations_with_replacement
from collections import Counter
import json
from math import comb
pairs=list(combinations_with_replacement(range(5),2))
def rank(A):
 A=np.array(A,dtype=int)%7;r=0
 for j in range(A.shape[1]):
  pos=np.flatnonzero(A[r:,j])
  if len(pos):
   k=r+pos[0];A[[k,r]]=A[[r,k]];A[r]=A[r]*pow(int(A[r,j]),-1,7)%7
   for i in range(len(A)):
    if i!=r:A[i]=(A[i]-A[i,j]*A[r])%7
   r+=1
   if r==len(A):break
 return r
def inv(M):
 A=np.c_[M.copy(),np.eye(len(M),dtype=int)]%7
 for j in range(len(M)):
  i=j+np.flatnonzero(A[j:,j])[0];A[[j,i]]=A[[i,j]]
  A[j]=A[j]*pow(int(A[j,j]),-1,7)%7
  for i in range(len(M)):
   if i!=j:A[i]=(A[i]-A[i,j]*A[j])%7
 return A[:,len(M):]
def pol(S):
 a=np.array([1])
 for t in S:a=np.convolve(a,[1,0] if t==7 else [-t,1])%7
 return a
def sym(v):
 m=np.zeros((5,5),int)
 for k,(i,j) in enumerate(pairs):m[i,j]=m[j,i]=v[k]*(1 if i==j else 4)%7
 return m
def act(g):
 A=[]
 for i in range(5):
  a=np.array([1])
  for j in range(i):a=np.convolve(a,[g[0,1],g[0,0]])
  for j in range(4-i):a=np.convolve(a,[g[1,1],g[1,0]])
  A.append(a%7)
 M=np.array(A);R=[]
 for i,j in pairs:R.append([M[i,k]*M[j,l]+(M[i,l]*M[j,k] if k!=l else 0) for k,l in pairs])
 det=int(g[0,0]*g[1,1]-g[0,1]*g[1,0])%7
 return np.array(R)*pow(det,-1,7)%7
def normal(v):
 nz=np.flatnonzero(v);return tuple(v*pow(int(v[nz[0]]),-1,7)%7) if len(nz) else None
def signnorm(v):return min(tuple(v),tuple(-v%7))
def perm_on(V,R,signed=True):
 keys={(signnorm(v) if signed else tuple(v)):i for i,v in enumerate(V.T)}
 return tuple(keys[signnorm(R@v%7) if signed else tuple(R@v%7)] for v in V.T)
def close(gens):
 e=tuple(tuple(range(len(g))) for g in gens[0]);seen={e};stack=[e]
 while stack:
  a=stack.pop()
  for b in gens:
   c=tuple(tuple(y[i] for i in x) for x,y in zip(a,b))
   if c not in seen:seen.add(c);stack.append(c)
 return sorted(seen)
# Frozen dictionary from prior actual Heawood torus enumeration, converted into
# the explicit projective-line labels (0,1,inf,2,6,4,3,5).
# Used only as an independent comparison, not to generate tensors.
labels=[[3,9],11,6,[2,8],[1,7],[2,13],[0,7],12,4,[1,8],3,[6,12],[4,11],9,[0,13],1,[5,11],[4,10],13,[2,9],[6,13],[3,10],7,[4,8],5,10,[0,11],[5,9],2,[1,12],[3,7],[5,12],0,8,[6,10]]
def main():
 P=[];types=[];Slist=[]
 for S in combinations(range(8),4):
  if 0 not in S:continue
  T=[t for t in range(8) if t not in S];a,b=pol(S),pol(T)
  assert np.array_equal(np.convolve(a,b)%7,[0,6,0,0,0,0,0,1,0])
  v=np.array([a[i]*b[j]+(b[i]*a[j] if i!=j else 0) for i,j in pairs])%7
  I=lambda x:(12*x[4]*x[0]-3*x[3]*x[1]+x[2]**2)%7
  J=lambda x:(72*x[4]*x[2]*x[0]+9*x[3]*x[2]*x[1]-27*x[4]*x[1]**2-27*x[3]**2*x[0]-2*x[2]**3)%7
  assert (I(a)==0)==(I(b)==0) and (J(a)==0)==(J(b)==0) and (I(a)==0)!=(J(a)==0)
  P.append(v);Slist.append(S);types.append('E' if I(a)==0 else 'H')
 P=np.array(P);types=np.array(types)
 assert rank(P)==7 and rank(P-P[0])==6
 assert rank(P[types=='H'])==6 and rank(P[types=='E'])==7
 assert all((isinstance(x,int))==(t=='E') for x,t in zip(labels,types))
 heawood={(i,j+7)for j in range(7) for i in [j,(j+1)%7,(j+3)%7]}
 assert {tuple(i) for i in labels if isinstance(i,list)}==heawood
 diff=Counter()
 for i,j in combinations(range(35),2):
  a,b=labels[i],labels[j];r=rank(sym(P[i]-P[j]));diff[r]+=1
  adj=(isinstance(a,int) and isinstance(b,int) and tuple(sorted((a,b))) in heawood) or (isinstance(a,int) and isinstance(b,list) and a in b) or (isinstance(b,int) and isinstance(a,list) and b in a)
  assert (r==3)==adj
 assert diff=={3:63,4:532}
 triples=[]
 for ids in combinations(range(35),3):
  if rank(P[list(ids)])<3:
   h=next(i for i in ids if types[i]=='H');u,v=[i for i in ids if i!=h]
   assert np.array_equal(2*P[h]%7,(P[u]+P[v])%7)
   assert sorted([labels[u],labels[v]])==labels[h]
   triples.append(ids)
 assert len(triples)==21
 chosen=[]
 for k in range(15):
  if rank(P[:,chosen+[k]])>len(chosen):chosen.append(k)
 assert chosen==[1,2,3,4,7,8,11]
 G=P[:,chosen].T
 idx=[]
 for i in range(35):
  if rank(G[:,idx+[i]])>len(idx):idx.append(i)
  if len(idx)==7:break
 Rs=[act(np.array(g))for g in [[[1,1],[0,1]],[[0,-1],[1,0]],[[3,0],[0,1]]]]
 AR=[(P@R)[:,chosen].T[:,idx]@inv(G[:,idx])%7 for R in Rs]
 for R,A in zip(Rs,AR):assert np.array_equal(A@G%7,(P@R)[:,chosen].T%7)
 group=close([(perm_on(G,A,False),)for A in AR]);assert len(group)==336
 # Multiplication sends the symmetric-product affine space to the fixed degree-eight octic.
 M=np.zeros((15,9),int)
 for k,(i,j) in enumerate(pairs):M[k,i+j]=1
 # No translation-equivariant origin on its affine fiber (even on the full ambient fiber).
 L=np.hstack([Rs[0]-np.eye(15,dtype=int),M])
 rhs=np.r_[np.zeros(15,dtype=int),[0,6,0,0,0,0,0,1,0]]
 assert rank(L.T)==13 and rank(np.c_[L.T,rhs])==14
 counts=Counter();joint=Counter()
 for off in range(0,7**7,16384):
  num=np.arange(off,min(off+16384,7**7));coeff=num[:,None]//7**np.arange(7)%7;c=coeff@G%7
  h=np.count_nonzero(c[:,types=='H'],axis=1);e=np.count_nonzero(c[:,types=='E'],axis=1)
  counts.update((h+e).tolist());joint.update(zip(h.tolist(),e.tolist()))
 assert sum(counts.values())==7**7 and min(x for x in counts if x)==14 and counts[14]==6
 assert min(h for h,e in joint if h)==12 and min(e for h,e in joint if e)==6
 assert rank(AR[0]-np.eye(7,dtype=int))==5
 GR=G@G.T%7;assert rank(GR)==5
 # determinant of nonsingular principal 5x5 minor of negative Gram is nonsquare.
 import sympy as sp
 ids=(1,2,3,5,6)
 assert int(sp.Matrix((-GR%7)[np.ix_(ids,ids)].tolist()).det())%7==3
 # explicit minimal (6), translation-equivariant (7), and full PGL-equivariant (14) completions.
 B6=np.array([[0,0,0,0,0,0],[4,5,0,0,1,0],[0,2,0,2,4,2],[1,5,1,6,6,5],[2,3,2,5,5,3],[0,4,3,6,1,1],[3,1,2,5,6,3]])
 v=np.array([3,0,0,0,0,0,0]);vs=[]
 for i in range(7):vs.append(v);v=AR[0]@v%7
 assert np.array_equal(v,vs[0]);B7=np.array(vs).T
 B14=np.array([[6,6,6,6,6,6,6,6,6,6,6,6,6,6],[0,0,2,2,4,4,6,6,1,1,3,3,5,5],[0,0,1,1,4,4,2,2,2,2,4,4,1,1],[6,1,0,5,0,5,0,2,0,5,0,2,0,2],[0,0,5,5,5,5,2,2,5,5,2,2,2,2],[0,0,3,6,6,5,5,3,5,3,6,5,3,6],[0,0,4,2,2,1,6,3,1,4,5,6,3,5]])
 css=[]
 for B in [B6,B7,B14]:
  E=np.c_[G,B];n=E.shape[1];assert not np.any(E@E.T%7)
  assert None not in {normal(x)for x in E.T} and len({normal(x)for x in E.T})==n
  # d_dual=3 from one original midpoint; C has no nonzero word below 14,
  # so d_quantum=3. No exhaustive CSS logical search needed.
  css.append({'parameters':[n,n-14,3],'appended':B.tolist()})
 assert len(close([(perm_on(G,A,False),perm_on(B14,A))for A in AR]))==336
 grp=close([(perm_on(G,A,False),perm_on(B14,A))for A in AR])
 # Match the new 14-position orbit to vertices by stabilizer set.
 stab={i for i,(a,b)in enumerate(grp) if b[0]==0}
 j=next(j for j in range(35) if types[j]=='E' and {i for i,(a,b)in enumerate(grp)if a[j]==j}==stab)
 mapping={b[0]:a[j] for a,b in grp};assert len(mapping)==14
 assert all(mapping[b[i]]==a[mapping[i]] for a,b in grp for i in mapping)
 # all projective points in F7^7; orbit census under full PGL.
 pow7=7**np.arange(7)
 num=np.arange(7**7);V=num[:,None]//pow7%7;nz=np.any(V,axis=1);first=np.argmax(V!=0,axis=1)
 canon=nz & (V[np.arange(len(V)),first]==1);keys=num[canon];VV=V[canon]
 assert len(keys)==(7**7-1)//6
 invs=np.array([0]+[pow(i,-1,7) for i in range(1,7)])
 moves=[]
 for A in AR:
  W=VV@A.T%7;f=W[np.arange(len(W)),np.argmax(W!=0,axis=1)];k=(W*invs[f,None]%7)@pow7
  maparr=np.full(len(num),-1,int);maparr[keys]=k;moves.append(maparr)
 seen=set();orbits=Counter();small=[]
 for key in keys:
  if int(key) in seen:continue
  o={int(key)};stack=[int(key)]
  while stack:
   a=stack.pop()
   for maparr in moves:
    b=int(maparr[a]);assert b>=0
    if b not in o:o.add(b);stack.append(b)
  seen|=o;orbits[len(o)]+=1
  if len(o)<14:
   so={signnorm(V[int(key)])};st=[np.array(next(iter(so)))]
   while st:
    x=st.pop()
    for A in AR:
     y=signnorm(A@x%7)
     if y not in so:so.add(y);st.append(np.array(y))
   small.append((len(o),len(so)))
 assert len(seen)==len(keys)
 # Any <14-coordinate PGL equivariant extension cannot include a nontrivial orbit if verified.
 assert sorted(small)==[(1,1),(8,24)]
 assert orbits[1]==1
 out={'scope':'characteristic-seven quartic factorization evaluation system, not standard binary Klein evaluation code','affine_rank':6,'linear_rank':7,'types':dict(Counter(types)), 'difference_matrix_rank_counts':dict(diff),'midpoint_triples':[list(x) for x in triples],'partitions':[{'tags':list(s),'label':lab,'tensor':v.tolist()}for s,lab,v in zip(Slist,labels,P)],'no_fixed_origin_ranks':[13,14],'generator':G.tolist(),'weight_enumerator':dict(sorted(counts.items())),'joint_weight_enumerator':[[h,e,k]for(h,e),k in sorted(joint.items())],'gram_rank':5,'negative_gram_det':3,'css_extensions':css,'full_group_order':336,'added_position_vertex_labels':[labels[mapping[i]] for i in range(14)],'projective_orbit_census':dict(sorted(orbits.items())), 'small_signed_orbits':small}
 print(json.dumps(out,indent=2,default=lambda x:int(x)))
if __name__=='__main__':main()
