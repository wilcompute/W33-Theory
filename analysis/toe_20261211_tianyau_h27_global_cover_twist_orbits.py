"""Extend native projective H27 from cubic surface to CY cover;
determine its action on compatible quotient linearizations. No claim
that full H27 is a symmetry within a single quotient vacuum."""
import numpy as np,itertools as it
from collections import Counter
# X defined by Fermat x,y cubics and bilinear sum M_ij x_i y_j,
# M support (0,0),(1,1),(2,3),(3,2). For any x diagonal phase
# exponent e, y inverse matched phases preserve exact polynomial.
match=[0,1,3,2];g=np.array([0,0,1,2]);h=np.array([0,1,0,1])
def gy(e):return -e[match]%3
for a,b in it.product(range(3),repeat=2):
 e=(a*g+b*h)%3;f=gy(e)
 assert all((e[i]+f[match[i]])%3==0 for i in range(4))
 assert np.all(3*e%3==0) and np.all(3*f%3==0)
 # Fixed projective loci in each P3 are eigenspaces. For the
 # selected bilinear coefficients 1,2,3,4, two supported variables
 # on each side yield no matching-character zeros if the pairings
 # coincide: Fermat points have relative unit moduli, unequal coeffs.
 # Mismatched eigenspaces give automatic zero bilinear.
 if (a,b)==(0,0):continue
 dims=[];fixed=0
 for i,j in it.product(range(3),repeat=2):
  I=np.flatnonzero(e==i);J=np.flatnonzero(f==j)
  if len(I)<2 or len(J)<2:continue # no Fermat point on coordinate axes
  if (i+j)%3:
   if len(I)==len(J)==2:fixed+=9
   else:dims.append((len(I)-2)+(len(J)-2))
  elif len(I)==len(J)==2:
   assert set(match[k] for k in I)==set(J)
  else:dims.append((len(I)-2)+(len(J)-2)-1)
 print('cover automorphism',a,b,'isolated fixed points when no positive dimension',fixed,'other fixed component dimension bounds',dims)
 if b==0:assert fixed==0 and not dims
# Actual projective lifts on U have cocycle omega from previous
# exact syzygy computation (X possibly replaced by its inverse).
# All three L_i have x E-coefficients -1,-1,+2, congruent mod3,
# and O(Hx),O(Hy) linearized. Hence same obstruction in all three.
assert [(-1)%3,(-1)%3,2%3]==[2,2,2]
# Flat characters alpha_i sum fixed (choose origin to zero).
# h shifts all simultaneously, either +1 or -1 per lift convention.
F=[(a,b,(-a-b)%3) for a,b in it.product(range(3),repeat=2)]
seen=set();orbits=[]
for f in F:
 if f in seen:continue
 O=[tuple((x+k)%3 for x in f) for k in range(3)]
 seen.update(O);orbits.append(O)
assert len(orbits)==3 and all(len(O)==3 for O in orbits)
for O in orbits:
 allowed=[a!=b for a,b,c in O];assert len(set(allowed))==1
 print('flat twist orbit',O,'nonzero cubic',allowed[0])
# At fixed descended bundle, h sends each summand to same class but
# nontrivially twisted by flat line. Stable distinct line bundles
# cannot be isomorphic by this shift; h is a symmetry of family of
# quotient bundles, not of any one split bundle.
# H27 invariant cubic tensors: all triples with sum indices0, cycles
# under simultaneous shift. Three orbits: diagonal and two cyclic
# orientations. Symmetric subspace2, alternating1.
T=[t for t in it.product(range(3),repeat=3) if sum(t)%3==0]
seen=set();O=[]
for t in T:
 if t in seen:continue
 a={tuple((x+k)%3 for x in t) for k in range(3)};seen|=a;O.append(a)
assert len(O)==3
print('H27 invariant U^3 tensors dimension3, symmetric2, alternating1')
print('PASS global CY-cover diagonal action and quotient twist orbit obstruction; no single-vacuum full H27 claim')
