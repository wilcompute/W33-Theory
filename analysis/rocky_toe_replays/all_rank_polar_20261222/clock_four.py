"""Four synchronous E8 walkers yield 400 orthogonal consecutive readings.
The first is a periodic 4-root clock; the other three form a jointly prepared stride-four block.
Integer interval and LP witness routines reused from recursive_clock_20261222/recursive_clock.py."""
import itertools,json,math
from math import isqrt
import numpy as np
from scipy.optimize import linprog
from fractions import Fraction as Q
D=10**60
class Iv:
 def __init__(self,l,h=None):self.l=int(l);self.h=int(l if h is None else h);assert self.l<=self.h
 @staticmethod
 def rat(a,b=1):return Iv(a*D//b,-((-a*D)//b))
 def __add__(self,v):return Iv(self.l+v.l,self.h+v.h)
 def __neg__(self):return Iv(-self.h,-self.l)
 def __sub__(self,v):return self+-v
 def __mul__(self,v):
  z=[a*b for a,b in itertools.product([self.l,self.h],[v.l,v.h])]
  return Iv(min(z)//D,-((-max(z))//D))
 def sqrt(self):
  assert self.h>=0
  return Iv(isqrt(max(0,self.l)*D),isqrt(max(0,self.h)*D)+1)
 def approx(self):return (self.l+self.h)/(2*D)
 def absmax(self):return max(abs(self.l),abs(self.h))
 def clamp(self):return Iv(max(-D,self.l),min(D,self.h))
one=Iv(D);zero=Iv(0);two=Iv(2*D)
def rat(a,b=1):return Iv.rat(a,b)
def enc(x,places=12):
 a=round(float(x)*10**places);return rat(a,10**places)
c=[rat(-1),rat(1),rat(0),rat(4,10),rat(3,10),rat(-3,10),rat(7,10)]
for a,b,n in [(2,10,13),(0,10,5),(5,10,10),(7,20,97)]:
 # sqrt term coefficient 1/b for all
 r=rat(a,b);z=rat(n).sqrt()*rat(1,b);c.extend([r-z,r+z])
assert len(c)==15
# sorted order distinct, exact disjoint intervals
c.sort(key=lambda z:z.l);assert all(a.h<b.l for a,b in zip(c,c[1:]))
def Tseq(x,k):
 if k==0:return [one]
 t=[one,x]
 for _ in range(2,k+1):t.append((two*x*t[-1]-t[-2]).clamp())
 return t
def pairT(x,n):
 if n==0:return one,x
 a,b=pairT(x,n//2);z=(two*a*a-one).clamp();w=(two*a*b-x).clamp();u=(two*b*b-one).clamp()
 return (z,w) if n%2==0 else (w,u)
def matrix(cols,k):return list(map(list,zip(*(Tseq(z,k-1) for z in cols))))
def floats(A):return np.array([[v.approx() for v in row] for row in A])
def primal(cols,k):
 # Solve a finite trigonometric moment feasibility problem, then certify via Neumann bound.
 A=matrix(cols,k);X=floats(A);rhs=np.r_[1,np.zeros(k-1)]
 lp=linprog(np.zeros(len(cols)),A_eq=X,b_eq=rhs,bounds=(0,None),method='highs')
 assert lp.success
 J=[i for i,z in enumerate(lp.x) if z>1e-10];assert len(J)==k
 AA=[[row[i] for i in J] for row in A];BB=np.linalg.inv(floats(AA));B=[[enc(x,13) for x in row] for row in BB]
 err=0
 for i in range(k):
  subtotal=0
  for j in range(k):
   p=zero
   for t in range(k):p=p+B[i][t]*AA[t][j]
   diff=(one if i==j else zero)-p;subtotal+=diff.absmax()
  err=max(err,subtotal)
 assert err<D
 psi=[r[0] for r in B];norm=max(x.absmax() for x in psi)
 bound=Q(err*norm,D-err) # in D-scaled units
 assert min(x.l for x in psi)>bound
 return {'support_indices':J,'weight_approx':[x.approx() for x in psi],'min_weight_lower':float(Q(min(x.l for x in psi),D)-bound/D),'inverse_residual_upper':float(Q(err,D)),'weight_error_upper':float(bound/D)}
def dual(cols,k):
 A=matrix(cols,k);X=floats(A)
 r=linprog(np.r_[1,np.zeros(k-1)],A_ub=-X.T,b_ub=np.zeros(len(cols)),bounds=[(-1,1)]*k,method='highs');assert r.success and r.x[0]<-1e-6
 # Move constant toward zero to gain strict positive margin; round rational.
 y=r.x.copy();y[0]*=.5;Y=[enc(t,12) for t in y]
 assert Y[0].h<0
 lo=D*100
 for j in range(len(cols)):
  p=zero
  for i in range(k):p=p+Y[i]*A[i][j]
  lo=min(lo,p.l)
 assert lo>0
 return {'rational_coefficients':[str(Q(x.l,D)) for x in Y],'positive_margin_lower':float(Q(lo,D)),'constant':float(Q(Y[0].l,D))}
# Actual 3-copy block taken at stride four (no altered update).
cs=[pairT(z,4)[0] for z in c]
sn=[(one-z*z).sqrt() for z in cs]
zs=[(x,s) for x,y in zip(cs,sn) for s in [y,-y]]
def cmul(a,b):return ((a[0]*b[0]-a[1]*b[1]).clamp(),(a[0]*b[1]+a[1]*b[0]).clamp())
groups={}
for i,j,k in itertools.combinations_with_replacement(range(len(zs)),3):
 v=cmul(cmul(zs[i],zs[j]),zs[k])[0]
 groups.setdefault(round(v.approx(),12),(v,(i,j,k)))
g=[groups[k] for k in sorted(groups)]
q=primal([z for z,l in g],100)
q['support_phase_triples']=[g[i][1] for i in q['support_indices']]
print(json.dumps({'coarse_candidate_nodes':len(g),'coarse_readings':100,'total_copy_count':4,'fine_clock_lower_bound':400,'cert':q},indent=2))
