"""Characteristic-zero rational lift of actual support16960 p7 seed1.
Solve the apolar kernel and z·f syzygy over Q in p-integral coordinates."""
from pathlib import Path
import json,itertools,sympy as s
from collections import Counter
from functools import lru_cache
P=7; data=json.loads(Path(__file__).with_name('finite_source.json').read_text())
W=(0,1,2,0,1,2);W5=W[1:]
def wt(m):return sum(x*y for x,y in zip(m,W5))%3
@lru_cache(None)
def mons(d,c):
 return [m for m in itertools.product(range(d+1),repeat=5)if sum(m)==d and wt(m)==c%3]
def dec(f):return {tuple(m):s.Rational(v)for m,v in f}
def slice_(f):return {m[1:]:v for m,v in f.items()if not m[0]}
def add(m,n):return tuple(a+b for a,b in zip(m,n))
def mod(v):
 v=s.Rational(v);return int(v.p)*pow(int(v.q),-1,P)%P
def solve_lift(A,old):
 """Return rational kernel vector congruent to supplied old vector mod p.
 Exact rank preservation at p verified by pivotal free column congruence."""
 A=s.Matrix(A); R,piv=A.rref();old=[mod(v)for v in old];n=len(old)
 out=[s.Rational(0)]*n
 for i in range(n):
  if i not in piv:out[i]=s.Rational(old[i])
 for r,j in enumerate(piv):out[j]=-sum(R[r,i]*out[i]for i in range(n)if i not in piv)
 assert list(A*s.Matrix(out))==[0]*A.rows
 assert [mod(x)for x in out]==old
 return out,dict(rows=A.rows,cols=A.cols,rank=len(piv),denominator_lcm=int(s.ilcm(*[x.q for x in out])))
def poly_plus(a,b,scale=1):
 d=dict(a)
 for m,v in b.items():d[m]=d.get(m,0)+scale*v
 return {m:s.Rational(v)for m,v in d.items()if v}
def poly_mul(a,b):
 d=Counter()
 for m,v in a.items():
  for n,w in b.items():d[add(m,n)]+=v*w
 return {m:s.Rational(v)for m,v in d.items()if v}
q=dec(data['quartic']);assert len(next(iter(q)))==5
old_f,old_g,old_p=[[dec(v)for v in data[k]]for k in ('f','g','p')]
# Joint unknowns slice f1,...,f5 and f0; all quadrics apolar to q.
# Relation sum z_i f_i=0 on slice. Full f0 doesn't appear there.
labels=[(i,m)for i in range(6)for m in mons(2,(1-W[i])%3)]
rows=[]
for i in range(6):
 for n in mons(2,(2-(1-W[i]))%3):
  rows.append([q.get(add(m,n),0)if j==i else 0 for j,m in labels])
for n in mons(3,1):
 rows.append([int(i>0 and add(m,tuple(int(k==i-1)for k in range(5)))==n)for i,m in labels])
old=[slice_(old_f[i]).get(m,0)for i,m in labels]
vals,cert=solve_lift(rows,old);f=[{}for i in range(7)]
for (i,m),v in zip(labels,vals):
 if v:f[i][(0,)+m]=v
for i in range(6):
 for m,v in old_f[i].items():
  if m[0]:f[i][m]=v
f[6]={(1,0,0,0,0,0):s.Rational(1)}
z=[{tuple(int(i==j)for j in range(6)):s.Rational(1)}for i in range(6)]
g=z+[{}]
fg={}
for i in range(6):fg=poly_plus(fg,poly_mul(f[i],g[i]))
assert all(m[0] for m in fg)
g[-1]={(m[0]-1,)+m[1:]:-v for m,v in fg.items()}
check={}
for a,b in zip(f,g):check=poly_plus(check,poly_mul(a,b))
assert not check
# Lift the two invariant cubics independently, preserving apolarity when z0=0.
M=mons(3,0)
A=[[q.get(add(m,n),0)for m in M]for n in mons(1,2)]
ps=[];p_cert=[]
for v in old_p:
 vals,c=solve_lift(A,[slice_(v).get(m,0)for m in M]);p_cert.append(c)
 ps.append({(0,)+m:w for m,w in zip(M,vals)if w}|{m:w for m,w in v.items()if m[0]})
for key,new,old in [('f',f,old_f),('g',g,old_g),('p',ps,old_p)]:
 for a,b in zip(new,old):assert {m:mod(v)for m,v in a.items()if mod(v)}=={m:mod(v)for m,v in b.items()if mod(v)},key
encode=lambda a:[[list(m),str(v)]for m,v in sorted(a.items())]
allc=[v for poly in f+g+ps for v in poly.values()]
out=dict(source=data['commit'],prime=P,geometry='support16960 seed1',quartic=encode(q),f=[encode(x)for x in f],g=[encode(x)for x in g],p=[encode(x)for x in ps],syzygy_kernel=cert,cubic_kernels=p_cert,denominator_lcm=int(s.ilcm(*[v.q for v in allc])),reduction_exact=True,composition_exact=True)
print(json.dumps(out,indent=1))
