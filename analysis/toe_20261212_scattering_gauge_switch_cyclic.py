"""Full cubic scattering, exact CSS gauge conversion, cyclic cup test, covariant calculus."""
import itertools as it
from math import comb,prod
from functools import reduce
from fractions import Fraction as F
import json
import numpy as np
import sympy as sp
from scipy.linalg import expm

def scattering():
    x=sp.symbols('x');ls=[0,2,4,6]
    a=sp.symbols('a:4')
    Z=[sp.Rational(l+3,3)*sp.gegenbauer(l,3,x) for l in ls]
    sol=sp.solve(sp.Poly((160*x**3-40*x)**2-sum(v*w for v,w in zip(a,Z)),x).coeffs(),a)
    eig=[sol[v] for v in a];dims=[1,35,294,1386]
    assert eig==[120,sp.Rational(360,7),20,sp.Rational(100,21)]
    assert sum(dims)==1716 and sum(e*d for e,d in zip(eig,dims))==14400
    charges=[sum(comb(p+3,3)*comb(9-p,3) for p in range(7) if (2*p-6)%3==c) for c in range(3)]
    assert charges==[568,574,574]
    # Exact sparse polynomial product spans of six U(4) components, modulo prime.
    # Each computed rank is a lower bound over Q; equals Q rank when saturates
    # bidegree upper bound. Modular ranks otherwise explicitly labeled.
    def mons(p,q):
        return [tuple(a+b) for a in it.combinations_with_replacement(range(4),p) for b in it.combinations_with_replacement(range(4,8),q)]
    def poly(mon):return {tuple(sorted(mon)):1}
    def mixed():
        H=[];T=[];groups=[[] for _ in range(4)]
        for m in mons(2,1):
            i,j,k=m;k-=4
            if k not in (i,j):H.append(poly(m))
            else:groups[j if k==i else i].append((m,2 if i==j else 1))
        for i,g in enumerate(groups):
            T.append({tuple(sorted((i,j,j+4))):1 for j in range(4)})
            m,c=g[0]
            for n,d in g[1:]:H.append({m:d,n:-c})
        assert len(H)==36
        return T,H
    def conjugate(P):return {tuple(sorted((i+4)%8 for i in m)):a for m,a in P.items()}
    T,H=mixed();spaces=[[poly(m) for m in mons(3,0)],[poly(m) for m in mons(0,3)],T,H,[conjugate(v) for v in T],[conjugate(v) for v in H]]
    p=[3,0,2,2,1,1]
    def rankproducts(A,B,same):
        piv={}
        for i,u in enumerate(A):
            for j,v in enumerate(B):
                if same and j<i:continue
                w={}
                for m,a in u.items():
                    for n,b in v.items():
                        k=tuple(sorted(m+n));w[k]=(w.get(k,0)+a*b)%101
                w={k:v for k,v in w.items() if v}
                while w:
                    k=min(w);c=w[k]
                    if k not in piv:
                        inv=pow(c,-1,101);piv[k]={l:v*inv%101 for l,v in w.items()};break
                    for l,v in piv[k].items():
                        t=(w.get(l,0)-c*v)%101
                        if t:w[l]=t
                        elif l in w:del w[l]
        return len(piv)
    ranks=[]
    for i,j in it.combinations_with_replacement(range(6),2):
        r=rankproducts(spaces[i],spaces[j],i==j);b=p[i]+p[j];upper=comb(b+3,3)*comb(9-b,3)
        # A linear-sector factor contains r^2. Two such factors contain r^4.
        t=int(i in (2,4))+int(j in (2,4))
        bound=comb(b-t+3,3)*comb(9-b-t,3)
        # z times harmonic (1,2), or conjugate, has double trace zero.
        if (i,j) in [(2,5),(3,4)]:bound-=1
        assert r==bound
        ranks.append(dict(pair=[i,j],bidegree=[b,6-b],exact_rank=r,bidegree_upper_bound=upper,structural_upper_bound=bound))
    # Stable-range O(8) invariant contractions of four symmetric cubic tensors:
    # graphs on four degree-three vertices; loops count twice.
    edges=list(it.combinations(range(4),2));graphs=[]
    for v in it.product(range(4),repeat=6):
        deg=[sum(v[k] for k,e in enumerate(edges) if i in e) for i in range(4)]
        if all(x<=3 and (3-x)%2==0 for x in deg):graphs.append(v)
    def canon(v,ps):
        a=dict(zip(edges,v))
        return min(tuple(a[tuple(sorted((p[i],p[j])))] for i,j in edges) for p in ps)
    ps=list(it.permutations(range(4)))
    real=len({canon(v,ps) for v in graphs})
    complex_nc=len({canon(v,[p for p in ps if set(p[:2])=={0,1}]) for v in graphs})
    assert (real,complex_nc)==(8,21)
    trace2=sum(e*e*d for e,d in zip(eig,dims))
    rank120_error=210*20**2+1386*sp.Rational(100,21)**2
    onsite_error=trace2+120*120**2-2*120*120*sp.Rational(160,9)
    assert trace2==256000 and rank120_error/trace2==sp.Rational(101,224) and onsite_error/trace2==sp.Rational(23,4)
    return dict(O8_real_quartic_invariants=real,O8_complex_number_preserving_invariants=complex_nc,
                continuum_frobenius_squared=int(trace2),rank120_best_relative_error_squared=str(rank120_error/trace2),
                onsite_relative_error_squared=str(onsite_error/trace2),minimum_exact_quartic_sampling_lines=1716,
                eigenvalues=list(map(str,eig))+['0'],multiplicities=dims+[5544],rank=1716,
                pair_charge_dimensions=[2420]*3,charge_ranks=charges,charge_nullities=[2420-r for r in charges],
                six_sector_labels=['30','03','21-linear','21-harmonic','12-linear','12-harmonic'],pair_ranks=ranks)

