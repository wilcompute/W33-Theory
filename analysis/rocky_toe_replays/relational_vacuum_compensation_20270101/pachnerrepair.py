"""Exact repair of the previous 135-state reflected ideal angular Pachner complex.
No previous file dependency. Character traces are exact fractions; only the
convergent Feshbach evaluation uses high-precision arithmetic."""
from itertools import combinations,permutations
from collections import Counter
from fractions import Fraction as F
import math,json
import mpmath as mp
from sympy.combinatorics import Permutation,PermutationGroup
C=combinations
P=[(p,(-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))) for p in permutations(range(4))]
I=tuple(tuple(int(i==j) for i in range(4)) for j in range(4))
births=[[0,0],[0,2],[2,0],[0,3],[2,3],[3,2],[0,1],[6,0]]
def refl(f,i):
    v=tuple(sum(x[k] for x in f)-2*f[i][k] for k in range(4))
    return tuple(v if j==i else x for j,x in enumerate(f))
def det(V):return sum(s*math.prod(V[i][p[i]] for i in range(4)) for p,s in P)
def mul(x,y):return tuple(x[y[i]] for i in range(len(x)))
def inv(w):return tuple(-x for x in w[::-1])
def red(w):
    a=[]
    for x in w:
        if a and a[-1]==-x:a.pop()
        else:a.append(x)
    return tuple(a)
def cyc(w):
    w=red(w)
    while len(w)>=2 and w[0]==-w[-1]:w=w[1:-1]
    if not w:return ()
    return min(q[i:]+q[:i] for q in (w,inv(w)) for i in range(len(q)))
def canon(L):return sorted(set(cyc(w) for w in L)-{()})
def boundary(T,D):
    b=Counter()
    for t in T:
        for i in range(4):b[t[:i]+t[i+1:]]+=(1 if D[t]>0 else -1)*(-1)**i
    return {k:v for k,v in b.items() if v}
