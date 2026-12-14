"""Signed tree symmetry and exact error-transparent clock certificates at [[81,1,16]]_3."""
import itertools as it, time, json, sys, math
from functools import lru_cache
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.linalg import qr
import sympy as sy
from math import gcd
perms=[(p,(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))) for p in it.permutations(range(3))]
@lru_cache(None)
def neg(v):return canon(tuple(-x%3 for x in v))
@lru_cache(None)
def canon(v):
 if len(v)==1:return v
 m=len(v)//3;return catcanon(tuple(canon(v[i*m:(i+1)*m]) for i in range(3)))
@lru_cache(None)
def catcanon(a):
 b=tuple(neg(v) for v in a)
 return min(sum(tuple((a if s==1 else b)[i] for i in p),()) for p,s in perms)
@lru_cache(None)
def wt(v):return sum(x!=0 for x in v)
@lru_cache(None)
def orb(n,q,w):
 if n==0:return ((q,),) if int(q!=0)<=w else ()
 rows=[(0,0,0),(1,1,1)] if q==0 else [(0,q,-q%3)]
 res=set()
 for r in rows:
  mins=[2**(n-1) if k else 0 for k in r]
  if sum(mins)>w:continue
  pools=[orb(n-1,k,w-sum(mins)+mins[j]) for j,k in enumerate(r)]
  for a in it.product(*pools):
   if sum(map(wt,a))<=w:res.add(catcanon(a))
 return tuple(sorted(res))
@lru_cache(None)
def errs(n,w):
 if n==0:return ((0,),) if w==0 else ((0,),(1,),(2,))
 res=set()
 for a in range(w+1):
  for b in range(w-a+1):
   for x in it.product(errs(n-1,a),errs(n-1,b),errs(n-1,w-a-b)):
    res.add(catcanon(x))
 return tuple(sorted(res))
def cp(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]-a[1]*b[1])
@lru_cache(None)
def chars(v,e):return char(v,e)
def char(v,e):
 if not any(e):return 6**((len(v)-1)//2),0
 if len(v)==1:return [(1,0),(0,1),(-1,-1)][v[0]*e[0]%3]
 m=len(v)//3;a=[v[i*m:(i+1)*m] for i in range(3)];b=[e[i*m:(i+1)*m] for i in range(3)];an=[neg(x) for x in a];r0=r1=0
 for p,s in perms:
  z=(1,0);v0=a if s==1 else an
  for i in range(3):z=cp(z,chars(v0[p[i]],b[i]))
  r0+=z[0];r1+=z[1]
 return r0,r1
def solve(t):
 V=orb(4,1,16+3*t);E=errs(4,t);den=6**40
 raw=[[char(v,e) for v in V] for e in E];mat=[list(x) for row in raw for x in zip(*row)];y=[x for e in E for x in (den,0)]
 for i,row in enumerate(mat):
  d=max(1,gcd(gcd(*row),y[i]));mat[i]=[x//d for x in row];y[i]//=d
 af=np.array(mat,dtype=float);sc=np.max(abs(af),axis=1);sc[sc==0]=1;af/=sc[:,None];yf=np.array(y,dtype=float)/sc
 Q,R,p=qr(af,pivoting=True,mode='economic');rank=int(np.count_nonzero(abs(np.diag(R))>1e-9));sel=p[:rank].tolist()
 Q,R,rp=qr(af[:,sel].T,pivoting=True,mode='economic');rows=rp[:rank].tolist()
 print('interpolation',t,len(V),len(E),rank,flush=True)
 # Fraction-free exact solve. QR merely selects a candidate square minor.
 A=sy.polys.matrices.DomainMatrix.from_Matrix(sy.Matrix([[mat[i][j] for j in sel] for i in rows])).convert_to(sy.ZZ);B=sy.polys.matrices.DomainMatrix.from_Matrix(sy.Matrix([y[i] for i in rows])).convert_to(sy.ZZ)
 X,dd=A.solve_den(B);sol=[Fraction(int(s),int(dd)) for s in X.to_Matrix()]
 # Common denominator verification is exact integer arithmetic on all rows.
 denom=math.lcm(*(x.denominator for x in sol));num=[int(x*denom) for x in sol]
 assert all(sum(x*row[j] for x,j in zip(num,sel))==yy*denom for row,yy in zip(mat,y))
 assert sorted(set(map(wt,V)))==[16+3*i for i in range(t+1)]
 print('verified',t,'weight',16+3*t,'terms',sum(bool(x) for x in sol),flush=True)
 return dict(errors=t,optimal_weight=16+3*t,candidate_orbits=len(V),error_orbits=len(E),rank=rank,nonzero_orbits=sum(bool(x) for x in sol),coefficients=[dict(v=list(V[j]),c=str(x)) for j,x in zip(sel,sol) if x])
if __name__=='__main__':
 out=[]
 for t in map(int,sys.argv[2:] or ['1','2','3','4','5','6','7']):
  out.append(solve(t));Path(sys.argv[1]).write_text(json.dumps(dict(code='[[81,1,16]]_3',group='recursive signed S3 child permutations',certificates=out,scope='exact coefficient checks against every signed error orbit; moment lower bound from prior pass'),separators=(',',':'))+'\n')
