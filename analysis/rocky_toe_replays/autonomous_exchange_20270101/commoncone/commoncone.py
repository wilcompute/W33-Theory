"""Compact photon twist and winding-diffusion certificates; standalone.
Geometry/positive proxy helpers adapted from previous isophoton.py."""
import itertools as it, math, json
from fractions import Fraction as F
from pathlib import Path
from collections import Counter
import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh,cg,LinearOperator,expm_multiply
from scipy.sparse.csgraph import breadth_first_order,connected_components
from scipy.linalg import eigh
def sqrt_upper(x, digits=14):
    """Exact rational upper sqrt rounded upward on rational lattice."""
    assert x>=0
    q=10**digits
    n=(x.numerator*q*q+x.denominator-1)//x.denominator
    a=math.isqrt(n)
    return F(a+(a*a<n),q)

def dot(a,b):
    return sum(int(x)*int(y) for x,y in zip(a,b))

def certificate(M,w):
    """M=2H integer stoquastic, positive integer vector w exactly."""
    n=len(w);ww=dot(w,w);mw=M@w
    # max entry <= nlinks+K*plaquette degree times max(w), safely int64
    imin=min(range(n),key=lambda i:F(int(mw[i]),int(w[i])))
    E_lo=F(int(mw[imin]),int(w[imin]))
    E_u=F(dot(w,mw),ww)
    assert all(int(mw[i])*E_lo.denominator>=int(w[i])*E_lo.numerator for i in range(n))
    root=int(np.argmax(w))
    G=M.copy();G.setdiag(0);G.eliminate_zeros()
    order,par=breadth_first_order(G,root,directed=False,return_predecessors=True)
    assert len(order)==n and order[0]==root
    depth=[0]*n
    for i in order[1:]:
        depth[i]=depth[par[i]]+1
    load=[int(w[i])**2*depth[i] for i in range(n)]
    maxC=F(0)
    for i in order[:0:-1]:
        p=int(par[i]);c=-int(G[i,p])*int(w[i])*int(w[p])
        assert c>0
        maxC=max(maxC,F(load[i],c))
        load[p]+=load[i]
    # ground transform weighted Dirichlet λ1≥1/C; Weyl shifts by E_lo
    gap=1/maxC
    E1lo=E_lo+gap
    if E1lo<=E_u:raise RuntimeError(('weak certificate',float(gap),float(E_u-E_lo),int(min(w))))
    # Rayleigh residual squared, exact
    ep,eq=E_u.numerator,E_u.denominator
    res=sum((int(a)*eq-int(b)*ep)**2 for a,b in zip(mw,w))
    r=sqrt_upper(F(res,ww*eq**2))
    sinbound=r/(E1lo-E_u)
    # sqrt(2) sin θ bounds Euclidean norm difference for positive overlap
    vecerr=F(14142135623731,10**13)*sinbound
    return dict(E_lo=E_lo,E_u=E_u,E1lo=E1lo,gap=gap,vecerr=vecerr,res=r,ww=ww,minw=int(min(w)),maxdepth=max(depth))

