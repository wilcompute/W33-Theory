"""Rational posterior certificates for compact electric susceptibility. NumPy/SciPy."""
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

def susceptibility(M,flux,Fvec,w,gc,nu):
    """All reported interval arithmetic before conversion to float is rational."""
    ff=dot(Fvec,Fvec);field=flux@Fvec
    B=[int(a)*int(b) for a,b in zip(field,w)]
    # charge conjugation paired ground proxy and odd field give exactly mean 0
    assert dot(B,w)==0
    s=max(map(abs,B)); assert s>0
    b=np.array([x/s for x in B],float)
    # approximate shift is a rational decimal grid; compare true E0 interval below
    d=10**9;ep=round(float(gc['E_u'])*d)
    E=F(ep,d)
    shiftbound=max(abs(E-gc['E_lo']),abs(E-gc['E_u']))
    A=M.astype(float)-diags(np.full(len(w),float(E)))
    Q=LinearOperator(A.shape,matvec=lambda x:A@(A@x)+nu*nu*x,dtype=float)
    y,info=cg(Q,b,atol=0,rtol=1e-12,maxiter=3000);assert info==0
    ys=10**13;yi=[int(round(float(v)*ys)) for v in y]
    # rational exact residual on integer-scaled y: Qy=(dM−ep I)^2 yi/(d²ys)+nu²yi/ys
    Ay=[d*a-ep*c for a,c in zip(mulbig(M,yi),yi)]
    AAy=[d*a-ep*c for a,c in zip(mulbig(M,Ay),Ay)]
    Qy=[a+(nu*d)**2*c for a,c in zip(AAy,yi)]
    den=s*d*d*ys
    r2=sum((x*d*d*ys-z*s)**2 for x,z in zip(B,Qy))
    rnorm=sqrt_upper(F(r2,den**2))
    bnorm=sqrt_upper(F(dot(B,B),s*s))
    factor=F(s*s,gc['ww']*ff)
    estimate=2*factor*F(dot(B,Ay),s*d*ys)
    solveerr=factor*bnorm*rnorm/nu
    # ground-vector error in normalized field and trial; ||F_field|| bounded exactly
    opnorm=sqrt_upper(F(int(np.max(abs(field)))**2,ff))
    delta_b=opnorm*gc['vecerr']
    # norm of true b<=norm trial + delta_b
    normalizedbn=sqrt_upper(factor*F(dot(B,B),s*s))
    stateerr=(2*normalizedbn+delta_b)*delta_b/nu
    shifterr=2*normalizedbn**2*shiftbound/nu**2
    err=solveerr+stateerr+shifterr
    lo=enclosing_decimal(max(F(0),estimate-err),12,False); hi=enclosing_decimal(estimate+err,12,True)
    # independent high precision conventional response on ground eigenvector
    return dict(nu=nu,estimate=float(estimate),lower=float(lo),upper=float(hi),error=float(err),solve_error=float(solveerr),state_error=float(stateerr),shift_error=float(shifterr),normalized_field_norm=float(normalizedbn),probe_max=float(opnorm),rational_lo=lo,rational_hi=hi)

def mom1_bound(M,flux,Fvec,w,gc):
    field=flux@Fvec;ff=dot(Fvec,Fvec)
    n=len(w);numer=0;maxrow=0
    for i in range(n):
        row=0
        for k in range(M.indptr[i],M.indptr[i+1]):
            j=int(M.indices[k])
            c=-int(M.data[k])*(int(field[i])-int(field[j]))**2
            assert c>=0
            row+=c;numer+=c*int(w[i])*int(w[j])
        maxrow=max(row,maxrow)
    est=F(numer,2*gc["ww"]*ff)
    err=F(maxrow,ff)*gc['vecerr']
    lo=est-err;hi=est+err
    assert lo>0
    return lo,hi

