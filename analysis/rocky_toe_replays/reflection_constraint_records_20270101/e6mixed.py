"""Exact E6 cubic exchange, weak gauge route selector and two-height seesaw."""
import numpy as np,itertools as it,json
from itertools import product
from pathlib import Path
w=np.exp(2j*np.pi/3);r=np.arange(3)
chirp=np.array([w**((p*r*r+k*r)%3)/np.sqrt(3) for p,k in it.product([1,2],range(3))])
allrays=np.vstack([chirp,np.eye(3)])
D=np.diag([1/256,1/16,1]);rho=1/8
TL=np.array([2.8e-4,.0588,1.6,.307/.693,.561/.439,.022,.0296])
def Y(h):
    a,b,c=h
    return np.array([[9*a,c,b],[c,9*b,a],[b,a,9*c]])

def overlaps():
    V=np.array([(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)])
    e=list(it.combinations(range(4),2));E=np.array([V[i]-V[j] for i,j in e]).T
    star=[e.index((0,i)) for i in (1,2,3)];opp=[next(j for j,f in enumerate(e) if not set(f)&set(e[i])) for i in star];U0=np.linalg.qr(E.T)[0]
    def step(k):
        z=np.ones(6);z[k]=2;B=E*np.sqrt(z)
        s,U=np.linalg.eigh(-B.T@B)
        return (U*np.exp(-1j*s*np.pi/32))@U.T
    A=[step(star[(j+1)%3])@step(star[j])@U0 for j in range(3)]
    B=[step(opp[(j+1)%3])@step(opp[j])@U0 for j in range(3)]
    gram=lambda x,y:np.array([[np.linalg.det(a.conj().T@b) for b in y] for a in x])
    return gram(A,A),gram(A,B)

def polar(overlap):
    U,s,Vh=np.linalg.svd(overlap)
    return U@Vh,float(s[-1])

def wilson(path,frames):
    W=np.eye(3,dtype=complex);s=1.
    for i,j in zip(path,path[1:]+path[:1]):
        P,sj=polar(frames[j].conj().T@frames[i]);W=P@W;s=min(s,sj)
    return W,s

def loops(base):
    a,b=base;assert a>=6 and b<6
    k=b%3;p=b//3
    chirps=[3*p+(k+i)%3 for i in range(3)]
    conj=[3*(1-p)+(k+i)%3 for i in range(3)]
    coords=[6+(a-6+i)%3 for i in range(3)]
    b0=base
    # Six finite triangle/square loops defined by primitive cycle / chirality flip.
    return {
      'chirp_cycle':[(a,x) for x in chirps],
      'coordinate_cycle':[(x,b) for x in coords],
      'chirality_triangle':[b0,(a,conj[0]),(a,chirps[1])],
      'mixed_square':[b0,(coords[1],b),(coords[1],chirps[1]),(a,chirps[1])],
      'mixed_chirality_square':[b0,(coords[1],b),(coords[1],conj[0]),(a,conj[0])],
      'coordinate_chirp_diagonal':[b0,(coords[1],chirps[1]),(coords[2],chirps[2])],
      'coordinate_chirality_diagonal':[b0,(coords[1],conj[1]),(coords[2],conj[2])],
    }

def frames_from(X,W):
    f={}
    for a,b in product(range(9),repeat=2):
        H=np.concatenate([X[a]@D,rho*W[b]@D],axis=1)
        Q=np.linalg.qr(H.conj().T,mode='complete')[0][:,3:]
        assert np.linalg.norm(H@Q)<1e-12 and np.linalg.norm(Q.conj().T@Q-np.eye(3))<1e-12
        f[a,b]=Q
    return f

def route_set(base,frames):
    paths=loops(base);out={}
    for nm,p in paths.items():
        out[nm]=p
        out[nm+'_inverse']=[p[0],*p[:0:-1]]
    C=paths['chirp_cycle'];K=paths['coordinate_cycle']
    out['chirp_then_coordinate']=C+K
    out['coordinate_then_chirp']=K+C
    out['identity']=[base]
    mats={};cost={}
    for nm,p in out.items():
        if nm=='identity':
            mats[nm]=np.eye(3);cost[nm]=(0.,1.)
            continue
        M,s=wilson(p,frames);mats[nm]=M
        raw=np.eye(3,dtype=complex);geo=0.
        for i,j in zip(p,p[1:]+p[:1]):
            O=frames[j].conj().T@frames[i];raw=O@raw
            geo+=np.arccos(np.clip(np.linalg.svd(O,compute_uv=False)[-1],-1,1))
        cost[nm]=(float(geo),float(abs(np.linalg.det(raw))**2))
    return out,mats,cost