def net_geometry():
    V=list(it.product(range(2),repeat=3))
    ed=[(i,j) for i,j in it.combinations(range(8),2) if sum(a!=b for a,b in zip(V[i],V[j]))==1]
    B=np.zeros((8,12),int)
    for k,(a,b) in enumerate(ed):B[a,k]=1;B[b,k]=-1
    tree=[];root=list(range(8))
    def rt(i):
        while root[i]!=i:i=root[i]
        return i
    for k,(a,b) in enumerate(ed):
        if rt(a)!=rt(b):tree.append(k);root[rt(a)]=rt(b)
    cot=[i for i in range(12) if i not in tree];assert len(cot)==5
    d=np.zeros((5**5,12),int);d[:,cot]=np.array(list(it.product(range(-2,3),repeat=5)))
    d[:,tree]=np.rint(np.linalg.solve(B[:-1,tree],-(B[:-1,cot]@d[:,cot].T)).T).astype(int)
    d=d[np.max(abs(d),axis=1)<=2]
    assert np.max(abs(d@B.T))==0 and len(d)==767
    axes=[next(i for i,(a,b) in enumerate(zip(V[x],V[y])) if a!=b) for x,y in ed]
    ai=[[i for i,x in enumerate(axes) if x==a] for a in range(3)]
    # Each net d has E_a-E_b=d. Both directed edges are physical links.
    eid={}
    B2=np.zeros((8,24),int)
    for i,(a,b) in enumerate(ed):
        eid[(a,axes[i])]=2*i;eid[(b,axes[i])]=2*i+1
        B2[a,2*i]=B2[b,2*i+1]=1;B2[b,2*i]=B2[a,2*i+1]=-1
    C=[];Paxes=[]
    for x,v in enumerate(V):
        for a,b in it.combinations(range(3),2):
            u=list(v);u[a]^=1;xa=V.index(tuple(u));u[b]^=1;xab=V.index(tuple(u));u[a]^=1;xb=V.index(tuple(u))
            c=np.zeros(24,int)
            c[eid[(x,a)]]=1;c[eid[(xa,b)]]=1;c[eid[(xb,a)]]=-1;c[eid[(x,b)]]=-1
            assert np.count_nonzero(c)==4
            C.append(c);Paxes.append([x,a,b])
    C=np.array(C);assert np.max(abs(B2@C.T))==0
    W=np.zeros((3,24),int)
    for a in range(3):W[a,2*np.array(ai[a])]=1
    assert np.max(abs(W@C.T))==0
    return V,ed,axes,ai,d,B2,C,W

def axis_options(z,ids):
    rows=[]
    for a in it.product(*[[x for x in range(-1,2) if -1<=x-int(z[i])<=1] for i in ids]):
        rows.append((sum(a),tuple(a)))
    return rows

def census(data):
    V,ed,axes,ai,d,B,C,W=data
    cnt=Counter()
    for z in d:
        aa=[Counter(w for w,_ in axis_options(z,ids)) for ids in ai]
        for a,b,c in it.product(*[list(x) for x in aa]):cnt[(a,b,c)]+=aa[0][a]*aa[1][b]*aa[2][c]
    assert sum(cnt.values())==5756661 and cnt[(0,0,0)]==146343 and cnt[(1,0,0)]==111264
    # sign and permutation cubic symmetries (all sectors)
    for z,n in cnt.items():
        assert all(cnt[t]==n for t in set(it.permutations(z)))
        for s in it.product([-1,1],repeat=3):assert cnt[tuple(x*y for x,y in zip(z,s))]==n
    return cnt

def sector(data,target,cnt):
    V,ed,axes,ai,d,B,C,W=data
    rows=[]
    for z in d:
        aa=[np.array([q for w,q in axis_options(z,ids) if w==t],dtype=np.int8) for ids,t in zip(ai,target)]
        if any(len(x)==0 for x in aa):continue
        a=np.zeros((len(aa[0])*len(aa[1])*len(aa[2]),12),np.int8)
        a[:,ai[0]]=np.repeat(aa[0],len(aa[1])*len(aa[2]),axis=0)
        a[:,ai[1]]=np.tile(np.repeat(aa[1],len(aa[2]),axis=0),(len(aa[0]),1))
        a[:,ai[2]]=np.tile(aa[2],(len(aa[0])*len(aa[1]),1))
        x=np.empty((len(a),24),np.int8);x[:,::2]=a;x[:,1::2]=a-z[None];rows.append(x)
    E=np.concatenate(rows);assert len(E)==cnt[tuple(target)]
    assert np.max(abs(E@B.T))==0 and np.max(abs(E@W.T-np.array(target)))==0
    pow3=3**np.arange(24,dtype=np.int64);code=(E.astype(np.int64)+1)@pow3
    order=np.argsort(code);code=code[order];E=E[order]
    assert len(np.unique(code))==len(E)
    rr=[];cc=[];pla=[]
    for c in C:
        loc=np.nonzero(c)[0]
        valid=np.where(np.all(abs(E[:,loc]+c[loc])<=1,axis=1))[0]
        target=code[valid]+int(c@pow3)
        i=np.searchsorted(code,target);assert np.array_equal(code[i],target)
        rr.append(i.astype(np.int32));cc.append(valid.astype(np.int32));pla.append((i,valid))
    rows=np.concatenate(rr);cols=np.concatenate(cc)
    P=coo_matrix((-np.ones(len(rows),dtype=np.int64),(rows,cols)),shape=(len(E),len(E))).tocsr();P=P+P.T
    D=diags(np.sum(E.astype(np.int16)**2,axis=1)).astype(np.int64).tocsr()
    nc,labels=connected_components(P,directed=False)
    counts=np.bincount(labels)
    return E,C,D,P,pla,labels,counts

