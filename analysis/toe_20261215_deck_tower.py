"""Explicit finite group checks for the tetragonal lift and its obstruction.
The geometric arguments identifying the cover monodromy are in the report.
"""
from collections import Counter
import math,json
from pathlib import Path
from toe_20261215_spectral_w33 import generated,cycles,read
P=Path(__file__).parent

def orders(S):
    return Counter(math.lcm(*cycles(g,range(len(g)))) for g in S)

def action(m):
    gens=[]
    for j in range(3):
        q=list(range(4))
        q[j],q[j+1]=q[j+1],q[j]
        gens.append([m*q[i]+a for i in range(4) for a in range(m)])
    gens.append([m*i+(a+b)%m for i,b in enumerate([1,-1,0,0]) for a in range(m)])
    return generated(gens,4*m)

def reduce(g,m):
    return bytes(m*(g[6*i+j]//6)+g[6*i+j]%m for i in range(4) for j in range(m))

def main():
    groups={m:action(m) for m in (2,3,6)}
    for m,G in groups.items():
        assert len(G)==24*m**3
        assert all(sum(g[i*m]%m for i in range(4))%m==0 for g in G)
    G=groups[6]
    images={(reduce(g,2),reduce(g,3)) for g in G}
    assert len(images)==len(G)
    for i,m in enumerate((2,3)):
        assert {a[i] for a in images}==groups[m]
    assert all(all(g[2*i]//2==h[3*i]//3 for i in range(4)) for g,h in images)
    native=generated(read('matching_law')['generators'],160)
    assert len(native)==51840
    hist=orders(native)
    assert not hist[18]
    g=min(g for g in G if math.lcm(*cycles(g,range(24)))==18)
    assert generated([list(b-41 for b in s[41:53]) for s in read('spectral_w33')['permutation_generators']],12)==groups[3]
    return dict(orders={m:len(S) for m,S in groups.items()},
                element_orders={m:dict(sorted(orders(S).items())) for m,S in groups.items()},
                native_element_orders=dict(sorted(hist.items())),order_18_witness=list(g),
                full_lift_embeds_in_native_group=False,
                scope='The common S4 fiber product for the connected unramified cyclic lifts over the simple tetragonal map. Only the ternary lift is used in reconstructing W33.')
if __name__=='__main__':
    r=main()
    print(r['orders'],r['native_element_orders'])
    (P/'toe_20261215_deck_tower_results.json').write_text(json.dumps(r,indent=2)+'\n')
