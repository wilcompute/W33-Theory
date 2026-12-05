"""Ternary nullspace checks for full Singer orbit unions."""
from orbit_activation import table,vectors,rank,combinations
from collections import Counter
import json

def add(a,b,c,d):
    return (a&~(c|d))|(c&~(a|b))|(b&d),(b&~(c|d))|(d&~(a|b))|(a&c)

def null(cols,sub):
    piv={};ker=[]
    for j in sub:
        a,b,p,q=cols[j],0,1<<j,0
        while a|b:
            k=(a|b).bit_length()
            u=piv.get(k)
            if u is None:
                piv[k]=(a,b,p,q) if a.bit_length()==k else (b,a,q,p)
                break
            c,d,e,f=u
            if a.bit_length()==k:c,d,e,f=d,c,f,e
            a,b=add(a,b,c,d); p,q=add(p,q,e,f)
        else:ker.append((p,q))
    return ker

def dot(x,y):
    a,b=x;c,d=y
    return ((a&c).bit_count()+(b&d).bit_count()-(a&d).bit_count()-(b&c).bit_count())%3

def pr(X,Z):
    R=[]
    for x in X:
        row=[dot(x,z) for z in Z];p=q=0
        for j,y in enumerate(row):
            if y==1:p|=1<<j
            if y==2:q|=1<<j
        R.append((p,q))
    piv={}
    for a,b in R:
        while a|b:
            k=(a|b).bit_length()
            if k not in piv:
                piv[k]=(a,b) if a.bit_length()==k else (b,a);break
            c,d=piv[k]
            if a.bit_length()==k:c,d=d,c
            a,b=add(a,b,c,d)
    return len(piv)

def main():
    V,O,A,B=table()
    idx={v:i for i,v in enumerate(V[3])}
    os=[sorted(idx[v] for v in o) for o in O]
    mask=[sum(1<<x for x in o) for o in os]
    def columns(rows):
        out=[0]*len(V[3])
        for i,r in enumerate(rows):
            for j in vectors(r):out[j]|=1<<i
        return out
    ca,cb=columns(A),columns(B)
    def report(S):
        sub=sorted(x for i in S for x in os[i])
        Z=null(ca,sub);X=null(cb,sub)
        return Z,X,pr(X,Z)
    live=[];two=Counter();four=Counter(); ex={}
    for S in combinations(range(len(O)),2):
        z,x,p=report(S)
        two[len(z),len(x),p]+=1
    acrossZ=[];acrossX=[]
    for tail in combinations(range(1,len(O)),2):
        S=(0,)+tail
        Z,X,p=report(S)
        if not Z and not X:continue
        def encoded(basis):
            ans=[]
            for u,v in basis:
                assert all(not ((u|v)&m) or u&m==m or v&m==m for m in [mask[i] for i in S])
                ans.append([1 if u&mask[i] else 2 if v&mask[i] else 0 for i in S])
            return ans
        live.append(dict(orbits=S,Z=encoded(Z),X=encoded(X),pairing_rank=p))
        acrossZ+=Z;acrossX+=X
    for tail in combinations(range(1,len(O)),3):
        S=(0,)+tail
        z,x,p=report(S)
        key=len(z),len(x),p
        four[key]+=1
        ex.setdefault(key,S)
    out=dict(all_two=[(k,n) for k,n in sorted(two.items())],first_live=live,first_union_pairing=pr(acrossX,acrossZ),
             all_four_including_propagation=[(k,n,ex[k]) for k,n in sorted(four.items())])
    print(json.dumps(out,indent=2))

if __name__=='__main__':main()
