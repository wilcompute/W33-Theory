"""Finite-spin native cube: noncommuting Wilson Bianchi product and canonical phase-POVM monopole floor."""
from pathlib import Path
from itertools import product,permutations
from collections import Counter,defaultdict
from functools import lru_cache
from math import factorial,comb,pi,sin
import json,numpy as np
# Actual native cube: A at even vertices, B at odd vertices. All nearest-axis edges are native.
V=list(product((0,1),repeat=3));A=[v for v in V if sum(v)%2==0];E=[(u,v)for u in A for v in V if sum(abs(a-b)for a,b in zip(u,v))==1];ind={e:i for i,e in enumerate(E)}
B=np.zeros((8,12),int)
for i,(u,v)in enumerate(E):B[V.index(u),i]=1;B[V.index(v),i]=-1
F=[]
for j,sg in product(range(3),(0,1)):
 a,b=(j+1)%3,(j+2)%3
 path=[]
 for x,y in ((0,0),(1,0),(1,1),(0,1)):
  u=[0]*3;u[j]=sg;u[a]=x;u[b]=y;path.append(tuple(u))
 if sg==0:path=path[::-1]
 row=np.zeros(12,int)
 for u,v in zip(path,path[1:]+path[:1]):
  if (u,v)in ind:row[ind[u,v]]=1
  else:row[ind[v,u]]=-1
 F.append(row)
F=np.array(F);assert not np.any(B@F.T);assert not np.any(F.sum(axis=0));assert np.linalg.matrix_rank(F)==5
assert np.all((F!=0).sum(axis=0)==2)
# Ordered surface products at S=1/2 are diagonal orthogonal rank-one projectors on cube occupation patterns.
counts=Counter()
for order in permutations(range(6)):
 n=tuple(int(next(F[j,e]for j in order if F[j,e])<0)for e in range(12))
 counts[n]+=1
assert sum(counts.values())==720
# Fourier coefficients of the centered face-angle event |sum of 5 principal angles|>π.
# Face phases are independent Haar coordinates except for one Bianchi relation. Any integer
# cube circulation is uniquely a combination of the first 5 outward-oriented face cycles.
P=np.linalg.pinv(F[:5].T)
@lru_cache(None)
def simplex(t,k):
 if t<=0:return 0j
 # Inverse Laplace transform of product (s−2πik)^−1, including k=0 factor for cumulative.
 C=Counter((0,*k));S=0j
 for b,m in C.items():
  poly=np.zeros(m,complex);poly[0]=1
  for c,n in C.items():
   if c==b:continue
   dd=2j*pi*(b-c)
   q=np.array([(-1)**r*comb(n+r-1,r)/dd**(n+r)for r in range(m)])
   poly=np.convolve(poly,q)[:m]
  S+=sum(poly[r]*t**(m-r-1)/factorial(m-r-1)for r in range(m))
 return S
@lru_cache(None)
def cum(t,k):return sum((-1)**j*comb(5,j)*simplex(t-j,k)for j in range(6))
@lru_cache(None)
def coeff(k):
 k=tuple(sorted(k));r=((-1.)**int(sum(k)))*(cum(3,k)-cum(2,k));assert abs(r.imag)<1e-10
 return (not any(k))-r.real
assert abs(coeff((0,)*5)-.45)<1e-12
# All local occupation sectors, including all possible external Gauss boundary conditions.
def blocks(S2):
 # spin S=S2/2; occupation from 0..S2; integer divergence equivalent up to fixed offsets.
 out=defaultdict(list)
 for n in product(range(S2+1),repeat=12):out[tuple(B@np.array(n))].append(n)
 return out

def measure(block):
 nn=np.array(block);d=nn[:,None,:]-nn[None,:,:];kk=np.rint(d@P.T).astype(int);assert np.array_equal(kk@F[:5],d)
 M=np.array([[coeff(tuple(k))for k in row]for row in kk]);assert np.max(abs(M-M.T))<1e-12
 return M

