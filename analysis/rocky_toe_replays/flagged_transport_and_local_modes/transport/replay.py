"""Replay a static, gauge-covariant Heawood geometry/flux tunnelling channel."""
from fractions import Fraction as F
from itertools import product
import json

edges = [(m, 7+(m+t)%7) for m in range(7) for t in (0,6,4)]
stars = [[j for j,e in enumerate(edges) if v in e] for v in range(14)]
par = list(range(14))
def root(a):
    while par[a]!=a:
        a=par[a]
    return a
chords=[]
for j,(a,b) in enumerate(edges):
    if root(a)==root(b):
        chords.append(j)
    else:
        par[root(a)]=root(b)
assert len(chords)==8

def faces(mask):
    turn = [{} for _ in stars]
    for v, js in enumerate(stars):
        js = sorted(js,key=lambda j:j%3)
        k = 1-2*(mask>>v&1)
        turn[v] = {j:js[(i+k)%3] for i,j in enumerate(js)}
    seen=set()
    result=[]
    for j in range(21):
        if j in seen:continue
        p=[]
        while j not in seen:
            seen.add(j)
            q=turn[edges[j][1]][j]
            p.extend([(j,1),(q,-1)])
            j=turn[edges[q][0]][q]
        r=[0]*21
        for a,s in p:r[a]+=s
        result.append((tuple(r),p))
    return result

def dot(r,x):return sum(a*b for a,b in zip(r,x))%3
def rotor(p,v):
    for i,(a,s) in enumerate(p):
        if edges[a][s<0]==v:
            return p[i:]+p[:i]
    raise AssertionError('root not on face')
def inv(p):return [(a,-b) for a,b in reversed(p)]
def fspace(ff):return {tuple(sum(k*r[j] for k,(r,_) in zip(s,ff))%3 for j in chords)
                      for s in product(range(3),repeat=len(ff)-1)}
def choose():
    for a in range(1,150):
        fa=faces(a)
        if len(fa)!=5:continue
        for v in range(14):
            b=a^(1<<v)
            if b<=a:continue
            fb=faces(b)
            if len(fb)!=5 or fspace(fa)==fspace(fb):continue
            da=[(r,p) for r,p in fa if any(r[j] for j in stars[v])]
            db=[(r,p) for r,p in fb if any(r[j] for j in stars[v])]
            assert len(da)==len(db)==2
            f,p=da[0];g,q=db[0]
            j=next(j for j in stars[v] if f[j] and g[j])
            assert abs(f[j])==abs(g[j])==1
            p=rotor(p,v);q=rotor(q,v)
            walk=(p if f[j]==1 else inv(p))+(inv(q) if g[j]==1 else q)
            reduced=[]
            for step in walk:
                if reduced and reduced[-1]==(step[0],-step[1]):
                    reduced.pop()
                else:
                    reduced.append(step)
            yield len(reduced),a,b,v,j,reduced,fa,fb
_,a,b,v,j,walk,fa,fb=min(choose(),key=lambda s:s[:5])
ell=[0]*21
v2=v
for k,s in walk:
    assert edges[k][s<0]==v2
    v2=edges[k][s>0]
    ell[k]+=s
assert v2==v and ell[j]==0
assert any(ell[k]%3 and k not in stars[v] for k in range(21))
assert all(sum(ell[k]*(int(w==t)-int(w==s))
               for k,(s,t) in enumerate(edges))==0 for w in range(14))

support=[k for k in range(21) if ell[k]%3]
vertices={w for k in support for w in edges[k]}
assert len(support)==len(vertices)==6 and v not in vertices
assert all(sum(w in edges[k] for k in support)==2 for w in vertices)
assert any(v in e and bool(vertices.intersection(e)) for e in edges)
assert len(walk)==len(support)+2
witness=next(r for r,_ in fa if r[j])
tested=old_count=moved_code=0
for digs in product(range(3),repeat=8):
    x=[0]*21
    for k,s in zip(chords,digs):x[k]=s
    for m in range(3): # verify every component of the neutral reference/carrier Bell pair
        orb=(m+sum(s*x[k] for k,s in walk))%3
        y=x.copy();y[j]=(y[j]+orb-m)%3
        final_carrier=(orb+sum(s*y[k] for k,s in inv(walk)))%3
        assert final_carrier==m
        z=y.copy();z[j]=(z[j]-dot(ell,y))%3
        assert z==x
        tested+=1
    if all(dot(r,x)==0 for r,_ in fa):
        old_count+=1
        assert all(dot(r,y)==0 for r,_ in fb)
        assert (dot(witness,y)!=dot(witness,x))==(y!=x)
        assert (not all(dot(r,x)==0 for r,_ in fb))==(y!=x)
        moved_code+=y!=x
assert old_count==81 and moved_code>0
# Gauge covariance of each elementary hop with completely arbitrary endpoint gauges.
for x,m,l,r in product(range(3),repeat=4):
    assert (m+l+x+r-l)%3==(m+x+r)%3
    assert (m+r-x-r+l)%3==(m-x+l)%3

# Bundle the root shift and orientation flip in one hop;
# reverse carrier steps uncompute the work. Exact endpoint Schur coefficients.
N=2*len(walk)+1
def det(n,E,delta,h):
    a,b=F(1), E-delta
    for _ in range(2,n+1):
        a,b=b,(E-delta)*b-h*h*a
    return b if n else a
def elimination(n,E,delta,h):
    d=E-delta;c=h;diag=F(0)
    for _ in range(1,n):
        diag+=c*c/d
        c=c*h/d
        d=E-delta-h*h/d
    return diag,c
ratio={}
for h in [F(1,8),F(1,32),F(1,128)]:
    D=det(N-1,F(0),F(1),h)
    S=h**N/D
    assert S>0
    assert elimination(N,F(0),F(1),h)==(h*h*det(N-2,F(0),F(1),h)/D,S)
    ratio[str(h)]=float(S/((-1)**(N-1)*h**N))
print(json.dumps(dict(
    source_mask=a,target_mask=b,flip_vertex=v,shift_link=j,shift_link_ends=edges[j],
    read_walk=walk,read_functional=ell,read_hops=len(walk),history_hops=N,
    full_basis_carrier_checks=tested,source_code_words=old_count,moved_code_words=moved_code,
    J_zero_amplitude_ratio_to_leading=ratio),indent=2))
