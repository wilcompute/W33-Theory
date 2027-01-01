"""Periodic isotropic compact gauge spectrum and winding-sector certificates. NumPy/SciPy."""
import itertools as it, math, json
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh,cg,LinearOperator
from scipy.sparse.csgraph import breadth_first_order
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
def mulbig(M,x):
    # Exact integer sparse multiplication even when intermediate exceeds int64.
    return [sum(int(M.data[k])*int(x[M.indices[k]]) for k in range(M.indptr[i],M.indptr[i+1])) for i in range(M.shape[0])]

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


def enclosing_decimal(x,digits,upper):
    q=10**digits
    n=x.numerator*q
    return F(-((-n)//x.denominator) if upper else n//x.denominator,q)

def safe_multiply(M,y,rownorm):
    assert max(map(abs,y.tolist()))*rownorm < 2**63
    return M@y

def fast_response(M,flux,Fvec,w,gc,nu,rownorm):
    # One complex first-order resolvent residual, instead of large integer
    # second-order sparse multiplication. All posterior checks exactly rational.
    ff=dot(Fvec,Fvec);field=flux@Fvec
    B=[int(a)*int(b) for a,b in zip(field,w)]
    assert dot(B,w)==0
    s=max(map(abs,B));b=np.array([v/s for v in B])
    d=2**36; ep=round(float(gc['E_u'])*d); np_=round(nu*d)
    E=F(ep,d); v=F(np_,d); assert v>0
    shift=max(abs(E-gc['E_lo']),abs(E-gc['E_u']))
    A=M.astype(float)-diags(np.full(len(w),float(E)))
    Q=LinearOperator(A.shape,matvec=lambda x:A@(A@x)+float(v)**2*x,dtype=float)
    z,info=cg(Q,b,atol=0,rtol=2e-12,maxiter=3000);assert info==0
    yr=A@z;yi=-float(v)*z
    ys=2**42
    ir=np.rint(yr*ys).astype(np.int64);ii=np.rint(yi*ys).astype(np.int64)
    mr=safe_multiply(M,ir,rownorm);mi=safe_multiply(M,ii,rownorm)
    # Exact polynomial residual of (M - ep/d + i*np_/d)y - b
    # use Python integers only once, after int64 sparse matvecs.
    den=s*d*ys
    r2=sum((s*(d*int(a)-ep*int(x)-np_*int(y))-int(bb)*d*ys)**2+
           (s*(d*int(c)-ep*int(y)+np_*int(x)))**2
           for a,c,x,y,bb in zip(mr,mi,ir,ii,B))
    rnorm=sqrt_upper(F(r2,den**2)); bnorm=sqrt_upper(F(dot(B,B),s*s))
    factor=F(s*s,gc['ww']*ff)
    estimate=2*factor*F(dot(B,ir),s*ys)
    solveerr=2*factor*bnorm*rnorm/v
    opnorm=sqrt_upper(F(int(np.max(abs(field)))**2,ff))
    db=opnorm*gc['vecerr']
    normalizedbn=sqrt_upper(factor*F(dot(B,B),s*s))
    stateerr=2*(2*normalizedbn+db)*db/v
    shifterr=2*normalizedbn**2*shift/v**2
    err=solveerr+stateerr+shifterr
    lo=enclosing_decimal(max(F(0),estimate-err),12,False); hi=enclosing_decimal(estimate+err,12,True)
    # Check against conventional response using same solver, independent of rounding.
    direct=2*float(factor)*float(b@(A@z)); assert float(lo)<=direct<=float(hi)
    return dict(nu=float(v),estimate=float(estimate),lower=float(lo),upper=float(hi),width=float(hi-lo),direct=direct),lo,hi,v

def moment1_by_plaquettes(C,pla,Fvec,w,gc,K):
    # M=2H has off-diagonal -K per allowed directed plaquette shift.
    # Double commutator sum gives K * sum(delta^2 w_i w_j)/(ww*ff).
    ff=dot(Fvec,Fvec);cw=C@Fvec
    num=sum(K*int(d)**2*dot(w[i],w[j]) for d,(i,j) in zip(cw,pla))
    est=F(num,gc['ww']*ff)
    # operator norm ≤ sum of K*delta²/ff: each shift and its reverse have norm ≤1
    err=2*F(K*dot(cw,cw),ff)*gc['vecerr']
    assert est>err
    return est-err,est+err

def scaled_test(r1,r2,ml,mh,omega0):
    # Z = (1 + (omega/omega0)^2)^-1, p proportional to omega times spectral measure.
    # r1 evaluated at omega0 exactly rational; r2 at 2*omega0 exactly rational.
    lo1,hi1=r1;lo2,hi2=r2
    scale=omega0**2
    xlo=lo1*scale/(2*mh);xhi=hi1*scale/(2*ml)
    ylo=lo2*scale/(2*mh);yhi=hi2*scale/(2*ml)
    phi=lambda t:t/(1+3*t)
    dlo=max(F(0),phi(xlo)-yhi);dhi=max(F(0),phi(xhi)-ylo)
    # Exact rational Jensen identity:
    # j = 3 E[(Z-x)^2/(1+3Z)]/(1+3x)^2.
    # This sharpens the global Taylor curvature upper bound on variance.
    vl=dlo*(1+3*xlo)**2/3
    vh=min(F(1,4),dhi*4*(1+3*xhi)**2/3)
    assert vl>0 and 0<xlo<=xhi<1 and vh>=vl
    # Fixed relative window [x/2,3x/2] around nominal center:
    # minimize (Z-x)^2/(1+3Z) outside this window, with certified mean.
    mid=(xlo+xhi)/2;zl=mid/2;zh=min(F(1),3*mid/2)
    assert 0<zl<xlo<=xhi<zh<=1
    tail=min((xlo-zl)**2/(1+3*zl),(zh-xhi)**2/(1+3*zh))
    mass=max(F(0),1-dhi*(1+3*xhi)**2/(3*tail))
    # finite frequency window bound; raw spectral mass scaled by omega0,
    # constructed in frequency variables using the positive omega-weight.
    # Outward rational frequency endpoints; residue lower is rational too.
    lo2=1/zh-1;hi2=1/zl-1
    assert lo2>=0 and hi2>0
    q=10**12
    wl=F(math.isqrt((lo2.numerator*q*q)//lo2.denominator),q)
    wh=sqrt_upper(hi2,12)
    wlo,whi=float(wl),float(wh)
    rlo=enclosing_decimal((ml/scale)*mass/wh,12,False)
    assert mass>0 and rlo>0
    residue_lower=float(rlo)
    return dict(mean_Z=[float(xlo),float(xhi)],variance_Z=[float(vl),float(vh)],jensen_deficit=[float(dlo),float(dhi)],
                guaranteed_weight=float(mass),Z_window=[float(zl),float(zh)],dimensionless_frequency_window=[wlo,whi],
                scaled_residue_lower=residue_lower,m1_over_scale=[float(ml/scale),float(mh/scale)])

from collections import Counter
from scipy.sparse.csgraph import connected_components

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

def sheet_certificate(E,C,w,gc,K):
    # Local spinor shifts on a full xy wrapping plane return the original
    # electric record while accumulating total phase φ. The corresponding
    # configuration graph cycles witness nontrivial magnetic cohomology.
    V=list(it.product(range(2),repeat=3))
    pow3=3**np.arange(24,dtype=np.int64);code=(E.astype(np.int64)+1)@pow3
    sheets=[[3*i for i,x in enumerate(V) if x[2]==layer] for layer in range(2)]
    seen=set();bounds=[]
    norm_hi=sqrt_upper(F(gc['ww']))
    for sheet in sheets:
        for r in range(4):
            order=sheet[r:]+sheet[:r];v=np.zeros(24,dtype=int);visit=[]
            for p in order:
                k=int((v+1)@pow3);i=int(np.searchsorted(code,k));assert code[i]==k
                visit.append(i);v+=C[p];assert np.max(abs(v))<=1
            assert not np.any(v);visit.append(visit[0])
            conduct=[]
            for i,j in zip(visit[:-1],visit[1:]):
                edge=tuple(sorted((i,j)));assert edge not in seen
                seen.add(edge)
                a=max(F(0),F(int(w[i]))/norm_hi-gc['vecerr'])
                b=max(F(0),F(int(w[j]))/norm_hi-gc['vecerr'])
                cc=K*a*b;assert cc>0;conduct.append(cc)
            bb=2/sum(1/x for x in conduct);bounds.append(bb)
    # A 2π change of global twist is removable by a periodic link rephase.
    # Units π/2: C α = xy-plane 1 except selected plaquette in each sheet −3.
    import sympy as sp
    rhs=np.array([1 if i%3==0 else 0 for i in range(24)])
    for sheet in sheets:rhs[sheet[0]]-=4
    sol,params=sp.Matrix(C.tolist()).gauss_jordan_solve(sp.Matrix(rhs.tolist()))
    sol=sol.subs({p:0 for p in params});assert sp.Matrix(C.tolist())*sol==sp.Matrix(rhs.tolist())
    return dict(cycles=len(bounds),edge_disjoint=len(seen),cycle_curvature_lower=[float(x) for x in bounds],
                stiffness_lower=float(sum(bounds)),phase_quarter_unit_rephase=[str(x) for x in sol],
                winding_phase_per_cycle='phi')

def helicity(M,w,gc,pla,K):
    # Global xy magnetic twist φ: each xy plaquette gets φ/L², L=2.
    # T_p shift matrix; M' = i (K/4) J, J=-(T−T^T), M''=(K/16)(T+T^T).
    n=len(w);rows=np.concatenate([i for i,j in pla[::3]]);cols=np.concatenate([j for i,j in pla[::3]])
    T=coo_matrix((np.ones(len(rows),dtype=np.int64),(rows,cols)),shape=M.shape).tocsr()
    J=T.T-T
    assert len(pla[::3])==8 and np.array_equal(w,w[::-1])
    B=(J@w).astype(np.int64);assert np.array_equal(B,-B[::-1]) and dot(B,w)==0
    bmax=int(max(abs(B)));assert bmax>0
    b=B.astype(float)/bmax
    d=2**36;ep=round(float(gc['E_u'])*d);E=F(ep,d)
    shift=max(abs(E-gc['E_lo']),abs(E-gc['E_u']))
    gap=gc['E1lo']-gc['E_u'];gap_shift=gc['E1lo']-E;assert min(gap,gap_shift)>0
    A=M.astype(float)-diags(np.full(n,float(E)))
    # Solve on exact odd parity; even block gets identity, avoiding inaccurate
    # numerical ground-direction denominator. Odd probe has no ground component.
    def matvec(x):
        odd=(x-x[::-1])/2;even=(x+x[::-1])/2
        y=A@odd
        return (y-y[::-1])/2+even
    Q=LinearOperator(M.shape,matvec=matvec,dtype=float)
    y,info=cg(Q,b,rtol=2e-12,atol=0,maxiter=3000);assert info==0
    y=(y-y[::-1])/2
    Y=2**42;yi=np.rint(y*Y).astype(np.int64);assert np.array_equal(yi,-yi[::-1])
    rn=int(np.max(np.asarray(abs(M).sum(axis=1))));my=safe_multiply(M,yi,rn)
    r2=sum((bmax*(d*int(a)-ep*int(x))-int(bb)*d*Y)**2 for a,x,bb in zip(my,yi,B))
    rnorm=sqrt_upper(F(r2,(bmax*d*Y)**2));bnorm=sqrt_upper(F(dot(B,B),bmax*bmax))
    alpha=F(K,4);factor=alpha*alpha*F(bmax*bmax,gc['ww'])
    param=2*factor*F(dot(B,yi),bmax*Y)
    solveerr=2*factor*bnorm*rnorm/gap_shift
    normalizedbn=sqrt_upper(factor*F(dot(B,B),bmax*bmax))
    db=alpha*16*gc['vecerr'] # eight shifts, two signs each, ||J||≤16
    stateerr=2*(2*normalizedbn+db)*db/gap
    shifterr=2*normalizedbn**2*shift/(gap*gap_shift)
    diam=F(K,8)*sum(dot(w[i],w[j]) for i,j in pla[::3])/gc['ww']
    diamerr=2*F(K,16)*16*gc['vecerr']
    lo=enclosing_decimal(diam-param-diamerr-solveerr-stateerr-shifterr,12,False)
    hi=enclosing_decimal(diam-param+diamerr+solveerr+stateerr+shifterr,12,True)
    assert lo>0 and hi>=lo
    # Nonperturbative twist energy at one small φ: independent complex ED.
    # Mφ = M −K[(exp(iφ/4)−1)T + h.c.]
    checks=[]
    for phi in (.02,.01):
        theta=phi/4
        Mp=M.astype(np.complex128)-K*((np.exp(1j*theta)-1)*T+(np.exp(-1j*theta)-1)*T.T)
        val=eigsh(Mp,k=1,which='SA',tol=1e-12,v0=w.astype(float)/np.linalg.norm(w),return_eigenvectors=False)[0]
        sec=2*(val-float(gc['E_u']))/phi**2
        # finite differences have O(φ²) bias, not an interval check.
        assert abs(sec-float(diam-param))<3e-4
        checks.append(dict(phi=phi,twisted_energy=float(val),second_difference=float(sec)))
    return dict(lower=float(lo),upper=float(hi),estimate=float(diam-param),diamagnetic=float(diam),paramagnetic=float(param),
                response_error=float(diamerr+solveerr+stateerr+shifterr),checks=checks)

def ground_sector(E,C,D,P,pla,labels,counts,K):
    # M=2H: D=sum E², P=-1 per allowed directed plaquette edge.
    M=D+K*P
    # Candidate minimum in every component; isolated nodes exact.
    # Largest component often unique, but do not assume it.
    ids=np.argsort(-counts)
    certs=[]
    for k in ids:
        ix=np.flatnonzero(labels==k)
        # singletons by exact diagonal. For disconnected non-singleton certify.
        Mk=M[ix,:][:,ix] if len(ix)<len(E) else M
        gc,w=block_certificate(Mk)
        certs.append((gc,ix,w))
    best=min(certs,key=lambda x:x[0]['E_u'])
    gc,ix,w=best
    global_lower=min(x[0]['E_lo'] for x in certs)
    global_u=gc['E_u']
    # Lower bound on global second distinct state from own block excitation,
    # and all competing component minima.
    others=[x[0]['E_lo'] for x in certs if x is not best]
    candidates=others+([gc['E1lo']] if len(ix)>1 else [])
    second=min(candidates) if candidates else global_lower
    result=dict(K=K,E_lower=float(global_lower),E_upper=float(global_u),dominant_component=len(ix),
                ground_vector_error=float(gc['vecerr']),second_lower=float(second))
    if K==2 and np.array_equal(E[::-1],-E) and global_u<second:
        # ground proxy averaged under charge conjugation before odd-probe response.
        Esub=E[ix]; assert np.array_equal(Esub[::-1],-Esub)
        Msub=M[ix,:][:,ix]
        remap=np.full(len(E),-1,dtype=np.int64);remap[ix]=np.arange(len(ix))
        psub=[]
        for i,j in pla:
            ok=remap[i]>=0;assert np.array_equal(ok,remap[j]>=0)
            psub.append((remap[i[ok]],remap[j[ok]]))
        w=(w+w[::-1])//2
        gc=certificate(Msub,w)
        f,curls=periodic_probe(C);rn=int(np.max(np.asarray(abs(Msub).sum(axis=1))))
        a,al,ah,v=fast_response(Msub,Esub,f,w,gc,2.,rn)
        b,bl,bh,v2=fast_response(Msub,Esub,f,w,gc,4.,rn);assert v2==2*v
        ml,mh=moment1_by_plaquettes(C,psub,f,w,gc,K=K)
        result['spectral']=dict(curl_eigs=curls,chi=[a,b],scaled_test=scaled_test((al,ah),(bl,bh),ml,mh,v))
        result['magnetic_twist']=helicity(Msub,w,gc,psub,K)
        result['magnetic_sheet_certificate']=sheet_certificate(Esub,C,w,gc,K)
    return result,global_lower,global_u,ix,w

def winding_paths(data):
    V,ed,axes,ai,d,B,C,W=data
    adj=[[] for _ in V]
    for e,(a,b) in enumerate(ed):
        adj[a]+=[(b,2*e,1),(b,2*e+1,-1)]
        adj[b]+=[(a,2*e,-1),(a,2*e+1,1)]
    paths=set()
    for root in range(8):
        def rec(curr,visited,seq):
            for nxt,e,sgn in adj[curr]:
                if e in [a for a,b in seq]:continue
                if nxt==root:
                    if len(seq)+1 in (2,4,6):
                        z=np.zeros(24,int)
                        for a,b in seq+[(e,sgn)]:z[a]=b
                        if np.array_equal(W@z,[1,0,0]):
                            assert np.max(abs(B@z))==0
                            paths.add(tuple(z))
                elif nxt>root and nxt not in visited and len(seq)<5:
                    rec(nxt,visited|{nxt},seq+[(e,sgn)])
        rec(root,{root},[])
    # All simple loops, modulo cyclic start, direction fixed by W=+1.
    lens=Counter(sum(abs(x) for x in z) for z in paths)
    assert lens=={2:4,4:16,6:128}
    return sorted(paths),lens

def loop_trials(data,E0,w0,E1,M1,zero_interval,charged_interval):
    paths,lens=winding_paths(data)
    pow3=3**np.arange(24,dtype=np.int64);c0=(E0.astype(np.int64)+1)@pow3;c1=(E1.astype(np.int64)+1)@pow3
    # Rational ground proxy, coarsened to bound all intermediate sums in int64.
    w=np.rint(w0.astype(float)/10**5).astype(np.int64);assert np.max(w)<=10**9
    norm0=dot(w,w)
    X=np.zeros((len(E1),3),dtype=np.int64);accepts={2:[],4:[],6:[]}
    for path in paths:
        z=np.array(path);loc=np.flatnonzero(z);ln=len(loc)
        valid=np.where(np.all(abs(E0[:,loc]+z[loc])<=1,axis=1))[0]
        code=c0[valid]+int(z@pow3);ix=np.searchsorted(c1,code)
        assert np.array_equal(c1[ix],code) and len(ix)==len(np.unique(ix))
        X[ix,ln//2-1]+=w[valid]
        accepts[ln].append(float(F(dot(w[valid],w[valid]),norm0)))
    # Build exact Gram and Hamiltonian matrices by int64 sparse products + integer dots.
    rownorm=int(np.max(np.asarray(abs(M1).sum(axis=1))))
    assert int(np.max(abs(X)))*rownorm < 2**63
    MX=M1@X
    G=np.array([[dot(X[:,i],X[:,j]) for j in range(3)] for i in range(3)],dtype=object)
    H=np.array([[dot(X[:,i],MX[:,j]) for j in range(3)] for i in range(3)],dtype=object)
    norms=np.sqrt(np.diag(G).astype(float))
    GG=G.astype(float)/norms[:,None]/norms[None,:]
    HH=H.astype(float)/norms[:,None]/norms[None,:]
    rows=[]
    for k in (1,2,3):
        val,v=eigh(HH[:k,:k],GG[:k,:k])
        c=v[:,0]/norms[:k];ci=np.rint(c/max(abs(c))*10**5).astype(np.int64)
        if np.max(abs(ci))==0:raise RuntimeError('bad coefficient')
        g=dot(ci,G[:k,:k]@ci);h=dot(ci,H[:k,:k]@ci)
        assert g>0
        e=F(h,g);gaphi=e-zero_interval[0];excess=e-charged_interval[0]
        assert e>=charged_interval[0]
        rows.append(dict(max_length=2*k,coefficients=ci.tolist(),trial_energy_upper=float(e),gap_upper=float(gaphi),
                         trial_excess_upper=float(excess),normalized_ritz=float(val[0])))
    return dict(path_counts={str(k):v for k,v in sorted(lens.items())},
                individual_shift_acceptance={str(k):[min(v),max(v)] for k,v in accepts.items()},rows=rows,
                exact_gram=[[str(x) for x in r] for r in G],exact_H=[[str(x) for x in r] for r in H])

def run():
    data=net_geometry();cnt=census(data)
    sectors=[];interval={};state0=None;loop_test=None
    targets=[(0,0,0),(1,0,0),(2,0,0),(1,1,0),(1,1,1)]
    for t in targets:
        E,C,D,P,pla,labels,counts=sector(data,t,cnt)
        print('sector',t,len(E),'components',len(counts), 'largest',int(max(counts)),flush=True)
        assert len(counts)<=1000,('fragmented sector',t,len(counts))
        rows=[]
        for K in (1,2,4):
            r,l,u,ix,w=ground_sector(E,C,D,P,pla,labels,counts,K);rows.append(r);interval[(t,K)]=(l,u)
            if t==(0,0,0) and K==2:state0=(E[ix].copy(),w.copy())
            if t==(1,0,0) and K==2:
                assert state0 is not None
                loop_test=loop_trials(data,*state0,E,D+K*P,interval[((0,0,0),2)],(l,u))
                print('loop trial',loop_test['rows'],flush=True)
            print(t,r,flush=True)
        sectors.append(dict(winding=t,dimension=len(E),components=len(counts),largest=int(max(counts)),rows=rows))
    gaps=[]
    for K in (1,2,4):
        lo0,hi0=interval[((0,0,0),K)]
        a=[]
        for t in targets[1:]:
            l,u=interval[(t,K)];dl,du=l-hi0,u-lo0
            a.append(dict(winding=t,gap_lower=float(dl),gap_upper=float(du)))
            assert dl>0
        g1=a[0]
        ratios=[dict(winding=r['winding'],ratio_to_axis1_lower=r['gap_lower']/g1['gap_upper'],
                ratio_to_axis1_upper=r['gap_upper']/g1['gap_lower'],quadratic_norm=sum(i*i for i in r['winding'])) for r in a]
        gaps.append(dict(K=K,gaps=a,ratios=ratios))
    tw=sectors[0]['rows'][1]['magnetic_twist']; gg=gaps[1]['gaps'][0]
    Ueff=[4*gg['gap_lower'],4*gg['gap_upper']];Keff=[2*tw['lower'],2*tw['upper']]
    c=[math.sqrt(Ueff[0]*Keff[0]),math.sqrt(Ueff[1]*Keff[1])]
    z=sectors[0]['rows'][1]['spectral']['scaled_test']['mean_Z']
    c_probe=[math.sqrt(1/z[1]-1),math.sqrt(1/z[0]-1)]
    maxwell=dict(Ueff_M=Ueff,Keff_M=Keff,speed_from_twists_M=c,speed_single_pole_surrogate_from_probe_M=c_probe,
                 note='finite-box harmonic-sector and transverse-probe consistency diagnostic only')
    return dict(loop_trials=loop_test,maxwell=maxwell,status='PASS',scaled_H='M=2H,U=1,K in 1,2,4',net_flow_count=len(data[4]),neutral_count=sum(cnt.values()),winding_sector_count=len(cnt),
                sectors=sectors,gaps=gaps)
if __name__=='__main__':
    result=run()
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
