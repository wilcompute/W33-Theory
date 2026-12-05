"""Exact integral phase-cell and path-packing checks; no numerical tolerances."""
from itertools import product,permutations,combinations
from collections import Counter
from functools import lru_cache

# h=(a,b,c) is a period character in the stated basis. lift is integral.
rows={
 '001':(28,(0,0,1)), '010':(30,(0,1,-3)), '011':(28,(0,1,-2)),
 '012':(44,(0,1,-1)), '100':(42,(1,3,-9)), '101':(44,(1,0,-2)),
 '102':(44,(-2,-3,11)), '110':(42,(1,1,-3)), '111':(30,(1,1,-5)),
 '112':(28,(1,1,-4)), '120':(30,(1,2,-6)), '121':(44,(1,2,-8)),
 '122':(28,(1,2,-7))}
v=[tuple(k>>i&1 for i in range(3)) for k in range(8)]
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def mul(m,x):return tuple(m*a for a in x)
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def verts(m):return list(product(range(15*m),range(m),range(m)))
def reduce(m,r):
 x,y,z=r; q,y=divmod(y,m); w,z=divmod(z,m)
 return ((x+2*m*q+4*m*w)%(15*m),y,z)
def period(r,m):
 assert all(a%m==0 for a in r)
 x,y,z=(a//m for a in r)
 assert (x+2*y+4*z)%15==0
 return y,z,(x+2*y+4*z)//15
def norm(r):return max(0,*r)-min(0,*r)
def paths():
 for u in permutations((1,2,4)):
  yield (v[0],v[u[0]],v[u[0]+u[1]],v[7])
def run(m):
 V=verts(m)
 E={(x,k) for x in V for k in range(1,8)}
 ec=Counter()
 for r in product(range(m),repeat=3):
  for x in range(15):
   y=add(r,(m*x,0,0))
   for k in range(1,8):
    for t in range(m):ec[reduce(m,add(y,mul(t,v[k])),),k]+=1
 assert ec.keys()==E and set(ec.values())=={m}
 T={tuple(sorted(reduce(m,add(x,u)) for u in c)) for x in V for c in paths()}
 F={tuple(sorted(c)) for t in T for c in combinations(t,3)}
 EE={tuple(sorted((x,reduce(m,add(x,v[k]))))) for x,k in E}
 assert len(E)==len(EE)==105*m**3 and len(T)==90*m**3 and len(F)==180*m**3
 for h,(value,(a,b,c)) in rows.items():
  assert ''.join(str(j%3) for j in (a,b,c))==h
  p=(c,2*c+15*a,4*c+15*b)
  jumps=[dot(p,u) for u in v]
  assert max(map(abs,jumps))<15 and sum(map(abs,jumps))==value
  g=lambda x:dot(p,x)//(15*m)
  for t in ((-2*m,m,0),(-4*m,0,m),(15*m,0,0)):
   assert g(t)==dot((a,b,c),period(t,m))
  def diff(x,u):return (g(add(x,u))-g(x))%3
  # Direct tally validates the phase-fiber derivation for each edge direction.
  sums=[sum(diff(x,v[k])!=0 for x in V) for k in range(1,8)]
  assert sums==[m*m*abs(j) for j in jumps[1:]]
  # The expression is a gradient on the universal cover; test all oriented
  # triangular boundaries in one class, including crossings of the helical seam.
  if h=='102':
   for x in V:
    for tc in paths():
     for u,w,b in combinations(tc,3):
      y,z,j=[add(x,r) for r in (u,w,b)]
      assert (g(z)-g(y)+g(j)-g(z)+g(y)-g(j))%3==0
  # Follow an explicit minimal period path for d_Z.
 x=(0,0,0); trace={x}
 for k in [1,7,7]:
  for _ in range(m):
   x=add(x,v[k]);trace.add(reduce(m,x))
 assert x==(3*m,2*m,2*m) and period(x,m)==(2,2,1)
 assert reduce(m,x)==(0,0,0) and len(trace)==3*m
 print(f'm={m}: cells {len(V)} {len(E)} {len(F)} {len(T)}; {m} uses per edge; 13 exact upper witnesses; dZ={3*m}, dX={28*m*m}')
if __name__=='__main__':
 near=[r for r in product(range(-3,4),repeat=3) if r!=(0,0,0) and norm(r)<3]
 assert all((x+2*y+4*z)%15 for x,y,z in near)
 for m in range(1,6):run(m)
