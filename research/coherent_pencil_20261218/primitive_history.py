"""Scan all oriented, relabeling-invariant four-site masks on a cyclic ternary word."""

from collections import Counter
import numpy as np,json

def scan(n):
    tag=3**np.arange(n)
    # exploit global color permutations by normalizing at the fired pair later
    V=np.arange(3**n)
    W=(V[:,None]//tag%3).astype(np.int16)
    l=np.roll(W,1,1)
    r=np.roll(W,-1,1)
    t=np.roll(W,-2,1)
    k=(r-W)%3
    kind=(3*((l-W)*k%3)+(t-W)*k%3)
    bit=np.where(k>0,1<<kind,0)
    # state changes on those bonds
    change=(((2*W-r)%3-W)*tag+(W-r)*np.roll(tag,-1))
    union=np.bitwise_or.reduce(bit,axis=1)
    unique=union.copy()
    seen=np.zeros_like(union)
    for col in bit.T:
        unique&=~(seen&col)
        seen|=col
    moves={1<<i:change[(bit==(1<<i)) & ((unique[:,None]&(1<<i))!=0)] for i in range(9)}
    dest=np.zeros((len(V),9),int)
    for i in range(9):
        select=(unique&(1<<i))!=0
        dest[select,i]=moves[1<<i]+V[select]
    log=np.zeros(512,int)
    log[2**np.arange(9)]=np.arange(9)
    out=Counter()
    witnesses={}
    for mask in range(1,512):
        p=union&mask
        choices=V[(p!=0)&((p&(p-1))==0)&((unique&p)>0)]
        target=np.full(len(V),-1,int)
        target[choices]=dest[choices,log[p[choices]]]
        counts=Counter()
        # peel states with no incoming edge
        inv=sum(1<<(3*((j//3+1)%3)+(j%3+1)%3) for j in range(9) if (mask>>j)&1)
        q=union&inv
        active=choices[(q[choices]!=0)&((q[choices]&(q[choices]-1))==0)&((unique[choices]&q[choices])>0)]
        while len(active):
            ok=np.zeros(len(V),bool)
            ok[target[active]]=True;ok[-1]=False
            smaller=active[ok[active]]
            if len(smaller)==len(active):break
            active=smaller
        # only cycles remain
        for v in active:
            if target[v]<0:continue
            length=0
            x=v; sites=[]; signs=[]
            while target[x]>=0:
                i=int((bit[x]&mask).argmax())
                sites.append(i)
                signs.append(int(k[x,i]))
                y=target[x];target[x]=-1;x=y;length+=1
            assert x==v
            inc=[(b-a)%n for a,b in zip(sites,sites[1:]+sites[:1])]
            distances={min(j,n-j) for j in inc}
            if len(set(signs))!=1 or set(sites)!=set(range(n)):continue
            if any(t>2 for t in inc):continue
            if any(sites==sites[:p]*(length//p) for p in range(1,length) if length%p==0):continue
            if len(distances)<2:continue
            key=str((mask,length,tuple(sorted(distances))))
            out[key]+=1
            witnesses.setdefault(key,sites)
    return dict(n=n,primitive=dict(out),examples=witnesses)
if __name__=='__main__':print(json.dumps([scan(n) for n in [10,11,12]]))
