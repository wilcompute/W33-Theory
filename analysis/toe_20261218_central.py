"""Explicit lifting through Aut(Parker loop), with multiplication certificates in MM."""
from mmgroup import AutPL,MM
from pathlib import Path
from collections import Counter
import json
def rank(rows):
    piv={}
    for x in rows:
        while x:
            i=x.bit_length()-1
            if i not in piv:
                piv[i]=x
                break
            x^=piv[i]
    return piv
def test(row):
    A={i:AutPL(0,i) for i in row['stabilizer']}
    def mul(i,j):return (A[i]*A[j]).perm_num
    gen=[];sub={0}
    for i in A:
        if i in sub:continue
        gen.append(i)
        q=list(sub)
        for a in q:
            for j in gen:
                b=mul(a,j)
                if b not in sub:q.append(b);sub.add(b)
    assert sub==set(A)
    from mmgroup import XLeech2
    def val(x):return int(XLeech2(x).ord)
    def Q(v):return MM(XLeech2(v))
    mask=(1<<24)-1
    assert val(Q(1<<24))==1<<24
    assert all(val(Q(1<<i)*Q(1<<j))&mask==((1<<i)^(1<<j)) for i in range(24) for j in range(24))
    m=24*len(gen)
    words={0:[0]*24};queue=[0];eq=[];inner=[]
    M={h:MM(a) for h,a in A.items()}
    pairs=[]
    for h in queue:
        s=M[h];inv=s**-1
        action=[val(s*Q(1<<k)*inv)&mask for k in range(24)]
        linear=[sum(((a>>i)&1)<<k for k,a in enumerate(action)) for i in range(24)]
        if h in gen:inner.extend(t^(1<<i) for i,t in enumerate(linear))
        for j,g in enumerate(gen):
            k=mul(h,g)
            pairs.append((h,g,k))
            c=val(s*M[g]*(M[k]**-1))&mask
            f=[v^(linear[i]<<(1+24*j))^((c>>i)&1) for i,v in enumerate(words[h])]
            if k not in words:
                words[k]=f;queue.append(k)
            else:eq.extend(x^y for x,y in zip(words[k],f))
    piv=rank(eq)
    out=dict(index=row['index'],order=len(A),quotient_split=0 not in piv)
    if 0 in piv:return out
    gauge={}
    for i,x in enumerate(inner):
        if len(rank(list(gauge.values())+[x]))>len(gauge):gauge[i+1]=x
    piv=rank(eq+[1<<i for i in gauge])
    assert 0 not in piv
    free=[j for j in range(1,m+1) if j not in piv]
    out.update(h1=len(free))
    # Central errors have degree at most two since Q is extraspecial.
    import numpy as np
    def section(t):
        sol=1+sum(((t>>j)&1)<<i for j,i in enumerate(free))
        for i,r in sorted(piv.items()):sol|=((sol&r).bit_count()%2)<<i
        return {i:Q(sum(((sol&r).bit_count()%2)<<k for k,r in enumerate(f)))*M[i] for i,f in words.items()}
    def obstruction(t):
        lifts=section(t)
        defects=[val(lifts[h]*lifts[g]*lifts[k]**-1) for h,g,k in pairs]
        assert set(defects)<={0,1<<24}
        return sum((v>>24)<<i for i,v in enumerate(defects))
    def evaluate(f):
        ids=np.arange(1<<len(free))
        c=f(0)
        vals=np.full(len(ids),c,dtype=np.int64)
        for i in range(len(free)):
            x=1<<i
            a=f(x)
            vals[(ids&x)>0]^=a^c
            for j in range(i):
                y=1<<j
                vals[((ids&x)>0)&((ids&y)>0)]^=f(x+y)^f(y)^a^c
        return vals
    from functools import lru_cache
    ob=evaluate(lru_cache(None)(obstruction))
    for t in [7,33,107,1025,54782]:assert obstruction(t)==ob[t]
    def delta(c):
        return sum((int(h==c)^int(g==c)^int(k==c))<<i for i,(h,g,k) in enumerate(pairs))
    # Include the identity coordinate in the central cochains.
    rr=rank([delta(h) for h in A])
    for i,x in sorted(rr.items(),reverse=True):ob[(ob&(1<<i))!=0]^=x
    good=np.flatnonzero(ob==0)
    out.update(success=len(good),central_solutions=2**(len(A)-len(rr)),fixed_dimension=24-len(gauge))
    print('central',len(good),out['central_solutions'],out['fixed_dimension'],flush=True)
    assert len(good)>0
    # Q-conjugacy on the central solutions above each section.
    innerpiv=rank(inner)
    fixed=[]
    for j in range(24):
        if j in innerpiv:continue
        v=1<<j
        for i,r in sorted(innerpiv.items()):v|=((r&v).bit_count()%2)<<i
        fixed.append(v)
    def conjugators(t):
        lifts=section(t)
        z=0
        for i,v in enumerate(fixed):
            for j,g in enumerate(gen):
                err=val(Q(v)*lifts[g]*Q(v)**-1*lifts[g]**-1)
                assert err in [0,1<<24]
                z|=(err>>24)<<(i*len(gen)+j)
        return z
    z0=conjugators(0)
    diff=[conjugators(1<<i)^z0 for i in range(len(free))]
    hist=Counter()
    for t in good:
        z=z0
        for i,a in enumerate(diff):
            if (t>>i)&1:z^=a
        d=len(rank([(z>>(j*len(gen)))&((1<<len(gen))-1) for j in range(len(fixed))]))
        hist[d]+=1
    out.update(ranks=dict(hist),Q_classes=sum(n*out['central_solutions']//(1<<d) for d,n in hist.items()))
    print('conjugacy',out['Q_classes'],hist,flush=True)
    return out
results=[]
for row in json.loads(Path(__file__).with_name('toe_20261218_mathieu.json').read_text()):
    t=test(row)
    print(t['index'],t['order'],t['quotient_split'],t.get('h1'),t.get('fixed196883'),flush=True)
    results.append(t)
Path(__file__).with_suffix('.json').write_text(json.dumps(results,indent=1)+'\n')
