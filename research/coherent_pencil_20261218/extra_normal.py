from mmgroup import MM,AutPL,XLeech2
from collections import Counter
import json
t=json.load(open('twists.json'))['39_support']['(1, 1)']
gs=[MM(AutPL(c,g)) for g,c in t['generators']]
K=json.load(open('residual.json'))['K']
print('key',[MM(AutPL(i,0))==MM(XLeech2(i)) for i in K])
B=[]
for i in sorted(K,reverse=True):
    for b in B:i=min(i,i^b)
    if i:B.append(i)
def red(i):
    for b in B:i=min(i,i^b)
    return i
piv={};kernel=[]
for j in range(24):
    x=1<<j
    d=sum(red(((XLeech2(x)*g).value^x)&0xffffff)<<(24*i) for i,g in enumerate(gs))
    while d:
        k=d.bit_length()
        if k not in piv:piv[k]=d,x;break
        a,b=piv[k];d^=a;x^=b
    if not d:kernel.append(x)
V={0}
for x in kernel:V|={u^x for u in V}
print('linear',len(V),flush=True)
allowed=[]
for x in V:
    a=MM(XLeech2(x))
    if all(any(a**-1*g*a==MM(AutPL(k,0))*g for k in K) for g in gs):allowed.append(x)
print('norm',len(allowed),sorted(allowed)[:30])
json.dump(dict(linear=len(V),allowed=sorted(allowed)),open('extra_normal.json','w'),indent=2)
