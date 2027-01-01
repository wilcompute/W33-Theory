"""Wavelength-scaled compact spectrum, fast rational resolvent, and all-volume Ward bounds. NumPy/SciPy."""
import itertools as it, math, json
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh,cg,LinearOperator
from scipy.sparse.csgraph import breadth_first_order
from scipy.linalg import eigh
def basis(nx,ny,nz):
    # Layer transfer: horizontal flux pattern determines outgoing vertical
    # currents from incoming and exact onsite Gauss. Only final zero accepted.
    xy=list(it.product(range(nx),range(ny)));n=len(xy)
    ed=[(i,j) for i,j in it.combinations(range(n),2) if sum(abs(a-b) for a,b in zip(xy[i],xy[j]))==1]
    B=np.zeros((n,len(ed)),int)
    for k,(i,j) in enumerate(ed):B[i,k]=1;B[j,k]=-1
    arr=np.array(list(it.product(range(-1,2),repeat=len(ed))),dtype=np.int8);div=arr@B.T
    z=np.zeros(n,int)
    if nz==2:
        groups=defaultdict(list)
        for i,d in enumerate(div):
            if np.max(abs(d))<=1:groups[tuple(d)].append(i)
        rows=[]
        for d,g in groups.items():
            rev=groups[tuple(-np.array(d))]
            a=np.repeat(arr[g],len(rev),axis=0);b=np.tile(arr[rev],(len(g),1))
            rows.append(np.column_stack([a,b,np.tile(-np.array(d),(len(a),1))]))
        E=np.concatenate(rows,axis=0).astype(np.int8)
    else:
        cache={};rows=[]
        def rec(incoming,path,vs,j):
            key=tuple(incoming)
            if key not in cache:
                out=incoming[None]-div
                cache[key]=[(i,tuple(o)) for i,o in enumerate(out) if np.max(abs(o))<=1]
            for i,o in cache[key]:
                if j==nz-1:
                    if any(o):continue
                    rows.append(np.concatenate(path+[arr[i]]+vs))
                else:rec(np.array(o),path+[arr[i]],vs+[np.array(o)],j+1)
        rec(z,[],[],0);E=np.array(rows,np.int8)
    V=[(x,y,k) for k in range(nz) for x,y in xy]
    edges=[(k*n+i,k*n+j) for k in range(nz) for i,j in ed]+[(k*n+i,(k+1)*n+i) for k in range(nz-1) for i in range(n)]
    inc=np.zeros((len(V),len(edges)),int)
    for i,(a,b) in enumerate(edges):inc[a,i]=1;inc[b,i]=-1
    assert np.max(abs(E@inc.T))==0
    C=[]
    for u,P in enumerate(V):
        for a,b in it.combinations(range(3),2):
            if P[a]+1>=(nx,ny,nz)[a] or P[b]+1>=(nx,ny,nz)[b]:continue
            q=list(P);ring=[u]
            for j,step in [(a,1),(b,1),(a,-1),(b,-1)]:
                q[j]+=step;ring.append(V.index(tuple(q)))
            c=np.zeros(len(edges),int)
            for i,j in zip(ring[:-1],ring[1:]):
                k=edges.index(tuple(sorted((i,j))));c[k]=1 if i<j else -1
            C.append(c)
    C=np.array(C);assert np.max(abs(inc@C.T))==0
    return E,C,inc
def geometry_probe(C,shape):
    H=C.T@C
    val,vec=eigh(H)
    predicted=[]
    for j in it.product(*(range(n) for n in shape)):
        m=sum(q>0 for q in j)-1
        if m>0:predicted.extend([sum(2-2*np.cos(np.pi*q/n) for q,n in zip(j,shape))]*m)
    assert np.max(abs(val[val>1e-8]-np.array(sorted(predicted))))<1e-9
    lam=val[val>1e-8][0]
    V=vec[:,abs(val-lam)<1e-8];P=V@V.T
    # deterministic column of eigenspace projector, invariant under basis rotations
    j=np.where(np.diag(P)>1e-6)[0][0]
    f=P[:,j]/np.sqrt(P[j,j])
    assert np.linalg.norm(H@f-lam*f)<1e-10
    return lam,f,V.shape[1]
def build(nx,ny,nz):
    E,C,B=basis(nx,ny,nz);n,lenE=E.shape
    pow3=3**np.arange(lenE,dtype=np.int64);code=(E.astype(np.int64)+1)@pow3
    order=np.argsort(code);code=code[order];E=E[order]
    assert len(np.unique(code))==n
    rr=[];cc=[];pla=[]
    for c in C:
        loc=np.nonzero(c)[0]
        valid=np.where(np.all(abs(E[:,loc]+c[loc])<=1,axis=1))[0]
        target=code[valid]+int(c@pow3)
        i=np.searchsorted(code,target);assert np.array_equal(code[i],target)
        rr.append(i.astype(np.int32));cc.append(valid.astype(np.int32));pla.append((i,valid))
    rows=np.concatenate(rr);cols=np.concatenate(cc)
    P=coo_matrix((-np.ones(len(rows),dtype=np.float64)/2,(rows,cols)),shape=(n,n)).tocsr();P=P+P.T
    e=np.sum(E.astype(np.int16)**2,axis=1)/2
    diag=diags(e)
    return E,C,P,diag,pla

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

