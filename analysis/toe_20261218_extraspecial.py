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
    print('quotient',row['index'],len(free),flush=True)
    return out
results=[]
for row in json.loads(Path(__file__).with_name('toe_20261218_mathieu.json').read_text()):
    t=test(row)
    print(t['index'],t['order'],t['quotient_split'],t.get('h1'),t.get('fixed196883'),flush=True)
    results.append(t)
Path(__file__).with_suffix('.json').write_text(json.dumps(results,indent=1)+'\n')