def quark_lepton_tables(X,W,XS,Q,ids,lam):
    a,b,k,l,m=ids
    down=D@np.concatenate([X[k]@D,W[l]@D],axis=1)@Q/np.sqrt(2)
    V,t,_=np.linalg.svd(down);U,s,_=np.linalg.svd(D@XS[m]@D);db=t[0]
    C=U[:,::-1].conj().T@V[:,::-1];J=abs(np.imag(C[0,0]*C[1,1]*C[0,1].conj()*C[1,0].conj()))
    targets=np.array([7e-6,.0036,9.5e-4,.019,.013,.225,.041,.0037,3e-5])
    qv=np.array([s[2]/s[0],s[1]/s[0],t[2]/t[0],t[1]/t[0],t[0]/s[0],abs(C[0,1]),abs(C[1,2]),abs(C[0,2]),J])
    assert ((qv>=targets/3)&(qv<=3*targets)).all()
    pairs=list(product(range(9),repeat=2));tables=np.array([(D@np.concatenate([X[i]@D,W[j]@D],axis=1)@Q).T/np.sqrt(2) for i,j in pairs])
    U,s,_=np.linalg.svd(tables);vals=np.array([s[:,2]/s[:,0],s[:,1]/s[:,0],s[:,0]/db]).T
    nvs=[];mats=[];sn=[];ind=[]
    for i,Xs in enumerate(XS):
        h=allrays[i];MR=D@(Xs+lam*np.outer(h,h))@D
        if np.linalg.cond(MR)>1e10:continue
        M=tables@np.linalg.solve(MR,tables.swapaxes(1,2))
        assert np.max(abs(M-M.swapaxes(1,2)))<1e-7
        un,sn0,_=np.linalg.svd(M);nvs.extend(un);mats.extend(M);sn.extend(sn0);ind.extend([(i,p) for p in pairs])
    return qv,U,s,vals,np.array(nvs),np.array(sn),np.array(mats),pairs,ind

def obs(U,s,vals,nvs,ss,mediator=False):
    C=U[:,None,:,::-1].conj().swapaxes(-1,-2)@nvs[None,:,:,::-1];P=abs(C)**2
    with np.errstate(divide='ignore',invalid='ignore'):
        o=np.stack([P[:,:,0,1]/P[:,:,0,0],P[:,:,1,2]/P[:,:,2,2],P[:,:,0,2],np.broadcast_to((ss[:,1]-ss[:,2])/(ss[:,0]-ss[:,2]),P.shape[:2])],axis=-1)
    rv=np.concatenate([np.broadcast_to(vals[:,None,:],o.shape[:2]+(3,)),o],axis=2)
    valid=np.isfinite(rv).all(-1)
    valid&=(np.min(abs(np.diff(s,axis=1))/s[:,:1],axis=1)[:,None]>1e-9)&(np.min(abs(np.diff(ss,axis=1))/np.maximum(ss[:,:1],1e-300),axis=1)[None,:]>1e-9)
    match=((rv>=TL/3)&(rv<=TL*3)).sum(-1)
    # Spurion traces normalize each positive family H matrix to unit trace.
    l=s[:,::-1]**2;l/=l.sum(1,keepdims=True)
    v=ss[:,::-1].copy();v/=v.sum(1,keepdims=True)
    trace=np.einsum('ai,abij,bj->ab',l,P,v)
    # off-diagonal interactions between H_l and H_n, exact conjugacy invariant.
    herm=(C*v[None,:,None,:])@C.conj().swapaxes(-1,-2)
    kappa=np.sum(abs(herm)**2*(l[:,:,None]-l[:,None,:])[:,None,:,:]**2,axis=(-2,-1))
    if mediator:
        Cmat=1j*(l[:,:,None]-l[:,None,:])[:,None,:,:]*herm
        eig=np.linalg.eigvalsh(Cmat)
        w2=eig**2
        # Negative of filled mediator vacuum energy; stable algebra.
        med1=np.sum(2*w2/(1+np.sqrt(1+4*w2)),axis=-1)
        med16=np.sum(2*w2/(16+np.sqrt(256+4*w2)),axis=-1)
    else:med1=med16=None
    return rv,valid,match,trace,kappa,med1,med16

