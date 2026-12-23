from plucker_repair import *
from bit_errors import columns,transpose,echelon,reduce
from collections import Counter
def add(a,b):
    u=a[0]|a[1];v=b[0]|b[1]
    return ((a[0]&~v)|(b[0]&~u)|(a[1]&b[1]),(a[1]&~v)|(b[1]&~u)|(a[0]&b[0]))
G,H,K,row=analyze(3);m=3;N=15*m**3
kc,kr=columns(K,m);kt=transpose(kc,kr);hc,hr=columns(H,m);ht=transpose(hc,hr);p=echelon(kt)
rs=[ht[i*N] for i in range(7)];h=Counter();best=None
for coeff in product(range(3),repeat=7):
    if not any(coeff):continue
    v=(0,0)
    for c,r in zip(coeff,rs):
        if c:v=add(v,r if c==1 else r[::-1])
    if reduce(v,p)!=(0,0):
        w=(v[0]|v[1]).bit_count();h[w]+=1
        if best is None or w<best['weight']:best=dict(weight=w,coefficients=coeff)
# independent missing classes at one cell
extra=len(echelon(list(p.values())+rs))-len(p)
assert sum(h.values())==3**7-3**(7-extra)
print(json.dumps(dict(best=best,local_nontrivial_combinations=sum(h.values()),local_quotient_rank=extra,hist=dict(sorted(h.items()))),indent=2))
