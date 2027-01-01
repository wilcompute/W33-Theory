"""Exact E8-root, physical insertion and hidden one-loop census.
All Euclidean weight vectors are doubled; no floating arithmetic."""
from itertools import combinations, product
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import json
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def neg(a): return tuple(-x for x in a)
def basis(n,i,s=1): return tuple(s if j==i else 0 for j in range(n))
def roots_d(n):
    return {add(basis(n,i,2*a),basis(n,j,2*b)) for i,j in combinations(range(n),2) for a,b in product((-1,1),repeat=2)}
E8=roots_d(8) | {p for p in product((-1,1),repeat=8) if p.count(-1)%2==0}
assert len(E8)==240
def grade(r):
    if all(abs(x)==1 for x in r): return sum(r[:3])%4
    return 2 if any(r[:3]) and any(r[3:]) else 0
# Each nonzero bracket of roots has target root, or a Cartan generator if opposite.
B=Counter(); equations=set(); triples=set()
for r,s in product(E8,repeat=2):
    t=add(r,s); a,b=grade(r),grade(s)
    if t in E8:
        c=grade(t)
        assert (a+b-c)%4==0
        B[(a,b,c)]+=1
        v=tuple((a==k)+(b==k)-(c==k) for k in (1,2,3))
        equations.add(v)
        if a==b==1 and c==2: triples.add((r,s,neg(t)))
    elif t==(0,)*8:
        equations.add(tuple((a==k)+(b==k) for k in (1,2,3)))
assert len(triples)>0
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ
eq=sp.Matrix(sorted(equations)); snf=smith_normal_form(eq,domain=ZZ); invariants=[abs(int(snf[i,i])) for i in range(3)]
assert invariants==[1,1,4]
Q=(4,4,4,2,2)
def wilson(w,q=Q):
    a=dot(w,q); assert a%2==0; return a//2%5
assert all(sum(wilson(r[3:]) for r in tri)%5==0 for tri in triples)
# An alternate SU4 embedding: A3 roots as e_i-e_j within first four coordinates.
# Its centralizer D5 consists of all roots orthogonal to them (first four equal).
# Overall complex-four phase is C=sum(first4 actual coordinates).
def grade_alt(r):
    w=r[:4]; sm=sum(w); v=tuple(4*x-sm for x in w)
    if len(set(v))==1: return 'D5'
    if sorted(v)==[-2,-2,-2,6] or sorted(v)==[-6,2,2,2] or sorted(v)==[-4,-4,-4,12] or sorted(v)==[-12,4,4,4]:
        return 'spinor'
    if len(set(v))==2 and v.count(min(v))==2: return 'six'
    return 'A3'
alt=Counter((grade_alt(r),sum(r[:4])//2) for r in E8)
alt_split=Counter((tuple(sorted(4*x-sum(r[:4]) for x in r[:4])),sum(r[:4])//2) for r in E8)
assert sum(v for (kind,_),v in alt.items() if kind=='D5')==40
# Hidden Sp2×Spin11 repaired bundle multiplicities. Exact row-0 lower bound
# for vector from prior stable_hidden verifier, H1 spinor exact.
hs=[3,4,3,3,4]; hv=[3]*5
# Self-dual wedge-complex and Serre duality: H1 extra (p=-2,q=3)
# bounded by conjugate row0 H2.  A d4 map may remove some.
hv_upper=[5,4,4,4,4]
S=list(product((-1,1),repeat=5))
V=[basis(5,i,s) for i in range(5) for s in (-2,2)]+[(0,)*5]
all_classes=[]
def hindex(q,root,weights,counts):
    # coroot evaluation <w,alpha^vee> = 2 dot(w2,root2)/|root2|^2.
    return sum(F(counts[-wilson(w,q)%5],4)*F(2*dot(w,root),dot(root,root))**2 for w in weights)
for z,m1,m2 in [(4,1,0),(2,2,1),(0,3,2),(1,0,4)]:
    q=[0]*z+[1]*m1+[2]*m2
    if sum(q)%2: q[-1]+=5
    assert (-sum(x*x for x in q)//2)%5==2 # even sum => even squared sum
    factors=[]
    if z:
        if z==1:r=basis(5,0,2); hc=2; name='A1(short B1)'
        else:r=add(basis(5,0,2),basis(5,1,-2));hc=2*z-1;name='B'+str(z)
        factors.append((name,hc,r))
    for m,i in [(m1,z),(m2,z+m1)]:
        if m>=2:factors.append(('A'+str(m-1),m,add(basis(5,i,2),basis(5,i+1,-2))))
    out=[]
    for name,hc,r in factors:
        ts=hindex(q,r,S,hs);tv=hindex(q,r,V,hv);tu=hindex(q,r,V,hv_upper);b=3*hc-ts-tv;bl=3*hc-ts-tu
        out.append(dict(factor=name,dual_Coxeter=hc,spinor_index=str(ts),vector_index_lower=str(tv),vector_index_upper=str(tu),beta_lower=str(bl),beta_upper=str(b),beta_upper_without_vector=str(3*hc-ts)))
    all_classes.append(dict(q=q,class_counts=[z,m1,m2],invariant_spinor=sum(hs[-wilson(w,q)%5] for w in S),invariant_vector_lower=sum(hv[-wilson(w,q)%5] for w in V),factors=out))
# Check four classes exhaust 5^5 residues satisfying C2 anomaly.
wc=Counter()
for q in product(range(5),repeat=5):
    if sum(x*x for x in q)%5!=1:continue
    wc[(q.count(0),q.count(1)+q.count(4),q.count(2)+q.count(3))]+=1
assert set(wc)=={tuple(x['class_counts']) for x in all_classes}
data=dict(E8_roots=240,grades=Counter(grade(r) for r in E8),nonzero_root_brackets={str(k):v for k,v in sorted(B.items())},grading_relations=sorted(equations),smith=invariants,ordered_16_16_10_root_triples=len(triples),all_Wilson_neutral=True,alternate_embedding_weight_and_charge={str(k):v for k,v in sorted(alt_split.items())},alternate_embedding_charges={str(k):v for k,v in sorted(alt.items())},hidden_classes=all_classes,hidden_residue_counts={str(k):v for k,v in wc.items()})
print(json.dumps(data,indent=2))
