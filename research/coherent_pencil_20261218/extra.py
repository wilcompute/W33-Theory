from mmgroup import XLeech2,MM,AutPL
import json
from collections import Counter
t=json.load(open('twists.json'))['39_support']['(1, 1)']
gs=[MM(AutPL(c,g)) for g,c in t['generators']]
piv={};basis=[]
for j in range(24):
    x=1<<j
    d=sum((((XLeech2(x)*g).value^x)&0xffffff)<<(24*i) for i,g in enumerate(gs))
    while d:
        k=d.bit_length()
        if k not in piv:piv[k]=d,x;break
        a,b=piv[k];d^=a;x^=b
    if not d:basis.append(x)
out=[]
for i in range(1<<len(basis)):
    x=0
    for j,b in enumerate(basis):
        if i>>j&1:x^=b
    a=XLeech2(x)
    assert all(((a*g).value&0xffffff)==x for g in gs)
    if all((a*g).value==x for g in gs):
        h=MM(a)
        assert all(h*g==g*h for g in gs)
        out.append(x)
print(basis,out,flush=True)
json.dump(dict(fixed_mod_center=basis,centralizing_mod_sign=out),open("extra.json","w"),indent=2)
