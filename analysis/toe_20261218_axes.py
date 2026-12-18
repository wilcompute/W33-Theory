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
common=[]
hist=Counter()
for x in els:
    g=Q(x)
    assert all(g*u==u*g for u in a)
    o=g.order()
    t=int(g.chi_G_x0()[0])
    hist[o,t]+=1
    if t==4371 and o==2 and all((u*g).chi_G_x0()[0]==275 for u in core):common.append(x)
print(hist,len(common),flush=True)
E=[]
for i,j in itertools.combinations(range(len(common)),2):
    g=Q(common[i])*Q(common[j])
    if g.order()==2 and g.chi_G_x0()[0]==275:E.append((i,j))
graph=ig.Graph(n=len(common),edges=E)
best=graph.clique_number() if common else 0
print(best,len(E),flush=True)
idx=next(iter(graph.cliques(min=best,max=best)),()) if best else []
more=[common[i] for i in idx]
axes=[Axis('i',g) for g in core+[Q(x) for x in more]]
classes=Counter((u.product_class(v),int(u.scalprod15(v))) for u,v in itertools.combinations(axes,2))
print(classes,flush=True)
out=dict(histogram={str(k):v for k,v in hist.items()},candidates=common,edges=E,max_additional=best,witness=more,axis_pairs={str(k):v for k,v in classes.items()})
Path(__file__).with_suffix('.json').write_text(json.dumps(out)+'\n')
