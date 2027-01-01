"""Native toroidal torsion charts, opposite Cayley forms and Majorana strong zero mode.
All integer certificates are replayed from native rotations and projective chart labels.
Dependencies NumPy and SymPy. Run: python cayley_winding.py > cayley_winding.json
"""
import itertools as it
from collections import Counter,deque,defaultdict
from functools import reduce
import json
import numpy as np
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

def parity(a):
    return (-1)**sum(a[i]>a[j] for i in range(len(a)) for j in range(i+1,len(a)))

def forms():
    q4=list(it.combinations(range(8),4))
    coord=[7,0,1,4,5,6,2,3] # native cubic conference coordinates, previous Life 0.202
    inv={x:i for i,x in enumerate(coord)}
    G=set();K=set()
    for a,b,c,d in it.product(range(7),repeat=4):
        det=(a*d-b*c)%7
        if not det:continue
        f=[]
        for x in coord:
            if x==7:y=7 if c==0 else a*pow(c,-1,7)%7
            else:y=7 if (c*x+d)%7==0 else (a*x+b)*pow((c*x+d)%7,-1,7)%7
            f.append(inv[y])
        f=tuple(f);K.add(f)
        if det in (1,2,4):G.add(f)
    assert len(G)==168 and len(K)==336
    assert all(parity(g)==1 for g in G) and all(parity(g)==-1 for g in K-G)
    seen=set();out=[];orbs=[]
    for S in q4:
        if S in seen:continue
        rows=defaultdict(set)
        for g in G:
            a=[g[i]for i in S];rows[tuple(sorted(a))].add(parity(a))
        seen.update(rows)
        orientable=all(len(v)==1 for v in rows.values())
        orbs.append(dict(representative=S,size=len(rows),alternating_support_possible=orientable))
        if orientable:
            out.append({s:next(iter(v))for s,v in sorted(rows.items())})
    assert [o['size']for o in orbs]==[42,14,14]
    assert [o['alternating_support_possible']for o in orbs]==[False,True,True]
    A=out[0];B={s:-v for s,v in out[1].items()}
    return A,B,G,K,orbs

def f(d,S):
    return d.get(tuple(sorted(S)),0)*parity(S)if len(set(S))==len(S)else 0

def winding():
    # Independent Smith calculation of the native chart winding lattices.
    masks=[127,6714,7384,5910,3357,4563,2955,1742]
    lines=[{i,(i+1)%7,(i+3)%7}for i in range(7)]
    edges=[(p,7+a)for a,s in enumerate(lines)for p in sorted(s)]
    graph=[[]for _ in range(14)]
    for u,v in edges:graph[u].append(v);graph[v].append(u)
    seen={0};queue=deque([0]);tree=set()
    while queue:
        u=queue.popleft()
        for v in graph[u]:
            if v not in seen:
                seen.add(v);queue.append(v);tree.add(tuple(sorted((u,v))))
    idx={e:i for i,e in enumerate(e for e in edges if e not in tree)}
    assert len(idx)==8
    def face(mask):
        seen=set();out=[]
        for start in [(u,v)for u in range(14)for v in graph[u]]:
            if start in seen:continue
            dart=start;row=np.zeros(8,dtype=int);k=0
            while dart not in seen:
                u,v=dart;seen.add(dart);k+=1
                a,b=(u,v)if u<7 else (v,u)
                if (a,b)in idx:row[idx[a,b]]+=1 if u<7 else -1
                j=graph[v].index(u);dart=(v,graph[v][(j+(1 if not((mask>>v)&1)else -1))%3])
            assert dart==start and k==6;out.append(row)
        assert len(out)==7
        return np.array(out)
    def snf(A):
        S=smith_normal_form(sp.Matrix(np.asarray(A).tolist()),domain=ZZ)
        return tuple(abs(int(S[i,i]))for i in range(min(S.shape))if S[i,i])
    L=[]
    for mask in masks:
        F=face(mask);assert snf(F)==(1,)*6
        K=sp.Matrix(F.tolist()).nullspace()
        assert len(K)==2 and all(v.q==1 for b in K for v in b)
        L.append(np.array([list(b)for b in K],dtype=int))
    L=np.array(L)
    w={S:snf(L[list(S)].reshape(-1,8))for S in it.combinations(range(8),4)}
    return masks,w

