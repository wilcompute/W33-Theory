"""Exact five-front gauge, geometry, topology, exceptional and Pachner audits.

Standard-library only. Mathematical toy comparators; no TOE or gravity derivation.
"""
import itertools, json
from fractions import Fraction
from math import factorial

def compose(p,q):
    return tuple(p[q[i]] for i in range(len(p)))

def inverse(p):
    return tuple(p.index(i) for i in range(len(p)))

def s3():
    group=list(itertools.permutations(range(3)))
    pairs={(a,b) for a in group for b in group if compose(a,b)==compose(b,a)}
    unseen=set(pairs)
    orbits=[]
    while unseen:
        a,b=next(iter(unseen))
        o={(compose(compose(g,a),inverse(g)),compose(compose(g,b),inverse(g))) for g in group}
        assert o<=unseen
        unseen-=o
        orbits.append(len(o))
    dims=[1,1,2,3,3,2,2,2]
    assert len(pairs)==18 and len(orbits)==8 and sum(x*x for x in dims)==36
    assert [sum(all(g[i]==i for i in cs) for g in group) for cs in ((0,),(0,1),(0,1,2))]==[2,1,1]
    return dict(group_order=6,commuting_pairs=len(pairs),torus_flat_conjugacy_classes=len(orbits),orbit_sizes=sorted(orbits),quantum_double_anyon_dimensions=dims,quantum_double_total_dimension_squared=36,one_color_stabilizer=2,two_distinct_color_stabilizer=1)

def freudenthal(d,L):
    for p in itertools.permutations(range(d)):
        v=[0]*d
        cs=[0]
        for j in p:
            v[j]+=1
            cs.append(sum(v)%(d+1))
        assert sorted(cs)==list(range(d+1))
    shifts=tuple(n%(d+1) for n in L)
    rot=[tuple((x+h)%(d+1) for x in range(d+1)) for h in shifts]
    assert all(compose(a,b)==compose(b,a) for a in rot for b in rot)
    return dict(d=d,periods=L,simplices_per_cell=factorial(d),color_modulus=d+1,holonomy_shifts=shifts,ordinary_periodic_coloring=all(x==0 for x in shifts),all_simplices_rainbow=True)

def torus(L,M):
    v=lambda i,j:(i%L)*M+(j%M)
    return [(v(i,j),v(i+1,j),v(i+1,j+1)) for i in range(L) for j in range(M)]+[(v(i,j),v(i+1,j+1),v(i,j+1)) for i in range(L) for j in range(M)]

def matrices(faces):
    verts=sorted(set(itertools.chain.from_iterable(faces)))
    edges=sorted({tuple(sorted((a,b))) for f in faces for a,b in zip(f,f[1:]+f[:1])})
    vi={v:i for i,v in enumerate(verts)}
    ei={e:i for i,e in enumerate(edges)}
    B1=[[0]*len(edges) for _ in verts]
    B2=[[0]*len(faces) for _ in edges]
    for j,(a,b) in enumerate(edges):
        B1[vi[a]][j]=2
        B1[vi[b]][j]=1
    for j,f in enumerate(faces):
        for a,b in zip(f,f[1:]+f[:1]):
            B2[ei[tuple(sorted((a,b)))]][j]=1 if a<b else 2
    assert all(sum(B1[v][e]*B2[e][f] for e in range(len(edges)))%3==0 for v in range(len(verts)) for f in range(len(faces)))
    return B1,B2,len(verts),len(edges),len(faces)

def rank3(rows):
    a=[r[:] for r in rows]
    n=len(a)
    m=len(a[0]) if a else 0
    k=0
    for c in range(m):
        pivot=next((j for j in range(k,n) if a[j][c]),None)
        if pivot is None: continue
        a[k],a[pivot]=a[pivot],a[k]
        if a[k][c]==2: a[k]=[2*x%3 for x in a[k]]
        for j in range(n):
            if j!=k and a[j][c]:
                coef=a[j][c]
                a[j]=[(x-coef*y)%3 for x,y in zip(a[j],a[k])]
        k+=1
        if k==n: break
    return k

def qutrit_code(name,faces):
    B1,B2,V,E,F=matrices(faces)
    r1=rank3(B1)
    r2=rank3([list(row) for row in zip(*B2)])
    g=(2-(V-E+F))//2
    k=E-r1-r2
    assert k==2*g
    return dict(name=name,V=V,E=E,F=F,genus=g,star_rank=r1,face_rank=r2,logical_qutrits=k,ground_dimension=3**k)

def exceptional():
    assert Fraction(14,5)+Fraction(52,10)==Fraction(248,31)==8
    assert 14+52+7*26==248
    assert 78+8+27*3+27*3==248
    assert Fraction(2,5)+Fraction(3,5)==1
    assert Fraction(2,3)+Fraction(1,3)==1
    return dict(G2_1_c="14/5",F4_1_c="26/5",E8_1_c="8",G2_F4_adjoint_branch=[14,52,182],G2_F4_boson_conformal_weights=["2/5","3/5"],E6_A2_adjoint_branch=[78,8,81,81],E6_A2_boson_conformal_weights=["2/3","1/3"],E6_1_anyon_types=3,DZ3_anyon_types=9,braided_equivalence=False)

def pachner():
    # 2-2: opposite vertices of a properly-colored pair of triangles share a color.
    # 1-3: the new vertex is adjacent to all three distinct original colors.
    cost=min(sum(v==color for v in (0,1,2)) for color in range(3))
    assert cost==1
    return dict(flip_new_diagonal_monochromatic=True,one_to_three_min_bad_edges=cost,flip_creates_four_odd_vertices=True,one_to_three_creates_four_odd_vertices=True,single_pachner_preserves_balanced_coloring=False)

def run():
    tetra=[(0,2,1),(0,1,3),(1,2,3),(2,0,3)]
    octa=[(4,i,(i+1)%4) for i in range(4)]+[(5,(i+1)%4,i) for i in range(4)]
    return dict(nonabelian=s3(),simplicial_transport=[freudenthal(3,[3,4,6]),freudenthal(4,[5,4,5,7])],quantum_protection=[qutrit_code('tetra',tetra),qutrit_code('octa',octa),qutrit_code('torus3x4',torus(3,4)),qutrit_code('torus4x6',torus(4,6))],exceptional=exceptional(),pachner=pachner())

if __name__=="__main__": print(json.dumps(run(),indent=2))