def prep():
    A,B=overlaps();X=np.array([Y(h)*A for h in allrays]);W=np.array([Y(h)*B for h in allrays]);XS=(X+X.transpose(0,2,1))/2
    return X,W,XS,frames_from(X,W)

def idx(b,i,j):return b*9+3*i+j

def eps(p):return (-1)**sum(p[i]>p[j] for i,j in it.combinations(range(len(p)),2))

def cubic_tensor():
    terms={}
    for b in range(3):
        for p in it.permutations(range(3)):terms[tuple(idx(b,i,j) for i,j in enumerate(p))]=eps(p)
    for i,j,k in product(range(3),repeat=3):terms[(idx(0,i,j),idx(1,j,k),idx(2,k,i))]=-1
    C=np.zeros((27,27,27),int)
    for p,v in terms.items():
        for q in it.permutations(p):C[q]=v
    assert len(terms)==45 and np.count_nonzero(C)==270
    flat=C.reshape(27,-1)
    assert np.array_equal(flat@flat.T,10*np.eye(27,dtype=int))
    return C

def gauge_generator(t,axis):
    # Blocks L=(L,R), B=(R,C), C=(C,L) oriented 3-cycles.
    a=np.zeros((27,27),complex)
    for b,i,j in product(range(3),range(3),range(3)):
        M=np.zeros((3,3));M[i,j]=1
        val=t@M if b==axis else -M@t if (b+1)%3==axis else np.zeros((3,3))
        a[9*b:9*b+9,idx(b,i,j)]=val.ravel()
    return a

def su3gens():
    G=[]
    for i,j in it.combinations(range(3),2):
        A=np.zeros((3,3),complex);A[i,j]=A[j,i]=.5;B=np.zeros((3,3),complex);B[i,j]=-.5j;B[j,i]=.5j;G.extend([A,B])
    return G+[np.diag([1,-1,0])/2,np.diag([1,1,-2])/np.sqrt(12)]

