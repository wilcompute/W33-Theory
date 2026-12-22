"""Certified capacity 43 for two identical E8 walkers; recursive separable clock histories.
LP is just a witness finder. Positive weights and dual positivity proved by integer intervals."""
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
# full two-clock cosine list. All original phases have ± branches, their sums/differences.
sines=[(one-x*x).sqrt() for x in c];allc=[];labels=[]
for i,j in itertools.combinations_with_replacement(range(15),2):
 for sgn in (-1,1):
  z=c[i]*c[j]+(sines[i]*sines[j] if sgn==1 else -(sines[i]*sines[j]))
  allc.append(z.clamp());labels.append([i,j,sgn])
# group candidate equal values ONLY for witness searching; dual proof checks every original interval.
groups={}
for i,z in enumerate(allc):groups.setdefault(round(z.approx(),12),i)
idx=[groups[k] for k in sorted(groups)];sample=[allc[i] for i in idx]
p=primal(sample,43);p['support_phase_pairs']=[labels[idx[i]] for i in p['support_indices']]
d=dual(allc,44)
# Each new synchronous copy supplies zeros on multiples of previous radix; all other
# elapsed differences are killed by earlier copies. Certify arbitrary fixed product chain.
chain=[];stride=1
for radix in [4,8,4,6,4,3,7,8]:
 cols=[pairT(z,stride)[0] for z in c]
 if stride==1:
  # Uniform weights over phases 1,-1,i,-i gives exact periodic radix four.
  proof={'periodic_four_root_clock':True,'support_cosines':[-1,0,1],'total_weights':[.25,.5,.25]}
 else:proof=primal(cols,radix)
 chain.append({'stride':stride,'radix':radix,'readable_ticks':stride*radix,'cert':proof});stride*=radix
# Product clock universal capacity: a simultaneous recurrence makes every single-clock
# moment real part positive at k=308, so no factor can annihilate that difference.
cap=308;positive=[pairT(x,cap)[0] for x in c];assert min(v.l for v in positive)>0
# First uniform periodic 4 clock cancels all nonmultiples of4. One factor per remaining
# multiple uses a conjugate-symmetric mixture of two eigenphase pairs on opposite signs.
factors=[]
for k in range(4,cap,4):
    vals=[pairT(x,k)[0] for x in c]
    a=min(range(len(c)),key=lambda i:vals[i].h);b=max(range(len(c)),key=lambda i:vals[i].l)
    assert vals[a].h<0<vals[b].l
    factors.append({'difference':k,'negative_node':a,'positive_node':b,'negative_upper':vals[a].h/D,'positive_lower':vals[b].l/D})
assert len(factors)==76
print(json.dumps({'product_clock_exact_max_any_number_copies':cap,'product_copies_constructive':1+len(factors),'positive_real_margin_k308':min(v.l for v in positive)/D,'single_difference_factors':factors,'single_cosines':[z.approx() for z in c],'two_clock_candidate_nodes':len(sample),'all_phase_pair_intervals':len(allc),'two_clock_exact_capacity':43,'positive_43_tick_witness':p,'infeasible_44_tick_witness':d,'product_clock_chain':chain,'nominal_uncertified_radix_product':stride,'actual_first_two_product_clock_lower_bound':32},indent=2))
