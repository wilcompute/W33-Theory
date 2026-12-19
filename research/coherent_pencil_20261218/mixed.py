"""Enumerate every minimum-weight mixed representative in the original binary CSS quotient."""
from syndrome import cosets,mat24,checks,logical,perms
import json,itertools
from collections import Counter
# Reduce the 128 X checks to a binary basis.
piv={}
for x in checks:
    while x:
        i=x.bit_length()-1
        if i not in piv:piv[i]=x;break
        x^=piv[i]
assert len(piv)==7
def ok(z):return all((z&c).bit_count()%2==0 for c in piv.values())
out={};M=set()
for i,C in enumerate(cosets[1:]):
    count=Counter();ex={}
    for a in C:
        x=int(mat24.gcode_to_vect(a))
        if x.bit_count()!=8:continue
        support=[j for j in range(24) if x>>j&1]
        for u in range(256):
            if not u.bit_count()%2:continue
            v=sum(1<<j for h,j in enumerate(support) if u>>h&1)
            for j in range(24):
                if j in support:continue
                z=v|(1<<j)
                if not ok(z):continue
                b=logical(z)
                assert b[i]==1
                name=str((i+1,b))
                M.add((x,z));count[name,z.bit_count()]+=1
                ex.setdefault(name,[x,z])
    for k in ex:out[k]=dict(example=ex[k],by_Z_weight={w:n for (h,w),n in count.items() if k==h})
assert len(out)==6

json.dump(out,open('mixed.json','w'),indent=2)

from syndrome import gs
def perm(a,g):
    return sum(1<<g[i] for i in range(24) if a>>i&1)
def orbs(U,fn,keep=False):
    todo=set(U);o=[]
    while todo:
        start=min(todo);seen={start};q=[start]
        for a in q:
            for g in gs:
                b=fn(a,g)
                if b not in seen:q.append(b);seen.add(b)
        assert seen<=todo
        todo-=seen;o.append(sorted(seen) if keep else len(seen))
    return o if keep else Counter(o)
def act(a,g):return tuple(perm(x,g) for x in a)
def fiber(x):
    Z=[z for y,z in M if y==x]
    H={a^b for a in Z for b in Z}
    return len(Z),len(H),sorted(Counter(z.bit_count() for z in H).items())
X={x for x,z in M}
profiles={str(fiber(x)) for x in X}
data=dict(orbits={w:orbs([(x,z) for x,z in M if z.bit_count()==w],act) for w in [2,4,6,8]},x_count=len(X),profiles=sorted(profiles))
print(data)
json.dump(data,open("mixed_action.json","w"),indent=2)

import igraph as ig
from syndrome import allcode,neutral
from sympy.combinatorics import Permutation,PermutationGroup
def graph_group():
    octs=[]
    for code in [allcode,set(neutral)-set(allcode)]:
        octs.append([int(mat24.gcode_to_vect(x)) for x in code if int(mat24.gcode_to_vect(x)).bit_count()==8])
    def rank(C):
        p={}
        for a in C:
            while a:
                i=a.bit_length()
                if i not in p:p[i]=a;break
                a^=p[i]
        return len(p)
    print('ranks',rank(octs[0]),rank(octs[0]+octs[1]))
    lines=octs[0]+octs[1]
    B=ig.Graph(24+len(lines),[(i,j+24) for j,x in enumerate(lines) for i in range(24) if x>>i&1])
    h=B.automorphism_group(color=[0]*24+[1]*39+[2]*48)
    return [g[:24] for g in h]
import numpy as np
def distance(a,b):return ((a[0]^b[0])|(a[1]^b[1])).bit_count()
def row(m):
    return tuple(next(i for i,C in enumerate(cosets) if mat24.vect_to_gcode(m[0]) in C) for _ in range(1))+logical(m[1])
def analyze(o):
    c=Counter(map(row,o));assert len(c)==6 and set(c.values())=={32}
    ds=sorted(set(distance(o[0],m) for m in o)-{0})
    layers=[]
    A=np.zeros((192,192),dtype=np.int64)
    for r in ds:
        E=np.array([[distance(m,n)==r for m in o] for n in o],int)
        A+=E
        g=ig.Graph.Adjacency(A.tolist(),mode='undirected')
        layers.append([r,int(E[0].sum()),len(g.connected_components()),int(np.trace(A@A@A)//6)])
        if g.is_connected():break
    return dict(Z=o[0][1].bit_count(),classes=len(c),multiplicity=list(c.values())[0],shells=layers,
        diameter=g.diameter(),degree=g.degree(0),automorphisms=g.count_automorphisms(),
        shell_spectrum=sorted(Counter(np.round(np.linalg.eigvalsh(A.astype(float)),7).tolist()).items()))
data['regular']=[analyze(o) for o in orbs(M,act,True)]
for r in data['regular']:print(r['Z'],r['shells'],r['degree'],r['diameter'],r['automorphisms'],flush=True)
gs=graph_group()
A=PermutationGroup([Permutation(g) for g in gs])
print('full',A.order(),len(gs))
data.update(css_order=int(A.order()),css_generators=gs,full_orbits=orbs(M,act))
print(data['full_orbits'])
json.dump(data,open("mixed_action.json","w"),indent=2)
