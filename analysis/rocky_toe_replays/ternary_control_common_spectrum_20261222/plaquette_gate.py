import numpy as np,json
from fractions import Fraction
rows=[]
# Qutrit 1,2 active; horizontal/vertical pi/2 pulse swaps active states, phase i^-1.
# Store phases modulo lcm(4,3)=12. Inverse pulse has opposite -i and reversed matrix-element phase.
def pulse(x,y,which,sgn):
 if which==0:
  return ((3-x if x else 0),y,(-3*sgn if x else 0)%12)
 if y==0:return x,y,0
 return x,3-y,(-3*sgn+4*x*(1 if y==1 else -1))%12
for x in range(3):
 for y in range(3):
  a,b,r=x,y,0
  for w,s in [(1,-1),(0,-1),(1,1),(0,1)]:
   a,b,z=pulse(a,b,w,s);r=(r+z)%12
  assert (a,b)==(x,y)
  assert r==0 if x==0 or y==0 else r in [4,8]
  rows.append((x,y,r))
assert all(3*r%12==0 for x,y,r in rows)
M=np.array([[np.exp(2j*np.pi*next(r for a,b,r in rows if a==x and b==y)/12)/2 for y in (1,2)] for x in (1,2)])
s=np.linalg.svd(M,compute_uv=False)**2
assert np.max(abs(np.sort(s)-[.25,.75]))<1e-12
print(json.dumps(dict(phase_table_mod12=rows,order=3,schmidt_squares=s.tolist(),entropy_bits=float(-np.sum(s*np.log2(s)))),indent=2))