def volume(T,D,V):return sum(F(abs(D[t]),math.prod(sum(V[i]) for i in t)) for t in T)
def geometry():
    fs=[I]
    for a,i in births:fs.append(refl(fs[a],i))
    V=sorted(set.union(*[set(f) for f in fs]));n=len(V);ix={v:i for i,v in enumerate(V)}
    assert n==11
    U=frozenset(tuple(sorted(ix[v] for v in f)) for f in fs)
    D={T:det([V[i] for i in T]) for T in C(range(n),4)}
    circuits=[]
    for c in C(range(n),5):
        ts=[c[:i]+c[i+1:] for i in range(5)];co=[(-1)**i*D[t] for i,t in enumerate(ts)]
        if 0 in co:continue
        A=frozenset(t for t,r in zip(ts,co) if r>0);B=frozenset(t for t,r in zip(ts,co) if r<0)
        if sorted([len(A),len(B)])==[2,3]:
            assert boundary(A,D)==boundary(B,D) and volume(A,D,V)==volume(B,D,V)
            circuits.append((c,A,B))
    states=[U];idx={U:0};edges=[]
    for i,T in enumerate(states):
        for c,A,B in circuits:
            if A<=T and not T&B:N=(T-A)|B
            elif B<=T and not T&A:N=(T-B)|A
            else:continue
            if N not in idx:idx[N]=len(states);states.append(N)
            k=idx[N]
            if k>i:edges.append((i,k,c))
    assert len(states)==135 and len(edges)==255
    for T in states:assert boundary(T,D)==boundary(U,D) and volume(T,D,V)==volume(U,D,V)
    nei=[{} for _ in states]
    for i,j,c in edges:nei[i][j]=c;nei[j][i]=c
    def turn(a,b):
        c=nei[a][b];A=states[a]-states[b];B=states[b]-states[a]
        if len(A)==2:direction=1;T=A
        else:assert len(B)==2;direction=-1;T=B
        face=sorted(set.intersection(*(set(t) for t in T)));ap=min(set(c)-set(face))
        f=face if det([V[v] for v in face+[ap]])*direction>0 else face[::-1]
        p=list(range(n))
        for x,y in zip(f,f[1:]+f[:1]):p[x]=y
        return tuple(p)
    one=tuple(range(n))
    def hol(path):
        p=one
        for a,b in zip(path,path[1:]):p=mul(turn(a,b),p)
        return p
    for i,j,c in edges:assert mul(turn(i,j),turn(j,i))==one
    squares=[]
    for i in range(len(states)):
        for j,k in C(sorted(v for v in nei[i] if v>i),2):
            for l in sorted(set(nei[j])&set(nei[k])):
                if l>i:squares.append([i,j,l,k,i])
    assert len(squares)==150
    tree={0:[0]};te=set();todo=[0]
    for u in todo:
        for v in sorted(nei[u]):
            if v in tree:continue
            te.add(tuple(sorted((u,v))));tree[v]=tree[u]+[v];todo.append(v)
    ps=[Permutation(list(hol(tree[p[0]]+p[1:]+tree[p[0]][-2::-1]))) for p in squares]
    group=PermutationGroup(ps);assert all(p.is_even for p in ps) and group.order()==math.factorial(n)//2
    nt=[(i,j) for i,j,c in edges if (i,j) not in te];ids={e:j+1 for j,e in enumerate(nt)}
    def word(path):
        return tuple((1 if a<b else -1)*ids[tuple(sorted((a,b)))] for a,b in zip(path,path[1:]) if tuple(sorted((a,b))) in ids)
    orig=[word(path) for path in squares];R=canon(orig);live=set(ids.values());maps={i:(i,) for i in live};steps=[]
    while True:
        candidates=[]
        for i,r in enumerate(R):
            count=Counter(map(abs,r))
            for j,x in enumerate(r):
                if count[abs(x)]==1:candidates.append((len(r),i,j,abs(x)))
        if not candidates:break
        _,i,j,k=min(candidates);r=R[i];a=r[j+1:]+r[:j];w=inv(a) if r[j]>0 else a
        def sub(q):return red(y for x in q for y in (w if x==k else inv(w) if x==-k else (x,)))
        maps={i:sub(q) for i,q in maps.items()};R=canon(sub(q) for a,q in enumerate(R) if a!=i);live.remove(k);steps.append((k,w))
    assert len(live)==2 and not R and len(steps)==119
    gens=sorted(live)
    assert all(red(y for x in r for y in (maps[x] if x>0 else inv(maps[-x])))==() for r in orig)
    assert all(maps[g]==(g,) for g in gens)
    # copy-label compensator S3, generated by two distinct swaps
    one3=(0,1,2);a=(1,0,2);b=(0,2,1)
    def evalw(w):
        x=one3
        for i in w:x=mul(a if abs(i)==gens[0] else b,x)
        return x
    labs={e:(evalw(maps[ids[e]]) if e in ids else one3) for e in [(i,j) for i,j,c in edges]}
    assert all(g in (one3,a,b) for g in labs.values())
    def hop(u,v,g):return mul(labs[tuple(sorted((u,v)))],g)
    def copyhol(path):
        p=one3
        for u,v in zip(path,path[1:]):p=hop(u,v,p)
        return p
    assert all(copyhol(p)==one3 for p in squares)
    todo=[(0,one3)];paths={todo[0]:None};loops={}
    for x in todo:
        u,g=x
        if u==0 and g not in loops:
            p=[];z=x
            while z is not None:p.append(z[0]);z=paths[z]
            loops[g]=p[::-1]
        for v in sorted(nei[u]):
            y=(v,hop(u,v,g))
            if y not in paths:paths[y]=x;todo.append(y)
    assert len(loops)==6
    stats=dict(states=len(states),moves=len(edges),squares=len(squares),square_group_order=int(group.order()),
        edge_generators=len(ids),initial_square_relators=len(orig),Tietze_eliminations=len(steps),remaining_generators=gens,
        remaining_relators=len(R),map_word_lengths=dict(Counter(map(len,maps.values()))),copy_link_nonidentity=sum(g!=one3 for g in labs.values()),
        square_identity_checks=len(squares),root_holonomy_order=len(loops),
        root_loop_lengths={str(g):len(p)-1 for g,p in sorted(loops.items())},root_shortest_paths={str(g):p for g,p in sorted(loops.items())})
    return stats,nei,labs

def part(n,m=1):
    if n==0:yield ()
    else:
        for i in range(m,n+1):
            for p in part(n-i,i):yield (i,)+p
def chi(p):
    a=[1]+[0]*5
    for k in p:
        for j in range(5,k-1,-1):a[j]+=a[j-k]
    return a[5]-a[4]
