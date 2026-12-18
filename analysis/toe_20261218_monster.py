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
    # bit zero is affine constant. Remaining variables are generator signs.
    m=12*len(gen)
    words={0:[0]*12};queue=[0];eq=[];inner=[]
    for h in queue:
        s=A[h];inv=s**-1
        action=[(s*AutPL(1<<k,0)*inv).cocode for k in range(12)]
        linear=[sum(((a>>i)&1)<<k for k,a in enumerate(action)) for i in range(12)]
        if h in gen:inner.extend(t^(1<<i) for i,t in enumerate(linear))
        for j,g in enumerate(gen):
            k=mul(h,g)
            c=(s*A[g]*(A[k]**-1)).cocode
            f=[v^(linear[i]<<(1+12*j))^((c>>i)&1) for i,v in enumerate(words[h])]
            if k not in words:
                words[k]=f
                queue.append(k)
            else:eq.extend(x^y for x,y in zip(words[k],f))
    piv=rank(eq)
    out=dict(index=row['index'],orbit=row['size'],order=len(A),generators=gen,split=0 not in piv)
    if 0 in piv:return out
    sol=1
    for i,r in sorted(piv.items()):sol|=((sol&r).bit_count()%2)<<i
    assert all((sol&r).bit_count()%2==0 for r in eq)
    lift={i:AutPL(sum(((sol&r).bit_count()%2)<<k for k,r in enumerate(f)),0)*A[i] for i,f in words.items()}
    monster={i:MM(x) for i,x in lift.items()}
    for i in lift:
        for j in gen:
            assert lift[i]*lift[j]==lift[mul(i,j)]
            assert monster[i]*monster[j]==monster[mul(i,j)]
    profile=Counter((x.order(),int(x.chi_G_x0()[0])) for x in monster.values())
    av=sum(t*n for (o,t),n in profile.items())
    assert av%len(A)==0
    out.update(z1=m-len(piv),h1=m-len(piv)-len(rank(inner)),trace_profile={str(k):v for k,v in profile.items()},fixed196883=av//len(A),generator_words=[str(monster[j]) for j in gen],section={i:x.cocode for i,x in lift.items()})
    return out
results=[]
for row in json.loads(Path(__file__).with_name('toe_20261218_mathieu.json').read_text()):
    t=test(row)
    print(t['index'],t['order'],t['split'],t.get('h1'),t.get('fixed196883'),flush=True)
    results.append(t)
Path(__file__).with_suffix('.json').write_text(json.dumps(results,indent=1)+'\n')
