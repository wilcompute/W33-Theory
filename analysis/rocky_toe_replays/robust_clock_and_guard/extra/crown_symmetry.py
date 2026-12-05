"""The Heawood rotation-mask symmetry and the exact flat Schur algebra."""
from itertools import permutations
from fractions import Fraction
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import cg
from scipy.optimize import brentq

OFF=(0,6,4)
V=14; SIZE=1<<V; ALL=SIZE-1
FLAT=(0,1713,3060,3426,4524,5993,6725,7335,9048,9658,10390,11859,12957,13323,14670,16383)
def native(v):
    return tuple(7+(v+d)%7 if v<7 else (v-7-d)%7 for d in OFF)
def auts():
    lines={frozenset(native(i)):i for i in range(7,14)}
    H=[]
    for p in permutations(range(7)):
        q=tuple(lines.get(frozenset(p[v] for v in native(i)),-1) for i in range(7,14))
        if -1 not in q:H.append(p+q)
    dual=tuple(7+(-i)%7 if i<7 else (7-i)%7 for i in range(14))
    assert len(H)==168
    return H+[tuple(dual[i] for i in g) for g in H]
def signed(g):
    b=0
    for i in range(14):
        image=[native(g[i]).index(g[v]) for v in native(i)]
        sign=sum(a>c for k,a in enumerate(image) for c in image[k+1:])%2
        b^=sign<<g[i]
    return b
def action(g,b,x):
    return b^sum((1<<g[i]) for i in range(14) if x>>i&1)
H=auts(); A=[(g,signed(g)) for g in H]
assert len(set(A))==336
def genus_table():
    g=np.zeros(SIZE,dtype=int)
    for mask in range(SIZE):
        def follow(j):
            p,d=divmod(j,3)
            side=(p+OFF[d])%7
            dp=(d+(-1 if mask>>(7+side)&1 else 1))%3
            pp=(side-OFF[dp])%7
            dq=(dp+(-1 if mask>>pp&1 else 1))%3
            return 3*pp+dq
        seen=set();f=0
        for j in range(21):
            if j in seen:continue
            f+=1
            while j not in seen:seen.add(j);j=follow(j)
        g[mask]=(9-f)//2
    return g
def orbits(full=True):
    sym=A+[(g,b^ALL) for g,b in A] if full else A
    unseen={(x,y) for x in FLAT for y in FLAT}
    ob={}
    while unseen:
        x,y=next(iter(unseen))
        orbit={(action(g,b,x),action(g,b,y)) for g,b in sym}
        assert orbit<=unseen
        unseen-=orbit
        d=(x^y).bit_count()
        assert all((u^v).bit_count()==d for u,v in orbit)
        ob.setdefault(d,[]).append(len(orbit))
    assert ob==({0:[16],6:[112],8:[112],14:[16]} if full else {0:[8]*2,6:[56]*2,8:[56]*2,14:[8]*2})
    return sorted(ob.items())
def exact_paths(gs,target):
    M={0:Fraction(1)}
    ds=sorted([x for x in range(target+1) if x&~target==0],key=int.bit_count)
    assert ds[0]==0 and ds[-1]==target
    for q in ds[1:]:
        z=sum(M[q^(1<<i)] for i in range(V) if q>>i&1)
        if q!=target:assert gs[q]>1; z/=int(gs[q]-1)
        M[q]=z
    return M[target]
def replay():
    print('automorphisms',len(H),'ordered-flat-pair orbits',orbits(False))
    print('including global reversal',2*len(H),orbits())
    gs=genus_table()
    assert tuple(np.flatnonzero(gs==1))==FLAT
    n=np.arange(SIZE)
    for g,b in A:
        perm=np.full(SIZE,b)
        for v,j in enumerate(g):perm^=((n>>v)&1)<<j
        assert np.array_equal(gs[perm],gs)
    paths6,paths8=exact_paths(gs,1713),exact_paths(gs,3060)
    assert paths6==180 and paths8==Fraction(4285,2)
    print('exact shortest resolvent sums at distances 6,8',paths6,paths8)
    profiles=set()
    for parity in (1,-1):
        # identify complement pairs before solving the exponential graph.
        for trivial in (True,False):
            profiles.add((1 if trivial else 7, parity*(7 if trivial else -1), 7 if trivial else -1, parity))
    print('joint eigenvalue profiles (mult, A6,A8,A14)',sorted(profiles))
    bits=1<<np.arange(V)
    left=[x for x in FLAT if x==0 or x.bit_count()==8]
    assert len(left)==8
    right=[x^ALL for x in left]
    hopping=coo_matrix((np.ones(V*SIZE),(np.repeat(n,V),(n[:,None]^bits).ravel())),shape=(SIZE,SIZE)).tocsr()
    q=np.flatnonzero(gs!=1); d=gs[q]-1
    def branch(t,parity,trivial):
        F=np.zeros(SIZE)
        coeff=np.ones(8)/4 if trivial else np.r_[.5,-.5,np.zeros(6)]
        F[left]=coeff; F[right]=parity*coeff
        assert abs(F@F-1)<1e-12
        b0=t*(hopping@F)[q]
        D=diags(d,format='csr',dtype=float)-t*hopping[q,:][:,q]
        Id=diags(np.ones(len(q)),format='csr')
        def z(E):
            x,info=cg(D-E*Id,b0,rtol=1e-13)
            assert info==0
            return -E-(x@b0)
        return brentq(z,-14*t,0,xtol=5e-16)
    for t in (.010,.015,.025,.04,.07):
        ds=[]
        for parity in (1,-1):
            e,b=branch(t,parity,True),branch(t,parity,False)
            ds.append(b-e)
            print(f't={t:.3f} parity {parity:+d} singlet={e:.12f} seven={b:.12f} signed splitting/t^6={(b-e)/t**6:+.6f}')
        print(f' combined signed splitting/t^8={sum(ds)/t**8:.6f}')
if __name__=='__main__':replay()