def switching():
    vs=list(it.product(range(2),repeat=4))[1:];A=list(range(7));B=list(range(7,15))
    mask=lambda l:sum(1<<i for i in l)
    am,bm=mask(A),mask(B);allm=am|bm
    par=lambda a,b:(a&b).bit_count()%2
    span=lambda xs:{reduce(int.__xor__,[a for a,b in zip(xs,c) if b],0) for c in it.product(range(2),repeat=len(xs))}
    XA=[mask(i for i in A if vs[i][j]) for j in range(1,4)]+[mask(i for i in B if vs[i][j]) for j in range(1,4)]+[bm]
    ZA=XA;XB=[mask(i for i in range(15) if vs[i][j]) for j in range(4)]
    ZB={i for i in range(1<<15) if not any(par(i,j) for j in XB+[allm])}
    assert span(XB)<=span(XA) and span(ZA)<=ZB
    cx,cz=span(XB),span(ZA);assert len(cx)==16 and len(cz)==128
    logicalx,logicalz=am,7
    assert not any(par(logicalx,j) for j in ZB) and not any(par(logicalz,j) for j in XA) and par(logicalx,logicalz)
    counts=[]
    for w in (1,2,3):
        count=0
        for supp in it.combinations(range(15),w):
            for p in it.product((1,2,3),repeat=w):
                x=mask(i for i,a in zip(supp,p) if a&1);z=mask(i for i,a in zip(supp,p) if a&2)
                if not any(par(x,j) for j in cz) and not any(par(z,j) for j in cx) and (par(x,logicalz) or par(z,logicalx)):count+=1
        counts.append(count)
    assert counts==[0,0,49]
    # Pick extra X gauges and paired Z gauges with symplectic pairing identity.
    SX=set(cx);gx=[]
    for x in XA:
        if x not in SX:gx.append(x);SX|={x^v for v in SX}
    gz=[]
    for i in range(3):
        z=next(z for z in sorted(ZB) if [par(x,z) for x in gx]==[int(j==i) for j in range(3)])
        gz.append(z)
    assert len(span(ZA+gz))==1024
    # Direct wavefunction check of all eight forward and reverse outcomes.
    def state(xs,l):
        v=np.zeros(1<<15,complex)
        s=span(xs);v[[w^l for w in s]]=1/np.sqrt(len(s));return v
    ids=np.arange(1<<15);errs=[];probs=[]
    def apply(v,x,z):
        return v[ids^x]*np.array([(-1)**par(int(i),z) for i in ids])
    for l in (0,am):
        u=state(XA,l);target=state(XB,l)
        for bits in it.product(range(2),repeat=3):
            v=u.copy()
            for b,z in zip(bits,gz):v=(v+(-1)**b*apply(v,0,z))/2
            probs.append(float(np.vdot(v,v).real))
            for b,x in zip(bits,gx):
                if b:v=apply(v,x,0)
            errs.append(float(np.linalg.norm(v-target/np.sqrt(8))))
            v=target.copy()
            for b,x in zip(bits,gx):v=(v+(-1)**b*apply(v,x,0))/2
            for b,z in zip(bits,gz):
                if b:v=apply(v,0,z)
            errs.append(float(np.linalg.norm(v-u/np.sqrt(8))))
    assert max(errs)<1e-12 and max(abs(x-1/8) for x in probs)<1e-12
    # A: transversal H on first seven. B: transversal T yields T dagger.
    assert sorted(x.bit_count() for x in span(XB))==[0]+[8]*15
    assert sorted((x^am).bit_count() for x in span(XB))==[7]*15+[15]
    # Coherent conversion: U_i=(I-X_i Z_i)/sqrt2 takes +X gauge to +Z.
    def conv(v,reverse=False):
        for x,z in zip(gx,gz):
            v=(v+(1 if reverse else -1)*apply(apply(v,0,z),x,0))/np.sqrt(2)
        return v
    coherent=[]
    for l in (0,am):
        u=state(XA,l);v=state(XB,l)
        coherent+=[float(np.linalg.norm(conv(u)-v)),float(np.linalg.norm(conv(v,True)-u))]
    # One closed encoding path with H and Tdagger: 7 H, 3 gauge rotations,
    # 15 T, 3 inverse rotations. 29 history states, 5 encoded clock digits.
    V=np.column_stack([state(XA,0),state(XA,am)])
    W=V.copy();history=[W]
    for i in A:
        W=np.where(((ids>>i)&1)[:,None]==0,(W+W[ids^(1<<i)])/np.sqrt(2),
            (W[ids^(1<<i)]-W)/np.sqrt(2));history.append(W)
    for x,z in zip(gx,gz):
        W=np.column_stack([(W[:,j]-apply(apply(W[:,j],0,z),x,0))/np.sqrt(2) for j in range(2)]);history.append(W)
    for i in range(15):
        phase=np.exp(1j*np.pi/4*((ids>>i)&1))
        W=phase[:,None]*W;history.append(W)
    for x,z in zip(gx,gz):
        W=np.column_stack([(W[:,j]+apply(apply(W[:,j],0,z),x,0))/np.sqrt(2) for j in range(2)]);history.append(W)
    assert len(history)==29
    Z3=np.array([(-1)**par(int(i),logicalz) for i in ids])
    logical=sum(w.conj().T@(Z3[:,None]*w) for w in history)/29
    assert np.linalg.norm(logical-np.trace(logical)*np.eye(2)/2)>.01
    target=V@np.diag([1,np.exp(-1j*np.pi/4)])@np.array([[1,1],[1,-1]])/np.sqrt(2)
    closed_error=float(np.linalg.norm(W-target));assert max(coherent+[closed_error])<1e-12
    return dict(coherent_switch_error=max(coherent),closed_encoding_HTdagger_error=closed_error,
                history_states=29,protected_history=[50,1,3],path_gap=float(2-2*np.cos(np.pi/29)),
                gauge_rotation_weights=[(x|z).bit_count() for x,z in zip(gx,gz)],
                subsystem=[15,1,3,3],center_rank=11,gauge_rank=17,dressed_logical_counts=counts,
                X_gauges=gx,Z_gauges=gz,forward_reverse_logical_basis_checks=len(errs),max_switch_residual=max(errs),
                outcome_probability=probs[0],universal_ideal_gates=['H','S','CNOT','Tdagger'],
                circuit_level_fault_tolerance_tested=False)

