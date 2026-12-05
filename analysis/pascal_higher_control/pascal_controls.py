"""Minimum-weight Pascal logical control closure. Requires NumPy."""
import numpy as np,itertools as it,json
from pascal_next import levels,checks,rank
L=levels(4);A,G=checks(L,2,1,1);N=35
seen={};cyc=set()
for inds in it.combinations(range(N),3):
 for vals in it.product([1,2],repeat=3):
  z=np.zeros(N,dtype=np.int64);z[list(inds)]=vals;s=bytes((A@z%3).astype(np.uint8))
  for old in seen.get(s,[]):
   v=(z-old)%3
   if np.any(v):cyc.add(bytes(v.astype(np.uint8)));cyc.add(bytes((-v%3).astype(np.uint8)))
  seen.setdefault(s,[]).append(z)
Z=np.array([np.frombuffer(v,dtype=np.uint8) for v in sorted(cyc)],dtype=np.int64);assert len(Z)==560
perp=lambda U:frozenset(x for x in range(16) if all((x&y).bit_count()%2==0 for y in U))
X=Z[:,[L[2].index(perp(U)) for U in L[2]]]
basis=[];r=rank(A,3)
for x in X:
 if rank(np.vstack([A]+basis+[x]),3)>r+len(basis):basis.append(x)
 if len(basis)==7:break
B=np.array(basis)
zb=[];r=rank(G,3)
for z in Z:
 if rank(np.vstack([G]+zb+[z]),3)>r+len(zb):zb.append(z)
 if len(zb)==7:break
C=np.array(zb)
M=C@B.T%3
aug=np.concatenate([M,np.eye(7,dtype=int)],axis=1)
for j in range(7):
 i=next(i for i in range(j,7) if aug[i,j]);aug[[i,j]]=aug[[j,i]];aug[j]=aug[j]*aug[j,j]%3
 for i in range(7):
  if i!=j:aug[i]=(aug[i]-aug[i,j]*aug[j])%3
Mi=aug[:,7:];assert np.array_equal(M@Mi%3,np.eye(7))
xs={tuple(x) for x in X@C.T%3};zs={tuple(z) for z in Z@B.T@Mi%3}
matches=0
for z in Z:
 pos=np.flatnonzero(z==1);neg=np.flatnonzero(z==2)
 assert len(pos)==len(neg)==3
 for perm in it.permutations(neg):
  if all(len(L[2][i]&L[2][j])==2 for i,j in zip(pos,perm)):
   matches+=1;break
assert matches==560
def closure(a,b):
 A=np.array(sorted(a),dtype=np.int16);B=np.array(sorted(b),dtype=np.int16);powers=3**np.arange(7);res=set(a)
 dot=A@B.T%3
 for j in range(len(B)):
  for c in [1,2]:
   S=A[dot[:,j]==c]
   if len(S)<2:continue
   ids=np.unique(((S[:,None,:]+S[None,:,:])%3@powers).ravel())
   for v in ids:res.add(tuple((v//powers%3).tolist()))
   if len(res)==2186:return res
 return res
hist=[[len(xs),len(zs)]]
for i in range(4):
 xs=closure(xs,zs);zs=closure(zs,xs);hist.append([len(xs),len(zs)])
 if hist[-1]==[2186,2186]:break
 if hist[-1]==hist[-2]:break
assert hist[-1]==[2186,2186]
print(json.dumps({'contact_matchings':matches,'pure_direction_closure':hist,'full_su_dimension':3**14-1,'logical_hilbert_dimension':3**7},indent=2))
