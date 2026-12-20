"""E8 roots split into D5 and D3. Test family flux and the adjoint channel."""
from collections import Counter
from itertools import product,combinations
import json
def run():
    roots=[]
    for i,j in combinations(range(8),2):
        for a,b in product([-2,2],repeat=2):
            r=[0]*8;r[i]=a;r[j]=b;roots.append(r)
    roots.extend(s for s in product([-1,1],repeat=8) if sum(x<0 for x in s)%2==0)
    assert len(roots)==len(set(map(tuple,roots)))==240
    hist={k:Counter() for k in ('45','15','10','16','16bar')}
    hist['45'][0]+=5;hist['15'][0]+=3
    for r in roots:
        count=sum(x!=0 for x in r[:5])
        key=('16' if sum(x<0 for x in r[:5])%2==0 else '16bar') if count==5 else ['15','10','45'][count]
        hist[key][3*(r[5]+r[6])//2]+=1
        if key=='45':assert not any(r[5:])
    assert hist['45']=={0:45} and hist['16']=={3:16,-3:16,0:32}
    assert sum(map(lambda c:sum(c.values()),hist.values()))==248
    import numpy as np
    w=np.array(list(product(range(-3,4),repeat=3)))
    hits=[]
    for a in product(range(1,5),repeat=3):
        r=w[w@a==0]
        for u in r[(r[:,0]==3)&(r.prod(1)==3)]:
            v=-r-u
            good=(abs(v).max(1)<=3)&(v.prod(1)==0)&(r.prod(1)==0)
            for b,c in zip(r[good],v[good]):
                if tuple(b)>=tuple(c):continue
                F=np.array([u,b,c,[0,0,0]])
                assert not F.sum(0).any() and not (F@a).any()
                hits.append(dict(slope=a,flux=F.tolist(),index=int(F.prod(1).sum()),gram=(F.T@F).tolist()))
    assert hits and all(h['index']==3 for h in hits)
    # Restrict to the three bulk species of the minimal trilinear.
    return dict(states=hist,three_tori=hits,net_16_index=sum(k*v for k,v in hist['16'].items())//16,
        adjoint_flux_modes=0,ten_D_dimension_deficit={n:496-n for n in (5,225,248,496)})
if __name__=='__main__':print(json.dumps(run(),indent=2))