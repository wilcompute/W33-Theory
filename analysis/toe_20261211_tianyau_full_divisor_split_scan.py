"""Bounded non-hyperplane Tian-Yau split scan. Exact arithmetic for
indices/cohomology dimensions; floating LP only for cone relaxation.
Not an exhaustive Kähler-cone or nonsplit-bundle classification."""
import numpy as np,itertools as it
from functools import lru_cache
from collections import Counter
from scipy.optimize import linprog
from toe_20261211_tianyau_nonstandard_three_family_bundle import G,O
B=np.array([O[0],O[3],(O[3]-O[4])/3]);K=np.rint(B@G@B.T).astype(int);d=np.rint(B@G@O[0]).astype(int);C=np.rint(B@G).astype(int)
assert np.allclose(B@G,C)
@lru_cache(None)
def h0(deg,ss,pair):
 if deg<0:return 0
 if deg==0:return int(not any(pair))
 p=np.array(pair);neg=np.flatnonzero(p<0)
 if len(neg):
  j=neg[0];return h0(deg-1,ss-2*int(p[j])-1,tuple(p-G[j]))
 return (ss+deg)//2+1 # nef, Kodaira
@lru_cache(None)
def hc(v):
 v=np.array(v);deg=int(v@d);ss=int(v@K@v);p=tuple(v@C)
 h=h0(deg,ss,p);h2=h0(-deg-3,ss+2*deg+3,tuple(-1-x for x in p));h1=h+h2-(ss+deg)//2-1
 assert h1>=0
 return np.array([h,h1,h2])
def amb(x,y):return np.convolve(hc(tuple(x)),hc(tuple(y)))
def types(x,y):
 a=amb(x,y);b=amb(x-[1,0,0],y-[1,0,0]);return a,b
R=5;vs=np.array(list(it.product(range(-R,R+1),repeat=3)));ds=vs@d;ss=np.sum((vs@K)*vs,axis=1)
# Compute index with common denominator to avoid floor of individual terms.
N=ss[:,None]*ds[None,:]+ds[:,None]*ss[None,:]+2*(ds[:,None]+ds[None,:]);assert not np.any(N%6)
ij=np.argwhere(N==-6);D=np.c_[vs[ij[:,0]],vs[ij[:,1]]];lookup={tuple(x):i for i,x in enumerate(D)}
cert=[]
for i,(x,y) in enumerate(zip(D[:,:3],D[:,3:])):
 a,b=types(x,y)
 # conditional slope-zero: H0,H3 vanish. If a2=0 and b3=a3,
 # H2 forced zero, H1 from exact sequence.
 if a[2]==0 and b[3]==a[3] and a[1]>=b[1] and a[1]-b[1]+b[2]==3:cert.append(i)
st=set(cert);assert len(cert)==384 and len(D)==2402
assert not any(lookup.get(tuple(-D[i]-D[j]),-1) in st for i,j in it.combinations(cert,2))
print('384 sufficient cohomology candidates, no determinant-trivial triple')
J=np.array([v for v in it.product(range(-6,7),repeat=3) if min(np.array(v)@C)>0]);assert len(J)==267
cc=np.block([[C,np.zeros_like(C)],[np.zeros_like(C),C]])
cone=cc.T;KK=np.block([[K,np.zeros_like(K)],[np.zeros_like(K),K]])
tri=[];pos=[];cnt=Counter()
for i,j in it.combinations(range(len(D)),2):
 k=lookup.get(tuple(-D[i]-D[j]),-1)
 if k<=j:continue
 M=D[[i,j,k]];x,y=M[:,:3],M[:,3:];dx=x@d;dy=y@d;sx=np.sum((x@K)*x,axis=1);sy=np.sum((y@K)*y,axis=1)
 res=np.r_[4*d+(sy.sum()*d+2*dy@(x@K))/6,4*d+(sx.sum()*d+2*dx@(y@K))/6]
 cnt['tri']+=1
 if np.any(res[[0,3]]<0):continue
 lp=linprog(np.ones(54),A_eq=cc,b_eq=res,bounds=(0,None),method='highs')
 if not lp.success:continue
 cnt['Bianchi']+=1;tri.append((i,j,k))
 # necessary for product-ample J: each slope functional corresponds
 # to an ample class on its respective cubic surface.
 lp=linprog(np.zeros(6),A_ub=-cone,b_ub=-np.ones(54),A_eq=M@KK,b_eq=np.zeros(3),bounds=[(None,None)]*6,method='highs')
 if lp.success:
  pos.append((i,j,k));print('LP survivor',M.tolist(),'ambient pairs',[(types(a,b)[0].tolist(),types(a,b)[1].tolist()) for a,b in zip(x,y)])
assert cnt=={'tri':4975,'Bianchi':2434} and len(pos)==12
# Check all integral product ample classes with coordinates <=6.
# Only the necessary-relaxation survivors can pass (LP numerical).
for a,b in it.product(J,repeat=2):
 slope=np.r_[(b@K@b)*d+2*(b@d)*(a@K),(a@K@a)*d+2*(a@d)*(b@K)]
 assert not any(not np.any(D[list(t)]@slope) for t in pos)
print('index triples',cnt,'necessary slope relaxation survivors',len(pos),'sampled product ample classes',len(J)**2,'none pass')
print('PASS bounded scan; LP is numerical, actual Kähler cone may be larger, rank-dependent Koszul cohomology not excluded')
