"""Exact reduced 4×4 twisted matching recurrence, stdlib only."""
from collections import defaultdict
from fractions import Fraction as Q
from math import gcd
L=4
N=L*L//2
full=(1<<(L*L))-1
edges=[]
for x in range(L):
    for y in range(L):
        for j in range(2):
            w=((x+(j==0))%L)*L+(y+(j==1))%L
            d=1 if (x+y)%2==0 else -1
            edges.append(((1<<(x*L+y)) | (1<<w), d*(j==0), d*(j==1)))
def cut(mask):
    return sum((e&mask).bit_count()==1 for e,_,_ in edges)
all_denoms=1
for d in range(1,2*L*L+1):
    all_denoms=all_denoms*d//gcd(all_denoms,d)
cur={0:{(0,0):1}}
for j in range(N):
    nxt=defaultdict(lambda:defaultdict(int))
    for S,dct in cur.items():
        for e,dx,dy in edges:
            if S&e: continue
            R=S|e
            fac=all_denoms//(1 if R==full else cut(R))
            for (x,y),val in dct.items():
                nxt[R][x+dx,y+dy]+=fac*val
    cur=nxt
assert all(x%L==y%L==0 for x,y in cur[full])
out={(x//L,y//L):Q(w,all_denoms**N) for (x,y),w in cur[full].items()}
groups={0:Q(2335740161,3000564000),1:Q(337644121,1875352500),
        2:Q(36103,3704400),4:Q(37651361,6667920000)}
assert len(out)==13
assert all(w==groups[x*x+y*y] for (x,y),w in out.items())
half=sum(w*(-1 if (x+y)%2 else 1) for (x,y),w in out.items())
c0,c1,cd,c2=[groups[i] for i in [0,1,2,4]]
assert 2*c1-4*cd-8*c2>0
assert half==Q(898909891,7501410000)>0
assert sum(out.values())==Q(48162641,30870000)
for k,w in sorted(out.items()):
    print(k, w)
print("uniform and minimum:",sum(out.values()),half)
