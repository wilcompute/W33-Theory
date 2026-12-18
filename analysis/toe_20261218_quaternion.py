"""Exact quaternionic polar links for the ten Hopf points."""
import sympy as s
from itertools import combinations
from pathlib import Path
import json
pairs=list(combinations(range(5),2))
H=s.Matrix([[9 if a==b else -3 if set(a)&set(b) else 3 for a in pairs] for b in pairs])/9
v=H[:,0]
G=H-v*v.T
ids=list(G.rref()[1])
assert len(ids)==4
L=G[ids,ids].cholesky()
Y=(G[:,ids]*L.T.inv()).applyfunc(s.simplify)
assert Y*Y.T==G
I=(s.S.One,0,0,0)
def star(a):return a[0],-a[1],-a[2],-a[3]
def mul(a,b):
    w,x,y,z=a
    t,u,v,r=b
    return tuple(s.expand(e) for e in (w*t-x*u-y*v-z*r,w*u+x*t+y*r-z*v,w*v+y*t+z*u-x*r,w*r+z*t+x*v-y*u))
c=[s.sqrt((1+h)/2) for h in v]
q=[tuple(s.simplify(y/(2*x)) for y in row) for x,row in zip(c,Y.tolist())]
def link(i,j):
    a=list(mul(star(q[j]),q[i]))
    a[0]+=c[i]*c[j]
    b=tuple(s.simplify(x/s.sqrt((1+H[i,j])/2)) for x in a)
    assert mul(star(b),b)==I
    return b
links={(i,j):link(i,j) for i in range(10) for j in range(10)}
def subgroup(sign):
    path={0:I}
    while len(path)<10:
        i,j=next((i,j) for i in path for j in range(10) if j not in path and sign*H[i,j]>0)
        path[j]=mul(links[i,j],path[i])
    generators={mul(star(path[j]),mul(links[i,j],path[i])) for i,j in combinations(range(10),2) if sign*H[i,j]>0}
    todo=[I];seen=set()
    while todo:
        a=todo.pop()
        if a in seen:continue
        seen.add(a)
        assert len(seen)<=24
        todo.extend(mul(a,b) for b in generators)
    def order(a):
        x=I
        for i in range(1,25):
            x=mul(x,a)
            if x==I:return i
        raise ValueError
    m=4 if sign==1 else 12
    a=next(x for x in seen if order(x)==m)
    b=next(x for x in seen if order(x)==4 and mul(x,a)!=mul(a,x))
    assert len(seen)==2*m and mul(mul(b,a),star(b))==star(a) and mul(b,b)==(-1,0,0,0)
    return len(seen)
A,B=links[4,2],links[4,3]
assert links[0,4]==links[2,0]==links[3,0]==I
comm=mul(mul(A,B),mul(star(A),star(B)))
assert 4*A[0]**2==4*B[0]**2==s.Rational(3,2) and 2*comm[0]==1
data=dict(positive=subgroup(1),negative=subgroup(-1),a=list(map(str,A)),b=list(map(str,B)),comm_trace=str(2*comm[0]))
print(data)
Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
