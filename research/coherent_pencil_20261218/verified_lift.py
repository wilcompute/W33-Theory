"""Direct verification of the spin character, matching stabilizer and lifted products."""
import json, re
from mmgroup import AutPL,MM,mat24
from collections import Counter
p=json.load(open('sections.json'))['mapping']
S=json.load(open('octa.json'))[1]['supports']
W=[mat24.vect_to_gcode(sum(1<<p[i] for i in range(24) if x>>i&1)) for x in S]
t=json.load(open('twists.json'))['39_support']['(1, 1)']
gs=[AutPL(c,g) for g,c in t['generators']]
def key(x):return x.perm_num,x.cocode
Q=[AutPL(0,0)];seen={key(Q[0])}
for x in Q:
    for g in gs:
        y=x*g
        if key(y) not in seen:
            seen.add(key(y));Q.append(y)
assert len(Q)==1536
def canon(m):return tuple(sorted(tuple(sorted(e)) for e in m))
atlas=json.JSONDecoder().raw_decode(open('tomotope.txt').read().split('nativeatlas ',1)[1])[0]
A=[canon(m) for m in atlas]
sign=[(t['mask']>>i)&1 for i in range(6)]
edge=set();proper=set();chars=Counter();joint=Counter()
M={key(x):MM(x) for x in Q}
for x in Q:
    for g in gs:assert M[key(x)]*M[key(g)]==M[key(x*g)]
    U=[mat24.op_ploop_autpl(w,x.rep) for w in W]
    v=[W.index(z&4095) for z in U]
    y=[v[2*i]//2 for i in range(3)]
    parity=sum(a>y[i] for i in range(3) for a in y[:i])%2
    det=(parity+sum(v[::2]))%2
    assert all(((z>>12)^sign[i]^sign[v[i]])==parity^det for i,z in enumerate(U))
    if not det:
        proper.add(x.perm_num)
        Rtrace=sum((1 if v[2*i]%2==0 else -1) for i in range(3) if y[i]==i)
        assert ((-1)**parity)*(sum(i==j for i,j in enumerate(v))-1)==Rtrace**2-Rtrace-1
    a=[p.index(x.perm[p[i]])+1 for i in range(24)]
    L=[canon([[a[i-1] for i in e] for e in m]) for m in A]
    native=set(L)==set(A)
    if native:edge.add(tuple(A.index(m) for m in L))
    joint[str((native,det,parity))]+=1
    chars[int(M[key(x)].chi_G_x0()[0])]+=1
assert len(edge)==len(proper)==96
for swaps in [[(5,10),(6,9),(7,12),(8,11)],[(1,6),(2,5),(3,8),(4,7)],[(5,9),(6,10),(7,11),(8,12)],[(5,8),(6,7),(9,12),(10,11)]]:
    r=list(range(12))
    for i,j in swaps:r[i-1],r[j-1]=j-1,i-1
    assert tuple(r) in edge
out=dict(lift=len(Q),edges=len(edge),joint=joint,chars=chars,fixed=sum(i*j for i,j in chars.items())//len(Q))
print(out)
json.dump(out,open('verified_lift.json','w'),indent=2)
