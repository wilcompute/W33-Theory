"""Exact joint quantum/classical minimum memory census for 2-slot stabilizer combs."""
from collections import Counter
from itertools import product
from pathlib import Path
import json
from cut_memory import J
import numpy as np

def nform(q,k,x):
    if not k:return int(x==0)
    return (q**(2*k)-1)*q**(2*k-1)+(q**(2*k) if x==0 else 0)

def weights(q,k,r):
    d=q**(2*k); C=Counter()
    if r==0:return {(0,0):1}
    if r==1:return {(0,0):(q+1)*q*q,(0,1):(q+1)*(d-1)*q*q} if k else {(0,0):(q+1)*q*q}
    a=(d-1)*(q*q-1)//(q-1)
    z=nform(q,k,0)-1-a
    assert z>=0
    C[0,0]=nform(q,1,q-1)
    C[0,1]=a*nform(q,1,q-1)
    C[0,2]=z*nform(q,1,q-1)
    C[1,0]=sum(nform(q,k,x)*nform(q,1,(-1-x)%q) for x in range(1,q))
    return {a:n for a,n in C.items()if n}

def explicit(q,k):
    # enumerate A images of two output basis vectors, group by rank and symplectic pair.
    d=2*k; V=np.array(list(product(range(q),repeat=d)),int).reshape(q**d,d)
    A=Counter()
    for a in V:
        for b in V:
            if not np.any(a) and not np.any(b):r=0
            elif not np.any(a) or not np.any(b) or any(np.array_equal((j*a)%q,b)for j in range(q)):r=1
            else:r=2
            lam=int(a@J(d)@b%q)
            A[lam,r]+=1
    B=Counter()
    for a in product(range(q),repeat=2):
        for b in product(range(q),repeat=2):
            B[(a[0]*b[1]-a[1]*b[0])%q]+=1
    result=Counter()
    for (lam,r),z in A.items():
        e=int(lam!=0)
        result[e,r-2*e]+=z*B[(-1-lam)%q]
    return {a:n for a,n in result.items()if n}

def main():
    cases=[]
    for q in [2,3,5,7,11,13,17,19,23,29,31]:
        # prefix rank deficit k=2,1,0 (r1=2-k)
        g={2:1,1:(q+1)*q*q,0:q*(q*q-1)}
        total=Counter(); chars=Counter()
        for k in g:
            for r in range(3):
                c=weights(q,k,r)
                assert sum(c.values())==[1,(q+1)*q**(2*k+2),(q**(2*k+2)-1)*q**(2*k+1)][r]
                if q in (2,3,5) and (r==2 and (q<=3 or k<2)):assert c==explicit(q,k)
                for ec,x in c.items():
                    total[ec]+=x*g[k];chars[ec]+=x*g[k]*q**(2-k+r)
        def clean(t):return {f'D={q**e},C={q**c}':v for (e,c),v in sorted(t.items())}
        cases.append(dict(q=q,geometry=clean(total),character_labelled=clean(chars),total_geometries=sum(total.values()),total_characters=sum(chars.values())))
    Path(__file__).with_suffix('.json').write_text(json.dumps(dict(cases=cases),indent=2)+'\n')
    print(cases[1])
if __name__=='__main__':main()
