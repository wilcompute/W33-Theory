from orbit_activation import table
from paired_activation import add
from port_basis import main as printbasis
from io import StringIO
from contextlib import redirect_stdout
from collections import Counter
buf=StringIO()
with redirect_stdout(buf): printbasis()
a,*words=buf.getvalue().splitlines()
ids=list(map(int,a.split()))
V,O,_,_=table(); S=O[0]; orb=set(S)
R=sum(1<<j for j,i in enumerate(ids) if V[3][i] in orb)
L=sum(1<<j for j,i in enumerate(ids) if (V[3][i]&S[0]).bit_count()>=4)
M=sum(1<<j for j,i in enumerate(ids) if (V[3][i]&S[1]).bit_count()>=4)
all_support=[]
for k in (0,15):
    J=[tuple(sum(1<<j for j,w in enumerate(v) if w==t) for t in '12') for v in words[k:k+15]]
    minimum=[172]*11; bysize=Counter(); small={}
    def walk(j,a,b):
        if j==15:
            u=a|b; w=u.bit_count(); p=(u&R).bit_count()
            bysize[p]+=1
            if w<minimum[p]: minimum[p]=w
            if w==64:
                assert u not in small
                small[u]=(a,b)
            return
        x,y=J[j]
        walk(j+1,a,b); walk(j+1,*add(a,b,x,y)); walk(j+1,*add(a,b,y,x))
    walk(1,*J[0])
    assert sum(bysize.values())==3**14 and min(minimum)==64
    assert len(small)==9 and all((u&L).bit_count()==(u&M).bit_count()==32 and not u&L&M for u in small)
    assert Counter((u&R).bit_count() for u in small)=={2:3,3:6}
    print('ZX'[k//15], 'minimum weights by exact propagation-site count',[None if v==172 else v for v in minimum])
    all_support.append(small)
assert all_support[0]==all_support[1]
for u in sorted(all_support[0]):
    print('support',[i for j,i in enumerate(ids) if u>>j&1], 'propagation',[i for j,i in enumerate(ids) if (u&R)>>j&1])
