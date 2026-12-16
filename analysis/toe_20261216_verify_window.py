"""Pure Python integer proof on the archived outward-rounded bounds.
Every off-diagonal has its own multiplier. No floating point or optimizer.
"""
from fractions import Fraction as F
from pathlib import Path
from itertools import combinations
import json
P=Path(__file__).parent

def source():
    return json.loads((P/'toe_20261215_charge_inertia_results.json').read_text())['rows']

def limits(row,q):
    diag=negative=0
    for i,j,l,h in row['intervals']:
        assert 0<l<=h
        if i==j:diag+=h*q[i]**2
        else:
            assert q[i]*q[j]<=0
            negative+=2*l*q[i]*q[j]
    return diag,negative

def verify(data,rows):
    if not __debug__:raise RuntimeError('Enable assertions')
    assert len(data)==len(rows)==31
    thresholds=[];caps=[];sizes=[];total=0
    for r,w in zip(data,rows):
        assert w['deleted']==r['deleted']
        d={i:l for i,j,l,h in r['intervals'] if i==j}
        c={(i,j):h for i,j,l,h in r['intervals'] if i<j}
        assert len(d)==74 and len(d)+len(c)==len(r['intervals'])
        x=w['charge']
        assert len(x)==80 and all(type(a)==int for a in x)
        assert sum(x)==0 and any(x) and all(v in d or not a for v,a in enumerate(x))
        for i,j in combinations(sorted(d),2):
            h=c.get((i,j),0)
            assert 100*(d[i]+d[j])>190*h
            if h:caps.append(F(d[i]+d[j],2*h))
        a,b=limits(r,x)
        assert 100*a+91*b<0
        thresholds.append(F(a,-b))
        sizes.append(max(map(abs,x)))
        total+=r['orbit_size']
    assert total==596160
    # After multiplying the whole response by a positive scalar, the
    # worst diagonal and cross-term errors fit inside the original box.
    assert F(93*99,100*101)>F(91,100)
    assert F(93*101,100*99)<F(95,100)
    return dict(matchings=total,dipoles=total*2701,max_charge=max(sizes),
                minimum_multiplier='91/100',maximum_multiplier='95/100',
                sufficient_strict_lower=str(max(thresholds)),sufficient_strict_upper=str(min(caps)),
                scope='Each off-diagonal is scaled independently. Diagonal intervals unchanged. Charge witnesses transported by each incidence permutation. This deformation is a model stress test.')
if __name__=='__main__':
    r=json.loads((P/'toe_20261216_collective_window_results.json').read_text())
    result=verify(source(),r['witnesses'])
    assert result==r['summary']
    print('PASS',result)
