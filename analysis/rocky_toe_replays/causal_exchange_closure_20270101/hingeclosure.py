"""Exact Lorentzian reflection unfolding and Bianchi/closed-link obstructions."""
import numpy as np
import sympy as s
import json
from itertools import combinations, permutations
from collections import Counter,defaultdict
from pathlib import Path
G=np.eye(4,dtype=np.int64)-np.ones((4,4),dtype=np.int64) # 2 Gram/s
I=np.eye(4,dtype=np.int64)
S=[]
for k in range(4):
    A=I.copy();A[:,k]=1;A[k,k]=-1
    assert np.array_equal(A@A,I) and np.array_equal(A.T@G@A,G)
    S.append(A)
for k,l in combinations(range(4),2):
    assert not np.array_equal(S[k]@S[l],I)
    assert np.array_equal(np.linalg.matrix_power(S[k]@S[l],3),I)

def key(A):return tuple(sorted(tuple(int(x) for x in A[:,i]) for i in range(4)))
def unfold():
    # fixed hinge spanned by rays 0,1, replace remaining rays alternately
    M=I.copy(); ring=[]; normals=[]
    B=s.Matrix(G);X=B[:2,:2].inv()
    for k in range(6):
        ring.append(key(M))
        x=s.Matrix(M[:,2]);y=s.Matrix(M[:,3])
        def proj(v): return v-s.Matrix([[1,0],[0,1],[0,0],[0,0]])*X*(B*v)[:2,0]
        xp,yp=proj(x),proj(y)
        assert (xp.T*B*xp)[0]==2 and (yp.T*B*yp)[0]==2 and (xp.T*B*yp)[0]==1
        normals.extend([tuple(xp),tuple(yp)])
        M=M@S[2+k%2]
    assert np.array_equal(M,I) and len(set(ring))==6 and len(set(normals))==6
    # all normal pair cosines among ring rays (two times cos are integral)
    nv=list(set(normals));c=Counter(str((s.Matrix(a).T*B*s.Matrix(b))[0]/2) for a,b in combinations(nv,2))
    # BFS in reflection chamber tessellation; check exact shared ray metrics and complete hinge rings.
    cells={key(I):I};front=[I];rows=[]
    for radius in range(7):
        if radius:
            new=[]
            for A in front:
                for T in S:
                    Q=A@T;kk=key(Q)
                    if kk not in cells:cells[kk]=Q;new.append(Q)
            front=new
        fac=Counter(); hinges=defaultdict(list)
        for ku,A in cells.items():
            assert np.array_equal(A.T@G@A,G)
            assert all(sum(q)>0 for q in ku) # future sheet; t-axis pairing proportional sum
            for f in combinations(ku,3):fac[f]+=1
            for h in combinations(ku,2):hinges[h].append(ku)
        assert max(fac.values())<=2
        hist=Counter(map(len,hinges.values()));assert max(hist)<=6
        full=0
        for h,cs in hinges.items():
            if len(cs)==6:
                # ring adjacency through shared face containing hinge
                counts=[sum(len(set(a)&set(b))==3 for b in cs if a!=b) for a in cs]
                assert counts==[2]*6
                full+=1
        rows.append(dict(radius=radius,cells=len(cells),new=len(front),rays=len(set(x for ku in cells for x in ku)),boundary_faces=fac.total()-2*sum(v==2 for v in fac.values()),internal_faces=sum(v==2 for v in fac.values()),full_flat_hinges=full,hinge_valences={str(k):v for k,v in sorted(hist.items())}))
    return dict(pair_coxeter_order=3,explicit_six_ring=[list(map(list,a)) for a in ring],normal_pair_cosines=dict(c),balls=rows)

def conn(A,B):
    # Transition maps coordinates in B into A's unfolded chart, fixing shared base rays.
    # Reflection across timelike shared face takes B's missing null ray to reflected A ray.
    shared=set(A)&set(B);assert len(shared)==3
    k=next(i for i,x in enumerate(A) if x not in shared)
    P=np.column_stack([I[:,A.index(v)] if v in shared else I[:,k] for v in B])
    R=S[k]@P
    assert np.array_equal(R.T@G@R,G)
    return R

