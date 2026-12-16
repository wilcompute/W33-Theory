"""Recover a W(3,3) incidence graph from the tetragonal C3 tower.

The four sheets have three lifts each. Their norm chooses a product class
of 27 transversals. All calculations below use only the norm equation,
the common deck translation and sheet permutations until the isomorphism
with the archived incidence is checked.
"""
from collections import Counter
from itertools import product, permutations, combinations
from pathlib import Path
import json
import math
import numpy as np
import sympy as sp
from toe_20261215_depth_and_exchange import graph,read

P=Path(__file__).parent
I=range(4)
F=range(3)
O=(0,)*4
ID=tuple(I)
A=[v for v in product(F,repeat=4) if sum(v)%3==0]
sheets=list(product(I,F))
def w(i):
    return tuple(int(j!=i) for j in I)
def add(a,b,t=1):
    return tuple((x+t*y)%3 for x,y in zip(a,b))
def orbit(i,a):
    return min(add(a,w(i),t) for t in F)
fiber=[(i,a) for i in I for a in A if orbit(i,a)==a]
assert (len(A),len(fiber))==(27,36)
# Types of vertices: four roots, 36 affine cosets, one base line,
# twelve lifts, 27 norm-compatible transversals.
def edges():
    e=[(i,40) for i in I]
    e += [(i,41+j) for j,(i,t) in enumerate(sheets)]
    for n,(i,a) in enumerate(fiber):
        e.append((4+n,41+sheets.index((i,a[i]))))
        for t in F:e.append((4+n,53+A.index(add(a,w(i),t))))
    assert len(set(e))==160
    return e

def act(perm,h):
    def image(a):
        v=list(h)
        for i in I:v[perm[i]]=(v[perm[i]]+a[i])%3
        return tuple(v)
    p=list(perm)+[4+fiber.index((perm[i],orbit(perm[i],image(a)))) for i,a in fiber]
    q=[40]+[41+sheets.index((perm[i],(t+h[perm[i]])%3)) for i,t in sheets]
    q.extend(53+A.index(image(a)) for a in A)
    return tuple(p+q)

def adjacency(e):
    G=[[] for _ in range(80)]
    for a,b in e:G[a].append(b);G[b].append(a)
    return G

