"""Bounds for the stripped Hamiltonian, neutral exchange and optical fixed-shot design."""
from toe_20261216_exchange import E,P,read
from fractions import Fraction as F
import json,math
def limits():
    # Closed-word majorant. Drop common norm of test charge.
    def bound(n):
        return F(74*n**3*157**n)*F(10,3)**(n-1)*4**(n-1)
    lead=F(48,162**3)
    ratio=4*157*F(10,3)*F(6,5)**3
    x=F(1,10**27)
    while ratio*x*10<1 and bound(5)*x*10/(1-ratio*x*10)<lead:x*=10
    floor=lead-bound(5)*x/(1-ratio*x)
    assert floor>0
    rows=[]
    for r in read('charge_inertia')['rows']:
        V=[i for i,j,l,h in r['intervals'] if i==j]
        m=r['deleted']
        # A regular link with a spectator. Integer dipole becomes fractional.
        k=next(k for k,(i,j) in enumerate(E) if k not in m and i in V and j in V)
        i,j=E[k];w=next(a for a in V if a not in (i,j))
        assert sum(i in e for h,e in enumerate(E) if h not in m)==4
        rows.append([m,k,i,w])
    return dict(leading_floor=str(lead),certified_x=str(x),normalized_floor=str(floor),
                order8_absolute_bound=str(bound(8)),order8_tail_constant=str(bound(8)*7*2*7/F(10,3)),
                reversal_witnesses=rows)
def protocol():
    # Outward engineering constants with room for rounding.
    assert max(abs(math.asin(math.sqrt(p))-math.pi/4) for p in (.495,.505))<.00501
    delta=.056+4*.00501
    assert 1-math.sqrt(.95)+.03<.056
    ranges=[]
    for a in [.5,.75,1.]:
        l=max(0,(a-delta)**2-.01)
        h=min(1,(a+delta)**2+.01)
        ranges.append([math.floor(.79*l*1e6)/1e6,math.ceil((.81*h+.001)*1e6)/1e6])
    gaps=[ranges[i+1][0]-ranges[i][1] for i in [0,1]]
    assert min(gaps)>0
    eps=min(gaps)/2
    n=math.ceil(math.log(6/.001)/(2*eps**2))
    return dict(order=['inverted','blocked','reference'],ranges=ranges,
                thresholds=[(ranges[i+1][0]+ranges[i][1])/2 for i in [0,1]],
                trials_per_setting=n,union_bound=6*math.exp(-2*n*eps**2))
if __name__=='__main__':
    out=dict(bounds=limits(),optics=protocol())
    print(out['bounds']['certified_x'],out['bounds']['normalized_floor'],out['optics'])
    (P/'toe_20261216_limits_results.json').write_text(json.dumps(out,indent=2)+'\n')
