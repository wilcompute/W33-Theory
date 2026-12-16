"""Route-independent cross response between separated regular link dipoles."""
from toe_20261216_exchange import P,E
import json,itertools
from fractions import Fraction as F
def run():
    d=json.loads((P/'toe_20261216_far_results.json').read_text())
    T={(i,j):(l,h) for i,j,l,h in d['intervals']}
    V={i for p in T for i in p}
    edges=[k for k,(i,j) in enumerate(E) if i in V and j in V]
    assert len(edges)==139
    rows=[]
    for e,f in itertools.combinations(edges,2):
        a,b=E[e];c,d0=E[f]
        pairs=[tuple(sorted(t)) for t in [(a,c),(b,d0),(a,d0),(b,c)]]
        if not all(t in T for t in pairs):continue
        x,y,z,w=[T[t] for t in pairs]
        rows.append([e,f,x[0]+y[0]-z[1]-w[1],x[1]+y[1]-z[0]-w[0]])
    D=d['denominator']
    # Both routes have single edge support, so |(n.q)(n.r)| <= nslots^2 max k^2.
    C=9**3*157**9*F(40,3)**8
    ratio=157*F(40,3)*F(10,9)**3
    witness=max(rows,key=lambda r:max(r[2],-r[3]))
    lower=F(max(witness[2],-witness[3]),D)
    radius=lower/(C+ratio*lower)
    assert all(b<0 or a==b==0 for e,f,a,b in rows)
    weakest=F(min(-b for e,f,a,b in rows if b<0),D)
    uniform=weakest/(C+ratio*weakest)
    print(float(uniform),float(weakest))
    out=dict(denominator=D,positive=sum(a>0 for e,f,a,b in rows),negative=sum(b<0 for e,f,a,b in rows),
             exact_zero=sum(a==b==0 for e,f,a,b in rows),uniform_strict_radius=str(uniform),total=len(rows),witness=witness,strict_radius=str(radius),rows=rows)
    print({k:v for k,v in out.items() if k!='rows'},float(radius))
    return out
if __name__=='__main__':
    (P/'toe_20261216_rectangles_results.json').write_text(json.dumps(run(),separators=(',',':'))+'\n')