def block_certificate(M):
    if M.shape[0]==1:
        e=F(int(M[0,0]));return dict(E_lo=e,E_u=e,E1lo=e,gap=F(0),vecerr=F(0),res=F(0),ww=1),np.ones(1,np.int64)
    n=M.shape[0];vals,V=eigsh(M.astype(float),k=1,which='SA',tol=2e-13,v0=np.ones(n))
    w=V[:,0];w=w if w.sum()>0 else -w
    # Positivity is Perron–Frobenius within graph component.
    assert w.min()>0,(n,w.min())
    w=np.rint(w/w.max()*1e14).astype(np.int64);assert min(w)>0
    rownorm=int(np.max(np.asarray(abs(M).sum(axis=1))))
    assert int(max(w))*rownorm < 2**63
    gc=certificate(M,w)
    return gc,w

def periodic_probe(C):
    H=C.T@C
    val,vec=eigh(H);rounded=np.rint(val).astype(int)
    assert np.max(abs(val-rounded))<1e-9
    vals,counts=np.unique(rounded,return_counts=True)
    assert dict(zip(vals,counts))=={0:10,4:6,8:6,12:2}
    # Select exact integral transverse mode x-directed alternating in y;
    # choose field with same oriented x direction on both antiparallel directed
    # link labels (these are oriented along periodic positive x).
    V,ed,axes,*_=net_geometry()
    a=np.array([(-1)**V[x][1] if axis==0 else 0 for (u,v),axis in zip(ed,axes) for x in (u,v)])
    assert int(a@a)==8 and np.array_equal(H@a,4*a)
    return a,dict(zip(map(str,vals.tolist()),counts.tolist()))

def gf_rank(a,p=257):
    a=np.array(a,dtype=np.int64)%p
    rank=0
    for col in range(a.shape[1]):
        yes=np.flatnonzero(a[rank:,col])
        if not len(yes):continue
        k=rank+int(yes[0]);a[[rank,k]]=a[[k,rank]]
        a[rank]=(a[rank]*pow(int(a[rank,col]),-1,p))%p
        z=np.flatnonzero(a[rank+1:,col])+rank+1
        a[z]=(a[z]-a[z,col,None]*a[rank])%p
        rank+=1
        if rank==a.shape[0]:break
    return rank

