from mmgroup import AutPL,MM,mat24
import json
from collections import Counter
S=json.load(open('octa.json'))[1]['supports']
p=json.load(open('sections.json'))['mapping']
W=[mat24.vect_to_gcode(sum(1<<p[i] for i in range(24) if x>>i&1)) for x in S]
def lift(t):
    gs=[AutPL(c,g) for g,c in t['generators']]
    Q=[AutPL(0,0)];seen={(0,0)}
    for x in Q:
        for g in gs:
            y=x*g
            if (y.perm_num,y.cocode) not in seen:
                seen.add((y.perm_num,y.cocode));Q.append(y)
    assert len(Q)==1536
    return {(x.perm_num,x.cocode):x for x in Q}
def sign(x):
    v=[W.index(mat24.op_ploop_autpl(w,x.rep)&4095) for w in W]
    return sum(v[::2])%2
t=json.load(open('twists.json'))['39_support']
A,B=[lift(t[k]) for k in ['(0, 0)','(1, 1)']]
def stabilizer(X):
    return {k:v for k,v in X.items() if not sign(v)}
a,b=stabilizer(A),stabilizer(B)
def generators(X):
    gs=[];seen={(0,0):AutPL(0,0)}
    for k,x in X.items():
        if k in seen:continue
        gs.append(x);q=list(seen.values())
        for h in q:
            for g in gs:
                v=h*g;m=(v.perm_num,v.cocode)
                if m not in seen:
                    seen[m]=v;q.append(v)
    return gs
def fixed(X):
    hist=Counter(int(MM(x).chi_G_x0()[0]) for x in X.values())
    return sum(k*v for k,v in hist.items())//len(X)
gs=generators(a)
good=[]
for i in range(4096):
    c=AutPL(i,0)
    if all((g.perm_num,(c*g*c).cocode) in b for g in gs):good.append(i)
out=dict(common=len(a.keys()&b.keys()),character_kernel_orders=[len(a),len(b)],conjugators=len(good),first=good[:1],fixed=[fixed(a),fixed(b)])
print(out)
json.dump(out,open('compare_lifts.json','w'),indent=2)