def ppower(p,k):return tuple(sorted(x//math.gcd(x,k) for x in p for _ in range(math.gcd(x,k))))
def irr():
    full=[]
    for p in part(11):
        z=math.prod(k**a*math.factorial(a) for k,a in Counter(p).items())
        full.append((p,F(1,z),(-1)**(11-len(p))))
    rows=[(p,2*w) for p,w,s in full if s==1]
    assert sum(w for p,w in rows)==1 and sum(w*chi(p)**2 for p,w in rows)==1
    ds=[int(sum(w*chi(p)**k for p,w in rows)) for k in range(1,5)]
    assert ds==[0,1,1,32]
    parity=[]
    for s in [0,1]:
        parity.append([int(sum(w*chi(p)**k*sg**s for p,w,sg in full)) for k in range(1,5)])
    assert [p[-1] for p in parity]==[27,5]
    copies={}
    for name,table,eps in [('A11',[(p,w,1) for p,w in rows],0),('S11_even',full,0),('S11_odd',full,1)]:
        tr={str(q):int(sum(w*sg**eps*math.prod(chi(ppower(p,k)) for k in q) for p,w,sg in table)) for q in part(4)}
        d,t,c=tr[str((1,1,1,1))],tr[str((1,1,2))],tr[str((1,3))]
        mult=[(d+3*t+2*c)//6,(d-3*t+2*c)//6,(d-c)//3]
        assert mult[0]+mult[1]+2*mult[2]==d
        copies[name]=dict(copy_S4_characters=tr,copy_S3_multiplicities=mult)
    ratios=[]
    for p in part(11):
        if len(p) in (1,11):continue
        contents=sum((j-i)**2 for i,k in enumerate(p[::-1]) for j in range(k))
        ratios.append((F(contents-math.comb(11,2),2*math.comb(11,3)),p[::-1]))
    vmax=max(a for a,p in ratios);assert vmax==F(7,10)
    stand=sum(w*chi(p)**4*(p.count(1)-1) for p,w in rows)
    assert stand==223
    return dict(rep_dimension=chi((1,)*11),A11_cycle_types=len(rows),A11_character_norm=1,replica_invariant_dims=ds,
        parity_invariant_dims=parity,replica_copy_S4=copies,central_3cycle_terms=2*math.comb(11,3),
        maximum_nontrivial_character_ratio=str(vmax),standard_irrep_multiplicity=int(stand),exact_repair_gap=str(1-vmax),
        whole_replica_erasure_KL=True,code_dimension=ds[-1],full_parity_gauge_dimension=parity[0][-1])

def feshbach(nei,labs):
    one=(0,1,2);a=(1,0,2);b=(0,2,1);L=120;mp.mp.dps=90
    A=mp.matrix([[1,0],[0,-1]]);B=mp.matrix([[-mp.mpf(1)/2,mp.sqrt(3)/2],[mp.sqrt(3)/2,mp.mpf(1)/2]])
    rhos={one:mp.eye(2)};todo=[one]
    for g in todo:
        for s,M in [(a,A),(b,B)]:
            h=mul(s,g)
            if h not in rhos:rhos[h]=M*rhos[g];todo.append(h)
    D={(0,one):1};N=[];first={}
    for k in range(1,L+1):
        E=Counter();ends=Counter()
        for (v,g),m in D.items():
            for u in nei[v]:
                h=mul(labs[tuple(sorted((u,v)))],g)
                if u==0:ends[h]+=m
                else:E[u,h]+=m
        D=E;N.append(sum((rhos[g]*m for g,m in ends.items()),mp.matrix(2,2)))
        for g,m in sorted(ends.items()):
            if g!=one and g not in first:first[g]=[k,m]
    assert first=={a:[20,7168],b:[20,7168],mul(a,b):[28,100352],mul(b,a):[28,100352],mul(a,mul(b,a)):[36,2809856]}
    d=max(map(len,nei));assert d==9
    out=[]
    for ts in ['.01','.02','.04']:
        t=mp.mpf(ts);r=d*t
        def se(E):
            M=mp.matrix(2,2)
            for i,m in enumerate(N,1):M-=t**i/(1-E)**(i-1)*m
            return M
        def eig(M,s):
            h=(M[0,0]+M[1,1])/2;k=(M[0,0]-M[1,1])/2
            return h+s*mp.sqrt(k*k+M[0,1]*M[1,0])
        es=[]
        for s in [-1,1]:
            x=mp.mpf(0)
            for k in range(1000):
                y=eig(se(x),s)
                assert -r<=y<=0
                if abs(x-y)<mp.mpf('1e-80'):break
                x=y
            else:raise AssertionError("fixed point")
            es.append(y)
        tail=r**(L+1)/(1-r);contract=(r/(1-r))**2;assert contract<1
        err=(2*tail+mp.mpf('1e-78'))/(1-contract)
        gap=es[1]-es[0];assert gap>err and err/gap<mp.mpf('1e-12')
        out.append(dict(t=ts,gap=mp.nstr(gap,16),ratio_to_14336_t20=mp.nstr(gap/(14336*t**20),14),
            analytic_tail_iteration_bound_excluding_roundoff=mp.nstr(err,8),path_series_tail=mp.nstr(tail,8)))
    return dict(max_degree=d,first_return_nontrivial={str(g):v for g,v in sorted(first.items())},
        leading_logical_interaction_coefficient=7168,leading_gap_coefficient=14336,leading_order=20,
        truncation_order=L,values=out)
def main():
    data,nei,labs=geometry();print(json.dumps(dict(geometry=data,representation=irr(),virtual=feshbach(nei,labs)),indent=2))
if __name__=='__main__':main()