def geometric():
    A,B,G,K,orbs=forms()
    masks,w=winding()
    assert set(A).isdisjoint(B)
    assert set(A)|set(B)=={S for S,s in w.items()if s==(1,)*7+(7,)}
    assert all(v==(1,)*7 for S,v in w.items()if S not in A and S not in B)
    # Both support systems are extended Hamming S(3,4,8), with canonical Cayley signs.
    standard={
        (0,1,2,3):1,(0,1,4,5):1,(0,1,6,7):1,(0,2,4,6):1,
        (0,2,5,7):-1,(0,3,4,7):-1,(0,3,5,6):-1,(1,2,4,7):-1,
        (1,2,5,6):-1,(1,3,4,6):-1,(1,3,5,7):1,(2,3,4,5):1,
        (2,3,6,7):1,(4,5,6,7):1}
    q4=list(it.combinations(range(8),4));pairs=list(it.combinations(range(8),2))
    hodge=[];checks=[]
    for d,lab in zip((A,B),([0,1,2,4,3,5,7,6],[0,1,2,4,5,7,6,3])):
        triples=Counter(t for S in d for t in it.combinations(S,3))
        assert len(triples)==56 and set(triples.values())=={1}
        assert all(reduce(lambda a,b:a^b,(lab[i]for i in S))==0 for S in d)
        transformed={}
        for S,v in d.items():
            t=tuple(lab[i]for i in S);transformed[tuple(sorted(t))]=v*parity(t)
        assert transformed.keys()==standard.keys()
        signs=[x for x in it.product([1,-1],repeat=8)
               if all(standard[S]*np.prod([x[i]for i in S])==v for S,v in transformed.items())]
        assert len(signs)==16
        ho={v*f(d,tuple(i for i in range(8)if i not in S))*parity(S+tuple(i for i in range(8)if i not in S))
            for S,v in d.items()}
        assert len(ho)==1
        hodge.append(next(iter(ho)))
        L=np.array([[f(d,p+q)for q in pairs]for p in pairs],dtype=int)
        assert np.array_equal(L@L,2*L+3*np.eye(28,dtype=int))
        assert np.trace(L)==0
        checks.append(dict(binary_chart_labels=lab,standard_Cayley_axis_signs=signs[0],
                           number_axis_sign_solutions=len(signs),hodge=hodge[-1],
                           two_form_spectrum={'3':7,'-1':21}))
    assert hodge==[-1,1]
    # Complete chart permutation symmetry, with no additional supplied gauge phases.
    def transform(d,g):
        return {tuple(sorted(t)):v*parity(t)for S,v in d.items()for t in [tuple(g[i]for i in S)]}
    fix=set();swap=set();indA=set();indB=set()
    for g in it.permutations(range(8)):
        a=transform(A,g)
        if a==A:indA.add(g)
        if a==A and transform(B,g)==B:fix.add(g)
        if a==B and transform(B,g)==A:swap.add(g)
        if transform(B,g)==B:indB.add(g)
    assert indA==indB==fix==G and swap==K-G
    # Coincident uniform axis: reflection R=I−J/4 sends A to B exactly.
    tri=list(it.combinations(range(8),3));c={t:sum(f(A,(i,)+t)for i in range(8))for t in tri}
    assert set(c.values())=={-1,1}
    for S in q4:
        assert 4*B.get(S,0)==4*A.get(S,0)-sum((-1)**j*c[S[:j]+S[j+1:]]for j in range(4))
    assert all(sum(f(B,(i,)+t)for i in range(8))==-c[t] for t in tri)
    # Rational Lie stabilizer: derivative of signed four-form.
    def lie(d):
        M=[]
        for S in q4:
            row=[]
            for a,b in pairs:
                v=0
                for j,x in enumerate(S):
                    if x==a:v+=f(d,S[:j]+(b,)+S[j+1:])
                    if x==b:v-=f(d,S[:j]+(a,)+S[j+1:])
                row.append(v)
            M.append(row)
        return np.array(M,dtype=int)
    L0,L1=lie(A),lie(B);L=sp.Matrix(np.vstack([L0,L1]).tolist())
    ranks=[sp.Matrix(L0.tolist()).rank(),sp.Matrix(L1.tolist()).rank(),L.rank()]
    assert ranks==[7,7,14]
    null=L.nullspace()
    for vec in null:
        D=sp.zeros(8)
        for (i,j),v in zip(pairs,vec):D[i,j]=v;D[j,i]=-v
        assert D*sp.ones(8,1)==sp.zeros(8,1)
    # Verify octonionic norm identity independently for arbitrary x,y ∈ n^perp.
    # Coordinates x=sum_i x_i(e_i−e_7), likewise y; no sampling.
    V=np.vstack([np.eye(7,dtype=int),-np.ones((1,7),dtype=int)])
    C=np.array([[[sum(f(A,(r,i,j,k))for r in range(8))for k in range(8)]
                 for j in range(8)]for i in range(8)],dtype=int)
    Q=np.einsum('ai,bj,abk->ijk',V,V,C)
    assert not Q.sum(axis=2).any()
    Gram=V.T@V
    left=defaultdict(int);right=defaultdict(int)
    for i,j,k,l in it.product(range(7),repeat=4):
        key=(tuple(sorted((i,k))),tuple(sorted((j,l))))
        left[key]+=int(Q[i,j]@Q[k,l])
        right[key]+=int(8*(Gram[i,k]*Gram[j,l]-Gram[i,l]*Gram[j,k]))
    assert left==right
    return A,B,dict(chart_masks=masks,orbits=orbs,smith_torsion_rows=28,smith_free_rows=42,
                    signed_Cayley_forms=[dict(checks[i],tetrads=[list(S)+[v]for S,v in sorted(d.items())])
                                          for i,d in enumerate((A,B))],
                    complete_permutation_audit=dict(count=40320,each_fixed=len(fix),swaps=len(swap)),
                    lie_constraint_ranks=ranks,connected_stabilizer_dimensions=[21,21,14],
                    common_lie_generators_fix_uniform_axis=len(null),
                    reflection_coefficients_checked=70,
                    cross_product_polynomial_coefficients=len(left))

