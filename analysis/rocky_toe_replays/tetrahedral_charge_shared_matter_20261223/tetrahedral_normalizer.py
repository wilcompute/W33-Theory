"""Exact ternary rank-one directions, normalizer, and abelian unit-group invariants."""
import itertools, math,json
import numpy as np
from collections import Counter
def det(A):
 a,b,c,d,e,f,g,h,i=A
 return (a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g))%3
def mv(A,v):return tuple(sum(A[3*i+j]*v[j] for j in range(3))%3 for i in range(3))
def proj(v):
 u=next(x for x in v if x)
 return tuple(x*u%3 for x in v)
pts=sorted({proj(v) for v in itertools.product(range(3),repeat=3) if any(v)})
cone={v for v in pts if (v[0]*v[2]-v[1]**2)%3==0}
nonsq=Counter((v[0]*v[2]-v[1]**2)%3 for v in pts)
normal=[];perm=set()
for A in itertools.product(range(3),repeat=9):
 if det(A) and {proj(mv(A,v)) for v in cone}==cone:
  normal.append(A);perm.add(tuple(sorted(cone).index(proj(mv(A,v))) for v in sorted(cone)))
assert len(normal)==48 and len(perm)==24
# GL2(F3) conjugation on trace-zero 2x2 matrices, exact
B=[np.array([[0,1],[0,0]]),np.array([[-1,0],[0,1]]),np.array([[0,0],[-1,0]])]
def enc(T):return [int(T[0,1])%3,int(T[1,1])%3,int(-T[1,0])%3]
im=set()
for v in itertools.product(range(3),repeat=4):
 a,b,c,d=v;e=(a*d-b*c)%3
 if not e:continue
 g=np.array([[a,b],[c,d]]);inv=e*np.array([[d,-b],[-c,a]])%3
 A=tuple(np.array([enc(g@T@inv) for T in B]).T.reshape(-1));im.add(A)
assert len(im)==24 and set(normal)==im|{tuple(-v%3 for v in A) for A in im}
def units(s):
 d=2*s-2
 D=sum((j+1)**2 for j in range(d+1))
 powers=[];k=1
 while k<=d or not powers:
  powers.append(sum((j+1)**2 for j in range(1,d//k+1)));k*=3
 powers.extend([0,0])
 multiplicities={str(3**i):powers[i-1]-2*powers[i]+powers[i+1] for i in range(1,len(powers)-1) if powers[i-1]-2*powers[i]+powers[i+1]}
 assert sum(int(round(math.log(int(q),3)))*v for q,v in multiplicities.items())==D-1
 return dict(spin=s,end_dimension=D,unit_group_sign_factor=2,unipotent_cyclic_factors=multiplicities,graded_normalizer_order=96)
print(json.dumps(dict(projective_directions=len(pts),cone=sorted(cone),determinant_hist=nonsq,normalizer_GL3=len(normal),projective_permutations=len(perm),conjugation_image=len(im),units=[units(s) for s in range(2,13)]),indent=2))
