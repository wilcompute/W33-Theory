"""Replay the rank-one fast channel and the seven-point incidence selector."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import lcm
from fractions import Fraction
import json
import numpy as np

def pascal():
    triples=list(combinations(range(1,8),3))
    tr={t:i for i,t in enumerate(triples)}
    fano=[t for t in triples if t[0]^t[1]^t[2]==0]
    orbit={}
    for p in permutations(range(1,8)):
        F=sum(1<<tr[tuple(sorted(p[i-1] for i in t))] for t in fano)
        parity=sum(a>b for a,b in combinations(p,2))%2
        assert F not in orbit or orbit[F]==parity
        orbit[F]=parity
    F=sorted(orbit)
    B=[x for x in F if not orbit[x]]
    C=[x for x in F if orbit[x]]
    A=np.array([[int(not (b&c)) for c in C] for b in B])
    assert np.array_equal(A@A.T,4*np.eye(15,dtype=int)+4*np.ones((15,15),dtype=int))
    assert all(a&b for u in (B,C) for a,b in combinations(u,2))
    X=sorted((a,b) for a in F for b in F if not a&b)
    def move_graph(width):
        edges=defaultdict(list)
        for i,j in combinations(range(len(X)),2):
            a,b=X[i];c,d=X[j]
            if (a^c).bit_count()+(b^d).bit_count()<=width:
                edges[i].append(j);edges[j].append(i)
        seen=set(); sizes=[]
        for i in range(len(X)):
            if i in seen: continue
            todo=[i];seen.add(i)
            for j in todo:
                for k in edges[j]:
                    if k not in seen: todo.append(k);seen.add(k)
            sizes.append(len(todo))
        return dict(components=dict(Counter(sizes)),degree=dict(Counter(len(edges[j]) for j in range(len(X)))))
    edge_count=lambda mask,e:sum(bool(mask>>i&1) and set(e)<=set(t) for i,t in enumerate(triples))
    edges=list(combinations(range(1,8),2))
    # Energy of local term: saturating all single-color constraints is
    # equivalent to a Steiner triple system, verified by exact cover.
    tripedge=[sum(1<<edges.index(e) for e in combinations(t,2)) for t in triples]
    allrows=[]
    def enum(covered,facemask):
        if covered==(1<<21)-1:
            allrows.append(facemask);return
        e=(~covered)&(covered+1)
        for j,r in enumerate(tripedge):
            if r&e and not (r&covered): enum(covered|r,facemask|(1<<j))
    enum(0,0)
    assert sorted(allrows)==F
    assert all(edge_count(a,e)==1 for a in F for e in edges)
    def changed(a,b):
        return (a[0]^b[0]).bit_count()+(a[1]^b[1]).bit_count()
    def permute(a,p):
        def move(f):
            return sum(1<<tr[tuple(sorted(p[v-1] for v in t))]
                       for j,t in enumerate(triples) if f>>j&1)
        return tuple(move(f) for f in a)
    # Reduce transition pairs at the reference ground geometry by its fixed
    # color-preserving stabilizer. Then solve minimax along shortest bit paths.
    root=X[0]
    stab=[p for p in permutations(range(1,8)) if permute(root,p)==root]
    todo={q for q in X if changed(root,q) in (12,16)}
    def barrier(q):
        changed_bits=[(i,j) for i in range(2) for j in range(35) if (root[i]^q[i])>>j&1]
        energy=[0]*(1<<len(changed_bits)); best=[0]*len(energy); paths=[0]*len(energy);paths[0]=1
        bank=[None]*len(energy);bank[0]=root
        def ec(x):
            # STS incidence replica for each color; the shared-triple penalty is one.
            v=(x[0]&x[1]).bit_count()
            for a in x:
                c=[0]*21
                while a:
                    b=a&-a; a^=b; g=tripedge[b.bit_length()-1]
                    while g:
                        z=g&-g; g^=z; c[z.bit_length()-1]+=1
                v+=sum((k-1)**2 for k in c)
            return v
        for w in range(1,len(energy)):
            u=w&-w; i,j=changed_bits[u.bit_length()-1]; a=list(bank[w^u]);a[i]^=1<<j;bank[w]=tuple(a)
            energy[w]=ec(a)
            p=w; vals=[]
            while p:
                b=p&-p;p^=b;vals.append(best[w^b])
            best[w]=max(energy[w],min(vals))
        peak=best[-1]
        for w in range(1,len(energy)):
            if energy[w]>peak: continue
            z=w
            while z:
                b=z&-z;z^=b;paths[w]+=paths[w^b]
        assert min(energy[1:-1])>0
        D=lcm(*set(energy[1:-1]))
        weight=[0]*len(energy);weight[0]=1
        for w in range(1,len(energy)):
            a=w
            while a:
                z=a&-a; a^=z
                weight[w]+=weight[w^z]
            if w!=len(energy)-1: weight[w]*=D//energy[w]
        exact=Fraction(weight[-1],D**(len(changed_bits)-1))
        return peak,paths[-1],exact
    barriers=[]
    while todo:
        q=min(todo); orb={permute(q,p) for p in stab}
        todo-=orb
        peak,hist,coeff=barrier(q)
        barriers.append(dict(width=changed(root,q),orbit_size=len(orb),
                             minimax_shortest=peak,histories_at_minimax=hist,coefficient=float(coeff),ratio=str(coeff)))
    assert len(stab)==21
    t12={Fraction(a['ratio']) for a in barriers if a['width']==12}
    assert len(t12)==1
    within=6*next(iter(t12))
    between=2*sum(a['orbit_size']*Fraction(a['ratio']) for a in barriers if a['width']==16)
    return dict(within_gap_coefficient=str(within),between_gap_coefficient=str(between),
                between_to_within_coefficient=float(between/within),leading_ratios_at_h={str(h):float(between/within)*h**4 for h in (.01,.05,.1)},zero_configurations=len(X),unoriented_color_pairs=len(X)//2,
                stabilizer_size=len(stab),barriers=barriers,
                width12_line_graph_spectrum={"14":1,"8":14,"4":14,"-2":91},
                projection_eigenvalues={"8":1,"2":14,"-2":14,"-8":1},
                route={w:move_graph(w) for w in (1,7,8,10,12,14,16)})

if __name__=="__main__":
    print(json.dumps(pascal(),indent=2))
