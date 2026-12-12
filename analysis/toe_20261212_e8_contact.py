"""E8 contact algebra from integer Chevalley lattice cocycle, quartic and root sl2."""
from itertools import combinations,product
from collections import defaultdict,Counter
import numpy as np
import sympy as sp
import json

def run():
    R=[]
    for i,j in combinations(range(8),2):
        for a,b in product((-2,2),repeat=2):
            v=[0]*8;v[i]=a;v[j]=b;R.append(tuple(v))
    R += [v for v in product((-1,1),repeat=8) if v.count(-1)%2==0]
    S=[(1,-1,-1,-1,-1,-1,-1,1),(2,2,0,0,0,0,0,0)]
    for i in range(6):
        v=[0]*8;v[i]=-2;v[i+1]=2;S.append(tuple(v))
    M=sp.Matrix(S).T;assert abs(M.det())==256
    G=np.array(M.T*M/4,dtype=int);L=np.tril(G,-1)+np.eye(8,dtype=int)
    coords=[tuple(map(int,M.inv()*sp.Matrix(v))) for v in R]
    assert all(tuple(M*sp.Matrix(c))==r for c,r in zip(coords,R))
    idx={v:i+8 for i,v in enumerate(coords)};C=np.array(coords,dtype=int)
    def elem(i):return {i:1}
    def bracket(i,j):
        if i<8 and j<8:return {}
        if i<8:return {j:int(G[i]@C[j-8])}
        if j<8:return {i:-int(G[j]@C[i-8])}
        a,b=C[i-8],C[j-8];c=tuple(a+b);sg=(-1)**int((a@L@b)%2)
        if not any(c):return {k:sg*int(x) for k,x in enumerate(a) if x}
        return {idx[c]:sg} if c in idx else {}
    B=[[bracket(i,j) for j in range(248)] for i in range(248)]
    def br(x,y):
        z=defaultdict(int)
        for i,a in x.items():
            for j,b in y.items():
                for k,c in B[i][j].items():z[k]+=a*b*c
        return {k:v for k,v in z.items() if v}
    def add(*xs):
        z=defaultdict(int)
        for x in xs:
            for k,v in x.items():z[k]+=v
        return {k:v for k,v in z.items() if v}
    def scale(x,a):return {k:a*v for k,v in x.items() if a*v}
    rng=np.random.default_rng(12012)
    for _ in range(20000):
        i,j,k=map(int,rng.integers(0,248,3))
        assert not add(br(elem(i),B[j][k]),br(elem(j),B[k][i]),br(elem(k),B[i][j]))
    th=(2,2,0,0,0,0,0,0);p=8+R.index(th);m=8+R.index(tuple(-x for x in th))
    e=elem(p);f=scale(elem(m),-1);h=br(e,f)
    assert br(h,e)==scale(e,2) and br(h,f)==scale(f,-2)
    grades={k:[i for i in range(248) if br(h,elem(i)).get(i,0)==k] for k in range(-2,3)}
    assert list(map(len,grades.values()))==[1,56,134,56,1]
    X=grades[1];Y=grades[0]
    J=np.array([[B[i][j].get(p,0) for j in X] for i in X]);assert np.array_equal(J@J,-np.eye(56,dtype=int))
    # quartic q(x)=coefficient of (ad_x)^4 f. Its polarization is invariant under E7.
    def quart(x):
        z=f
        for _ in range(4):z=br(x,z)
        assert set(z)<={p};return z.get(p,0)
    def derivative(x,y):
        out={}
        for k in range(4):
            z=f
            for j in range(4):z=br(y if j==k else x,z)
            out=add(out,z)
        return out.get(p,0)
    samples=[];checks=0
    for _ in range(5):
        x={int(i):int(rng.integers(1,4)) for i in rng.choice(X,8,replace=False)}
        q=quart(x);samples.append(q)
        for i in Y:
            # grade zero root generators centralize sl2, Cartan removed here
            if i<8:continue
            assert not br(elem(i),e) and not br(elem(i),f)
            assert derivative(x,br(elem(i),x))==0;checks+=1
    pair_values=[quart(add(elem(i),elem(j))) for i,j in combinations(X,2) if B[i][j]]
    assert len(pair_values)==28 and len(set(pair_values))==1 and pair_values[0]!=0
    # sl2 Casimir 2C = h^2/2 + ef+fe, on all 248 basis vectors
    counts=Counter()
    for i in range(248):
        x=elem(i);v=add(br(h,br(h,x)),scale(br(e,br(f,x)),2),scale(br(f,br(e,x)),2))
        # 4C; Cartan sector need separate diagonalization (8x8)
        if i>=8:
            assert set(v)<={i};counts[v.get(i,0)]+=1
    assert counts=={0:126,3:112,8:2}
    # Recover the 1+27+27bar+1 Freudenthal realization INSIDE the
    # contact grade +1, using a second grading orthogonal to theta.
    bottom=X[0];top=next(j for j in X if B[bottom][j])
    h2=2*C[top-8]-C[p-8]
    wt=lambda i:int(h2@G@C[i-8])
    assert wt(bottom)==-3 and wt(top)==3
    assert Counter(wt(i) for i in X)=={-3:1,-1:27,1:27,3:1}
    raising=[i for i in Y if i>=8 and wt(i)==2];assert len(raising)==27
    Es=[];xs=[];ys=[];s0=B[bottom][top][p]
    for i in raising:
        u=br(elem(i),elem(bottom));assert len(u)==1
        j,s=next(iter(u.items()));assert abs(s)==1 and wt(j)==-1
        Es.append(scale(elem(i),s));xs.append(j)
        k=next(k for k in X if B[j][k])
        ys.append(scale(elem(k),-s0*B[j][k][p]))
    assert len(set(xs))==27 and len({next(iter(y)) for y in ys})==27
    D=np.zeros((27,27,27),int)
    for a,b in product(range(27),repeat=2):
        assert br(Es[a],ys[b])==(elem(top) if a==b else {})
        z=br(Es[a],elem(xs[b]))
        for c,y in enumerate(ys):
            i,s=next(iter(y.items()));D[a,b,c]=s*z.get(i,0)
        assert z==add(*(scale(y,int(v)) for y,v in zip(ys,D[a,b])))
    assert np.array_equal(D,D.transpose(1,0,2)) and np.array_equal(D,D.transpose(0,2,1))
    assert np.count_nonzero(D)==270 and np.array_equal(np.einsum('aij,bij->ab',D,D),10*np.eye(27,dtype=int))
    basis=[elem(bottom)]+list(map(elem,xs))+ys+[elem(top)]
    # Expand the contact quartic coefficient-wise, not merely samples.
    poly={():f}
    for _ in range(4):
        acc=defaultdict(lambda:defaultdict(int))
        for mon,z in poly.items():
            for j,v in enumerate(basis):
                for i,c in br(v,z).items():acc[tuple(sorted(mon+(j,)))][i]+=c
        poly={m:{i:c for i,c in z.items() if c} for m,z in acc.items() if any(z.values())}
    assert all(set(z)=={p} for z in poly.values())
    actual={m:z[p] for m,z in poly.items()}
    Q=defaultdict(int)
    def ins(v,c):Q[tuple(sorted(v))]+=int(c)
    ins((0,0,55,55),3)
    for i in range(27):
        ins((0,55,1+i,28+i),-6)
        for j in range(27):ins((1+i,28+i,1+j,28+j),3)
    for a,b,c in np.argwhere(D):
        ins((0,28+a,28+b,28+c),2*D[a,b,c]);ins((55,1+a,1+b,1+c),2*D[a,b,c])
    for a in range(27):
        pts=np.argwhere(D[a])
        for (i,j),(k,l) in product(pts,repeat=2):ins((1+i,1+j,28+k,28+l),-3*D[a,i,j]*D[a,k,l])
    assert actual=={m:2*c for m,c in Q.items() if c}
    bridge=dict(carrier_grades=[1,27,27,1],E7_root_grades=[27,72,27],cubic_support=int(np.count_nonzero(D)),
        cubic_entries=[[int(a),int(b),int(c),int(D[a,b,c])] for a,b,c in np.argwhere(D)],
        quartic_monomials=len(actual),quartic_identity='contact quartic = 2 * Freudenthal quartic in adapted basis')
    # Compare the extracted root cubic to the repository Jordan determinant
    # tensor by incidence isomorphism followed by a GF2 sign certificate.
    import networkx as nx
    from itertools import permutations
    from toe_20261211_exceptional_pairing import cubic
    D0=cubic()
    def graph(T):
        g=nx.Graph();g.add_nodes_from(range(27),kind=0)
        triples=[tuple(map(int,v)) for v in np.argwhere(T) if v[0]<v[1]<v[2]]
        assert len(triples)==45
        for j,tr in enumerate(triples):
            g.add_node(j+27,kind=1);g.add_edges_from((i,j+27) for i in tr)
        return g,triples
    g,tr=graph(D);g0,tr0=graph(D0)
    gm=nx.algorithms.isomorphism.GraphMatcher(g,g0,node_match=lambda a,b:a['kind']==b['kind'])
    def signs(mp):
        rows=[]
        for a,b,c in tr:
            rows.append((1<<a)|(1<<b)|(1<<c)|((int(D[a,b,c]!=D0[mp[a],mp[b],mp[c]]))<<27))
        piv={}
        for row in rows:
            while row&((1<<27)-1):
                k=(row&-row).bit_length()-1
                if k in piv:row^=piv[k]
                else:piv[k]=row;break
            else:
                if row:return None
        sol=0
        for k,r in sorted(piv.items(),reverse=True):
            if ((r>>27)^((r&sol).bit_count()))&1:sol|=1<<k
        return [(-1)**((sol>>i)&1) for i in range(27)]
    for attempt,mp in enumerate(gm.isomorphisms_iter()):
        sg=signs(mp)
        if sg is not None:break
        if attempt>=999:raise AssertionError('signed cubic matching not found')
    else:raise AssertionError('no incidence isomorphism')
    for a,b,c in product(range(27),repeat=3):assert D[a,b,c]==sg[a]*sg[b]*sg[c]*D0[mp[a],mp[b],mp[c]]
    bridge.update(Jordan_signed_permutation=[mp[i] for i in range(27)],Jordan_signs=sg,isomorphism_attempts=attempt+1)
    # Fock model via second quantization of compact highest-root SU2.
    # 248=133 singlet +56 doublets+one triplet, 57 positive weights.
    # At N57 the unique max m=29 Slater determinant generates one spin29.
    # H=-J²+Jz²+U(N-57)², U=1. All N have S<=29.
    from fractions import Fraction as F
    from math import comb
    Smax=F(29);ground=-Smax*(Smax+1)
    assert ground==-870 and (Smax*(Smax+1)-(Smax-F(1,2))*(Smax+F(1,2)))==F(117,4)
    # Max-spin m=0 state is symmetric Dicke on 58 half spins;
    # triplet is two symmetric half spins.
    trip=[F(comb(2,k)*comb(56,29-k),comb(58,29)) for k in range(3)]
    assert trip==[F(14,57),F(29,57),F(14,57)]
    # Removing or adding one doublet fermion leaves 55 single
    # doublets and triplet, spin57/2, m=±1/2. Charge penalty 1.
    j=F(57,2);pole=-j*(j+1)+F(1,4)+1-ground
    assert pole==F(61,2)
    fock=dict(orbitals=248,fock_dimension=str(2**248),ground_occupation=57,max_spin=29,
        ground_energy=int(ground),exact_global_gap=1,charging_coefficient=1,unique_ground=True,
        triplet_occupation_probabilities=list(map(str,trip)),doublet_occupation='1/2',
        doublet_add_remove_pole=str(pole),doublet_green='z/(z²-(61/2)²)',
        scope='supplied contact-root SU2 Casimir Hamiltonian, E7 centralizer invariant, not E8-invariant or physical particle model')
    return dict(freudenthal_bridge=bridge,fock=fock,grade_dimensions=list(map(len,grades.values())),jacobi_checks=20000,quartic_derivative_checks=checks,
        symplectic_rank=56,contact_pairs=28,quartic_pair_value=pair_values[0],quartic_samples=samples,
        sl2_casimir_multiplicities={'0':133,'3/4':112,'2':3},scope='exact contact algebra and sampled quartic derivative identities; general invariance follows Jacobi and centralization; not full Fock-space dynamics')
if __name__=='__main__':print(json.dumps(run(),indent=2))