def topology(L):
    V=list(it.product(range(L),repeat=3));N=len(V);idx={x:i for i,x in enumerate(V)}
    ori=list(it.combinations(range(3),2))
    def sh(x,a):return idx[tuple((v+(j==a))%L for j,v in enumerate(V[x]))]
    C=np.zeros((3*N,3*N),np.int8)
    G=np.zeros((N,3*N),np.int8)
    for x in range(N):
        for a in range(3):
            G[x,3*x+a]=1;G[sh(x,a),3*x+a]=-1
        for j,(a,b) in enumerate(ori):
            c=C[3*x+j];c[3*x+a]=1;c[3*sh(x,a)+b]=1;c[3*sh(x,b)+a]=-1;c[3*x+b]=-1
    cycles=[]
    for x in range(N):
        # oriented boundary of cube dx^dy^dz
        cycles.append([(3*sh(x,0)+2,1),(3*x+2,-1),(3*sh(x,1)+1,-1),(3*x+1,1),
                       (3*sh(x,2)+0,1),(3*x+0,-1)])
    for j,(a,b) in enumerate(ori):
        r=3-a-b
        for h in range(L):
            cycles.append([(3*x+j,1) for x in range(N) if V[x][r]==h])
    S=np.zeros((len(cycles),3*N),np.int8)
    prefixes=0
    for n,cyc in enumerate(cycles):
        cur=np.zeros(3*N,np.int16)
        for i,s in cyc:
            cur+=s*C[i];S[n,i]+=s;prefixes+=1
            assert np.max(abs(cur))<=1
        assert not np.any(cur)
    assert not np.any(G@C.T)
    # upper rank bound from connected primal vertex constraints and 3 harmonic constraints
    # exact dual graph cube incidence rank N-1 (all cubes connected); three sheets
    # independent by summing coefficients over each orientation, each contributes L².
    sums=S.reshape(-1,N,3).sum(axis=1)
    assert not np.any(sums[:N])
    for j in range(3):
        target=np.zeros((L,3),int);target[:,j]=L*L
        assert np.array_equal(sums[N+j*L:N+(j+1)*L],target)
    if L<=6:
        ranks=[gf_rank(G),gf_rank(C),gf_rank(S)]
        assert ranks==[N-1,2*N-2,N+2]
    else:ranks=None
    return dict(L=L,sites=N,plaquettes=3*N,static_rank=N+2,static_null=2*N-2,
                curl_rank_gf257=None if ranks is None else ranks[1],cycle_rank_gf257=None if ranks is None else ranks[2],
                cube_and_sheet_loops=len(cycles),verified_prefix_updates=prefixes)

