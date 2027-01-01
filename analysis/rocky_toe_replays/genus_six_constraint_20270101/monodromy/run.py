"""Exact A4 branch tuple and braid orbit enumeration for signature (2,2,2,3,3)."""
import itertools as it
from collections import Counter,deque
import json
from pathlib import Path
P=Path(__file__).parent
def even(p):return sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2==0
G=list(filter(even,it.permutations(range(4))));idx={p:i for i,p in enumerate(G)}
mul=[[idx[tuple(p[q[i]] for i in range(4))] for q in G] for p in G]
iv=[row.index(0) for row in mul]
def order(x):
 a=x;n=1
 while a:a=mul[a][x];n+=1
 return n
def prod(t):
 a=0
 for x in t:a=mul[a][x]
 return a
def conj(h,x):return mul[mul[h][x]][iv[h]]
def gen(t):
 seen={0};front=[0]
 while front:
  a=front.pop()
  for x in t:
   y=mul[a][x]
   if y not in seen:seen.add(y);front.append(y)
 return len(seen)
def can(t):return min(tuple(conj(h,x) for x in t) for h in range(12))
def braid(t,k):
 a,b=t[k:k+2];return t[:k]+(conj(a,b),a)+t[k+2:]
def reverse(t):return tuple(iv[x] for x in t[::-1])
def curve_controls():
 # Algebraic A4 cover: f_i(z)=prod(z-omega^i a) for a=1,2,3,
 # u^2=f0f1, v^2=f0f2, w=uv/f0, C_i quotient y^2=f_j f_k.
 # Over split finite fields count normalized branch fibers and infinity separately.
 from math import prod as product
 import sympy as s
 rows=[]
 for p in list(s.primerange(13,180)):
  if p%3!=1:continue
  om=next(x for x in range(2,p) if pow(x,3,p)==1)
  roots=[[pow(om,i,p)*a%p for a in (1,2,3)] for i in range(3)]
  if len(set(sum(roots,[])))!=9:continue
  f=lambda i,z:product((z-r)%p for r in roots[i])%p
  chi=lambda y:0 if y%p==0 else (1 if pow(y%p,(p-1)//2,p)==1 else -1)
  C=[2,2,2];X=4
  for z in range(p):
   a,b,c=[f(i,z) for i in range(3)]
   assert all(f(i,om*z%p)==f((i-1)%3,z) for i in range(3))
   t=[chi(a*b),chi(a*c),chi(b*c)]
   for i in range(3):C[i]+=1+t[i]
   if a*b*c%p:X+=(1+t[0])*(1+t[1])
   else:X+=1+sum(t) # two unramified values at the branch point, normalize
  assert len(set(C))==1 and X==sum(C)-2*(p+1)
  rows.append(dict(p=int(p),omega=om,quotient_counts=C,genus6_count=int(X),trace_genus2=int(p+1-C[0]),trace_genus6=int(p+1-X)))
 assert len(rows)>=10
 return rows
def main():
 order2=[x for x in range(12) if order(x)==2];order3=[x for x in range(12) if order(x)==3]
 assert len(order2)==3 and len(order3)==8
 types=sorted(set(it.permutations((2,2,2,3,3))))
 allraw=set();fixed=[];counts=[]
 for typ in types:
  states=[t for t in it.product(*[order2 if x==2 else order3 for x in typ]) if prod(t)==0 and gen(t)==12]
  allraw.update(states);counts.append(len(states))
  if typ==(2,2,2,3,3):fixed=states
 allc={can(t) for t in allraw};fc={can(t) for t in fixed}
 todo=set(allc);orbits=[]
 while todo:
  start=min(todo);seen={start};front=[start]
  while front:
   t=front.pop()
   for k in range(4):
    z=can(braid(t,k));assert z in allc
    if z not in seen:seen.add(z);front.append(z)
  todo-=seen;orbits.append(dict(size=len(seen),fixed_type_count=len(seen&fc),representative=list(start),reversal_closed=all(can(reverse(t)) in seen for t in seen)))
 # V4 quotient: opposite order3 conjugacy classes, both order3 orientation choices present.
 assert all(any(conj(h,t[3])==iv[t[4]] for h in range(12)) for t in fixed)
 out=dict(fixed_order_raw=len(fixed),fixed_inner_classes=len(fc),all_ordered_raw=len(allraw),all_inner_classes=len(allc),type_counts=counts,braid_orbits=orbits,quotient_complex_moduli_dimension=5-3,A4_invariant_H1_Hodge_domain_complex_dimension=3,algebraic_curve_finite_field_checks=curve_controls())
 (P/'results.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
if __name__=='__main__':main()