def full_e6_root_check(C):
    from collections import defaultdict,Counter
    from fractions import Fraction
    from math import gcd,lcm
    import sympy as sp
    # Integer Cartan weights of (3,bar3,1) etc.
    u=np.array([[1,0],[0,1],[-1,-1]])
    weights=[]
    for b,i,j in product(range(3),repeat=3):
        w=np.zeros(6,dtype=int);w[2*b:2*b+2]=u[i]
        k=(b+1)%3;w[2*k:2*k+2]-=u[j];weights.append(w)
    groups=defaultdict(list)
    for i,j in product(range(27),repeat=2):
        groups[tuple(weights[i]-weights[j])].append((i,j))
    terms=[(q,int(C[q])) for q in it.combinations(range(27),3) if C[q]]
    roots={};cartan=0
    for w,cols in groups.items():
        eq=defaultdict(lambda:np.zeros(len(cols),dtype=int))
        for k,(i,j) in enumerate(cols):
            for q,v in terms:
                if i not in q:continue
                p=tuple(sorted(j if x==i else x for x in q));eq[p][k]+=v
        M=sp.Matrix(np.array(list(eq.values())).tolist())
        ns=M.nullspace()
        if not any(w):cartan=len(ns);continue
        assert len(ns)<=1
        if ns:
            v=ns[0];den=lcm(*(int(x.q) for x in v));vv=[int(x*den) for x in v];d=gcd(*vv);vv=[x//abs(d) for x in vv]
            E=np.zeros((27,27),dtype=int)
            for x,(i,j) in zip(vv,cols):E[i,j]=x
            roots[w]=E
    assert cartan==6 and len(roots)==72
    norms=Counter(int(np.sum(E*E)) for E in roots.values())
    assert norms=={6:72}
    # Opposite roots transpose up to sign; this gives actual Hermitian
    # compact root generators with the same normalization as SU3 ladders.
    for w,E in roots.items():
        F=roots[tuple(-np.array(w))];assert np.array_equal(E.T,F) or np.array_equal(E.T,-F)
    mixed=sum(sum(x!=0 for x in np.array(w).reshape(3,2).any(1))==3 for w in roots)
    # all 54 mixed roots act across three SU3 axes.
    assert mixed==54
    # Pairs from neutral singlets remain outside 27 channel under every root.
    p=[]
    for i,j in [(idx(0,2,1),idx(0,2,1)),(idx(0,2,1),idx(0,2,2)),(idx(0,2,2),idx(0,2,2))]:
        M=np.zeros((27,27),dtype=int);M[i,j]=M[j,i]=1;p.append(M)
    P=C.reshape(27,-1)
    checks=0
    for E in roots.values():
        for M in p:
            assert np.max(abs(P@(E@M+M@E.T).ravel()))==0;checks+=1
    return dict(weight_difference_groups=len(groups),cartan_dim=cartan,root_count=len(roots),mixed_root_count=int(mixed),root_norm_squared=dict(norms),full_stabilizer_dim=cartan+len(roots),neutral_pair_root_checks=checks)
def e6test():
    C=cubic_tensor();full=full_e6_root_check(C);res=[]
    for axis,t in product(range(3),su3gens()):
        G=gauge_generator(t,axis);assert abs(np.trace(G@G)-3)<1e-12
        # Infinitesimal invariance C(G .,. .)+...=0.
        d=np.einsum('ijk,ia->ajk',C,G)+np.einsum('ijk,jb->ibk',C,G)+np.einsum('ijk,kc->ijc',C,G)
        res.append(float(np.max(abs(d))));assert res[-1]<1e-12
    # Projector on the cubic 27 pair channel; valid on symmetric pair space.
    B=C.reshape(27,-1).astype(float)
    gram=B@B.T
    assert np.array_equal(gram,10*np.eye(27))
    P27=B.T@B/10
    assert np.linalg.norm(P27@P27-P27)<1e-12 and abs(np.trace(P27)-27)<1e-12
    pairs=[]
    NS=[idx(0,2,1),idx(0,2,2)]
    for a,b in [(NS[0],NS[0]),tuple(NS),(NS[1],NS[1])]:
        e=np.zeros((27,27));e[a,b]=e[b,a]=1;e/=np.linalg.norm(e);v=e.ravel()
        assert np.max(abs(P27@v))==0
        pairs.append(v)
    # Orthogonal symmetric pair complement has dim 378-27=351.
    # Neutral pair singlets all reside there: no cubic 27 exchange.
    # Hypercharge integers in units of 1/6, from native trinification chart.
    yl=np.array([-1,-1,2]);yr=np.array([-4,2,2])
    ell=[idx(0,0,1),idx(0,1,1)];E=idx(0,2,0);N=idx(0,2,2)
    Hd=idx(0,0,2);Hu=idx(0,1,0)
    assert [yl[i]-yr[j] for i,j in [(0,1),(1,1),(2,0),(2,2),(0,2),(1,0)]]==[-3,-3,6,0,-3,3]
    ee=C[ell,E,Hd];nn=C[ell,N,Hu]
    assert np.array_equal(abs(ee),[0,1]) and np.array_equal(abs(nn),[1,0])
    Pe=np.outer(ee,ee);Pn=np.outer(nn,nn);assert np.max(abs(Pe@Pn))==0
    T=np.zeros((3,3));T[0,1]=1
    L=gauge_generator(T,0)[np.ix_(ell,ell)]
    assert np.array_equal(L,[[0,1],[0,0]]) and np.array_equal(L@Pe@L.T,Pn)
    # Full neutral one-loop mass spectrum splits; A and B can be noncommuting
    # after a physical weak lift but free block commutator is zero identically.
    h=allrays[0];k=allrays[3];y=Y(h);z=Y(k)
    A=y@y.conj().T;K=z@z.conj().T
    M=np.kron(Pe,A);N0=np.kron(Pn,K);J=np.kron(L,np.eye(3))
    assert np.linalg.norm(M@N0)==0
    lifted=J@M@J.conj().T
    comm=np.linalg.norm(lifted@N0-N0@lifted)
    assert comm>1e-8
    MM=J@M@J.conj().T
    t1=np.trace(MM@MM@N0@N0).real;t2=np.trace(MM@N0@MM@N0).real
    assert abs(comm**2-2*(t1-t2))<1e-8
    # This quartic spurion difference is not a single weak exchange;
    # gauge Lie matrices carry no family tensor on their own.
    
    # Family-blind gauge polynomials/commutators act identity in family space.
    # Normalized neutral pair CG is identity on the symmetric pair test basis.
    # One combined conjugate height yields a rank-one species tensor and
    # full-rank family coefficients can only give 3 heavy masses.
    a=np.array([1/16,1.]);F=np.array([[2,1,0],[1,3,1],[0,1,2.]])
    M1=np.kron(np.outer(a,a),F)
    M2=np.kron(np.diag(a*a),F)
    rank1=int(np.linalg.matrix_rank(M1));rank2=int(np.linalg.matrix_rank(M2))
    assert rank1==3 and rank2==6
    return dict(full_e6=full,monomials=45,ordered_coefficients=270,cubic_contraction_norm=10,max_su3_cubic_residual=max(res),fundamental_trinification_index=3,symmetric_pair_dims=[27,351],neutral_pair_cubic_projection=[float(np.linalg.norm(P27@v)) for v in pairs],Y_ell=-.5,Y_E=1,Y_N=0,charged_tensor=ee.tolist(),neutral_tensor=nn.tolist(),weak_raising=L.real.tolist(),free_mixed_product_zero=True,weak_lift_commutator=float(comm),quartic_mixed_traces=[float(t1),float(t2)],single_height_species_rank=rank1,two_independent_height_rank=rank2)

def weak_kernel(a,b,Om):
    return a*b*(2*Om+a+b)/(Om*(Om+a)*(Om+b)*(Om+a+b))

def weak_exchange():
    X,W,XS,f=prep();out=[]
    for ids in [[8,0,3,6,1],[8,0,3,6,4],[8,2,2,6,3]]:
      base=tuple(ids[:2]);paths,Ws,cost=route_set(base,f);names=list(Ws)
      for lam in [0.,1.,9.]:
        qv,U,s,vals,nvs,sn,MM,pairs,ind=quark_lepton_tables(X,W,XS,f[base],ids,lam)
        data=[];scores={x:[] for x in [1.,16.]}
        a=s[:,::-1]/s[:,:1];b=sn[:,::-1]/sn[:,:1]
        for nm in names:
            V=Ws[nm].conj()@nvs;r,v,h,_,_,_,_=obs(U,s,vals,V,sn**2);data.append((r,v,h))
            P=abs(U[:,None,:,::-1].conj().swapaxes(-1,-2)@V[None,:,:,::-1])**2
            for Om in scores:
                # exact second-order two-W charge exchange kernel after
                # subtracting W-independent marginal terms.
                K=weak_kernel(a[:,None,:,None],b[None,:,None,:],Om)
                score=np.sum(P*K,axis=(-2,-1));scores[Om].append(score)
        matches=np.stack([z[2] for z in data]);valid=np.stack([z[1] for z in data])
        rows=[]
        for Om,score in scores.items():
            score=np.array(score);best=np.max(np.where(valid,score,-np.inf),axis=0)
            ties=valid&(abs(score-best[None])<1e-12)
            v=valid.any(0);yes=np.any(ties&(matches==7),axis=0);allpass=np.all(~ties|(matches==7),axis=0)
            rows.append(dict(Omega=Om,tested=int(v.sum()),optimistic_hits=int((yes&v).sum()),robust_hits=int((allpass&v).sum())))
        out.append(dict(ids=ids,lam=lam,selectors=rows))
    return out

def physical_weak_check():
    # Explicit 12-mode chiral-block toy, two charge oscillator modes.
    # Each e/n left component is in fundamental weak doublet, gauge current
    # only acts on left; full negative bands filled.
    a=np.array([.03,.2,1.]);b=np.array([.01,.17,1.4]);Om=1.3
    c,s=.8,.6
    R=np.array([[c,-s,0],[s,c,0],[0,0,1.]])
    M=np.block([[np.zeros((3,3)),np.diag(a)],[np.diag(a),np.zeros((3,3))]])
    K=np.block([[np.zeros((3,3)),R@np.diag(b)],[np.diag(b)@R.T,np.zeros((3,3))]])
    Z=np.zeros((6,6));H=np.block([[M,Z],[Z,K]]);ev,V=np.linalg.eigh(H)
    J=np.zeros((12,12));J[:3,6:9]=np.eye(3)
    Pm=ev<0;Pp=ev>0;v1=V[:,Pp].conj().T@J@V[:,Pm];v2=V[:,Pp].conj().T@J.T@V[:,Pm]
    D=Om+ev[Pp,None]-ev[None,Pm]
    direct=-np.sum((abs(v1)**2+abs(v2)**2)/D)
    theory=-.5*np.sum(abs(R)**2/(Om+a[:,None]+b[None,:]))
    assert abs(direct-theory)<1e-12
    # Rearrangement check across arbitrary unitary perturbations.
    rng=np.random.default_rng(2027)
    eq=.5*np.sum(1/(Om+a+b));low=.5*np.sum(1/(Om+a+b[::-1]))
    errors=[]
    for j in range(100):
        U=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]
        E=.5*np.sum(abs(U)**2/(Om+a[:,None]+b[None,:]))
        assert low-1e-12<=E<=eq+1e-12
        errors.append(float(E))
    return dict(direct_energy=float(direct),theory=float(theory),best_aligned_energy=-float(eq),opposite_energy=-float(low),random_pair_checks=100)