from fractions import Fraction as Q
# Exact real Fourier coefficients as polynomials in x=(2*pi)^(-1).
@lru_cache(None)
def J_exact(t,k):
 out=[Q(0)]*6
 if t<=0:return tuple(out)
 C=Counter((0,*k))
 for b,m in C.items():
  poly=[Q(1)]+[Q(0)]*(m-1)
  for c,n in C.items():
   if c==b:continue
   q=[Q((-1)**r*comb(n+r-1,r),(b-c)**(n+r)) for r in range(m)]
   poly=[sum(poly[j]*q[r-j]for j in range(r+1))for r in range(m)]
  for r in range(m):
   d=6-m+r
   if d%2==0:out[d]+=(-1)**(d//2)*poly[r]*Q(t**(m-r-1),factorial(m-r-1))
 return tuple(out)
@lru_cache(None)
def coeff_exact(k):
 k=tuple(sorted(k));ans=[Q(int(not any(k)))]+[Q(0)]*5
 sg=1
 if sum(k)%2:sg=-1
 else:sg=1
 for j in range(6):
  a,b=J_exact(3-j,k),J_exact(2-j,k)
  for d in range(6):ans[d]-=sg*((-1)**j)*comb(5,j)*(a[d]-b[d])
 return tuple(ans)
# Machin atan alternating series, exact rational enclosure for pi (no imported decimal claim).
def atan_interval(n,steps):
 r=sum((Q((-1)**i,(2*i+1)*n**(2*i+1))for i in range(steps)),Q(0))
 t=Q((-1)**steps,(2*steps+1)*n**(2*steps+1))
 return min(r,r+t),max(r,r+t)
a,b=atan_interval(5,24);c,d=atan_interval(239,12)
pi_lo,pi_hi=16*a-4*d,16*b-4*c
xl,xh=1/(2*pi_hi),1/(2*pi_lo)
@lru_cache(None)
def interval(k):
 ans=coeff_exact(tuple(map(int,k)));lo=hi=Q(0)
 for j,c in enumerate(ans):
  z=[c*xl**j,c*xh**j];lo+=min(z);hi+=max(z)
 assert float(lo)-1e-12<=coeff(k)<=float(hi)+1e-12
 return lo,hi

def posdef(M):
 # Exact Schur complement LDL without square roots.
 A=[list(row)for row in M]
 for i in range(len(A)):
  d=A[i][i];assert d>0
  for j in range(i+1,len(A)):
   for k in range(j,len(A)):
    A[j][k]-=A[i][j]*A[i][k]/d;A[k][j]=A[j][k]
 return True

def exact_gersh(bl):
 # Every block has uniform diagonal 9/20. Off-diagonal entries have rational-polynomial intervals.
 # Gershgorin lower bound is valid even for all superpositions and all external divergence sectors.
 lower=Q(1);tested=0;certified=0
 for ns in bl.values():
  nn=np.array(ns);kk=np.rint((nn[:,None,:]-nn[None,:,:])@P.T).astype(int)
  for i,row in enumerate(kk):
   upper=sum(max(abs(interval(tuple(k))[0]),abs(interval(tuple(k))[1]))for j,k in enumerate(row)if j!=i)
   lower=min(lower,Q(9,20)-upper);tested+=1
  # Midpoint rounding bounded in exact rational arithmetic; max block size nine.
  n=len(ns);A=[[Q(0)]*n for i in range(n)]
  eps=Q(1,10**10)
  for i in range(n):
   for j in range(i,n):
    l,h=interval(tuple(kk[i,j]));a=Q((l*10**12).__floor__(),10**12)
    assert h-a<eps/n and a<=l
    A[i][j]=A[j][i]=a
  assert posdef([[A[i][j]-(Q(224,1000)+eps if i==j else 0)for j in range(n)]for i in range(n)])
  assert posdef([[(Q(562,1000)-eps if i==j else 0)-A[i][j]for j in range(n)]for i in range(n)])
  certified+=1
 assert lower>Q(17,100)
 return dict(rows=tested,LDL_certified_blocks=certified,fractional_pi_interval_width=float(pi_hi-pi_lo),rigorous_Gershgorin_lower=float(lower),certified_rational_floor='224/1000',certified_rational_upper='562/1000')

def half_integer_surface():
 # Exact maximum for every tested half-integer spin with spectrally normalized S+/(S+1/2).
 # An arbitrary occupation m can first be decreased to |m|=1/2 without reducing any factor.
 # At |m|=1/2 each edge contributes 1 or 1-(S+1/2)^-2 depending on the order.
 patterns={sum(z<<i for i,z in enumerate(n)):v for n,v in counts.items()}
 hist=[]
 for n in range(4096):
  h=[0]*13
  for m,v in patterns.items():h[(n^m).bit_count()]+=v
  assert sum(h)==720 and sum(i*v for i,v in enumerate(h))==4320
  hist.append(h)
 rows=[]
 for g in (1,2,3,4,8,16,32,64):
  w=[(g*g-1)**d*(g*g)**(12-d)for d in range(13)]
  ns=[sum(a*b for a,b in zip(h,w))for h in hist];m=max(ns);den=720*(g*g)**12
  n=ns.index(m);rows.append(dict(S=g-.5,max_average=float(Q(m,den)),exact=str(Q(m,den)),optimal_pattern=n,degeneracy=ns.count(m),asymptotic_defect_scaled=float((1-Q(m,den))*g*g)))
 return rows

def main():
 bl=blocks(1);mn=1;mx=0;hist=Counter();cert=None;worst_gersh=1
 for q,ns in bl.items():
  hist[len(ns)]+=1;M=measure(ns);eps=np.linalg.eigvalsh(M);g=np.min(np.diag(M)-np.sum(abs(M-np.diag(np.diag(M))),axis=1));worst_gersh=min(worst_gersh,g)
  if eps[0]<mn:mn=float(eps[0]);cert=dict(divergence=list(map(int,q)),occupations=ns,M=M.tolist(),eig=eps.tolist())
  mx=max(mx,eps[-1])
 # exact analytic conservative floor via operator norm perturbation of pi evaluated over finite Fourier coefficients;
 # the explicit diagonal dominance value is an additional numerical check, not interval-certified here.
 # Surface product normalized ladders R=S+/(S+1/2) are contractions. For S=.5, the projector count maximum is exact.
 rigor=exact_gersh(bl)
 assoc=dict(n_patterns=len(counts),multiplicity_hist=dict(Counter(counts.values())),max_orders=max(counts.values()),max_surface_average=max(counts.values())/720,min_discrepancy=1-max(counts.values())/720)
 res=dict(cube_vertices=V,edges=E,faces=F.tolist(),surface=assoc,half_integer_surface=half_integer_surface(),blocks=len(bl),block_sizes=dict(hist),monopole_effect=dict(min_eigen=mn,max_eigen=float(mx),gershgorin=worst_gersh,exact_certificate=rigor,worst=cert,uniform=.45),notes='Exact local spin-half cube, all possible boundary divergence sectors. Canonical phase POVM monopole labels, not intrinsic magnetic charge eigenstates.')
 print('surface',assoc,'blocks',len(bl),hist,'monopole floor',mn,'upper',mx,'gersh',worst_gersh)
 Path(__file__).with_suffix('.json').write_text(json.dumps(res,indent=2)+'\n')
if __name__=='__main__':main()