def cyclic():
    def invbasis(shape,det):
        B=[]
        for a in it.product(*map(range,shape)):
            r=tuple(n-1-i for n,i in zip(shape,a))
            if a>r or (sum(a)+det)%2:continue
            x=np.zeros(shape,int);x[a]=1
            if a==r:
                if det:continue
            else:x[r]=(-1)**det
            B.append(x.ravel())
        return np.column_stack(B)
    E=invbasis((2,4),0);F0=invbasis((3,2,2),1);R=invbasis((3,2,2,3),1)
    def maps(e,f,r,route):
        top=np.zeros((3,2,2),int);bottom=np.zeros((2,4),int)
        for (a,b,c,d),val in np.ndenumerate(r):
            if route:b,c=c,b
            for l in range(2):top[a,c,l]+=val*e[b,l+d]
            for l in range(2):bottom[b,d+l]+=val*f[a,c,l]
        return np.r_[top.ravel(),bottom.ravel()]
    out=[]
    for a,b in [((1,0),(0,0,-1)),((1,1),(-1,-1,0)),((1,-1),(1,-1,0))]:
        e=(E@a).reshape(2,4);f=(F0@b).reshape(3,2,2)
        # Recheck the original diamond obstruction cancels.
        def cup(e,f,route):
            o=np.zeros((3,2,2,3),int)
            for (a,b,c),val in np.ndenumerate(f):
                for j,h in it.product(range(2),range(3)):
                    idx=(a,j,b,h) if not route else (a,b,j,h)
                    o[idx]+=val*e[j,h+c]
            return o
        assert np.any(cup(e,f,0)) and not np.any(cup(e,f,0)+cup(e,-f,1))
        M=np.column_stack([np.r_[maps(e,f,r.reshape(3,2,2,3),0),maps(e,-f,r.reshape(3,2,2,3),1)] for r in R.T])
        N=sp.Matrix(M);assert N.rank()==7
        basis=[list(map(int,v)) for v in N.nullspace()]
        assert all(not np.any(M@v) for v in basis)
        out.append(dict(top=list(a),lower=list(b),reverse_cup_rank=7,reverse_kernel=basis))
    return dict(reverse_arrow_dimension=9,cases=out,quadratic_obstructions_cancel=True,higher_Massey_products_checked=False,actual_cyclic_bundle_proved=False)

