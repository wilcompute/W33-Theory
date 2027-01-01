from pathlib import Path
import sys
p=Path(__file__).resolve().parent
sys.path[:0]=[str(p.parent/name) for name in ['record_sector_20270101','exchange_hierarchy_20270101']]
from sectors import step,dims,n,np,group,t,reps,key,json,it,C,X
from vacuum import coins,gaps
from nodes import R
from bands import T
from functools import cache
from collections import Counter
def polynomial(m,H):
    # Pack signed spatial powers plus coefficient exponents into an integer
    B=32
    opts={}
    for i,j in it.combinations(range(4*m),2):
        u,v=i//m,j//m
        opts[i,j]=[]
        if u==v:continue
        l=next(k for k in range(3) if X[u,k]==X[v,k])
        h=int(C([1,1,1]).imag[u,v])
        a=int(H[u,v][i%m,j%m])
        if a:opts[i,j].append((B**(3+l)-int(X[u,l])*B**l,h*a))
        if i%m==j%m:opts[i,j].append((B**(6+l),-h))
    @cache
    def rec(mask):
        if not mask:return {0:1}
        i=(mask&-mask).bit_length()-1
        a=mask^(1<<i)
        out=Counter()
        for j in range(i+1,4*m):
            if a>>j&1:
                for offset,h in opts[i,j]:
                    sign=h*(-1)**((a%(1<<j)).bit_count())
                    for k,v in rec(a^(1<<j)).items():out[k+offset]+=sign*v
        return {k:v for k,v in out.items() if v}
    raw=rec((1<<(4*m))-1)
    def unpack(k):
        k+=15*(1+B+B*B)
        return tuple(k//B**j%B-(15 if j<3 else 0) for j in range(9))
    result={unpack(k):v for k,v in raw.items()}
    rec.cache_clear()
    return result
