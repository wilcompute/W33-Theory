from mmgroup import AutPL,MM,mat24
from collections import Counter
import json
p=json.load(open('sections.json'))['mapping']
O=json.load(open('octa.json'))
out={}
for k,row in json.load(open('kernels.json')).items():
    S=O[int(k.startswith('39'))]['supports']
    W=[mat24.vect_to_gcode(sum((1<<p[i]) for i in range(24) if s>>i&1)) for s in S]
    gs=[AutPL(c,g) for g,c in row['generators']]
    Q=[AutPL(0,0)];seen={(0,0)}
    for g in Q:
        for h in gs:
            a=g*h;m=a.perm_num,a.cocode
            if m not in seen:seen.add(m);Q.append(a)
    assert len(Q)==row['lift_order']
    chars=Counter();images=set();cnt=0
    for a in Q:
        x=MM(a);chars[int(x.chi_G_x0()[0])]+=1
        U=tuple(int(mat24.op_ploop_autpl(w,a.rep)) for w in W)
        assert set(i&4095 for i in U)==set(W)
        images.add(U)
        cnt+=len({i>>12 for i in U})==1
    choices=[]
    for j in range(32):
        d={w:(j>>i)&1 for i,w in enumerate(W)}
        choices.append(sum(len({(x>>12)^d[x&4095]^d[w] for w,x in zip(W,U)})==1 for U in images))
    j=choices.index(len(images))
    d={w:(j>>i)&1 for i,w in enumerate(W)}
    character=Counter()
    for U in images:
        v=[W.index(x&4095) for x in U]
        y=[v[2*i]//2 for i in range(3)]
        assert len(set(y))==3 and all(v[i^1]==(v[i]^1) for i in range(6))
        parity=sum(x>y[i] for i in range(3) for x in y[:i])%2
        det=(parity+sum(v[::2]))%2
        sign=(U[0]>>12)^d[U[0]&4095]^d[W[0]]
        character[str((det,parity,sign))]+=1
    tr=sum(i*j for i,j in chars.items())
    assert tr%len(Q)==0
    out[k]=dict(sign_character=dict(character),sign_mask=j,rephased=dict(Counter(choices)),order=len(Q),trace=dict(chars),fixed=tr//len(Q),signed_image=len(images),uniform_signs=cnt,
        kernel_signs=[[int(mat24.scalar_prod(w,c)) for w in W] for c in row['kernel']])
    print(k,out[k],flush=True)
json.dump(out,open('traces.json','w'),indent=2)