def geometry():
    R=[]
    for i,j in it.combinations(range(8),2):
        for a,b in it.product([-2,2],repeat=2):
            v=np.zeros(8,int);v[i]=a;v[j]=b;R.append(v)
    R += [np.array(v) for v in it.product([-1,1],repeat=8) if prod(v)==1]
    X=np.array([v for v in R if v[np.flatnonzero(v)[0]]>0])/np.sqrt(8)
    assert len(X)==120
    def rep(g):
        t=X@g@X.T;return (160*t**3-40*t)/120
    rng=np.random.default_rng(88)
    def rot():
        A=rng.normal(size=(8,8));return expm((A-A.T)/5)
    g,h,k=rot(),rot(),rot();G,H,K=map(rep,(g,h,k))
    er=[np.linalg.norm(G.T@G-np.eye(120)),np.linalg.norm(rep(g@h)-G@H)]
    v,w=rng.normal(size=(2,120))
    # Oriented edge from x to y, U maps fiber y into x.
    U=K;vp=G@v;wp=H@w;Up=G@U@H.T
    d=U@w-v;dp=Up@wp-vp
    er.append(np.linalg.norm(dp-G@d))
    # Covariant shifted Leibniz on tensor-valued section.
    a,b,c,e=rng.normal(size=(4,120))
    lhs=np.outer(U@b,U@e)-np.outer(a,c)
    rhs=np.outer(U@b-a,U@e)+np.outer(a,U@e-c)
    er.append(np.linalg.norm(lhs-rhs))
    # Ward identity: variation of edge action under independent left gauge.
    A=rng.normal(size=(8,8));A=A-A.T
    t=X@X.T;dt=X@A@X.T;L=(480*t*t-40)*dt/120
    assert np.linalg.norm(L+L.T)<1e-10
    matter=-d@(L@v);link=d@(L@U@w)
    er.append(abs(matter+link))
    # Nonabelian tetrahedral holonomy identity, all faces based at vertex 0.
    links={(i,j):rep(rot()) for i,j in it.combinations(range(4),2)}
    links.update({(j,i):u.T for (i,j),u in list(links.items())})
    def P(i,j,k):return links[i,j]@links[j,k]@links[k,i]
    bianchi=np.linalg.norm(P(0,1,2)@P(0,2,3)@P(0,3,1)-links[0,1]@P(1,2,3)@links[1,0])
    er.append(bianchi)
    # Full SO8 action exact, rather than only finite Weyl subgroup.
    assert max(er)<1e-9
    return dict(max_residual=float(max(er)),SO8_generator_count=28,edge_Ward_residual=float(abs(matter+link)),
                nonlinear_shifted_Leibniz=True,nonabelian_bianchi_residual=float(bianchi),spacetime_diffeomorphism_derived=False)

def capacity():
    # Unit vectors and normalized weights: trace frame operator m, rank<=N.
    # min Frobenius mismatch squared >= m^2/N-m.
    m=120
    bounds=[dict(lines=n,relative_Frobenius_squared=str(F(m,n)-1)) for n in [40,80,100,119,120]]
    return dict(bounds=bounds,minimum_d_above_two=8,next_known_exact_dimension=23,
                channels_ratio=str(F(comb(25,3),120)),spatial_dimension_derived=False)

if __name__=='__main__':
    print(json.dumps(dict(scattering=scattering(),switching=switching(),cyclic=cyclic(),geometry=geometry(),capacity=capacity()),indent=2))
