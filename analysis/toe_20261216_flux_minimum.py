from itertools import product,combinations_with_replacement
from collections import Counter
import numpy as np
import json
from pathlib import Path

def run():
    mats={}
    for a,b,c,d,e,f in product(range(-3,4),repeat=6):
        if a+b+c or a*a+b*b+c*c+2*(d*d+e*e+f*f)>10 or a*b*c+2*d*e*f-a*f*f-b*e*e-c*d*d==0:continue
        mats[(a,b,c,d,e,f)]=np.array([[a,d,e],[d,b,f],[e,f,c]])
    sols=[]
    for x,y in combinations_with_replacement(sorted(mats),2):
        z=tuple(-i-j for i,j in zip(x,y))
        if z in mats and z>=y and sum((mats[t]**2).sum() for t in [x,y,z])<=18:sols.append([mats[i] for i in [x,y,z]])
    import math
    def det(M):
        a,b,c=M
        return int(a@np.cross(b,c))
    def index(t):
        return math.gcd(*(int(x*y1-y*x1) for (x,y),(x1,y1) in combinations_with_replacement(list(zip(t[0].flat,t[1].flat)),2)))
    census=Counter()
    chosen=[]
    for t in sols:
        h=sum(a@a for a in t)
        if not np.array_equal(h,h[0,0]*np.eye(3)):continue
        ds=tuple(map(det,t))
        assert np.trace(h)==18 and len(set(ds))==1
        census[ds[0],index(t)]+=1
        if index(t)!=1:continue
        A,B,C=t
        assert all((a@a@a-3*a==ds[0]*np.eye(3)).all() for a in t)
        assert np.array_equal(A@B,B@A)
        assert all(abs(det(u-v))==9 for u,v in [(A,B),(B,C),(C,A)])
        for u in t:
            assert any(np.array_equal(-ds[0]*(u@u-2*np.eye(3)),v) for v in t)
        if ds[0]<0:chosen.append(t)
    assert census=={(-1,1):8,(1,1):8,(-2,3):1,(2,3):1}
    # Off-diagonal family determinants and diagonal singlet test
    A,B,C=chosen[0]
    assert np.array_equal(A@B@C,-np.eye(3))
    assert sum(det(t) for t in chosen[0])==-3
    return dict(matrices=len(mats),triples=len(sols),isotropic={str(k):v for k,v in census.items()},
        sample=[a.tolist() for a in chosen[0]],index=-3,c3=-6,c2_degree=9,root_flux=9)
if __name__=='__main__':
    data=run()
    print(data)
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
