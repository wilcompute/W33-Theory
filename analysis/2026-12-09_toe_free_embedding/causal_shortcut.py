"""Exact causal-shortcut obstruction for the circle-channel embedding."""
from fractions import Fraction as Q
from itertools import combinations
import json

E=[tuple(int(i==j) for j in range(4)) for i in range(4)]
K=E+[tuple(a+b for a,b in zip(E[i],E[j])) for i,j in combinations(range(4),2)]
dot=lambda x,y:sum(a*b for a,b in zip(x,y))
a=Q(1,4)
def mink(v):return -v[0]**2+sum(x*x for x in v[1:])
def quartic(v):return sum(dot(k,v)**4 for k in K)
nulls=[(1,0,0,1),(1,0,0,-1),(1,1,0,0),(1,-1,0,0)]
coeffs=[]
for v in nulls:
    assert mink(v)==0
    coeffs.append(-a*a*quartic(v)/12)
assert coeffs==[Q(-11,96),Q(-1,32),Q(-11,96),Q(-1,32)]
# Taylor lower bound for cos on |z|<= 3: cos z >= 1-z^2/2+z^4/24-z^6/720.
# Alternating tail begins with positive z^8/8! and decreases thereafter.
v=(Q(1),Q(0),Q(0),Q(101,100))
z=[dot(k,v) for k in K]
assert max(map(abs,z))<=3
intrinsic=mink(v)
upper=intrinsic-a*a*sum(x**4/12-x**6/360 for x in z)
assert intrinsic>0 and upper<0
# Six axial directions and three mixed directions. Nine independent constraints.
import sympy as s
r=s.sqrt(2)/2
rays=[(1,*(sign*int(j==i) for j in range(3))) for i in range(3) for sign in [-1,1]]
for i,j in combinations(range(3),2):rays.append((1,*(r if t in (i,j) else 0 for t in range(3))))
pairs=list(combinations(range(4),2)); pairs=[(i,i) for i in range(4)]+pairs
A=s.Matrix([[u[i]*u[j]*(1 if i==j else 2) for i,j in pairs] for u in rays])
assert A.rank()==9 and A*s.Matrix([-1,1,1,1,0,0,0,0,0,0])==s.zeros(9,1)
print(json.dumps({'null_chord_quartic_coefficients':[str(c) for c in coeffs],'spacelike_delta':[str(x) for x in v],'intrinsic_interval':str(intrinsic),'ambient_interval_exact_upper_bound':str(upper),'ambient_interval_upper_bound_decimal':float(upper),'null_cone_constraint_rank':A.rank(),'null_vanishing_symmetric_forms_dimension':1},indent=2))
