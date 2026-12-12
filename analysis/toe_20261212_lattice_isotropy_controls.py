"""Exact direct shell moment controls in nonexceptional lattices."""
from itertools import product
from collections import defaultdict
from math import prod,isqrt
from toe_20261212_e8_harmonic_optimality import rank
import json

def parts(s,d,hi=None):
    if d==0:
        if s==0:yield ()
        return
    for x in range(min(s,hi if hi is not None else s),-1,-1):
        for r in parts(s-x,d-1,x):yield (x,)+r

def df(k):return prod(range(1,2*k,2))

def main():
    cases=[('square',2,lambda v:True,[1,2,4,5,8],[960,448,84,32,1]),
           ('cubic',3,lambda v:True,[1,2,3,4,5,6,8],[448,240,96,50,16,8,1]),
           ('FCC',3,lambda v:sum(v)%2==0,[2,4,6,8,10,12],[6848,2200,640,160,32,3]),
           ('BCC',3,lambda v:len({x%2 for x in v})==1,[3,4,8,11,12,16],[464,320,64,16,10,1]),
           ('D4',4,lambda v:sum(v)%2==0,[2,4,6,8],[224,48,8,1])]
    out={}
    for name,d,fn,ks,w in cases:
        S=defaultdict(list);R=ks[-1]
        for v in product(range(-isqrt(R),isqrt(R)+1),repeat=d):
            n=sum(x*x for x in v)
            if 0<n<=R and fn(v):S[n].append(v)
        assert sorted(S)==ks and min(w)>0
        rows=[]
        for s in range(2,5):
            for a in parts(s,d):
                if a[0]==s:continue
                rows.append([df(s)*sum(prod(x**(2*p) for x,p in zip(v,a)) for v in S[n])-prod(df(p) for p in a)*sum(v[0]**(2*s) for v in S[n]) for n in ks])
        r=rank([row[:-1] for row in rows]);assert r==len(ks)-1
        assert all(sum(x*y for x,y in zip(row,w))==0 for row in rows)
        out[name]={'dimension':d,'squared_radii':ks,'weights':w,'neighbor_count':sum(map(len,S.values())),'minimum_max_shell':len(ks),'rank':r}
    print(json.dumps(out,indent=2));return out
if __name__=='__main__':main()
