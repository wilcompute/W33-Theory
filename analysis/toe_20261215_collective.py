"""Uniform neutral charge witnesses from the geometry of the marked graph.
No spectral fitting. Test staggered charge, contact attenuation and all dipoles.
"""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
from itertools import combinations
import json,math
from toe_20261215_spectral_w33 import graph,read
P=Path(__file__).parent

def quadratic(r,V,field):
    # Within the interval used below signs of charges are fixed. This
    # allows a single coefficientwise upper form for the entire interval.
    out=[0]*3
    for i,j,lo,hi in r['intervals']:
        x,y=field[i];u,v=field[j]
        w=hi if i==j else 2*lo
        out[0]+=w*x*u
        out[1]+=w*(x*v+y*u)
        out[2]+=w*y*v
    return out
def val(poly,t):return poly[0]+poly[1]*t+poly[2]*t*t
def maximum(poly,l,h):
    candidates=[l,h]
    if poly[2]<0:
        z=F(-poly[1],2*poly[2])
        if l<=z<=h:candidates.append(z)
    return max(val(poly,t) for t in candidates)
def main():
    E,M,_,_=graph()
    data=read('charge_inertia')
    law=read('integer_law')
    hist=Counter()
    rows=[]
    for r in data['rows']:
        m=r['deleted']
        low={v for e in m for v in E[e]}
        V=sorted(set(range(80))-low)
        G=[{a+b-i for j,(a,b) in enumerate(E) if i in (a,b) and j not in m} for i in range(80)]
        contact={v for v in low if G[v]&low}
        halo={v for v in V if G[v]&contact}
        sign=lambda i:1 if i<40 else -1
        bias=sum(sign(i) for i in halo)
        field={i:(74*sign(i),bias-74*sign(i)*int(i in halo)) for i in V}
        assert sum(a for a,b in field.values())==sum(b for a,b in field.values())==0
        assert all((x+y*F(3,4))*sign(i)>0 for i,(x,y) in field.items())
        q=quadratic(r,V,field)
        half=val(q,F(1,2))
        assert half<0
        # Opposite signs at every regular incidence. Check the undamped
        # lower and upper forms separately, including the failures.
        flatlo=sum(lo if i==j else -2*hi for i,j,lo,hi in r['intervals'])
        flathi=sum(hi if i==j else -2*lo for i,j,lo,hi in r['intervals'])
        assert flathi*74**2==q[0] and flatlo*flathi>0
        S={(i,j):(lo,hi) for i,j,lo,hi in r['intervals']}
        edge={k:i for i,k in enumerate(E)}
        negative=[]
        for i,j in combinations(V,2):
            f,g=S.get((i,j),(0,0))
            lo=S[i,i][0]+S[j,j][0]-2*g
            hi=S[i,i][1]+S[j,j][1]-2*f
            assert lo*hi>0
            if hi<0:negative.append(edge[i,j])
        old=next(z for z in law['results'] if z['deleted']==m)
        assert sorted(negative)==old['negative']
        hist[bool(negative),flatlo>0]+=r['orbit_size']
        a={i:2*x+y for i,(x,y) in field.items()}
        g=math.gcd(*a.values())
        assert g>0 and half*4%g**2==0
        rows.append(dict(deleted=m,orbit_size=r['orbit_size'],contacts=sorted(contact),attenuated=sorted(halo),
                  flat_bounds=[flatlo,flathi],negative_dipoles=negative,quadratic_upper=q,
                  neutral_vector=[a.get(i,0)//g for i in range(80)],upper=int(4*half/g**2)))
    good=[j for j in range(76) if all(val(r['quadratic_upper'],F(j,100))<0 for r in rows)]
    l,h=F(min(good),100),F(max(good),100)
    assert all(maximum(r['quadratic_upper'],l,h)<0 for r in rows)
    return dict(denominator=data['denominator'],all_neutral_dipoles=math.comb(74,2)*law['matchings'],
                universal_interval=[str(l),str(h)],counts=[dict(negative_dipole=i,flat_positive=j,matchings=n) for (i,j),n in sorted(hist.items())],
                rows=rows,scope='Neutral charges only on regular sites. Quadratic upper polynomial uses charges scaled by 74 and power order 0,1,2. The reported interval is sufficient, with no maximality claim. Vectors at half attenuation are reduced to primitive integers.')
if __name__=='__main__':
    d=main()
    print(d['counts'],d['universal_interval'])
    (P/'toe_20261215_collective_results.json').write_text(json.dumps(d,indent=2)+'\n')
