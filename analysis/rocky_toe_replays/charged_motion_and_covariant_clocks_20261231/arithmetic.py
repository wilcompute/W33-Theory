"""Actual 103 exceptional law matter response and continuously protected charges."""
from itertools import product,combinations,permutations
from collections import Counter
from fractions import Fraction as Q
import numpy as np
import sympy as sp
import json
EDGES=list(combinations(range(5),2))
def rootdata():
    base=list(combinations(range(4),2));labels={}
    for i,e in enumerate(base):labels[e]=np.eye(6,dtype=int)[i if i<3 else 8-i]
    for i in range(4):labels[i,4]=sum(labels[e]for e in base if i in e)%2
    reps=[sum(1<<i for i in I)for I in combinations(range(7),4)]
    def choose(S):
        if len(S)==6:return S
        for r in reps:
            if all(((r&t).bit_count()%2)==(j==len(S)-3)for j,t in enumerate(S)):
                ans=choose(S+[r])
                if ans:return ans
    basis=choose([])
    def root(v):
        m=0
        for j in range(6):
            if v[j]:m^=basis[j]
        if m.bit_count()>4:m^=255
        J=[i for i in range(8)if m>>i&1]
        if len(J)==2:return 2*(np.eye(8,dtype=int)[J[0]]-np.eye(8,dtype=int)[J[1]])
        return np.array([1 if i in J else -1 for i in range(8)],int)
    R=np.array([root(labels[e])for e in EDGES])
    assert np.array_equal(abs(R@R.T)//4,np.array([[2 if e==f else int(not set(e)&set(f))for f in EDGES]for e in EDGES]))
    def closure(S):
        A={tuple(x)for x in S}|{tuple(-x)for x in S}
        while True:
            B=np.array(sorted(A));N=set(A)
            for r in B:N.update(map(tuple,B-(B@r//4)[:,None]*r))
            if N==A:return B
            A=N
    A=closure(R);assert len(A)==72
    U=[]
    for i,j in combinations(range(8),2):
        v=2*(np.eye(8,dtype=int)[i]-np.eye(8,dtype=int)[j]);U.extend([v,-v])
    for S in combinations(range(8),4):U.append(np.array([1 if i in S else -1 for i in range(8)]))
    null=sp.Matrix(R).nullspace();N=np.array([np.array(v*sp.ilcm(*[x.q for x in v]),dtype=int).ravel()for v in null])
    v=next(v for v in U if np.any(N@v))
    W=np.array([u for u in U if np.array_equal(N@u,N@v)])
    assert len(W)==27 and not np.any(W@R.T%4)
    return R,A,W,closure
def main():
    R,A,W,closure=rootdata()
    idx={tuple(r):i for i,r in enumerate(A)};wi={tuple(w):i for i,w in enumerate(W)}
    ip=A@A.T//4
    planes=set()
    for i,j in product(range(72),repeat=2):
        if ip[i,j]==-1:
            k=idx[tuple(-A[i]-A[j])]
            planes.add(frozenset([i,j,k,idx[tuple(-A[i])],idx[tuple(-A[j])],idx[tuple(-A[k])]]))
    planes=list(planes)
    def ort(a,b):return not ip[np.ix_(sorted(a),sorted(b))].any()
    S=set()
    for a in planes:
        near=[b for b in planes if ort(a,b)]
        for b,c in combinations(near,2):
            if ort(b,c):S.add(a|b|c)
    S=sorted(S,key=sorted);assert len(S)==40
    pos=[r for r in A if next(x for x in r if x)>0];assert len(pos)==36
    S2=[frozenset(i for i,r in enumerate(A)if r@v==0 or abs(r@v)==8)for v in pos]
    S3=[frozenset(i for i,r in enumerate(A)if r@w==0)for w in W]
    assert len(set(S2))==36 and all(len(s)==32 for s in S2)and len(set(S3))==27 and all(len(s)==40 for s in S3)
    SS=S+S2+S3
    perms=np.array([[idx[tuple(v-(v@r//4)*r)]for v in A]for r in R])
    wp=np.array([[wi[tuple(v-(v@r//4)*r)]for v in W]for r in R])
    si={s:i for i,s in enumerate(SS)}
    pp=np.array([[si[frozenset(p[list(s)])]for s in SS]for p in perms])
    wt=np.array([2 if 4 not in e else 1 for e in EDGES],int)
    assert sum(wt)==16
    mu=np.array([sum(wt*(pp[:,i]!=i))for i in range(103)])
    mins=[int(mu[s].min())for s in [slice(0,40),slice(40,76),slice(76,None)]];assert mins==[4,4,6]

    # Actual full compact Casimir on minuscule weight basis with
    # orthonormal Cartan in the standard long-root squared=2 metric.
    energies=[];rootenergies=[];active_counts=[]
    for s in SS:
        rs=A[list(s)];dim=rs.shape[0]+(5 if len(s)==40 else 6)
        # projection to root span via exact independent rows.
        rows=list(sp.Matrix(rs.T).rref()[1])
        B=sp.Matrix(rs[rows].tolist()); WW=sp.Matrix(W.tolist())
        proj=WW*B.T*(B*B.T).inv()*B*WW.T/4
        counts=np.count_nonzero(W@rs.T,axis=1)//2
        active_counts.append([int(x)for x in counts])
        rh=[Q(int(c)*27,int(sum(counts)))for c in counts];rootenergies.append(rh)
        vals=[Q(proj[i,i])+int(counts[i])for i in range(27)]
        H=[v*Q(9,2*dim)for v in vals]
        assert sum(H)==27
        energies.append(H)

    spec=[Counter(energies[j])for j in [0,40,76]]
    assert spec==[Counter({Q(1):27}),Counter({Q(21,19):15,Q(33,38):12}),Counter({Q(9,8):16,Q(9,10):10,Q(0):1})]
    assert all(Counter(e)==spec[0 if j<40 else 1 if j<76 else 2]for j,e in enumerate(energies))
    tet=next(j for j in range(40)if mu[j]==4)
    assert SS[tet]==frozenset(idx[tuple(r)]for r in closure(R[[i for i,e in enumerate(EDGES)if 4 not in e]]))
    # Exact corrected parallel spectral factor (16 times transition).
    T40=sum(w*np.eye(40,dtype=int)[p[:40]]for w,p in zip(wt,pp))
    poly=sp.Matrix(T40.tolist()).charpoly().as_poly()
    x=poly.gens[0];factor=sp.Poly(x**4-20*x**3+44*x**2+800*x-2496,x)
    assert poly.rem(factor).is_zero
    l2=float(np.linalg.eigvalsh(T40)[-2]/16)
    assert abs(l2-.81649651)<1e-7 and abs(l2*l2-2/3)>1e-9
    # Actual jointly retained branch cost and the Bell test on matter.
    keep=pp==np.arange(103)[None,:]
    p6=np.sum(wt[:,None]*keep*((wt==2)[:,None]),axis=0)
    p8=np.sum(wt[:,None]*keep*((wt==1)[:,None]),axis=0)
    assert np.array_equal(p6+p8,16-mu)
    assert (p6[tet],p8[tet])==(12,0)
    ties=[i for i in range(40,76)if mu[i]==4]
    assert len(ties)==6 and all(p8[i]>0 for i in ties)
    # For any nonzero g before first A5 revival, its Bell factor is <1.
    # Exact A5 two-energy difference 9/38: U(2g) revival at g=38*pi/9.
    score=[]
    for g in [.1,.5,1,2,4,8,12]:
        f=np.array([abs(np.mean(np.exp(-2j*g*np.array(list(map(float,H))))))**2 for H in energies])
        S=(p6+p8*f)/16
        assert S[tet]>max(np.delete(S,tet))
        score.append([g,float(S[tet]),float(max(np.delete(S,tet)))])

    rsp=[Counter(rootenergies[j])for j in [0,40,76]]
    assert rsp==[Counter({Q(1):27}),Counter({Q(9,8):15,Q(27,32):12}),Counter({Q(9,8):16,Q(9,10):10,Q(0):1})]
    assert all(Counter(e)==rsp[0 if j<40 else 1 if j<76 else 2]for j,e in enumerate(rootenergies))
    rscores=[]
    for g in [.1,.5,1,2,4,8,10]:
        f=np.array([abs(np.mean(np.exp(-2j*g*np.array(list(map(float,H))))))**2 for H in rootenergies])
        zscore=(p6+p8*f)/16
        assert zscore[tet]>max(np.delete(zscore,tet))
        rscores.append([g,float(zscore[tet]),float(max(np.delete(zscore,tet)))])
    # Microscopic root-address reservoir. H = [[0,V†],[V,Delta I]],
    # V has independent root-address rows h X_r. Exact singular values
    # squared h² c_w, with c_w the actual moved-root count.
    micro=[];Delta=1.;h=.13
    for j in [tet,40,76]:
        rr=[r for r in A[list(SS[j])]if next(x for x in r if x)>0]
        blocks=[]
        for r in rr:
            X=np.zeros((27,27),int)
            for i,w in enumerate(W):
                if w@r:
                    k=wi[tuple(w-(w@r//4)*r)];X[k,i]=1
            assert np.array_equal(X,X.T) and np.array_equal(X@X,np.diag(np.diag(X@X)))
            assert np.trace(X@X)==12
            blocks.append(X)
        V=h*np.vstack(blocks)
        c=np.array(active_counts[j])
        assert np.max(abs(V.T@V-h*h*np.diag(c)))<1e-13
        H=np.block([[np.zeros((27,27)),V.T],[V,Delta*np.eye(V.shape[0])]])
        ev=np.linalg.eigvalsh(H)[:27]
        pred=np.sort((Delta-np.sqrt(Delta*Delta+4*h*h*c))/2)
        err=float(np.max(abs(ev-pred)));assert err<1e-11
        micro.append(dict(family=0 if j<40 else 1 if j<76 else 2,full_matrix_dimension=len(H),active_count_histogram=dict(Counter(map(int,c))),dressed_spectrum=[float(x)for x in pred],ED_residual=err))
    # Root-blind charge and continuous exchange path census.
    Eix={e:i for i,e in enumerate(EDGES)}
    basis=[Eix[e]for e in [(0,1),(2,3),(0,2),(1,3),(0,3),(1,2)]]
    C=sp.Matrix((W@R[basis].T//4).tolist())
    paths={tuple(sorted(Eix[tuple(sorted(e))]for e in zip(p,p[1:])))for t in combinations(range(5),4)for p in permutations(t)}
    actual={s for s in combinations(range(10),3)if len(closure(R[list(s)]))==8 and np.linalg.matrix_rank(R[list(s)])==3}
    assert paths==actual and len(paths)==60
    def counts(q):return Counter(str(v)for v in q)
    check=0;allY=[];sincensus=Counter();neutral_roots=Counter();yhist=None
    for t in combinations(range(5),4):
        for p in permutations(t):
            if p>p[::-1]:continue
            a,b,c,d=p
            ep=[Eix[tuple(sorted(e))]for e in zip(p,p[1:])]
            U=sp.Matrix.hstack(*sp.Matrix((R[ep]@R[basis].T//4).tolist()).nullspace())
            assert U.shape==(6,3)
            L=C@U
            z=sp.Matrix(sp.symbols("z:3"));q=L*z
            m2=sum(v*v for v in q);m3=sum(v**3 for v in q);m4=sum(v**4 for v in q)
            assert sp.expand(sum(q))==0 and sp.expand(m3)==0 and sp.expand(12*m4-m2*m2)==0
            # Polarized trace of cubic yields mixed anomaly cancellation
            # for every charge vector in the path centralizer.
            for root in ep:
                tr=sum(v*int(w@R[root]//4)**2 for v,w in zip(q,W))
                assert sp.expand(tr)==0
            sing=[i for i in range(27)if all(wp[j,i]==i for j in ep)]
            assert len(sing)==3
            for extra in [(a,c),(b,d)]:
                j=Eix[tuple(sorted(extra))]
                pair=[i for i in sing if wp[j,i]!=i];other=[i for i in sing if i not in pair]
                assert len(pair)==2 and len(other)==1
                row=sp.Matrix((R[j]@R[basis].T//4).tolist()).T@U
                Y=sp.Matrix.vstack(row,L[pair[0],:]).nullspace()
                assert len(Y)==1
                yy=Y[0]/(L[other[0],:]@Y[0])[0]
                y=L*yy
                assert sum(y)==0 and sum(v**3 for v in y)==0 and sum(v*v for v in y)==5
                assert sum(v**4 for v in y)==sp.Rational(25,12)
                assert sum(v**6 for v in y)==sp.Rational(1775,1296)
                t3=[Q(int(w@R[ep[1]]//4),2)for w in W]
                assert sum(v*v for v in t3)==3
                sincensus[str(Q(3,8))]+=1
                qroot=sp.Matrix((A@R[basis].T//4).tolist())*U*yy
                neutral_roots[sum(v==0 for v in qroot)]+=1
                for r in closure(R[ep+[j]]):
                    for i,w in enumerate(W):
                        if (w@r)//4==-1:
                            j0=wi[tuple(w+r)]
                            assert y[i]==y[j0]
                            check+=1
                # Sixth moment is not stationary at standard Y with fixed
                # quadratic norm, so generic weak unobserved phase-noise
                # coherence cannot choose the desired direction.
                m6=sum(v**6 for v in q)
                g2=sp.Matrix([sp.diff(m2,t).subs(dict(zip(z,yy)))for t in z])
                g6=sp.Matrix([sp.diff(m6,t).subs(dict(zip(z,yy)))for t in z])
                assert g2.cross(g6)!=sp.zeros(3,1)
                allY.append(tuple(map(str,y)))
                if yhist is None:yhist=counts(y)
    assert len(allY)==120
    # Specific parallel convention to freeze an interpretable certificate.
    ep=[Eix[e]for e in [(0,1),(2,3),(0,2)]]
    U=sp.Matrix.hstack(*sp.Matrix((R[ep]@R[basis].T//4).tolist()).nullspace());L=C@U
    z=sp.Matrix(sp.symbols('x:3'));q=L*z;M=[sum(v**n for v in q)for n in range(1,7)]
    yy=sp.Matrix([sp.Rational(1,3),sp.Rational(1,3),sp.Rational(-2,3)])
    s=dict(zip(z,yy));g2=sp.Matrix([sp.diff(M[1],t).subs(s)for t in z]);g6=sp.Matrix([sp.diff(M[5],t).subs(s)for t in z]);v=sp.Matrix([2,0,1])
    assert (g2.T@v)[0]==0 and (g6.T@v)[0]==sp.Rational(10,3)
    return dict(root_count=len(A),weight_count=len(W),family_mutation_minima_over16=mins,
        family_mutation_histograms=[dict(Counter(map(int,mu[s])))for s in [slice(0,40),slice(40,76),slice(76,None)]],
        normalized_root_activity_spectra=[{str(k):v for k,v in sorted(s.items())}for s in rsp],joint_root_clock_score_samples=rscores,microscopic_root_address_reservoir_sample=micro,normalized_Casimir_spectra=[{str(k):v for k,v in sorted(s.items())}for s in spec],
        short_tetrahedron=tet,retained_short_long_over16_tetrahedron=[int(p6[tet]),int(p8[tet])],
        retained_short_long_over16_best_A5=[[i,int(p6[i]),int(p8[i])]for i in ties],joint_clock_score_samples=score,
        corrected_parallel_quartic_factor=[1,-20,44,800,-2496],corrected_parallel_lambda2=l2,
        path_count=len(paths),hypercharge_candidates=len(allY),unique_charge_vectors=len(set(allY)),continuous_root_exchange_checks=check,
        hypercharge_sin2_histogram=dict(sincensus),hypercharge_neutral_root_count_histogram=dict(neutral_roots),
        example_charge_histogram=dict(yhist),cartan_charge_matrix=[[str(u)for u in row]for row in L.tolist()],
        example_Y_coords=list(map(str,yy)),example_grad2=list(map(str,g2)),example_grad6=list(map(str,g6)),example_tangent_6th_derivative="10/3",
        charge_moment_polynomials=[str(sp.factor(m))for m in M])
if __name__=='__main__':print(json.dumps(main(),indent=2,sort_keys=True))
