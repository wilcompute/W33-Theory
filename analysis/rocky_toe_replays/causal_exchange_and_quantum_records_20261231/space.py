"""Exact coherent K5 face recoupling and record-compatible geometric updates."""
import sympy as s
import numpy as np
from itertools import combinations, product, permutations
from collections import Counter, defaultdict, deque
from pathlib import Path
import math, json
E5=list(combinations(range(5),2))
words=['XII','IXI','IIX','XXX','IIZ','IZI','XZZ','ZII','ZXZ','ZZX']
one=s.eye(2);X=s.Matrix([[0,1],[1,0]]);Z=s.diag(1,-1);Y=s.Matrix([[0,-s.I],[s.I,0]])
paulis={a:s.kronecker_product(*[dict(I=one,X=X,Y=Y,Z=Z)[v] for v in a]) for a in map(''.join,product('IXYZ',repeat=3))}
P=dict(zip(E5,[paulis[w] for w in words]))
I8=s.eye(8);id5=tuple(range(5))
def mul(p,q):return tuple(p[q[i]] for i in range(5))
def inv(p):return tuple(p.index(i) for i in range(5))
def trp(e):
    p=list(id5);a,b=e;p[a],p[b]=p[b],p[a];return tuple(p)
def cyctype(p):
    seen=set();out=[]
    for i in range(5):
        if i in seen:continue
        j=i;n=0
        while j not in seen:seen.add(j);n+=1;j=p[j]
        out.append(n)
    return tuple(sorted(out))
def choices(e):
    F=set(id5)-set(e);A=[P[x] for x in combinations(sorted(F),2)]
    Q=[(I8-a)/2 for a in A];u=I8
    assert all(a*b==b*a for a,b in combinations(A,2))
    for a,b in combinations(Q,2):u=u*(I8-2*a*b)
    out=[]
    for v in product(range(2),repeat=3):
        g=u
        for i in range(3):
            if v[i]:g=g*A[i]
        assert g*g==I8 and g.T==g
        for B in A:assert g*B*g==B
        for f,B in P.items():
            target=P[tuple(sorted(trp(e)[i] for i in f))]
            assert g*B*g in (target,-target)
        out.append(g)
    return out

def native_tori():
    A=[{i,(i+1)%7,(i+3)%7} for i in range(7)]
    edges=[(p,7+a) for a,s in enumerate(A) for p in sorted(s)]
    adj=[[v for v in range(14) if tuple(sorted((u,v))) in edges] for u in range(14)]
    def canon(v):
        v=tuple(v);w=v[::-1]
        return min([v[i:]+v[:i] for i in range(len(v))]+[w[i:]+w[:i] for i in range(len(v))])
    darts=[(u,v) for u in range(14) for v in adj[u]]
    didx={e:i for i,e in enumerate(darts)}
    nxt=[[didx[(v,adj[v][(adj[v].index(u)+s)%3])] for s in (1,-1)] for u,v in darts]
    tori={}
    for bits in range(1<<14):
        visited=set();cycles=[]
        for i in range(42):
            if i in visited:continue
            j=i;cyc=[]
            while j not in visited:
                visited.add(j);u,v=darts[j];cyc.append(u);j=nxt[j][(bits>>v)&1]
            if len(cyc)!=6:break
            cycles.append(canon(cyc))
        if len(cycles)==7:tori.setdefault(tuple(sorted(cycles)),[]).append(bits)
    assert len(tori)==8 and all(len(x)==2 for x in tori.values())
    tori=sorted(tori)
    pairs=list(combinations(range(8),2))
    noninc=[(p,7+a) for p in range(7) for a,s in enumerate(A) if p not in s]
    # Graph automorphism group, including duality.
    coll=[]
    for p in permutations(range(7)):
        ss=[{p[x] for x in a} for a in A]
        if all(a in A for a in ss):coll.append(p+tuple(7+A.index(a) for a in ss))
    assert len(coll)==168
    bsets=[{j for j,s in enumerate(A) if u in s} for u in range(7)]
    for p in permutations(range(7)):
        ss=[{p[x] for x in a} for a in A]
        if all(s in bsets for s in ss):
            pol=tuple(7+j for j in p)+tuple(bsets.index(s) for s in ss);break
    full=coll+[tuple(pol[x] for x in p) for p in coll]
    gt=[tuple(tori.index(tuple(sorted(canon([g[v] for v in c]) for c in t))) for t in tori) for g in full]
    assert len(set(gt))==336
    
    signs=[(-1)**sum(g[i]>g[j] for i in range(8) for j in range(i+1,8)) for g in gt]
    assert Counter(signs)=={1:168,-1:168}
    assert signs[:168]==[1]*168 and signs[168:]==[-1]*168
    # actual optical three-path matchings and central parity product
    s0={i for i,g in enumerate(gt) if {g[0],g[1]}=={0,1}}
    candidates=[p for p in noninc if {i for i,g in enumerate(full) if set(g[v] for v in p)==set(p)}==s0]
    assert len(candidates)==1
    Nmap={tuple(sorted(h[v] for v in candidates[0])):tuple(sorted((g[0],g[1]))) for g,h in zip(gt,full)}
    hexmap={c:tuple(i for i,t in enumerate(tori) if c in t) for t in tori for c in t}
    mats=[]
    for (a,b),central in sorted(Nmap.items()):
        p=[(a,7+next(j for j,T in enumerate(A) if a in T and q in T),q,b) for q in sorted(A[b-7])]
        c=[canon(x+y[2:0:-1]) for x,y in combinations(p,2)]
        mat=tuple(sorted([central]+[hexmap[x] for x in c]))
        assert len({v for e in mat for v in e})==8
        mats.append(mat)
    assert len(set(mats))==28
    return tori,gt,mats
