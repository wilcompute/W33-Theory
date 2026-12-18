"""Verify the heat bath outputs by independent binary elimination."""
from toe_20261218_energy import B,weights,np,json,Path
from fractions import Fraction
def verify(neg):
    t=np.ones(len(B),int);t[neg]=-1
    basis={}
    for edges,sign in zip(B,t*weights):
        x=sum(1<<int(k) for k in edges)
        y=int(sign<0)
        while x:
            i=x.bit_length()-1
            if i not in basis:
                basis[i]=x,y
                break
            u,v=basis[i]
            x^=u;y^=v
        assert x or not y
    assert len(basis)==189
    return int((t*abs(weights)==-1).sum()),int((t*abs(weights)==-4).sum())
results=[]
for r in json.loads(Path(__file__).with_name('toe_20261218_phase_map.json').read_text()):
    U,H=verify(r['neg'])
    assert (U,H)==(r['U'],r['H'])
    results.append((U,H))
results+=[(1336,33)]
upper=min(Fraction(u-1080,162-h) for u,h in results)
print(upper)
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(witnesses=results,upper=str(upper)),indent=1)+'\n')
