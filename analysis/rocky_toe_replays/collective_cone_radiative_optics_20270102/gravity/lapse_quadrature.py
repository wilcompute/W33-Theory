"""Positive optical-free lapse: cube-local obstruction, exponentially local repair."""
from pathlib import Path
import itertools as it,json
from fractions import Fraction as F
from collections import defaultdict
import sympy as s
import numpy as np
d0=(0,0,0);d1=(1,1,1)
D=[d for d in it.product((0,1),repeat=3)if any(d)]
add=lambda x,y:tuple(a+b for a,b in zip(x,y))
def body(f):
 # solve body coefficient from C·ell=0 in cube-centered convention
 out=defaultdict(lambda:0)
 for d in D:
  if sum(d)==3:continue
  comp=[i for i in range(3)if not d[i]]
  if sum(d)==1:
   for j in comp: # two axial ring edges
    offset=tuple(int(i==j)for i in range(3))
    out[offset]-=F(3,8);out[add(offset,d)]-=F(3,8)
  else:
   for j in [0,1]: # face diagonal on opposing faces
    offset=tuple(j if i==comp[0] else 0 for i in range(3))
    out[offset]+=f/2;out[add(offset,d)]+=f/2
    for a in [i for i in range(3)if d[i]]:
     out[add(offset,tuple(int(i==a)for i in range(3)))]+=(1-f)/2
 return dict(out)
def w(q,x):
 return q**sum(abs(i) for i in x)
def centered_difference_smoothing(q,n):
 # cyclic geometric kernel: periodization of q^|n|. Exact rational Fourier positive proof separately.
 return [(q**i+q**(n-i))/(1-q**n) for i in range(n)]
if __name__=='__main__':
 f=s.symbols('f');formal=body(f)
 assert all(s.simplify(v-(3*f/2 if sum(x)in (0,3) else s.Rational(1,4)-f/2))==0 for x,v in formal.items())
 assert s.simplify(sum(formal.values())-s.Rational(3,2))==0
 # At all-Nyquist k, the transverse b eigenvalue is f-1/2.
 # At k=0 b is the native metric, so a strictly positive body forces a scalar-degeneracy somewhere.
 alpha=s.Matrix(3,3,lambda i,j:s.Rational(3,4) if i==j else s.Rational(5,4)-f)
 assert s.expand(alpha.charpoly().as_expr()-(s.Symbol('lambda')-f+s.Rational(1,2))**2*(s.Symbol('lambda')+2*f-s.Rational(13,4)))==0
 orig=body(F(1));out=[]
 # Exact quotient argument: project x->x_2-x_3, annihilating both
 # shifts e1 and body diagonal. This includes arbitrary gauge dressing.
 pr=defaultdict(F)
 for x,v in orig.items():pr[x[1]-x[2]]+=v
 assert dict(pr)=={-1:F(-1,2),0:F(5,2),1:F(-1,2)}
 # Any finite normalized common smearing W has axis projection
 # 3 W_l/2; positivity forces W_l nonnegative. Body convolution's
 # coefficient past rightmost support is exactly -W_l(max)/2.
 for m in range(1,20):
  v={i:F(i+1,m*(m+1)//2) for i in range(m)}
  b=defaultdict(F)
  for i,a in pr.items():
   for j,c in v.items():b[i+j]+=a*c
  assert b[m]==-v[m-1]/2

 for q in [F(1,2),F(2,3),F(3,4)]:
  mn=None;mx=F(0);count=0
  for x in it.product(range(-5,7),repeat=3):
   W=lambda v:w(q,tuple(a-b for a,b in zip(x,v)))
   exact=sum(v*W(vv)for vv,v in orig.items())
   lower=(F(3,2)-F(3,4)/q)*(W(d0)+W(d1))
   assert exact>=lower>=0
   rel=exact/(W(d0)+W(d1));mn=rel if mn is None else min(mn,rel);mx=max(mx,rel);count+=1
  out.append(dict(q=str(q),checked=count,min_ratio=str(mn),max_ratio=str(mx),lower_bound=str(F(3,2)-F(3,4)/q),min_normalized_fourier=float(((1-q)/(1+q))**6)))
 # Demonstrate finite periodic implementations with full support (not uniform finite range).
 periodic=[]
 for n in (3,4,6,8,16):
  q=F(2,3);w1=centered_difference_smoothing(q,n)
  W=lambda x:np.prod([float(w1[z%n])for z in x])
  vals=[sum(float(v)*W(tuple(a-b for a,b in zip(x,vv)))for vv,v in orig.items())for x in it.product(range(n),repeat=3)]
  ft=np.fft.fft(np.array([float(x)for x in w1]));assert min(ft.real)>0 and max(abs(ft.imag))<1e-12
  assert min(vals)>0
  periodic.append(dict(n=n,min_body_weight=min(vals),min_fourier=float(min(ft.real))))
 ans=dict(projected_body_kernel={str(k):str(v)for k,v in pr.items()},strict_finite_common_smearing_plus_gauge_no_go=True,cube_weights={''.join(map(str,x)):str(s.simplify(v))for x,v in formal.items()},nyquist_eigenvalues=['f-1/2 (twice)','13/4-2f'],infinite_geometric=out,periodic=periodic)
 print(ans);Path(__file__).with_suffix('.json').write_text(json.dumps(ans,indent=2)+'\n')