def enclosing_decimal(x,digits,upper):
    q=10**digits
    n=x.numerator*q
    r=-((-n)//x.denominator) if upper else n//x.denominator
    return F(r,q)

def jensen(rows,m1):
    """Certified transformed spectral variance, from two Stieltjes samples."""
    ml,mh=m1
    a,b=rows[:2]
    # rows already carry outward decimal rational brackets
    xlo=a['rational_lo']/(2*mh);xhi=a['rational_hi']/(2*ml)
    ylo=b['rational_lo']/(2*mh);yhi=b['rational_hi']/(2*ml)
    delta=b['nu']**2-a['nu']**2
    phi=lambda t:t/(1+delta*t)
    dlo=max(F(0),phi(xlo)-yhi);dhi=max(F(0),phi(xhi)-ylo)
    vl=dlo/delta;vh=dhi*(1+F(delta,a['nu']**2))**3/delta
    # All comparisons rational. ν1=1 -> t in [0,1], maximal variance <=1/4.
    vh=min(vh,F(1,4*a['nu']**4))
    assert vl>0 and vh>=vl
    return dict(m1_lower=float(ml),m1_upper=float(mh),jensen_deficit_lower=float(dlo),jensen_deficit_upper=float(dhi),transformed_variance_lower=float(vl),transformed_variance_upper=float(vh))
def run(shape):
    E,C,P,D,pla=build(*shape)
    M=(2*D+4*P).astype(np.int64).tocsr()
    # signed base3 order means reversal of every electric configuration reverses basis.
    assert np.array_equal(E[::-1],-E)
    vals,V=eigsh(M.astype(float),k=1,which='SA',tol=1e-12,v0=np.ones(len(E)))
    v=V[:,0];v=v if v.sum()>0 else -v
    v=(v+v[::-1])/2
    assert np.min(v)>0
    w=np.rint(v/v.max()*1e13).astype(np.int64);assert min(w)>0
    gc=certificate(M,w)
    lam,f,deg=geometry_probe(C,shape)
    fcount=np.rint(f*1e8).astype(np.int64)
    # Lowest curl probe approximated by explicitly rational direction.
    assert np.linalg.norm(fcount/np.linalg.norm(fcount)-f)<1e-7
    rows=[susceptibility(M,E,fcount,w,gc,nu) for nu in [1,2,4]]
    # direct check using actual ground and numerical resolvent (not part of certificate).
    b=(E@fcount/np.linalg.norm(fcount))*(v/np.linalg.norm(v))
    v0=float(vals[0]);A=M.astype(float)-diags(np.full(len(E),v0))
    for row in rows:
        nu=row["nu"]; Q=LinearOperator(A.shape,matvec=lambda x:A@(A@x)+nu**2*x,dtype=float)
        y,info=cg(Q,A@b,atol=0,rtol=1e-11,maxiter=3000);assert info==0
        exact=float(2*b@y)
        assert row['lower']<=exact<=row['upper'],(shape,row,exact)
        row['direct']=exact
    m1=mom1_bound(M,E,fcount,w,gc)
    spectral=jensen(rows,m1)
    for row in rows:
        del row['rational_lo'];del row['rational_hi']
    result=dict(transformed_spectral_test=spectral,shape=shape,dimension=len(E),lambda_curl=float(lam),ground_lower=float(gc['E_lo']),ground_upper=float(gc['E_u']),second_lower=float(gc['E1lo']),tree_gap=float(gc['gap']),ground_vector_error=float(gc['vecerr']),residual_bound=float(gc['res']),min_integer_amplitude=gc['minw'],tree_depth=gc['maxdepth'],response=rows)
    print(shape, result['tree_gap'],result['ground_vector_error'],[(r['lower'],r['upper']) for r in rows],flush=True)
    return result
if __name__=='__main__':
    results=[run(s) for s in [(2,2,2),(2,2,3),(2,2,4)]]
    Path(__file__).with_suffix('.json').write_text(json.dumps(dict(status='PASS',scaled_H='M=2H,U=1,K=2',results=results),indent=2)+'\n')