def actual(K=2):
    data=net_geometry();cnt=census(data); E,C,D,P,pla,labels,counts=sector(data,(0,0,0),cnt)
    M=D+K*P
    zero=np.where(np.all(E==0,axis=1))[0][0];ix=np.flatnonzero(labels==labels[zero])
    assert len(ix)==146327 and np.array_equal(E[ix][::-1],-E[ix])
    E=E[ix];M=M[ix,:][:,ix]
    remap=np.full(len(labels),-1,int);remap[ix]=np.arange(len(ix))
    psub=[]
    for i,j in pla:
        ok=remap[i]>=0;assert np.array_equal(ok,remap[j]>=0)
        psub.append((remap[i[ok]],remap[j[ok]]))
    gc,w=block_certificate(M);w=(w+w[::-1])//2;gc=certificate(M,w)
    assert float(gc['E_u'])<min(np.asarray(D.diagonal())[labels!=labels[zero]])
    psi=w/np.linalg.norm(w);A=M.astype(float)-diags(np.full(len(w),float(gc['E_u'])))
    # Transform generator has gap protected in odd parity. B=√pi * outgoing drift.
    def mv(x):
        o=(x-x[::-1])/2;e=(x+x[::-1])/2
        y=A@o
        return (y-y[::-1])/2+e
    Q=LinearOperator(A.shape,matvec=mv,dtype=float)
    B=np.zeros((len(psi),24));q=np.zeros(24)
    for p,(i,j) in enumerate(psub):
        B[j,p]+=K*psi[i];B[i,p]-=K*psi[j]
        q[p]=2*K*np.dot(psi[i],psi[j])
    assert np.max(abs(B+B[::-1]))<1e-12
    YY=np.zeros_like(B);res=[]
    for p in range(24):
        y,info=cg(Q,B[:,p],rtol=1e-11,atol=0,maxiter=2500);assert not info
        YY[:,p]=(y-y[::-1])/2
        res.append(float(np.linalg.norm(A@YY[:,p]-B[:,p])))
    print('all 24 inverse solves', max(res), flush=True)
    H=np.diag(q)-2*(B.T@YY);symerr=float(np.max(abs(H-H.T)));H=(H+H.T)/2
    eig=np.linalg.eigvalsh(H);assert eig[-10]>1e-3 and max(abs(eig[:-10]))<1e-7
    # Check exact rephasing gradient in every link direction; rank 14.
    null=float(np.max(abs(H@C)));assert null<1e-7
    # Bound static Hessian operator error via exact ground-vector and gap proxy
    # plus numerical inverse residual. ||ΔB|| <= 2K√24*eps by column norms,
    # ||B|| <= Frobenius norm (from numerical data) + this error.
    gap=float(gc['E1lo']-gc['E_u']);shift=float(gc['E_u']-gc['E_lo'])
    ve=float(gc['vecerr']);be=2*K*math.sqrt(24)*ve;bn=float(np.linalg.norm(B))
    diamerr=4*K*ve
    err=diamerr+2*(2*bn+be)*be/gap+2*bn**2*shift/gap**2+2*bn*np.linalg.norm(res)/gap
    # Last numerical norms are not rationally rounded; report as posterior numerical estimates only.
    # Complex mode + orthogonal magnetic sheet: test harmonic, coexact, exact.
    a=np.array([1/4 if i%3==0 else 0 for i in range(24)])
    # f integral transverse mode, normalized, b=Cf phase; q_local = κ²*4K*<cos> etc
    f,_=periodic_probe(C); f=f/np.linalg.norm(f); grad=C@f; Fv=E@f
    h=B@a; y=YY@a
    # coexact representative actual cube boundary in plaquette space
    V=data[0];idx={x:i for i,x in enumerate(V)}
    co=np.zeros(24)
    co[3*idx[(1,0,0)]+2]=1;co[2]=-1
    co[3*idx[(0,1,0)]+1]=-1;co[1]=1
    co[3*idx[(0,0,1)]]=1;co[0]=-1
    assert np.max(abs(C.T@co))==0
    ward=float(np.linalg.norm(B@grad+A@(psi*Fv)));assert ward<1e-8
    # Polynomial identity for every primitive link gradient: B C = -A diag(E) psi
    allward=float(np.max(abs(B@C+A@(psi[:,None]*E))));assert allward<1e-9
    arows=[]
    for label,vec in [('harmonic_xy',a),('coexact_cube',co),('exact_transverse',grad)]:
        b=B@vec;u=YY@vec;dia=float((vec**2)@q);D0=float(vec@H@vec)
        if abs(D0)<1e-8:D0=0.
        # Diffusion trajectory variance/t and derivative. Positive spectral correlation.
        times=[.01,.1,1.,4.,12.]
        diffuse=[]
        for t in times:
            eu=expm_multiply(-t*A,u,traceA=-t*float(A.diagonal().sum()))
            vt=D0*t+2*float(u@(u-eu))
            slope=D0+2*float(b@eu)
            diffuse.append(dict(t=t,variance=vt,variance_per_t=vt/t,slope=slope))
            assert vt/t>=D0-1e-7 and slope>=D0-1e-7 and slope<=vt/t+1e-7
        assert all(x['variance_per_t']>=z['variance_per_t']-1e-7 for x,z in zip(diffuse,diffuse[1:]))
        freqs=[]
        for nu in (0.5,1.,2.,4.):
            R=LinearOperator(A.shape,matvec=lambda v:A@(A@v)+nu**2*v,dtype=float)
            z,info=cg(R,b,rtol=1e-10,atol=0,maxiter=3000);assert not info
            v=float(dia-2*b@(A@z))
            assert D0-1e-7<=v<=dia+1e-7
            # direct electric spectral Lehmann calculation independent of phase current
            if label=='exact_transverse':
                zz,info=cg(R,psi*Fv,rtol=1e-11,atol=0,maxiter=3000);assert not info
                chi=2*float((psi*Fv)@(A@zz))
                assert abs(v-nu**2*chi)<1e-7
            else:chi=None
            qerr=float(np.linalg.norm(R@z-b))
            freqs.append(dict(nu=nu,dynamic_helicity=v,independent_electric_chi=chi,solve_res=qerr))
        arows.append(dict(probe=label,static=D0,diamagnetic=dia,diffusion=diffuse,frequencies=freqs))
    # exact finite t full tilted characteristic via quantum semigroup, independent from inverse formula
    t=.2;eps=.002
    i_all=np.concatenate([i for i,j in psub]);j_all=np.concatenate([j for i,j in psub]);aa=np.repeat(a,[len(i) for i,j in psub])
    ch=coo_matrix((-K*(np.exp(1j*eps*aa)-1),(i_all,j_all)),shape=A.shape).tocsr()
    Af=A.astype(complex)+ch+ch.getH()
    v=expm_multiply(-t*Af,psi.astype(complex),traceA=-t*float(A.diagonal().sum()))
    char=float(np.real(psi@v));var=(2-2*char)/eps**2
    u=YY@a;eu=expm_multiply(-t*A,u,traceA=-t*float(A.diagonal().sum()))
    vref=float(a@H@a)*t+2*float(u@(u-eu))
    assert abs(var-vref)<2e-5
    return dict(K=K,basis=len(labels),principal_component=len(ix),ground_interval=[float(gc['E_lo']),float(gc['E_u'])],gap_cert=gap,ground_error=ve,
                eigenvalues=eig.tolist(),matrix=H.tolist(),null_residual=null,all_gradient_Ward_residual=allward,symmetry_residual=symerr,
                max_inverse_residual=max(res),posterior_estimated_matrix_error=err,normalized_gradient_Ward_residual=ward,
                response=arows,independent_tilted_semigroup=dict(time=t,epsilon=eps,variance_finite_difference=var,variance_formula=vref))

