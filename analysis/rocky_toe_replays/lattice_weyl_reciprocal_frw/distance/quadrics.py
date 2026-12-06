from geometry import *
from random import Random
V=[(1,0),(0,1),(1,1),(1,2)]
def norm(x):
    x=tuple(t%3 for t in x)
    c=pow(next(t for t in x if t),-1,3)
    return tuple(c*t%3 for t in x)
ix={p:i for i,p in enumerate(lines)}
tensor=lambda a,b:norm(tuple(x*y for x in a for y in b))
seed=tuple(sorted(ix[tuple(sorted(tensor(a,b) for b in V))] for a in V)) + tuple(sorted(ix[tuple(sorted(tensor(b,a) for b in V))] for a in V))
seed=tuple(sorted(seed))
def sw(x,j):
    z=list(x);z[j],z[j+1]=z[j+1],z[j]
    return z
funcs=[lambda x,j=j:sw(x,j) for j in range(3)]+[lambda x:(2*x[0],*x[1:]),lambda x:(x[0]+x[1],*x[1:])]
perms=[[ix[tuple(sorted(norm(fn(x)) for x in l))] for l in lines] for fn in funcs]
Q=[seed]; seen={seed}
for x in Q:
    for p in perms:
        y=tuple(sorted(p[i] for i in x))
        if y not in seen: Q.append(y);seen.add(y)
assert len(Q)==10530
vQ=[sum(1<<i for i in x) for x in Q]
for t in (0,1,2,3,4,5,8,12,16,20,24,28,32,36,38):
    s=sum(1<<i for i in S[:t])
    print(t,8-max((q&s).bit_count() for q in vQ))
# Search is only for improved candidate controls, not proving globally optimal placement.
rng=Random(2817)
cs=[sum(1<<j for j,row in enumerate(R.values()) if row>>i&1) for i in range(n)]
found=None
for _ in range(2000):
    sel=sorted(rng.sample(range(n),8)); s=sum(1<<i for i in sel)
    if len(basis(cs[i] for i in sel))==8 and all((q&s).bit_count()<=3 for q in vQ):
        found=sel; break
print('candidate optimized size-eight line set:',found)
if found:
    with open('optimized.txt','w') as f:
        print(n,len(R),len(U),len(found),file=f)
        for v in list(R.values())+list(U.values()):print(hx(v),file=f)
        print(*found,file=f)
