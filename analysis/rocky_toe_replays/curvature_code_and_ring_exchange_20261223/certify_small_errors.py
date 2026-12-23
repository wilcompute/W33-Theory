"""Single- and two-site CSS logical error test on odd finite covers."""
from finite_ternary_helicity import *
def columns(M,m):
    mods,C=assemble(M,m);N=math.prod(mods);points=list(product(*(range(q) for q in mods))); cols=[]
    for col in C:
        for t in points:
            a=b=0
            for i,(x,y,z),v in col:
                q=(((t[0]+x)%mods[0])*mods[1]+(t[1]+y)%mods[1])*mods[2]+(t[2]+z)%mods[2]+i*N
                if v==1:a|=1<<q
                else:b|=1<<q
            cols.append((a,b))
    return cols,N*M.rows
def transpose(C,r):
    A=[[0,0] for _ in range(r)]
    for j,(a,b) in enumerate(C):
        for k,v in enumerate((a,b)):
            while v:
                low=v&-v; i=low.bit_length()-1; A[i][k]|=1<<j;v-=low
    return list(map(tuple,A))
def reduce(v,piv):
    a,b=v
    while a|b:
        h=(a|b).bit_length()-1
        if h not in piv:return a,b
        c,d=piv[h]
        if(a>>h)&1:c,d=d,c
        u=a|b;w=c|d
        a,b=(a&~w)|(c&~u)|(b&d),(b&~w)|(d&~u)|(a&c)
    return 0,0
def echelon(C):
    piv={}
    for x in C:
        a,b=reduce(x,piv)
        if a|b:
            h=(a|b).bit_length()-1
            piv[h]=(b,a) if (b>>h)&1 else (a,b)
    return piv
def test(check,stab):
    piv=echelon(stab);seen={}; single=0;pair=0;wit=None; checked_pairs=0
    for i,(a,b) in enumerate(check):
        if not(a|b):
            if reduce((1<<i,0),piv)!=(0,0):single+=1;wit=wit or [(i,1)]
            continue
        flip=bool((b>>((a|b).bit_length()-1))&1)
        key=(b,a) if flip else(a,b)
        if key in seen:
            for j,f in seen[key]:
                checked_pairs+=1
                v=(1<<i|1<<j,0) if flip!=f else(1<<i,1<<j)
                if reduce(v,piv)!=(0,0):pair+=1;wit=wit or [(i,1),(j,1 if flip!=f else 2)]
        seen.setdefault(key,[]).append((i,flip))
    return dict(single_logical=single,nontrivial_weight2_patterns=pair,collision_pairs_checked=checked_pairs,witness=wit,at_least=1 if single else 2 if pair else 3)
out=[]
for s in [1,2,3,4]:
 K,G=symbol(s)
 for m in [1,3]:
    kc,kr=columns(K,m);gc,gr=columns(G,m);kt=transpose(kc,kr);gt=transpose(gc,gr)
    z=test(kc,gc);x=test(gt,kt)
    row=dict(spin=s,refinement=m,n=len(kc),X=x,Z=z)
    out.append(row);print(json.dumps(row),file=sys.stderr,flush=True)
print(json.dumps(out,indent=2))
