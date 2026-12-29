"""Exact integer-symbol and mod-3 propagation verifier; no dependencies."""
from itertools import product
def add(*A):return [[sum(a[i][j] for a in A) for j in range(3)] for i in range(3)]
def mul(a,H):return [[a*x for x in r] for r in H]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def outer(a,b):return [[x*y for y in b] for x in a]
def tr(h):return sum(h[i][i] for i in range(3))
def mv(h,d):return [dot(r,d) for r in h]
I=[[int(i==j) for j in range(3)] for i in range(3)]
def A(p):return add(mul(2,p),mul(-tr(p),I))
def B(d,h):
 t=tr(h);s=dot(d,d);v=mv(h,d)
 return add(mul(s,h),mul(-1,outer(d,v)),mul(-1,outer(v,d)),mul(t,outer(d,d)),mul(dot(d,v)-s*t,I))
def R(d,h):return dot(d,mv(h,d))-dot(d,d)*tr(h)
n=0
for d in product(range(-2,3),repeat=3):
 for a,b in product(range(-2,3),repeat=2):
  h=[[a,b,-a],[b,-a,2*b],[-a,2*b,b]]
  assert mv(B(d,h),d)==[0,0,0]
  assert R(d,A(h))==2*dot(d,mv(h,d))
  s=(1,-1,2); S=add(outer(d,s),outer(s,d))
  assert B(d,S)==[[0]*3 for _ in range(3)]
  n+=1
h,p={},{}
for t in range(1,13):
 src={**h}
 src[0]=src.get(0,0)+1
 p={j:(p.get(j,0)+src.get(j-2,0)-2*src.get(j,0)+src.get(j+2,0))%3 for j in range(-2*t,2*t+1)}
 h={j:(h.get(j,0)+2*p[j])%3 for j in p}
 assert h[2*t]==h[-2*t]==pow(2,t,3)
print(dict(integer_symbol_tests=n,frontier_ticks=12,final_frontier_h=h[24]))

