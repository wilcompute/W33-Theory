"""Single-color substitutions vs. degree checks and conserved alternating charge.

On even rings each exchange changes adjacent entries equally. Thus h is
conserved, including at the seam. A substitution changes h by a nonzero
trit. Zero charge is invariant under all color relabelings. A fixed charge
sector detects these classical faults, without identifying the error site.
This does not test quantum phase errors or physical syndrome extraction.
"""
import json
from collections import Counter
from intrinsic_schedule import step,cycles,seed

def charge(x):return sum((-1)**j*v for j,v in enumerate(x))%3

def main():
    live={tuple(map(int,x)) for orbit in cycles() for x in orbit}
    delay=Counter()
    hits=Counter()
    for x in sorted(live):
        h=charge(x)
        assert charge(step(x)[1])==h
        for j in range(12):
            for a in (1,2):
                y=x[:j]+((x[j]+a)%3,)+x[j+1:]
                assert charge(y)!=h
                hits[str((h,charge(y),y in live))]+=1
    x=seed([3,1])
    for _ in range(72):
        assert charge(x)==0
        for j in range(12):
            for a in (1,2):
                y=x[:j]+((x[j]+a)%3,)+x[j+1:]
                if y in live:
                    delay['different_legal_history']+=1
                    continue
                for i in range(73):
                    try:y=step(y)[1]
                    except ValueError:
                        delay[str(i)]+=1
                        break
                else:raise AssertionError('long transient')
        x=step(x)[1]
    assert sum(hits.values())==51840 and sum(delay.values())==1728
    print(json.dumps(dict(seed_degree_delay=delay,all_charge_transitions=hits,
        undetected_fixed_charge=0),sort_keys=True))
if __name__=='__main__':main()
