from rr_scan import *
from functools import lru_cache
def source_dim(v,ch=2):
 P=F.P;db=v.db;sb=v.sb;c=v.ga
 @lru_cache(None)
 def labels3(r):
  return [(a,B,c0)for a in range(4)for c0 in range(4-a)for B in itertools.combinations(range(7),3-a-c0)if c0-a==r]
 def monlab(l):
  a,B,c0=l;return -a+sum(db[i]for i in B)+2*c0,sum(sb[i]for i in B)+c*c0
 @lru_cache(None)
 def edges(r,l,k,kl):
  a,B,c0=l;R=[]
  if a:
   for i in range(7):
    if i not in B:
     sg=(-1)**sum(j<i for j in B)
     R.extend((r+1,(a-1,tuple(sorted(B+(i,))),c0),k,kl,m,a*sg*w)for m,w in v.g[i].items())
  for i0,i in enumerate(B):
   R.extend((r+1,(a,B[:i0]+B[i0+1:],c0+1),k,kl,m,(-1)**i0*w)for m,w in v.f[i].items())
  if k==-2:
   for j,poly,sg in [(0,v.p[1],-1),(1,v.p[0],1)]:
    R.extend((r,l,-1,j,m,w*sg*(-1 if r%2 else 1))for m,w in poly.items())
  elif k==-1:R.extend((r,l,0,0,m,w*(-1 if r%2 else 1))for m,w in v.p[kl].items())
  return R
 def b5(a):
  B=[]
  for r in range(-3,4):
   k=a-r
   if k not in [-2,-1,0]:continue
   for l in labels3(r):
    d,w=monlab(l);deg=-d-3*k-6
    if deg<0:continue
    for kl in range(2 if k==-1 else 1):
     for m in F.mons(deg,6):
      ex=tuple(-1-x for x in m)
      if (G.wt(ex)+w)%3==ch:B.append((r,l,k,kl,ex))
  return B
 def matrix(S,T):
  ix={v:i for i,v in enumerate(T)};A=np.zeros((len(T),len(S)),np.int64)
  for j,(r,l,k,kl,ex)in enumerate(S):
   for rr,ll,kk,jj,m,w in edges(r,l,k,kl):
    e=F.add(ex,m)
    if all(a<0 for a in e):
     key=(rr,ll,kk,jj,e);A[ix[key],j]=(A[ix[key],j]+w)%P
  return A
 U,S,T=[b5(a)for a in [-5,-4,-3]];A=matrix(S,T);B=matrix(U,S);assert not ((A@B)%P).any()
 ra=F.rank(A.copy());rb=F.rank(B.copy());return dict(dim=len(S)-ra-rb,ranks=[int(rb),int(ra)],shapes=[list(B.shape),list(A.shape)])