def iso(e1,e2,root):
    G,H=adjacency(e1),adjacency(e2)
    def search(c,d):
        while True:
            u,v=[[(co[j],tuple(sorted(co[i] for i in row))) for j,row in enumerate(R)] for R,co in [(G,c),(H,d)]]
            labels={a:i for i,a in enumerate(sorted(set(u+v)))}
            a,b=[[labels[x] for x in row] for row in (u,v)]
            if Counter(a)!=Counter(b):return None
            stable=len(set(a))==len(set(c))
            c,d=a,b
            if stable:break
        hist=Counter(c)
        if len(hist)==80:return [d.index(t) for t in c]
        k=min((v for v in hist if hist[v]>1),key=lambda v:(hist[v],v))
        for j,t in enumerate(d):
            if t!=k:continue
            a,b=c.copy(),d.copy()
            a[c.index(k)]=b[j]=1+max(c)
            hit=search(a,b)
            if hit is not None:return hit
    col=[i//40 for i in range(80)]
    c,d=col.copy(),col.copy()
    c[40]=d[root]=2
    f=search(c,d)
    assert f is not None and f[40]==root and {(f[i],f[j]) for i,j in e1}==set(e2)
    return f

def norm_check():
    r,c=sp.symbols('r c')
    rows=[]
    for f in read('tetragonal_spectral_marking')['rows']:
        D,E=map(sp.sympify,[f['D'],f['E']])
        S=-1-r**3
        H=-E*(S*D+E)-D**2*c**3
        Q=sp.Poly(H,c)
        assert Q.degree()==4 and Q.LC().is_number
        assert sp.primitive(H)[1]==sp.sympify(f['quartic_over_Qr'])
        num=sp.resultant(H,-E,c)
        den=Q.LC()**2*D**4
        e=sp.Poly(E,c)
        R=e.nth(0)/e.LC()
        assert sp.cancel(num/den-R**3)==0
        d=sp.factor_list(sp.discriminant(H,c),r)[1]
        assert sorted((sp.degree(g,r),m) for g,m in d)==[(1,4),(20,1)]
        branch=sp.cancel(sp.discriminant(H,c)/D**4)
        assert sp.degree(branch,r)==20 and sp.degree(sp.gcd(branch,sp.diff(branch,r)),r)==0
        # At the exceptional base value, E has two simple roots, each with
        # two distinct choices of a. The original map is unramified there.
        x=-D.subs(r,0)/D.diff(r)
        e0=E.subs(r,x)
        assert sp.discriminant(e0,c)!=0 and sp.resultant(e0,(S*S-4*c**3).subs(r,x),c)!=0
        rows.append(dict(character=f['char'],rational_norm_root=str(R),branch_degree=20,
                         branch_irreducible_over_Q=True,exceptional_fiber='four distinct points'))
    return rows

def cycles(p,indices):
    seen=set()
    sizes=[]
    for i in indices:
        if i in seen:continue
        j=i;k=0
        while j not in seen:
            seen.add(j);k+=1;j=p[j]
        assert j==i
        sizes.append(k)
    return tuple(sorted(sizes))

def generated(gens,n):
    gens=[bytes(g)+bytes(range(n,256)) for g in gens]
    Q=[bytes(range(n))];seen=set(Q)
    for a in Q:
        for g in gens:
            b=a.translate(g)
            if b not in seen:Q.append(b);seen.add(b)
    return seen

def check_quadratics():
    # Translation coordinates t_i are evaluations of a binary quadratic.
    Y=[(1,0),(0,1),(1,1),(1,-1)]
    table={}
    for l,m,n in product(F,repeat=3):
        B=np.array([[l,m],[m,n]])
        a=tuple(int(np.array(y)@B@np.array(y)%3) for y in Y)
        table[a]=[l,m,n]
        for i,y in enumerate(Y):
            for j,z in enumerate(Y):
                if i==j:continue
                assert (int(y[0]*z[1]-y[1]*z[0])**2)%3==1
    assert set(table)==set(A)
    for i,y in enumerate(Y):
        l,m,n=table[w(i)]
        assert not np.any(np.array([[l,m],[m,n]])@y%3)
    return [table[a] for a in A]

def main():
    norm=norm_check()
    e=edges();E,marked,_,_=graph()
    f=iso(e,E,40)
    groups=[range(4),range(4,40),range(40,41),range(41,53),range(53,80)]
    N=adjacency(e)
    assert all(len(n)==4 for n in N)
    for i in range(40):
        for j in range(40,80):
            if j in N[i]:continue
            assert sum(t in N[u] for t in N[i] for u in N[j])==1
    elements={};order=Counter();lens=Counter()
    rs=set(e);edge_index={pair:i for i,pair in enumerate(e)}
    for perm,h in product(permutations(I),A):
        p=act(perm,h)
        assert {(p[i],p[j]) for i,j in e}==rs
        assert len(cycles(p,range(80)))%2==0
        elements[perm,h]=p
        lens[cycles(p,range(41,53))]+=1
        order[math.lcm(*cycles(p,range(80)))]+=1
    assert len(set(elements.values()))==648
    trans=[elements[ID,a] for a in A]
    swaps=[]
    for i in range(3):
        a=list(I);a[i],a[i+1]=a[i+1],a[i]
        swaps.append(elements[tuple(a),O])
    gens=swaps+[elements[ID,(1,2,0,0)]]
    assert generated(gens,80)==set(map(bytes,elements.values()))
    branch=[]
    for domain in groups:
        assert {p[domain.start] for p in elements.values()}==set(domain)
        mu=cycles(swaps[0],domain)
        assert max(mu)<=2
        m=mu.count(2)
        branch.append(dict(degree=len(domain),simple_inertia_pairs=m,
                           genus=1-len(domain)+10*m))
    # Recover the three-dimensional integral invariant cycle lattice.
    i0=list(range(4))+[i for i,t in sheets]+[i for i,a in fiber for j in range(4)]
    layer=[0]*4+[1]*12+[h for _ in fiber for h in (2,3,3,3)]
    labels=list(zip(i0,layer))
    orbits=[{(p[i],p[j]) for p in trans} for i,j in e]
    assert len(set(map(frozenset,orbits)))==16
    assert all({labels[edge_index[x]] for x in o}=={labels[j]} for j,o in enumerate(orbits))
    boundary=np.zeros((80,160),int)
    for k,(i,j) in enumerate(e):boundary[i,k]=1;boundary[j,k]=-1
    simple=np.vstack([np.eye(3,dtype=int),-np.ones((1,3),int)])
    Z=np.array([(-27,9,-3,1)[m]*simple[i] for i,m in labels])
    assert not np.any(boundary@Z)
    R=np.array([[int(q==s) for s in product(I,I)] for q in labels])
    assert sp.Matrix(boundary@R).rank()==13
    assert np.array_equal(Z.T@Z,1080*simple.T@simple)
    assert np.array_equal(Z[:4],-27*simple)
    for perm,h in product(permutations(I),A):
        p=elements[perm,h]
        induced=[edge_index[p[i],p[j]] for i,j in e]
        assert np.array_equal(Z[induced],Z@simple[list(perm)[:3]])
    # Three deletions select a subspace only in a chosen labeling. Each
    # deleted edge forces its color coordinate zero in an invariant lift.
    def color_rank(f):
        marks={E[i] for i in marked}
        touched={i0[k] for k,(a,b) in enumerate(e) if (f[a],f[b]) in marks}
        return sorted(touched),max(0,3-len(touched))
    choices=[iso(e,E,j) for j in range(40,80)]
    counts=Counter(color_rank(h)[1] for h in choices)
    rows=[]
    for r in read('matter_evaluation_map')['rows']:
        t=tuple(sorted(r['quotient_factor_degrees']))
        rows.append(dict(character=r['char'],factor_degrees=t,matching_elements=lens[t]))
    return dict(norm=norm,model_edges=e,transversals=A,cosets=fiber,
                quadratic_coordinates=check_quadratics(),native_labels=f,
                permutation_generators=gens,element_count=len(elements),order_histogram=dict(order),
                degree12_cycle_index={str(k):v for k,v in sorted(lens.items())},
                cover_orbits=branch,translation_edge_orbits=16,
                invariant_cycle_basis=Z.tolist(),cycle_gram=(Z.T@Z).tolist(),
                selected_mark_colors=color_rank(f)[0],chosen_marked_intersection_rank=color_rank(f)[1],
                marked_intersection_ranks_over_40_base_lines=dict(counts),matter_cycle_test=rows,
                scope='All 160 original flags, with one chosen numerical identification. The monodromy acts on the complete W33 bundle. No natural quotient of the fixed marked cycle lattice is assumed.')
if __name__=='__main__':
    r=main()
    (P/'toe_20261215_spectral_w33_results.json').write_text(json.dumps(r,indent=2)+'\n')
    for k in ['norm','cover_orbits','marked_intersection_ranks_over_40_base_lines','matter_cycle_test','cycle_gram']:print(k,r[k])