def neutral_scale():
    # Replay the actual Pass13179 two-height ansatz with shared RNG, explicit
    # right-depth factorization and direct SVD, not a full 2.4m cloud run.
    def sample(seed,T,ratio=16.,h1=1.2e16,lam=1.,planck=2.435e18):
        rg=np.random.default_rng(seed)
        def g(*z):return (rg.normal(size=(T,)+z)+1j*rg.normal(size=(T,)+z))/np.sqrt(2)
        v=(1/16)**np.array([2.,1,0]);Q=v[:,None]*v[None,:];sy=lambda a:(a+a.transpose(0,2,1))/np.sqrt(2)
        up=sy(g(3,3))*Q
        ew=85/np.median(np.linalg.svd(up,compute_uv=False)[:,0])
        h=np.concatenate([g(3,3)*Q/ratio,g(3,3)*Q],2)
        NL=np.linalg.qr(h.conj().transpose(0,2,1),'complete')[0][:,:,3:]
        lep=(np.concatenate([g(3,3)*Q,g(3,3)*Q],2)/np.sqrt(2)@NL).transpose(0,2,1)
        # Dirac right-depth cancellation exact; g family table before depths.
        G=np.zeros((T,6,6),complex);G[:,:3,:3]=g(3,3);G[:,3:,3:]=g(3,3)
        F=sy(g(6,6));vv=np.tile(v,2);R=np.array([ratio]*3+[1.]*3)
        b=(NL.transpose(0,2,1)*vv)@G.transpose(0,2,1)*R
        pref=ew**2*planck/(lam*h1**2)
        nu=pref*(b@np.linalg.solve(F,b.transpose(0,2,1)))
        # Check explicit original formula against factorization.
        di=ew*(G*vv[:,None]*vv[None,:]@NL).transpose(0,2,1)
        vvfull=vv/R*h1
        M=lam*F*vvfull[:,None]*vvfull[None,:]/planck
        sc=1/np.sqrt(vvfull);S=sc[:,None]*sc[None,:]
        original=(di*sc)@np.linalg.solve(M*S,(di*sc).transpose(0,2,1))
        err=float(np.max(np.linalg.norm(nu-original,axis=(1,2))/np.linalg.norm(nu,axis=(1,2))));assert err<1e-10
        U,s,_=np.linalg.svd(lep);N,sn,_=np.linalg.svd(nu)
        P=abs(U[:,:,::-1].conj().transpose(0,2,1)@N[:,:,::-1])**2
        gap=(sn[:,1]**2-sn[:,2]**2)/(sn[:,0]**2-sn[:,2]**2)
        atm=1e9*np.sqrt(sn[:,0]**2-sn[:,2]**2)
        L=np.log(np.stack([P[:,0,1]/P[:,0,0],P[:,1,2]/P[:,2,2],P[:,0,2],gap],axis=1))
        target=np.log([.307/.693,.561/.439,.022,.0296])
        logw=-.5*np.sum(((L-target)/.4)**2,axis=1)
        # Stable conditional distribution given four measured shape values.
        weights=np.exp(logw-logw.max());weights/=weights.sum()
        order=np.argsort(atm);cum=np.cumsum(weights[order])
        q=np.interp([.05,.5,.95],cum,atm[order])
        return atm,dict(ratio=ratio,h1=h1,lam=lam,ew_calibration=float(ew),factorization_error=err,unconditional=np.percentile(atm,[5,50,95]).tolist(),conditioned=q.tolist(),effective_draws=float(1/np.sum(weights**2)))
    a,r=sample(13179,12000);b,s=sample(13179,12000,h1=6e15);c,t=sample(13179,12000,lam=2.)
    assert np.max(abs(b/a-4))<1e-12 and np.max(abs(c/a-.5))<1e-12
    _,u=sample(13179,12000,ratio=8.);_,v=sample(13179,12000,ratio=1.)
    return dict(draws_each=12000,cases=[r,s,t,u,v],reduced_planck_scale_supplied=True,h1_halving_factor=4,lambda_doubling_factor=.5)

def main():
    out=dict(cubic=e6test(),weak_check=physical_weak_check(),weak_select=weak_exchange(),pass13179=neutral_scale())
    print(out,flush=True);Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=="__main__":main()