def bianchi():
    cells=list(combinations(range(5),4))
    links={(i,j):conn(A,B) for i,A in enumerate(cells) for j,B in enumerate(cells) if i!=j}
    assert all(np.array_equal(links[i,j]@links[j,i],I) for i,j in links)
    def hol(a,b,c):return links[a,b]@links[b,c]@links[c,a]
    tris=[]
    for a,b,c in combinations(range(5),3):
        W=hol(a,b,c)
        assert np.array_equal(W@W,I) and np.trace(W)==0
        base=set(cells[a])&set(cells[b])&set(cells[c]);assert len(base)==2
        assert all(np.array_equal(W@I[:,cells[a].index(v)],I[:,cells[a].index(v)]) for v in base)
        tris.append(dict(cells=[a,b,c],hinge_vertices=sorted(base),charpoly=str(s.Matrix(W).charpoly().as_expr()),matrix=W.tolist()))
    rows=[]
    # each null radial edge has four incident tetra, link tetrahedron dual triangular faces.
    for v in range(5):
        a,b,c,d=[i for i,cell in enumerate(cells) if v in cell]
        L=hol(a,b,c)@hol(a,c,d)@hol(a,d,b)
        R=links[a,b]@hol(b,c,d)@links[b,a]
        assert np.array_equal(L,R)
        comm=hol(a,b,c)@hol(a,c,d)-hol(a,c,d)@hol(a,b,c)
        assert np.any(comm)
        rows.append(dict(radial_vertex=v,ordered_bianchi=True,max_commutator_entry=int(np.abs(comm).max()),untransported_scalar_deficits=4))
    return dict(hinges=tris,bianchi=rows)
def census(cells):
    faces=[set() for _ in range(4)];edges=Counter()
    for t in cells:
        for k in range(1,5):faces[k-1].update(combinations(sorted(t),k))
        edges.update(combinations(sorted(t),2))
    f=[len(x) for x in faces]
    assert f[0]-f[1]+f[2]-f[3]==0 and f[2]==2*f[3]
    assert sum(edges.values())==6*f[3]
    # defects in pi/3 units: δ=(6-valence)π/3.
    deficit=sum(6-m for m in edges.values())
    assert deficit==6*f[0]
    return dict(f=f,edge_valences=dict(Counter(edges.values())),deficit_in_pi_over3=deficit)
def closed():
    # Closed link triangulations: boundary K5, boundary 16-cell, Freudenthal 3-tori.
    examples={}
    examples['4_simplex']=census(list(combinations(range(5),4)))
    examples['16_cell']=census([tuple(2*i+s for i,s in enumerate(sig)) for sig in __import__('itertools').product(range(2),repeat=4)])
    for L in (3,4,6):
        cells=[]
        for x in __import__('itertools').product(range(L),repeat=3):
            for p in permutations(range(3)):
                v=list(x);c=[tuple(v)]
                for i in p:v[i]=(v[i]+1)%L;c.append(tuple(v))
                cells.append(c)
        examples['torus_'+str(L)]=census(cells)
    return examples
def dimensions():
    d=s.symbols('d',positive=True,integer=True)
    # Hinge with p=d-2 null rays, Gram 1/2(I-J); projection inner = -p/[2(p-1)].
    p=d-2; cross=-p/(2*(p-1))
    cosine=s.factor((-s.Rational(1,2)-cross)/(-cross))
    assert s.simplify(cosine-1/(d-2))==0
    rows=[]
    for n in range(4,17):
        G=s.eye(n)-s.ones(n);H=G[:-2,:-2]
        N=G[-2:,-2:]-G[-2:,:-2]*H.inv()*G[:-2,-2:]
        c=s.factor(N[0,1]/N[0,0])
        assert c==s.Rational(1,n-2)
        R=s.eye(n);R[:,0]=s.ones(n,1)*s.Rational(2,n-2);R[0,0]=-1
        assert R.T*G*R==G and R*R==s.eye(n)
        # Exact integer-root-of-unity necessary condition, sufficient at n=4.
        admissible=(2%(n-2)==0)
        assert admissible==(n==4)
        rows.append(dict(spacetime_dimension=n,dihedral_cos=str(c),necessary_integer=admissible,flat_valence=6 if admissible else None))
    return dict(cosine=str(cosine),checks=rows,only_finite_flat_dimension=4)
def main():return dict(unfold=unfold(),cone=bianchi(),closed=closed(),dimensions=dimensions())
if __name__=='__main__':
    r=main();print(json.dumps(r,indent=2));Path(__file__).with_suffix('.json').write_text(json.dumps(r,indent=2)+'\n')