def gaussian(L,U=2.,K=3.):
    # M in natural lattice units; fixed coupling noncompact comparator.
    # Lowest momentum along x, both polarizations. φ normalized global sheet.
    k=2*math.sin(math.pi/L);c=math.sqrt(U*K);omega=c*k
    # <E(t)E(0)> = omega/(2U)*exp(-omega*t)
    # gradient magnetic probe C f; A_t=F(X_t)-F(X_0); Var(A_t)=omega/U*(1-exp(-omega*t))
    # K(iν)=ν²*omega²/(U*(omega²+ν²))=K*k²*ν²/(omega²+ν²).
    vals=[]
    for r in (.5,1.,2.,4.):
        nu=r*k; tau=r/k
        chi=omega*omega/(U*(omega*omega+nu*nu))
        vals.append(dict(nu_over_k=r,chi_E=chi,dyn_gradient_per_k2=nu**2*chi/k**2,
                         endpoint_variance_per_k=(omega/U)*(1-math.exp(-omega*tau))/k))
    return dict(L=L,kappa=k,winding_electric=U/(2*L),global_helicity=K/L,local_speed=omega/k,
                two_pole_scaled_residue=omega/(2*U*k),response=vals)

def plane_coefficient(L):
    n=L*L;N=1<<n
    # Oriented positive bonds of the LxL plaquette adjacency torus.
    # L=2 keeps both physically distinct parallel edges.
    bonds=[(x*L+y,((x+1)%L)*L+y) for x in range(L) for y in range(L)]
    bonds += [(x*L+y,x*L+((y+1)%L)) for x in range(L) for y in range(L)]
    DP=[F(0)]*N;DP[0]=F(1)
    maxboundary=0
    for S in range(1,N):
        tot=F(0);ss=S
        while ss:
            b=ss&(-ss);tot+=DP[S^b];ss^=b
        if S!=N-1:
            boundary=sum(((S>>i)^(S>>j))&1 for i,j in bonds)
            assert boundary>0
            maxboundary=max(maxboundary,boundary)
            DP[S]=tot/boundary
        else:DP[S]=tot
    coef=2*L*DP[-1]
    if L==2:
        check=F(0)
        for order in it.permutations(range(n)):
            S=0;d=F(1)
            for i in order[:-1]:
                S|=1<<i; e=sum(((S>>a)^(S>>b))&1 for a,b in bonds);d/=e
            check+=d
        assert check==DP[-1]
    return dict(L=L,area=n,subset_states=N,history_count=str(math.factorial(n)),max_boundary=maxboundary,
                one_plane_history_sum=str(DP[-1]),leading_helicity_coefficient=str(coef),coefficient_float=float(coef))