# Native Jordan-Wigner axes; physical Spin(8) parity spinors.
from functools import reduce
G=[s.kronecker_product(*([Z]*j+[p]+[one]*(3-j))) for j in range(4) for p in (X,Y)]
I16=s.eye(16);Omega=reduce(lambda a,b:a*b,G)
even=[i for i in range(16) if i.bit_count()%2==0];odd=[i for i in range(16) if i.bit_count()%2]
B=[G[i]*G[j]/2 for i,j in combinations(range(8),2)]
assert Omega==s.diag(*[(-1)**i.bit_count() for i in range(16)])
def simp(A):return A.applyfunc(s.simplify)
def gram(U):return s.GramSchmidt((U+I8).nullspace(),orthonormal=True)
def native():
    tori,gt,mats=native_tori();signs=[(-1)**sum(g[i]>g[j] for i in range(8) for j in range(i+1,8)) for g in gt]
    for mat in mats:
        f=sum(mat,());sgn=(-1)**sum(a>b for i,a in enumerate(f) for b in f[i+1:])
        W=reduce(lambda a,b:a*b,[s.I*G[i]*G[j] for i,j in mat])
        assert W==sgn*Omega
    # Algebraic commutant of all bilinears among 256 Clifford monomials.
    masks=[k for k in range(256) if all(((k>>i)^(k>>j))&1==0 for i,j in combinations(range(8),2))]
    assert masks==[0,255]
    assert -sum((a*a for a in B),s.zeros(16))==7*I16
    # Actual odd duality relabel: use extra Majorana to implement transpositions in total even parity.
    eta=s.kronecker_product(Omega,X);GT=[s.kronecker_product(g,one) for g in G];Ptot=s.kronecker_product(Omega,Z)
    iv=s.eye(32);test=0
    for i,j in combinations(range(8),2):
        U=eta*(GT[i]-GT[j]);assert (U*U.conjugate().T).applyfunc(s.expand)==2*iv
        assert (U*Ptot-Ptot*U).applyfunc(s.expand)==s.zeros(32)
        for k,g in enumerate(GT):
            v=j if k==i else i if k==j else k
            assert (U*g*U.conjugate().T).applyfunc(s.expand)==2*GT[v]
            test+=1
        assert (U*s.kronecker_product(Omega,one)*U.conjugate().T).applyfunc(s.expand)==-2*s.kronecker_product(Omega,one)
    return dict(tori=len(tori),tori_faces=tori,native_context_parity_products=len(mats),
        label_permutations=len(set(gt)),orientation_preserving_even=signs[:168].count(1),orientation_dual_odd=signs[168:].count(-1),
        bilinear_commutant_monomial_masks=masks,quadratic_casimir=7,ancillary_transposition_checks=test,odd_example=gt[168])

es=[(0,1),(1,2),(2,3),(3,4)]
choices_cache=[choices(e) for e in es]
def ng(U):
    P=(np.eye(8)-np.array(U,dtype=float))/2;b=[]
    for q in P.T:
        q=q.copy()
        for a in b:q-=a*(a@q)
        if np.linalg.norm(q)>1e-9:b.append(q/np.linalg.norm(q))
    return b
def rat(A):
    # Recover exact Gaussian dyadics; all resulting identities are checked symbolically.
    for d in [1,2,4,8,16,32,64]:
        z=np.rint(A.real*d)+1j*np.rint(A.imag*d)
        if np.max(abs(A-z/d))<1e-10:
            return s.Matrix(A.shape[0],A.shape[1],lambda i,j:s.Rational(int(z[i,j].real),d)+s.I*s.Rational(int(z[i,j].imag),d))
    raise ValueError("non-dyadic rotor")
