"""Independent presentation audit of the 2B centralizer lift via three commuting involutions."""
from mmgroup import MM,XLeech2,AutPL
from pathlib import Path
import numpy as np,json,itertools
from collections import Counter
read=lambda n:json.loads(Path(__file__).with_name('toe_20261218_'+n+'.json').read_text())
r=next(t for t in read('monster') if t['split'])
A=[MM(AutPL(r['section'][str(i)],i)) for i in r['generators']]
Q=lambda a:MM(XLeech2(int(a)))
val=lambda x:int(XLeech2(x).ord)
central=1<<24
mask=central-1
unit=[1<<i for i in range(24)]
def subspace(rows):
    piv={}
    for a in rows:
        while a:
            k=a.bit_length()-1
            if k not in piv:
                piv[k]=a;break
            a^=piv[k]
    return piv
def kernel(rows,n):
    p=subspace(rows);out=[]
    for i in range(n):
        if i in p:continue
        v=1<<i
        for j,x in sorted(p.items()):v|=((v&x).bit_count()%2)<<j
        out.append(v)
    return out
def transpose(cols,n):
    return [sum(((v>>i)&1)<<j for j,v in enumerate(cols)) for i in range(n)]
def action(a):return [v^(val(a*Q(v)*a**-1)&mask) for v in unit]
assert len(A)==3 and all((a*b)**2==MM() for a in A for b in A) and all(a**2==MM() for a in A)
ops=[action(a) for a in A]
M=[transpose(c,24) for c in ops]
rows=[v<<(24*i) for i in range(3) for v in M[i]]
for i,j in itertools.combinations(range(3),2):
    rows.extend((u<<(24*i))^(v<<(24*j)) for u,v in zip(M[j],M[i]))
cob=[sum(c[j]<<(24*i) for i,c in enumerate(ops)) for j in range(24)]
z=kernel(rows,72)
p=subspace(cob)
base=[]
for x in z:
    while x and x.bit_length()-1 in p:x^=p[x.bit_length()-1]
    if x:p[x.bit_length()-1]=x;base.append(x)
fixed=kernel(M[0]+M[1]+M[2],24)
print('Z1,B1,H1,fixed',len(z),len(subspace(cob)),len(base),len(fixed))
assert (len(z),len(base),len(fixed))==(31,16,9)
def lift(x):return [Q((x>>(24*i))&mask)*a for i,a in enumerate(A)]
def prod(a,i):
    g=MM()
    for j in range(3):
        if (i>>j)&1:g=g*a[j]
    return g
def allzero(x):
    a=lift(x)
    assert all(g**2==MM() for g in a)
    assert all((g*h)**2==MM() for g,h in itertools.combinations(a,2))
    return a
from mmgroup.axes import Axis
import igraph as ig
a=[MM(w) for w in read('fusion')['witness']['51']['generators']]
H=[prod(a,i) for i in range(1,8)]
core=[g for g in H if g.chi_G_x0()[0]==4371]
def span(b):
    z=[0]
    for x in b:z+=[y^x for y in z]
    return z
els=span(fixed+[central])
assert len(els)==1024
assert all(Q(x)**2==MM() for x in els)
assert len(set(els))==1024
# Use actual products for the basis of the elementary abelian subgroup.
generators=[Q(v) for v in fixed+[central]]+a
assert all(u**2==MM() and u*v==v*u for u in generators for v in generators)
classes=[MM()]
for g in generators:classes.extend([u*g for u in classes])
char=np.array([int(u.chi_G_x0()[0]) for u in classes])
print('characters',Counter(char),flush=True)
assert char[0]==196883 and set(char[1:])=={275,4371}
counts=Counter()
for i in range(8):counts[i]=int((char[i*1024:(i+1)*1024]==4371).sum())
print('cosets',counts,flush=True)
v=char.copy()
for i in range(13):
    r=v.reshape(-1,2,1<<i)
    x,y=r[:,0].copy(),r[:,1].copy()
    r[:,0]=x+y;r[:,1]=x-y
assert (v%8192==0).all()
print('walsh',Counter(v//8192),flush=True)
S=np.where(char==4371)[0]
core=[i*1024 for i in [1,2,5,6]]
ok=S[np.all(char[S[:,None]^core]==275,axis=1)]
print('extend',len(ok),np.unique((char[ok[:,None]^ok]==275).sum(1),return_counts=True),flush=True)
out=dict(generators=[str(g) for g in generators],axes=S.tolist(),cosets=counts,walsh={int(x):int(y) for x,y in Counter(v//8192).items()},candidates=ok.tolist())
Path(__file__).with_suffix('.json').write_text(json.dumps(out)+'\n')