def run(shape):
    E,C,P,D,pla=build(*shape);n=len(E)
    M=(2*D+4*P).astype(np.int64).tocsr()
    assert np.array_equal(E[::-1],-E)
    rownorm=int(np.max(np.asarray(abs(M).sum(axis=1))))
    vals,V=eigsh(M.astype(float),k=1,which='SA',tol=2e-13,v0=np.ones(n))
    w=V[:,0];w=w if w.sum()>0 else -w;w=(w+w[::-1])/2;assert w.min()>0
    w=np.rint(w/w.max()*1e14).astype(np.int64);assert min(w)>0 and int(max(w))*rownorm < 2**63
    gc=certificate(M,w)
    lam,f,_=geometry_probe(C,shape);Fvec=np.rint(f*1e8).astype(np.int64)
    assert np.linalg.norm(Fvec/np.linalg.norm(Fvec)-f)<1e-7
    # same rational denominator in both calls -> exactly ratio 2.
    omega0=round(math.sqrt(lam)*2**36)/2**36
    a,al,ah,v=fast_response(M,E,Fvec,w,gc,omega0,rownorm)
    b,bl,bh,v2=fast_response(M,E,Fvec,w,gc,2*omega0,rownorm);assert v2==2*v
    ml,mh=moment1_by_plaquettes(C,pla,Fvec,w,gc,K=2)
    z=scaled_test((al,ah),(bl,bh),ml,mh,v)
    result=dict(shape=shape,dimension=n,lambda_curl=float(lam),omega0=omega0,
            ground_lower=float(gc['E_lo']),ground_upper=float(gc['E_u']),second_lower=float(gc['E1lo']),
            tree_gap=float(gc['gap']),ground_vector_error=float(gc['vecerr']),m1=[float(ml),float(mh)],response=[a,b],scaled_test=z)
    print(shape,n,'gap',result['tree_gap'],'err',result['ground_vector_error'],'response',a,b,'Z',z,flush=True)
    return result

def geometry_count(L):
    # Periodic simple cubic graph, L >=4. Exact support-intersection census.
    V=list(it.product(range(L),repeat=3));N=len(V)
    edges=[(x,a) for x in V for a in range(3)]
    eidx={e:i for i,e in enumerate(edges)}
    shift=lambda x,a:tuple((v+int(i==a))%L for i,v in enumerate(x))
    ps=[]
    for x in V:
        for a,b in it.combinations(range(3),2):
            ps.append({eidx[(x,a)],eidx[(shift(x,a),b)],eidx[(shift(x,b),a)],eidx[(x,b)]})
    byedge=defaultdict(set)
    for p,s in enumerate(ps):
        for e in s:byedge[e].add(p)
    neighbors=[set().union(*(byedge[e] for e in s)) for s in ps]
    # Y_p,[H,Y_q] requires H overlaps q and p overlaps H union q.
    links=set(range(3*N))
    # local H links: q contains e, then p overlaps q as e contained by q.
    edge_max=0;pla_max=0
    for q,s in enumerate(ps):
        # count p multiplicities (pairs p,r where r H term overlaps q).
        ne=4*len(neighbors[q]);np_=sum(len(neighbors[q]|neighbors[r]) for r in neighbors[q])
        edge_max=max(edge_max,ne);pla_max=max(pla_max,np_)
    # explicit disjoint plaquette tiles, use first 2 axes even coordinate pairs.
    sel=[ps[i] for i in range(0,3*N,3) if all(V[i//3][a]%2==0 for a in (0,1))]
    assert len(sel)==N//4 and len(set().union(*sel))==N
    return dict(L=L,plaquettes=len(ps),neighbors_max=max(map(len,neighbors)),edge_H_row_count=edge_max,plaquette_H_row_count=pla_max,disjoint_tiles=len(sel))

def all_volume():
    # H=U/2 sum E^2 - K/2 sum (T_p+T_p^dagger), Y=i[H,E_f].
    # ||Y_p|| <= K |d_p|. For h_e norm U/2 and h_r norm K:
    # ||[Y_p,[h_r,Y_q]]||<=4||h_r|| K²|d_p d_q|.
    # m3=1/2 expectation double commutator. 4 links per plaquette;
    # at most 13 plaquettes (incl itself) sharing links in cubical lattice.
    # q neighborhood overlap ≤13 (4 links × 3 other + itself).
    # For magnetic H overlap r only 13; p overlaps union supports ≤26.
    # Conservative row maximum 52 electric and 338 magnetic.
    # 2ab<=a²+b² gives symmetric quadratic bound.
    K=2;U=1
    controls=[geometry_count(L) for L in (4,6,8)]
    assert all(c['neighbors_max']<=13 and c['edge_H_row_count']<=52 and c['plaquette_H_row_count']<=338 for c in controls)
    # tiled plaquette exact 3×3 local eigenvalue e=U-sqrt(U²+K²/2).
    # all translations and cubic rotations can be averaged over an exact ground state;
    # each plaquette expectation cbar >= |e|/(12K).
    e=U-math.sqrt(U*U+K*K/2);cmin=-e/(12*K)
    c_m1=K*cmin/2
    C_m3=2*K*K*(52*U/2+338*K)
    # finite ν: Jensen E[1/(ω²+ν²)] >=1/(m3/m1+ν²)
    # m1≥aλ, m3≤bλ -> χ≥2a²λ/(b+aν²). upper χ≤Kλ/ν².
    return dict(K=K,U=U,geometry=controls,trial_plaquette_energy=e,magnetic_stiffness_lower=cmin,
                m1_coefficient_lower=c_m1,m1_coefficient_upper=K/2,m3_coefficient_upper=C_m3,
                chi_over_lambda_lower_at_nu1=2*c_m1*c_m1/(C_m3+c_m1),chi_over_lambda_upper_at_nu1=K)

if __name__=='__main__':
    results=[run(s) for s in [(2,2,2),(2,2,3),(2,2,4),(3,3,2)]]
    # 3×3×2 is an actual larger cross section, NOT an isotropic volume limit.
    data=dict(status='PASS',scaled_H='M=2H,U=1,K=2',finite=results,all_volume=all_volume())
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')
