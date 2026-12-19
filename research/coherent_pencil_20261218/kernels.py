"""Find the smallest cocode kernel permitting a lift, by invariant subspace enumeration."""
from mmgroup import AutPL,MM
import json
from pathlib import Path
from collections import Counter

def red(x,B):
    for b in B:
        x=min(x,x^b)
    return x

def basis(rows):
    B=[]
    for x in rows:
        x=red(x,B)
        if x:
            B=sorted([min(y,y^x) for y in B]+[x],reverse=True)
    return tuple(B)
def lin(A,x):
    y=0
    while x:
        b=x&-x
        y^=A[b.bit_length()-1]
        x-=b
    return y

def search(gs):
    group={0:AutPL(0,0)}
    words={0:[0]*12}
    queue=[0];eq=[];actions=[]
    for h in queue:
        s=group[h];inv=s**-1
        A=[(s*AutPL(1<<j,0)*inv).cocode for j in range(12)]
        if h in gs:actions.append(A)
        R=[sum((x>>i&1)<<j for j,x in enumerate(A)) for i in range(12)]
        for j,g in enumerate(gs):
            w=s*AutPL(0,g);k=w.perm_num
            c=(w*AutPL(0,k)**-1).cocode
            f=[v^(R[i]<<(1+12*j))^(c>>i&1) for i,v in enumerate(words[h])]
            if k not in words:
                words[k]=f;queue.append(k);group[k]=AutPL(0,k)
            else:eq.append([a^b for a,b in zip(f,words[k])])
    def solve(B):
        piv={}
        for row in eq:
            row=row.copy()
            for b in B:
                v=row[b.bit_length()-1]
                for j in range(12):
                    if b>>j&1:row[j]^=v
            for x in row:
                while x:
                    i=x.bit_length()-1
                    if not i:return None
                    if i not in piv:piv[i]=x;break
                    x^=piv[i]
        sol=1
        for i,x in sorted(piv.items()):sol|=((x&sol).bit_count()%2)<<i
        return sol
    spaces={():True}
    def close(B,v):
        q=[v]
        for y in q:
            if red(y,B):
                B=basis(B+(y,))
                q.extend(lin(A,y) for A in actions)
        return B
    cyclic={close((),v) for v in range(1,4096)}
    hist=[]
    for dim in range(13):
        layer=sorted(B for B in spaces if len(B)==dim)
        hist.append(len(layer))
        for B in layer:
            sol=solve(B)
            if sol is not None:
                L={i:AutPL(sum(((sol&x).bit_count()%2)<<j for j,x in enumerate(words[i])),0)*group[i] for i in queue}
                for i in queue:
                    for g in gs:
                        w=L[i]*L[g];k=w.perm_num
                        x=(w*L[k]**-1).cocode
                        assert not red(x,B)
                        assert MM(L[i])*MM(L[g])==MM(AutPL(x,0))*MM(L[k])
                return dict(order=len(group),spaces=hist,kernel=list(B),lift_order=len(group)*2**dim,
                            generators=[[g,L[g].cocode] for g in gs],central=all(lin(a,x)==x for a in actions for x in B))
        for B in layer:
            for C in cyclic:spaces[basis(B+C)]=True

out={}
for row in json.load(open('sections.json'))['tests']:
    if row['index'] in ['15_support','39_support'] or 'half' in row['index']:
        out[row['index']]=search(row['generators'])
        print(row['index'],out[row['index']],flush=True)
Path('kernels.json').write_text(json.dumps(out,indent=2))
