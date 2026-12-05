"""Verify a compensator-dressed unary history clock for the actual 64-site logical."""
from collections import Counter
from math import pi, sqrt, comb
from pathlib import Path
import json, sys

BASE=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[2]/"two_port_pascal_interface"
sys.path.insert(0,str(BASE))
from orbit_activation import table

def main():
    V, _, A, B = table()
    tokens=(BASE/"min_weights.txt").read_text().splitlines()[0].split(";")[1].split()
    w={int(i): 1 if int(a)==1 else -1 for i,a in (s.split(":") for s in tokens)}
    assert len(w)==64 and sum(x*x for x in w.values())%3==1
    assert all(sum(a for i,a in w.items() if row>>i&1)%3==0 for row in A+B)
    neighbors={i: sorted(j for j in w if i!=j and (V[3][i]&V[3][j]).bit_count()==4)
               for i in w}
    next_order=[min(w)]
    # Enforce consecutive contacts if possible, preferring available degree. Leave a disjoint
    # clock as a correct fallback; no claim of native bounded metric merely from term arity.
    while len(next_order)<len(w):
        left=set(w)-set(next_order)
        cand=left&set(neighbors[next_order[-1]])
        next_order.append(min(cand if cand else left,key=lambda i:(len(left&set(neighbors[i])),i)))
    jumps=sum(b not in neighbors[a] for a,b in zip(next_order,next_order[1:]))
    assert jumps==0
    cols={i:tuple(r for r,row in enumerate(A) if row>>i&1) for i in w}
    assert {len(c) for c in cols.values()}=={7}
    q=[0]*len(A); peak=0; rows_visited=set()
    for i in next_order:
        for r in cols[i]:
            q[r]+=w[i]
            rows_visited.add(r)
        peak=max(peak,sum(x%3!=0 for x in q))
    assert not any(q), "compensators actually close over the integers for this word"
    L=len(w); M=max(sqrt((j+1)*(L-j)) for j in range(L))
    # Uniform and perfect-transfer clocks have matching max link J. The exact transfer
    # time uses the spin-L/2 representation and is not numerically fitted.
    T=pi*M/2
    mu=[sqrt((j+1)*(L-j))/M for j in range(L)]
    assert max(mu)==1 and all(abs(a-b)<1e-14 for a,b in zip(mu,mu[::-1]))
    # Off the one-excitation sector the construction is unspecified. Each register
    # memory kick (and hence its inverse) commutes with the static enlarged gauge checks.
    # Optional reset terms pin an auxiliary until the first related transition. Thereafter
    # auxiliary X labels are still transported, not reset by dissipation.
    print(json.dumps(dict(contact_route=next_order, noncontact_jumps=jumps,
       logical_word_size=L, elementary_hop_qutrits=1+len(cols[next_order[0]]),
       elementary_hop_clock_bits=2, largest_fixed_gauge_check_support=1+max(r.bit_count() for r in A),
       touched_compensators=len(rows_visited), peak_nonzero_clock_conditioned_compensators=peak,
       dimensionless_transfer_time_JT=T, link_profiles=mu),indent=2))

if __name__=="__main__": main()