def rotor_vector(U):
    b=ng(U);assert len(b) in (2,4)
    GG=np.array([np.array(g,dtype=complex) for g in G])
    R=rat(reduce(np.matmul,[np.einsum('i,ijk->jk',q,GG) for q in b]))
    assert (R*R.conjugate().T).applyfunc(s.expand)==I16
    for i,g in enumerate(G):assert R*g*R.conjugate().T==sum((U[j,i]*G[j] for j in range(8)),s.zeros(16))
    return R
def signs_and_rephase(R):
    R=list(R);adj=[];disj=[]
    for i in range(3):
        Z0=simp((R[i]*R[i+1])**3)
        assert Z0 in (I16,-I16);sign=1 if Z0==I16 else -1;adj.append(sign)
        R[i+1]=sign*R[i+1]
    for i,j in combinations(range(4),2):
        Z0=simp((R[i]*R[j])**(3 if j==i+1 else 2))
        if j==i+1:assert Z0==I16
        else:
            assert Z0 in (I16,-I16,Omega,-Omega)
            disj.append('I' if Z0==I16 else '-I' if Z0==-I16 else 'Omega' if Z0==Omega else '-Omega')
    return R,adj,disj
def char_rep(R,ix):
    J=s.eye(len(ix));U={id5:J};q=deque([id5]);RG=[u.extract(ix,ix) for u in R]
    while q:
        p=q.popleft()
        for e,a in zip(es,RG):
            r=mul(p,trp(e));M=(U[p]*a).applyfunc(s.expand)
            if r in U:assert U[r]==M
            else:U[r]=M;q.append(r)
    assert len(U)==120
    ch={}
    for p,u in U.items():
        c=cyctype(p);t=s.trace(u)
        if c in ch:assert ch[c]==t
        ch[c]=t
    return dict(character={str(k):int(v) for k,v in sorted(ch.items())},commutant=int(sum(s.trace(u)*s.conjugate(s.trace(u)) for u in U.values())/120))
def doubled_group(R):
    U={tuple(I16):I16};q=deque([I16])
    while q:
        u=q.popleft()
        for g in R:
            p=(u*g).applyfunc(s.expand);k=tuple(p)
            if k not in U:U[k]=p;q.append(p)
    assert len(U)==240 and tuple(Omega) in U
    char={str(k):0 for k in ['+','-']}
    for k,ix in [('+',even),('-',odd)]:
        char[k]=int(sum(s.trace(u.extract(ix,ix))*s.conjugate(s.trace(u.extract(ix,ix))) for u in U.values())/len(U))
    return char
def vector_triality():
    cases=[]
    projective=[[0,0,0,5],[0,3,0,6],[3,0,3,3],[3,3,0,0],[5,3,6,0],[5,5,5,0],[6,6,6,5]]
    cache={}
    for v in projective:
        rr=[]
        for i,a in enumerate(v):
            k=i,a
            if k not in cache:cache[k]=rotor_vector(choices_cache[i][a])
            rr.append(cache[k])
        assert all(r*r==I16 for r in rr)
        R,adj,ds=signs_and_rephase(rr);assert ds==['Omega']*3
        cases.append(dict(options=v,disjoint_relators=ds,adjacent_rephasing=adj))
        if v==projective[0]:
            pr=char_rep(R,even);dc=doubled_group(R)
    ordv=[1,1,1,2];rr=[s.I*rotor_vector(choices_cache[i][a]) for i,a in enumerate(ordv)]
    assert all(r*r==I16 for r in rr)
    O,adj,ds=signs_and_rephase(rr);assert ds==['I']*3
    return dict(projective_cases=cases,periodic_companion=pr,full_projective_group=240,projective_parity_commutants=dc,
        ordinary_vector_choice=ordv,ordinary_vector_lift_spinor_even=char_rep(O,even),ordinary_vector_lift_spinor_odd=char_rep(O,odd),
        ordinary_disjoint_relators=ds)
