"""Small exception and exact reconstruction of all missing binary differences."""
from pathlib import Path
from itertools import product
import numpy as np
import json

def run():
    points=np.array([[x>>j&1 for j in range(4)] for x in range(16)
                     if ((x&5)&(x>>1)).bit_count()%2])
    good=[]
    for b in product(range(2),repeat=6):
        B=np.zeros((4,4),int)
        B[np.triu_indices(4,1)]=b
        B=B+B.T
        if not round(np.linalg.det(B))%2:continue
        H=1-2*((points@B@points.T)%2)
        if np.array_equal(H@H,4*np.eye(6)+2*H):
            good.append(B.tolist())
    assert len(good)==12
    assert len({tuple(x^y) for x in points for y in points})==16
    def q(x):return ((x&21)&(x>>1)).bit_count()%2
    def B(x,y):return q(x^y)^q(x)^q(y)
    V=[x for x in range(64) if q(x)]
    checks=0
    for a in V:
        W=[x^a for x in V]
        f=lambda x:int(x in W)
        for d in range(1,64):
            h=sum((-1)**B(x,d) for x in W)
            assert abs(h)==4
            overlap=[x for x in W if x^d in W]
            assert len(overlap)==12 and overlap==[x for x in W if h==-4*(-1)**B(x,d)]
        for d,y in product(range(64),repeat=2):
            assert f(y^d)==1^f(y)^f(d)^B(y,d)
            checks+=1
    return dict(six_pairings=len(good),example=good[0],polarization_checks=checks)
if __name__=='__main__':
    data=run()
    print(data)
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
