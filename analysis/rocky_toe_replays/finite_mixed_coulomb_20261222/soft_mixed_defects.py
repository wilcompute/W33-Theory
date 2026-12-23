"""Rigorous finite-volume free-energy and relative-defect density estimates.
The tree comparison deliberately overcounts integer defects; no Wilson-loop phase claim."""
import math,json,itertools
from fractions import Fraction
N=27360
def logtheta_upper(a):
 # theta(a)=1+2 sum_{m>=1} exp(-a*m²); m²>=1+3(m-1)
 return math.log1p(2*math.exp(-a)/(-math.expm1(-3*a)))
def bound(eta):
 return (N-1)*logtheta_upper(eta/2)
rows=[]
for eta in [10,20,30,40,50,60,80]:
 # eta/2 * norm² in action; density D=sum norm² per base face
 # derivative bound via eta-2; choose shift 2 approximately optimal at large eta.
 density=bound(eta-2) # factor 2/2
 rows.append({'eta':eta,'log_Z_ratio_per_base_plaquette_upper':bound(eta),'relative_integer_gradient_squared_density_upper':density,'prob_any_defect_4D_L4_upper':min(1,-math.expm1(-bound(eta)*6*4**4)),'prob_any_defect_4D_L16_upper':min(1,-math.expm1(-bound(eta)*6*16**4))})
# Tiny graph tests for exact tree majorant (triangle, square, complete graph).
tiny=[]
for nv,edges in [(3,[(0,1),(1,2),(2,0)]),(4,[(0,1),(1,2),(2,3),(3,0)]),(4,list(itertools.combinations(range(4),2)))]:
 for eta in [.5,1,3,5]:
  val=0
  for tail in itertools.product(range(-7,8),repeat=nv-1):
   m=(0,)+tail;val+=math.exp(-eta/2*sum((m[a]-m[b])**2 for a,b in edges))
  up=math.exp((nv-1)*logtheta_upper(eta/2));assert val<=up+1e-12 and val>=1
  tiny.append({'vertices':nv,'edges':len(edges),'eta':eta,'truncated_exact_sum':val,'tree_upper':up})
# check shifted Gaussian theta domination on a positive-definite lattice by sampling
# shift t and use converged integer box sums.
import numpy as np
Q=np.array([[1.3,.51],[.51,.92]])
z=np.array(list(itertools.product(range(-10,11),repeat=2)))
def theta(t):
 x=z+t
 return float(np.sum(np.exp(-np.einsum('ni,ij,nj->n',x,Q,x))))
val=theta([0,0]);max_ratio=0
for t in itertools.product(np.linspace(0,1,41),repeat=2):
 ratio=theta(t)/val;assert ratio<=1+1e-12;max_ratio=max(max_ratio,ratio)
print(json.dumps({'eta_bounds':rows,'tiny_graph_checks':tiny,'shifted_theta_checks':1681,'maximum_ratio':max_ratio,'scope':'partition and mixed integer defect density; does not prove area/perimeter law at finite penalty'},indent=2))