def physical_triality():
    C=paulis['YXY'];I=I8
    assert C.T==C and C*C.conjugate()==I
    assert all(b.extract(even,even)*C==C*b.extract(even,even).conjugate() for b in B)
    T0=(I+C)/2+s.I*(I-C)/2
    out=[]
    for ori in (0,1):
        T=T0 if not ori else T0*s.diag(-1,1,1,1,1,1,1,1)
        assert (T.conjugate().T*T).applyfunc(s.expand)==I and (T*T.T).applyfunc(s.expand)==C
        A=[simp(T.conjugate().T*b.extract(even,even)*T) for b in B]
        assert all(q.T==-q and q.conjugate()==q for q in A)
        assert all(s.trace(a.T*b)==(2 if i==j else 0) for i,a in enumerate(A) for j,b in enumerate(A))
        AN=np.array([np.array(q,dtype=float) for q in A]);BN=np.array([np.array(q,dtype=complex) for q in B])
        TN=np.array(T,dtype=complex)
        def lift(U):
            basis=ng(U);R=np.eye(16,dtype=complex)
            for n in range(0,len(basis),2):
                u,v=basis[n:n+2];K=np.outer(u,v)-np.outer(v,u)
                coeff=-np.einsum('aij,ji->a',AN,K)/2
                L=np.einsum('a,aij->ij',coeff,BN);Lo=L[np.ix_(odd,odd)]
                assert np.max(abs(Lo@Lo+np.eye(8)/4))<1e-12
                assert np.max(abs(TN.conj().T@L[np.ix_(even,even)]@TN-K))<1e-12
                P=np.zeros((16,16),complex)
                P[np.ix_(even,even)]=TN@(np.eye(8)+2*K@K)@TN.conj().T
                P[np.ix_(odd,odd)]=2*Lo;R=R@P
            R=rat(R)
            assert (R*R.conjugate().T).applyfunc(s.expand)==I16
            assert R.extract(even,even)==(T*U*T.conjugate().T).applyfunc(s.expand)
            # Exact Gaussian/Spin membership: conjugation of every native gamma is in their real span.
            for g in G:
                v=(R*g*R.conjugate().T).applyfunc(s.expand)
                c=[s.trace(v*q)/16 for q in G]
                assert all(a.is_real for a in c) and v==sum((a*q for a,q in zip(c,G)),s.zeros(16))
            return R
        pr=[lift(choices_cache[i][a]) for i,a in enumerate([0,0,0,5])]
        ps=[]
        for i,j in combinations(range(4),2):
            if j>i+1:
                q=simp((pr[i]*pr[j])**2)
                assert q.extract(even,even)==-I
                assert q.extract(odd,odd) in (I,-I)
                ps.append(int(s.trace(q.extract(odd,odd))/8))
        assert ps==([-1]*3 if ori==0 else [1]*3)
        result=dict(real_form_orientation=ori,projective_active_relator_sign=-1,projective_companion_relator_signs=ps)
        if ori==1:
            O=[lift(choices_cache[i][a]) for i,a in enumerate([1,1,1,2])]
            # Controlled phase on odd parity makes each a Hermitian involution while preserving active U.
            phase=(I16+Omega)/2+s.I*(I16-Omega)/2
            O=[simp(phase*u) for u in O]
            assert all(u*u==I16 for u in O)
            # Adjacent signs may require additional odd-conditional signs, which do not change active labels.
            for i in range(3):
                q=simp((O[i]*O[i+1])**3)
                assert q.extract(even,even)==I and q.extract(odd,odd) in (I,-I)
                if q.extract(odd,odd)==-I:O[i+1]=Omega*O[i+1]
            assert all(simp((O[i]*O[j])**(3 if j==i+1 else 2))==I16 for i,j in combinations(range(4),2))
            result['ordinary_native_active']=char_rep(O,even);result['ordinary_native_companion']=char_rep(O,odd)
        out.append(result)
    return out
def central_counts():
    # Three distinct nonzero central characters. A rep periodic for one twist, odd for the other two.
    # Any balanced pair chooses exactly one center element for which BOTH reps are odd.
    rows=[]
    for x in combinations(range(3),2):
        data=[]
        for z in range(3):
            neutral=sum(i==z for i in x);oddn=2-neutral
            data.append(dict(center=z,periodic_colors=8*neutral,twisted_colors=8*oddn,
                collapse=8*neutral<=7*oddn))
        assert sum(r['collapse'] for r in data)==1
        rows.append(dict(pair=x,sectors=data))
    # Full triality triplet has 8 periodic/16 twisted at every nontrivial central element.
    # Same-mass positive mass strict condition n0+8>(7/8)*16 gives neutral>=7.
    assert min(n for n in range(20) if 8+n>14)==7
    return dict(pairs=rows,triality_triplet_periodic_colors=8,triality_triplet_twisted_colors=16,
        full_triality_collapse=True,min_additional_center_neutral_colors=7)
if __name__=='__main__':
    c=physical_triality();print('physical passed',flush=True);a=native();print('native passed',flush=True);b=vector_triality();print('vector passed',flush=True);out=dict(native=a,vector_triality=b,physical_triality=c,central_sector_counts=central_counts())
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