def tree_integral_checks(L):
    # Independent height-space importance integral and Schwinger conductance integral.
    # This checks the molecular combinatorial coefficient by two unrelated numerical integrals.
    from scipy.stats import qmc
    import sympy as sp
    n=L*L
    edges=[(x*L+y,((x+1)%L)*L+y) for x in range(L) for y in range(L)]
    edges += [(x*L+y,x*L+((y+1)%L)) for x in range(L) for y in range(L)]
    m=len(edges);g=m-n+1
    BB=np.zeros((n,m))
    for j,(u,v) in enumerate(edges):BB[u,j]=1;BB[v,j]=-1
    D=BB[1:]
    tau=int(sp.Matrix((D@D.T).astype(int)).det())
    # Build breadth-first tree to sample pinned heights in graph difference coordinates.
    adj=[[] for _ in range(n)]
    for j,(u,v) in enumerate(edges):adj[u].append((v,j));adj[v].append((u,j))
    seen={0};queue=[0];tree=[]
    for u in queue:
        for v,j in adj[u]:
            if v not in seen:seen.add(v);queue.append(v);tree.append((u,v,j))
    keep={j for u,v,j in tree};assert len(tree)==n-1
    others=[(u,v) for j,(u,v) in enumerate(edges) if j not in keep]
    # QMC independently in 4 replicas; numerical cross-check rather than a certified estimate.
    hh=[];ss=[]
    for seed in (11,22,33,44):
        z=qmc.Sobol(n-1,scramble=True,seed=seed).random_base2(m=18)
        # Tree Laplace law with scale 1/2, importance reweighting. Tree exponent two.
        dif=-.5*np.sign(z-.5)*np.log(1-2*abs(z-.5))
        t=np.zeros((len(z),n))
        for j,(u,v,e) in enumerate(tree):t[:,v]=t[:,u]+dif[:,j]
        weight=np.exp(np.sum(abs(dif),axis=1)-sum(abs(t[:,u]-t[:,v]) for u,v in others))
        hh.append(float(np.mean(weight))) # (2*scale)^(n-1)=1
        v=qmc.Sobol(m,scramble=True,seed=seed+100).random_base2(m=17)
        batch=[]
        for start in range(0,len(v),4096):
            r=-np.log(np.maximum(v[start:start+4096],1e-300))
            mats=(D[None,:,:]/r[:,None,:])@D.T
            sign,logdet=np.linalg.slogdet(mats);assert np.all(sign>0)
            logP=np.sum(np.log(r),axis=1)+logdet
            batch.append(np.exp(-logP/2))
        ss.append(float(2**(n-1)*math.pi**(-g/2)*np.mean(np.concatenate(batch))))
    exact=float(F(plane_coefficient(L)['one_plane_history_sum']))
    lower=2**(n-1)*math.pi**(-g/2)/math.sqrt(tau)
    assert max(lower,2**(-(n-1)))<=exact<=2**(n-1)
    tol=.04 if L==2 else .14
    assert abs(np.mean(hh)/exact-1)<tol and abs(np.mean(ss)/exact-1)<tol
    return dict(L=L,m=m,n=n,cycle_rank=g,tree_count=tau,one_plane_exact=exact,
                jensen_lower=lower,degree_lower=2**(-(n-1)),tree_upper=2**(n-1),
                independent_height_qmc=hh,independent_Schwinger_qmc=ss,
                height_relative_error=float(np.mean(hh)/exact-1),Schwinger_relative_error=float(np.mean(ss)/exact-1))

if __name__=='__main__':
    topo=[topology(L) for L in range(2,11)]
    print('topology checked',sum(x['verified_prefix_updates'] for x in topo),flush=True)
    g=[gaussian(L) for L in (2,3,4,6,8,12,16,32,64,128)]
    out=dict(status='PASS',topology=topo,plane_strong_coupling=[plane_coefficient(L) for L in (2,3,4)],tree_integrals=[tree_integral_checks(L) for L in (2,3)],actual=actual(),gaussian=g)
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