def fermions(A,B):
    X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]],complex)
    Z=np.diag([1,-1]);I2=np.eye(2);I=np.eye(16)
    kron=lambda a:reduce(np.kron,a)
    gam=[kron([Z]*i+[p]+[I2]*(3-i))for i in range(4)for p in [X,Y]]
    op=lambda S:reduce(np.matmul,[gam[i]for i in S],I)
    P=op(tuple(range(8)));N=sum(gam)
    eq=lambda a,b:np.array_equal(a,b)
    for i,j in it.product(range(8),repeat=2):
        assert eq(gam[i]@gam[j]+gam[j]@gam[i],2*I if i==j else np.zeros((16,16)))
    HA=sum(v*op(S)for S,v in A.items());HB=sum(v*op(S)for S,v in B.items())
    # Q± = 16 times a rank-one projector; all calculations Gaussian integer exact.
    QA=I-P-HA;QB=I+P-HB;Q=QA+QB
    for R,e in ((QA,-1),(QB,1)):
        assert eq(R@R,16*R) and np.trace(R)==16 and eq(P@R,e*R)
    assert eq(QA@QB,np.zeros_like(QA)) and eq(Q@Q,16*Q)
    assert eq(HA+HB,2*I-Q)
    assert eq(N@N,8*I) and eq(N@HA@N,8*HB) and eq(N@HB@N,8*HA)
    assert eq(N@(HA+HB),(HA+HB)@N)
    # Use exact unnormalized projectors to certify low-weight observables.
    degrees={}
    for degree in range(5):
        a=[];b=[]
        for S in it.combinations(range(8),degree):
            T=op(S)
            a.append(complex(np.trace(QA@T)/16));b.append(complex(np.trace(QB@T)/16))
            if degree==4:
                assert a[-1]==-A.get(S,0) and b[-1]==-B.get(S,0)
        if degree in (1,2,3):assert all(x==0 for x in a+b)
        degrees[degree]=dict(monomials=len(a),distinguish=sum(x!=y for x,y in zip(a,b)))
    # Every one of eight Majoranas projects to the same uniform mode.
    for i in range(8):
        assert eq(8*Q@gam[i]@Q,Q@N@Q)
    # All flagged within-block one-Majorana errors satisfy exact KL, even on pair code.
    # On the single block ground space P0γ_iγ_jP0=δij P0, with unnormalized Q.
    for i,j in it.product(range(8),repeat=2):
        assert eq(Q@gam[i]@gam[j]@Q,16*Q if i==j else np.zeros_like(Q))
    # Pair total parity +1 ground code; compare cross-block CAR product algebraically.
    # Physical c_i^left=γ_i⊗I, c_j^right=P⊗γ_j.
    # Pγ(n)=-γ(n)P. Restricted to |A>,|B>=γ(n)|A> gives parity=-Z and γ(n)=X.
    L0=np.diag([-1,1]);XZ=1j*X@L0
    W=np.eye(4)[:,[0,3]]
    logical=W.T@np.kron(XZ,X)@W
    assert eq(logical,-Y)
    # Because every γ_i projects γ(n)/sqrt8, every cross bilinear is logical/8.
    # The unnormalized single-block matrix checks above make this coefficient exact.
    # Matched inter-block physical interaction and octonionic virtual correction.
    # V=i sum gamma_i^L gamma_i^R (using the correct fermionic parity string).
    # V0=i zeta_L zeta_R is separately conserved. W8=8(V−V0) has integer entries.
    Ibig=np.eye(256); H0=np.kron(HA+HB,I)+np.kron(I,HA+HB)
    V=sum(1j*np.kron(g@P,g)for g in gam)
    V08=1j*np.kron(N@P,N)
    W8=8*V-V08
    assert eq(V08@V08,64*Ibig)
    assert eq(V08@H0,H0@V08) and eq(V08@W8,W8@V08)
    Qc=np.kron(QA,QA)+np.kron(QB,QB)
    assert eq(Qc@Qc,256*Qc) and np.trace(Qc)==512
    A1=W8@Qc; assert not (Qc@A1).any()
    assert not (np.kron(Q,I)@A1).any() and not (np.kron(I,Q)@A1).any()
    A2=W8@A1; A3=W8@A2
    assert eq(Qc@A2,256*64*7*Qc)
    assert eq(Qc@A3,64*42*Qc@V08@Qc)
    # Exact four-dimensional invariant Krylov space (two V0 sectors of dimension two).
    # W^2 P0 = 7P0 + 6 W V0 P0: not just an approximate SW coefficient.
    assert eq(A2,64*7*Qc+6*W8@V08@Qc)
    assert eq(H0@A1,4*A1)
    assert eq(H0@Qc,-28*Qc)
    # Independently resolve finite Hamiltonian in exact total parity and V0 sectors.
    Ptot=np.kron(P,P); ix=np.where(np.diag(Ptot)>0.5)[0]
    z,u=np.linalg.eigh(V08[np.ix_(ix,ix)]/8)
    subH=H0[np.ix_(ix,ix)];subV=V[np.ix_(ix,ix)]
    blocks=[]
    for e in [-1,1]:
        U=u[:,np.abs(z-e)<1e-8]
        assert U.shape==(128,64)
        blocks.append((U.conj().T@subH@U,U.conj().T@subV@U))
    curves=[]; radical_error=0.
    for t in (0.01,0.025,0.05,0.1,0.2,0.4):
        em,ep=[float(np.linalg.eigvalsh(a+t*b)[0])for a,b in blocks]
        exact=lambda e:-12+4*e*t-np.sqrt((16+3*e*t)**2+7*t*t)
        err=max(abs(em-exact(-1)),abs(ep-exact(1)))
        assert err<1e-10
        radical_error=max(radical_error,float(err))
        center=(ep+em)/2
        half=(ep-em)/2
        c2=(center+28)/(t*t)
        c3=(half-t)/(t*t*t)
        assert abs(c2+7/32)<0.002 and abs(c3-21/512)<0.002
        curves.append(dict(t=t,ground_minus=em,ground_plus=ep,second_scaled=c2,third_scaled=c3))
    return dict(matched_channel=dict(physical_bilinears=8,zero_mode_commutes_exactly=True,
                 orthogonal_virtual_gap=32,second_order_coefficient='-7/32',
                 third_order_logical_coefficient='21/512',octonionic_triple_norm_squared=7,
                 compressed_first_second_third_powers_exact=True,
                 exact_krylov_dimension=4,each_zero_mode_sector_dimension=2,
                 lower_eigenvalue_formula='-12+4*e*t-sqrt((16+3*e*t)^2+7*t^2)',
                 radical_max_residual=radical_error,finite_curves=curves),
                 exact_CAR_pairs=64,individual_spectrum={'-14':1,'0':8,'2':7},
                individual_ground_parities=[-1,1],joint_spectrum={'-14':2,'2':14},
                joint_gap=16,strong_zero_mode='sum gamma_i / sqrt(8)',
                correlator_degrees=degrees,exact_projected_single_majoranas=8,
                exact_within_block_KL_pairs=64,two_block_total_parity='+1',
                any_cross_block_bilinear_logical='-Y/8',cross_block_error_pairs=64,
                flagged_block_single_majorana_correctable=True,
                unflagged_block_single_majorana_correctable=False)

def main():
    A,B,g=geometric();out=dict(geometry=g,fermion=fermions(A,B))
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
