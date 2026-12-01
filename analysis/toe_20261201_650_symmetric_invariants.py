"""Exact Weyl-character singlet census of Sym^k(650), k<=4."""
import json,collections,itertools
from pathlib import Path
R=Path(__file__).resolve().parent.parent
C=json.loads((R/'data/toe_20261130_signed_e6_cubic.json').read_text())
W=[tuple(w) for w in C['weights']]
roots=[tuple(r) for r in C['simple_roots']]
add=lambda a,b:tuple(x+y for x,y in zip(a,b))
sub=lambda a,b:tuple(x-y for x,y in zip(a,b))
scale=lambda a,k:tuple(k*x for x in a)
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
zero=(0,)*8
diff=collections.Counter(sub(a,b) for a in W for b in W)
for r in list(diff):
    if dot(r,r)==8:diff[r]-=1
diff[zero]-=7
assert sum(diff.values())==650
diff={r:m for r,m in diff.items() if m}
positive=[r for r in diff if dot(r,r)==8 and next(x for x in r if x)>0]
ps=set(positive)
roots=[r for r in positive if not any(sub(r,s) in ps for s in positive)]
assert len(roots)==6
rho=tuple(sum(r[i] for r in positive)//2 for i in range(8))
assert len(positive)==36 and all(dot(rho,r)==4 for r in roots)
orbit={rho:1};q=[rho]
for a in q:
    for r in roots:
        k=dot(a,r)//4;b=sub(a,scale(r,k))
        if b not in orbit:orbit[b]=-orbit[a];q.append(b)
        else:assert orbit[b]==-orbit[a]
assert len(orbit)==51840
# All weights have last three components equal: compress to six coordinates.
red=lambda a:a[:6]
D={red(a):m for a,m in diff.items()}
Z=red(zero)
P=collections.Counter()
for a,m in D.items():
    for b,n in D.items():P[add(a,b)]+=m*n
bounds=[max(abs(a[i]) for a in D) for i in range(6)]
targets=[(red(sub(rho,a)),sgn) for a,sgn in orbit.items() if all(abs(rho[i]-a[i])<=4*bounds[i] for i in range(6))]
print('targets',len(targets),'pair weights',len(P),flush=True)
def scaled(k):return {scale(a,k):m for a,m in D.items()}
D2,D3,D4=[scaled(k) for k in [2,3,4]]
def conv_at(A,B,t):
    if len(A)>len(B):A,B=B,A
    return sum(m*B.get(sub(t,a),0) for a,m in A.items())
def dominant(t):
    a=t+(t[-1],t[-1])
    while True:
        for r in roots:
            k=dot(a,r)//4
            if k<0:a=sub(a,scale(r,k));break
        else:return red(a)
combined=collections.Counter()
for t,s in targets:combined[dominant(t)]+=s
combined={t:s for t,s in combined.items() if s}
print('dominant signed targets',len(combined),flush=True)
out=[0]*5
for t,s in combined.items():
    p2=P.get(t,0);d2=D2.get(t,0)
    p3=conv_at(P,D,t);q3=conv_at(D,D2,t);d3=D3.get(t,0)
    p4=conv_at(P,P,t);q4=conv_at(P,D2,t);r4=conv_at(D2,D2,t);s4=conv_at(D,D3,t);d4=D4.get(t,0)
    v=[int(t==Z),D.get(t,0),(p2+d2)//2,(p3+3*q3+2*d3)//6,(p4+6*q4+3*r4+8*s4+6*d4)//24]
    assert (p4+6*q4+3*r4+8*s4+6*d4)%24==0
    for k,x in enumerate(v):out[k]+=s*x
res=dict(dimension=650,weight_count=len(D),weyl_order=len(orbit),targets=len(targets),pair_weights=len(P),singlet_multiplicities=out)
print(json.dumps(res),flush=True)
(R/'data'/'toe_20261201_650_symmetric_invariants.json').write_text(json.dumps(res,indent=2)+'\n')
