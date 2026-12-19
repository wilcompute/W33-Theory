"""Find the smallest cocode kernel permitting a lift, by invariant subspace enumeration."""
from mmgroup import AutPL,MM,mat24
import json
from pathlib import Path
from collections import Counter

def red(x,B):
    for b in B:
        x=min(x,x^b)
    return x

def basis(rows):
    B=[]
    for x in rows:
        x=red(x,B)
        if x:
            B=sorted([min(y,y^x) for y in B]+[x],reverse=True)
    return tuple(B)
def lin(A,x):
    y=0
    while x:
        b=x&-x
        y^=A[b.bit_length()-1]
        x-=b
    return y

def search(gs,W,target):
    extra=[]
    group={0:AutPL(0,0)}
    words={0:[0]*12}
    queue=[0];eq=[];actions=[]
    for h in queue:
        s=group[h];inv=s**-1
        A=[(s*AutPL(1<<j,0)*inv).cocode for j in range(12)]
        if h in gs:actions.append(A)
        R=[sum((x>>i&1)<<j for j,x in enumerate(A)) for i in range(12)]
        for j,g in enumerate(gs):
            w=s*AutPL(0,g);k=w.perm_num
            c=(w*AutPL(0,k)**-1).cocode
            f=[v^(R[i]<<(1+12*j))^(c>>i&1) for i,v in enumerate(words[h])]
            if k not in words:
                words[k]=f;queue.append(k);group[k]=AutPL(0,k)
            else:eq.append([a^b for a,b in zip(f,words[k])])
    forms=[sum(int(mat24.scalar_prod(w,1<<j))<<j for j in range(12)) for w in W]
    for i,g in enumerate(gs):
        U=[mat24.op_ploop_autpl(w,AutPL(0,g).rep) for w in W]
        v=[W.index(x&4095) for x in U]
        y=[v[2*a]//2 for a in range(3)]
        parity=sum(x>y[j] for j in range(3) for x in y[:j])%2
        det=(parity+sum(v[::2]))%2
        for a,x in enumerate(U):
            extra.append((forms[a]<<(1+12*i))^(x>>12)^(target[0]*parity)^(target[1]*det)^(1<<(1+12*len(gs)+a))^(1<<(1+12*len(gs)+v[a])))
    def solve(B):
        piv={}
        for row in eq:
            row=row.copy()
            for b in B:
                v=row[b.bit_length()-1]
                for j in range(12):
                    if b>>j&1:row[j]^=v
            for x in row:
                while x:
                    i=x.bit_length()-1
                    if not i:return None
                    if i not in piv:piv[i]=x;break
                    x^=piv[i]
        for x in extra:
            while x:
                i=x.bit_length()-1
                if not i:return None
                if i not in piv:piv[i]=x;break
                x^=piv[i]
        def solvebit(x):
            for i,r in sorted(piv.items()):x|=((x&r).bit_count()%2)<<i
            return x
        def compact(sol):
            return sum(red((sol>>(1+12*i))&4095,B)<<(12*i) for i in range(len(gs)))
        free=[compact(solvebit(1<<j)) for j in range(1,1+12*len(gs)+6) if j not in piv]
        cob=basis([compact(sum((a[j]^(1<<j))<<(1+12*i) for i,a in enumerate([[(AutPL(0,h)*AutPL(1<<k,0)*AutPL(0,h)**-1).cocode for k in range(12)] for h in gs]))) for j in range(12)])
        assert len(basis(tuple(free)+cob))==len(basis(free))
        reps=basis([red(x,cob) for x in free])
        print(target,len(basis(free)),len(cob),len(reps),flush=True)
        out=[]
        def lifts(z):
            gen=[AutPL((z>>(12*i))&4095,h) for i,h in enumerate(gs)]
            q=[AutPL(0,0)]
            seen={0}
            for a in q:
                for g in gen:
                    b=a*g
                    if b.perm_num not in seen:
                        q.append(b);seen.add(b.perm_num)
            assert len(q)==192
            hist=Counter(int(MM(AutPL(lin(B,m),0)*a).chi_G_x0()[0]) for a in q for m in range(8))
            t=sum(x*y for x,y in hist.items())
            assert t%1536==0
            return dict(generator_mask=z,trace=hist,fixed=t//1536)
        for i in range(2**len(reps)):
            out.append(lifts(compact(solvebit(1))^lin(reps,i)))
        return out
    B=tuple(row['kernel'])
    return solve(B)
p=json.load(open('sections.json'))['mapping']
S=json.load(open('octa.json'))[1]['supports']
W=[mat24.vect_to_gcode(sum((1<<p[i]) for i in range(24) if x>>i&1)) for x in S]
row=json.load(open('kernels.json'))['39_support']
out={str(t):search([g for g,c in row['generators']],W,t) for t in [(0,0),(1,1)]}
print({k:Counter(x['fixed'] for x in v) for k,v in out.items()})
json.dump(out,open('lift_classes.json','w'),indent=2)
