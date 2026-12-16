"""Punctured binary kernel, quantum checks and compatible cubic signs."""
import json
from itertools import combinations,product
from collections import Counter
from pathlib import Path
import numpy as np
import toe_20261216_adjoint_switch as e

def bits(b):return sum((int(v)%2)<<j for j,v in enumerate(b))
def solve(eq):
    piv={}
    for x,y in eq:
        while x:
            k=x.bit_length()-1
            if k not in piv:
                piv[k]=(x,y)
                break
            a,b=piv[k]
            x^=a
            y^=b
        if not x and y:return None
    v=0
    for k,(x,y) in sorted(piv.items()):
        v|=(int(y)^((x&v).bit_count()%2))<<k
    return v,len(piv)
def rank(words):return solve((w,0) for w in words)[1]
def coords():
    a=e.idx[(0,0,0,0,0,0,3,-3,0)]
    b=e.idx[(0,0,0,0,0,0,3,0,-3)]
    roots=[b]+[i for i in range(240) if e.dot[a,i]==1 and e.dot[b,i]==1]
    assert len(roots)==28
    C=np.array(list(product([0,1],repeat=8)))
    G=np.array(e.G,dtype=int)
    q=(np.sum((C@G)*C,axis=1)//2)%2
    L=C@G@e.C[roots].T%2
    orth=(C@G@e.C[a])%2==0
    h=C[(~orth)&(q==0)][0]
    left=C[orth&(C@G@h%2==0)]
    # Split three hyperbolic pairs in the complement.
    basis=[]
    for _ in range(3):
        sing=[u for u in left if (u@G@u)%4==0 and u.any()]
        x=sing[0]
        z=next(u for u in sing if x@G@u%2)
        basis.extend([x,z])
        left=left[(left@G@x%2==0)&(left@G@z%2==0)]
    V=sorted(set(bits(w) for w in (e.C[roots]@G@np.array(basis).T)%2))
    assert len(V)==28
    def yz(t):return ((t&21)&(t>>1)).bit_count()
    assert all(yz(t)%2 for t in V)
    # evaluation on the active root lines is independent of orientation
    # for shifts orthogonal to a.
    code=set(map(bits,L[orth]))
    assert len(code)==128
    assert set(map(bits,L[orth]))==set(bits(((e.C[roots]@G@np.array(basis).T@u)+k)%2)
        for u in product([0,1],repeat=6) for k in range(2))
    V=[bits(w) for w in (e.C[roots]@G@np.array(basis).T)%2]
    return roots,V,sorted(code),yz
def run():
    roots,V,code,y=coords()
    n=len(V)
    assert all((u&v).bit_count()%2==0 for u in code for v in code)
    assert all((u&v&w).bit_count()%2==0 for u in code for v in code for w in code)
    assert rank([u&v for u in code for v in code])==21
    T=[(i,j,k,l) for i,j,k,l in combinations(range(n),4) if V[i]^V[j]^V[k]^V[l]==0]
    assert len(T)==315
    assert set(Counter(pair for t in T for pair in combinations(t,2)).values())=={5}
    masks=[sum(1<<i for i in t) for t in T]
    assert rank(masks)==21
    assert all((m&c).bit_count()%2==0 for m in masks for c in code)

    local=[]
    for i in range(n):
        def signed(t):
            u,v,w=[V[i]^V[j] for j in t if j!=i]
            assert u^v==w
            p=y(u)+y(v)-y(w)+2*((u>>1)&v&21).bit_count()
            assert p%2==0
            return (p//2)%2
        part=[(j,signed(t)) for j,t in enumerate(T) if i in t]
        assert len(part)==45
        lines=[masks[j]^(1<<i) for j,b in part]
        assert rank(lines)==21
        local.append(part)
    # All four vertices see exactly the same triple of Pauli differences.
    s={}
    for part in local:
        for j,b in part:
            assert s.setdefault(j,b)==b
    from toe_20261216_switch_cubic import run as cubic
    ref=cubic()
    assert roots[1:]==ref['families'][0]['labels']
    target=dict(zip([tuple(i+1 for i in t) for t in ref['triples']],ref['families'][0]['signs']))
    gauge,r=solve([(masks[j]^1,b^int(target[T[j][1:]]<0)) for j,b in local[0]])
    assert r==21
    # Exact Jordan identity for every coordinate derivative.
    for i,part in enumerate(local):
        terms=[(tuple(k for k in T[j] if i!=k),(-1)**b) for j,b in part]
        grad=[[(tuple(k for k in t if k!=h),v) for t,v in terms if h in t] for h in range(28)]
        for h in range(28):
            if i==h:continue
            eq=Counter()
            for (a,b),v in grad[h]:
                for x,d in grad[a]:
                    for z,w in grad[b]:eq[tuple(sorted(x+z))]+=v*d*w
            for t,v in terms:eq[tuple(sorted(t+(h,)))]-=v
            assert not any(eq.values())
    # Walsh spectrum of the 315 commuting signed Z words modulo X checks.
    piv={}
    def row(x):
        bit=0
        while x:
            k=x.bit_length()-1
            if k not in piv:piv[k]=(x,1<<len(piv))
            a,b=piv[k]
            x^=a
            bit^=b
        return bit
    indices=[row(m) for m in masks]
    assert len(piv)==21
    def rep(y):return solve([(a,(b&int(y)).bit_count()%2) for a,b in piv.values()])[0]
    A=np.arange(2**21)
    test=np.ones(len(A),bool)
    basis=[code[1<<i] for i in range(7)]
    assert rank(basis)==7
    for c in basis:
        v=A&row(c)
        for k in [16,8,4,2,1]:v=v^(v>>k)
        test&=(v&1)==0
    assert test.sum()==2**14
    def spectrum(flip):
        z=np.zeros(2**21,dtype=np.int32)
        for j,t in enumerate(T):
            neg=flip in [V[t[0]]^V[i] for i in t[1:]]
            z[indices[j]]=1-2*(s[j]^int(neg))
        for i in range(21):
            u=z.reshape(-1,2,1<<i)
            a,b=u[:,0].copy(),u[:,1].copy()
            u[:,0]=a+b
            u[:,1]=a-b
        def hist(v):
            a,b=np.unique(v,return_counts=True)
            return dict(zip(map(int,a),map(int,b)))
        return hist(z),hist(z[test]),[rep(m) for m in np.flatnonzero(z==max(z))]
    full,css,L=spectrum(0)
    assert full[135]==css[135]==4 and max(full)==135 and L[0]==0
    assert rank(code+L)==9 and all((a&b).bit_count()%2==0 for a in L for b in code)
    assert all(sum((-1)**(s[j]+(m&v).bit_count()) for j,m in enumerate(masks))==135 for v in L)
    dx=min((x^c).bit_count() for x in L[1:] for c in code)
    sectors=Counter(sum((((m&x).bit_count()%2)<<j) for j,x in enumerate(L[1:3])) for m in masks)
    assert dx==6 and sorted(sectors.values())==[60,60,60,135]
    assert rank([m for m in masks if all((m&x).bit_count()%2==0 for x in L)])==19
    assert all(c.bit_count()%4==0 for c in code)
    assert all((c^x).bit_count()%4==2 for x in L[1:] for c in code)
    sums=Counter()
    for j,m in enumerate(masks):
        tag=tuple((m&x).bit_count()%2 for x in L[1:3])
        sums[tag]+=(-1)**s[j]
    assert sums[(0,0)]==135 and all(not sums[g] for g in [(0,1),(1,0),(1,1)])
    alternative=spectrum(1)[1]
    return dict(roots=roots,paulis=V,code_basis=basis,code_weights=dict(Counter(c.bit_count() for c in code)),
                blocks=T,signs=[int((-1)**s[i]) for i in range(len(T))],gauge=gauge,
                full=full,css=css,ground=L,dx=dx,dz=4,sectors=dict(sectors),flip_XII=alternative)
if __name__=='__main__':
    d=run()
    print(d['css'],d['flip_XII'],d['ground'],d['sectors'])
    Path(__file__).with_suffix('.json').write_text(json.dumps(d,indent=2)+'\n')
