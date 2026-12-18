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
for x in [0]+base+[x^y for x,y in itertools.combinations(base,2)]:allzero(x)
for x in [0]+base:
    for a in lift(x):
        for v in fixed:assert Q(v)*a==a*Q(v)
print('verified central relations')
def span(base):
    a=[0]
    for x in base:a+= [v^x for v in a]
    return a
states=span(base)
counts=Counter()
# Central bits are a free linear character on F2^3. Reduce each nonzero element
# by Q-conjugation. Central coordinate is quadratic in the 16 parameters.
sigs=np.zeros((65536,8),dtype=int)
for i in range(1,8):
    g=prod(A,i)
    pivot={}
    for v,y in zip(unit,action(g)):
        while y:
            k=y.bit_length()-1
            if k not in pivot:
                pivot[k]=y,v;break
            a,b=pivot[k];y^=a;v^=b
    def reduced(x):
        h=prod(lift(x),i)
        y=val(h*g**-1)&mask;v=0
        for k,(a,b) in sorted(pivot.items(),reverse=True):
            if (y>>k)&1:y^=a;v^=b
        q=Q(v)
        w=val(q*h*q**-1*g**-1)
        assert w&mask==y
        return w
    t=np.arange(65536)
    res=np.zeros(len(t),dtype=np.int64)
    linear=[reduced(x) for x in base]
    for j,x in enumerate(base):
        res[t&(1<<j)!=0]^=linear[j]
        for k in range(j):
            f=reduced(x^base[k])^linear[j]^linear[k]
            assert f in (0,central)
            if f:res[(t&(1<<j)!=0)&(t&(1<<k)!=0)]^=f
    for k in (15,2047,53632,65535):assert reduced(states[k])==res[k]
    table={}
    for w in np.unique(res&mask):
        for bit in (0,1):
            h=Q(int(w)+bit*central)*g
            assert h.order()==2
            table[int(w)+bit*central]=int(h.chi_G_x0()[0])
    assert set(table.values())<={275,4371}
    for b in range(8):
        bit=((b&i).bit_count()%2)*central
        sigs[:,b]|=np.array([int(table[int(w)^bit]==4371) for w in res])<<(i-1)
    print(i,len(table),Counter(table.values()))
hist=Counter(map(int,sigs.ravel()))
out=dict(Z1=len(z),B1=len(subspace(cob)),fixed=len(fixed),classes=int(sigs.size),patterns=hist,counts_2A=dict(Counter(int(x).bit_count() for x in sigs.ravel())))
print(out['counts_2A'],len(hist))
# Validate representatives for every profile and all seventeen four-2A lifts directly.
witness={}
rare=[]
for pattern,n in hist.items():
    for u,b in np.argwhere(sigs==pattern)[:(n if pattern.bit_count()==4 else 1)]:
        a=lift(states[int(u)])
        a=[Q(central*((int(b)>>j)&1))*g for j,g in enumerate(a)]
        assert all(g.order()==2 and all(g*h==h*g for h in a) for g in a)
        chars=[int(prod(a,i).chi_G_x0()[0]) for i in range(1,8)]
        assert sum(int(t==4371)<<j for j,t in enumerate(chars))==pattern
        dims=[(196883+sum((-1)**((j&i).bit_count()%2)*t for i,t in enumerate(chars,1)))//8 for j in range(8)]
        assert sum(dims)==196883
        rec=dict(pattern=pattern,parameters=[int(u),int(b)],generators=[str(g) for g in a],dimensions=dims)
        witness[pattern]=rec
        if pattern.bit_count()==4:rare.append(rec)
assert set(hist)=={m for m in range(128) if m&~55==0 and m!=55}
assert hist[51]==1 and len(rare)==17
# Fano complement invariant under GL(3,2).
caps=[p for p in hist if p.bit_count()==4 and all((p>>((x^y)-1))&1==0 for x,y in itertools.combinations([i for i in range(1,8) if (p>>(i-1))&1],2))]
assert caps==[51]
print(witness[51],flush=True)
out.update(witness=witness,rare=rare)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=1)+'\n')
