"""Independent color-basis enumeration of all eight-site windows, including ablations."""
from itertools import product
from collections import Counter
import json
from guard_certificate import certify

def tags(x,back):
    out=[]
    for l,a,b,r in zip(x,x[1:],x[2:],x[3:]):
        if back:a,b=b,(2*b-a)%3
        s=(b-a)%3
        out.append((1<<(3*((l-a)*s%3)+(r-a)*s%3)) if s else 0)
    return out

def audit():
    counts=Counter()
    for z in product(range(3),repeat=6):
        x=list(z[:3]) + [0,1] + list(z[3:])
        u=x.copy()
        u[3:5]=[2,0]
        v=x.copy()
        v[3:5]=[1,2]
        A,B,C=map(lambda a:tags(a,False),(x,u,v))
        D,E,F=map(lambda a:tags(a,True),(x,u,v))
        for m in range(1,512):
            if not (m&A[2] and m&B[2]):continue
            L=[[i for i,b in enumerate(row) if b&m] for row in [A,B,C,D,E,F]]
            if L[0]!=[2] or L[1]!=[2] or L[4]!=[2] or L[5]!=[2]:continue
            if len(L[2])!=1 or len(L[3])!=1:continue
            i,j=L[3][0],L[2][0]
            if i==2 or j==2:continue
            directed=i<2<j
            signed=(x[i+2]-x[i+1])%3==(v[j+2]-v[j+1])%3==1
            for a,b in product(range(2),repeat=2):
                if (not a or directed) and (not b or signed):counts[a,b,m]+=1
    assert {m:c for (a,b,m),c in counts.items() if a and b}=={m:len(x) for m,x in certify().items()}
    return {str((a,b)):{m:c for (i,j,m),c in sorted(counts.items()) if i==a and j==b}
            for a,b in product(range(2),repeat=2)}
if __name__=='__main__':print(json.dumps(audit()))
