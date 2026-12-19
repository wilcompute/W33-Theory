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

def spectrum(G):
    # S4 acts on four unoriented body diagonals of the cube
    R=Counter()
    fs=Counter()
    for a in G.values():
        v=[W.index(mat24.op_ploop_autpl(w,a.rep)&4095) for w in W]
        y=[v[2*i]//2 for i in range(3)]
        parity=sum(x>y[j] for j in range(3) for x in y[:j])%2
        det=(parity+sum(v[::2]))%2
        if det:continue
        t=sum((-1)**v[2*i] for i in range(3) if y[i]==i)
        z=int(MM(a).chi_G_x0()[0])
        e=sum(i==j for i,j in enumerate(y))-1
        for key,c in dict(one=1,sign=(-1)**parity,E=e,T1=t,T2=t*(-1)**parity).items():
            R[key]+=z*c
        if v==list(range(6)):fs[0]+=z
    assert all(m%768==0 for m in R.values())
    M={k:v//768 for k,v in R.items()}
    assert sum(M[k]*d for k,d in zip(['one','sign','E','T1','T2'],[1,1,2,3,3]))==fs[0]//32
    return dict(multiplicities=M,visible=fs[0]//32)
out=dict(trivial=spectrum(A),spin=spectrum(B))
print(out)
json.dump(out,open('spectrum.json','w'),indent=2)
