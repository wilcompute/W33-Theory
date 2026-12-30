"""Reference modular algebra: exact oriented stress reconstruction on harmonic lattices."""
import itertools,json
import numpy as np
from numpy.linalg import eigh,norm
rng=np.random.default_rng(13153)

def modes(D,L,m,beta=np.inf,kappa=1):
    ks=np.array(np.meshgrid(*[2*np.pi*np.arange(L)/L]*D,indexing='ij')).reshape(D,-1)
    om=np.sqrt(m*m+4*kappa*np.sum(np.sin(ks/2)**2,axis=0))
    c=np.ones_like(om) if np.isinf(beta) else 1/np.tanh(beta*om/2)
    X=c/(2*om);P=c*om/2
    return ks,om,X,P

def modular(x,p):
    n=np.sqrt(x*p);assert n>.5
    e=np.log1p(1/(n-.5))
    return e*np.sqrt(p/x),e*np.sqrt(x/p)

def calibration(D,L,m,beta=np.inf):
    ks,om,X,P=modes(D,L,m,beta)
    x0,p0=np.mean(X),np.mean(P)
    x1,p1=np.mean(X*np.cos(ks[0])),np.mean(P*np.cos(ks[0]))
    a,b=modular(x0,p0)
    am,bm=modular(x0-x1,p0-p1)
    ap,bp=modular(x0+x1,p0+p1)
    ad,bd=(ap+am)/2,(bp+bm)/2
    ao,bo=(ap-am)/2,(bp-bm)/2
    # Q=s q, P=p/s
    s=(a/b)**.25
    return dict(a=a,b=b,ad=ad,bd=bd,ao=ao,bo=bo,
        omega=np.sqrt(a*b),s=s,A=ao/s**2,B=bo*s**2,
        diagq=ad/s**2,diagp=bd*s**2,orient=a*bo+b*ao,div=a*bd-b*ad)

def geometry(D,L):
    sites=list(np.ndindex(*(L,)*D))
    coords=np.array(sites); ind=lambda v:np.ravel_multi_index(tuple(np.asarray(v)%L),(L,)*D)
    adj=np.array([[ind(x+y) for y in np.eye(D,dtype=int)] for x in coords])
    return coords,adj

def mat(n,i,j,c=1):
    G=np.zeros((2*n,2*n))
    if i==j:G[i,i]=2*c
    else:G[i,j]=G[j,i]=c
    return G
def sym(n):
    return np.block([[np.zeros((n,n)),np.eye(n)],[-np.eye(n),np.zeros((n,n))]])
def bracket(G,F,J):return G@J@F-F@J@G
def qeval(G,z):return z@G@z/2
def graph_test(D,L,m,beta):
    X,adj=geometry(D,L);n=len(X);J=sym(n);cal=calibration(D,L,m,beta)
    A,B,w,s=cal['A'],cal['B'],cal['omega'],cal['s'];assert min(abs(A+B),abs(A-B))>1e-8
    qs=lambda i,j:mat(n,i,j)
    ps=lambda i,j:mat(n,n+i,n+j)
    qp=lambda i,j:mat(n,i,n+j)
    K=[w*(qs(i,i)+ps(i,i))/2 for i in range(n)]
    Lfun=lambda i,G:bracket(K[i],G,J)/w
    edges={}
    err=0
    for i in range(n):
        for j in adj[i]:
            kij=.5*cal['diagq']*(qs(i,i)+qs(j,j))+.5*cal['diagp']*(ps(i,i)+ps(j,j))+A*qs(i,j)+B*ps(i,j)
            C=Lfun(i,Lfun(i,Lfun(j,Lfun(j,kij))))
            Dm=Lfun(i,Lfun(j,C))
            Q=(A*C-B*Dm)/(A*A-B*B);P=(A*Dm-B*C)/(A*A-B*B)
            edges[tuple(sorted((i,j)))]=Q
            err=max(err,norm(Q-qs(i,j)),norm(P-ps(i,j)),
                norm(Lfun(i,Lfun(j,Q))-ps(i,j)),
                norm(bracket(Q,-Lfun(i,Q),J)-qs(j,j)))
            if i==0:
                # Orientation operator in physical coordinates, normalized qp is unchanged.
                oracle=cal['div']*(qp(i,i)-qp(j,j))+cal['orient']*(qp(i,j)-qp(j,i))
                err=max(err,norm(bracket(K[i]-K[j],kij,J)-oracle))
    # Propagate along connected graph to generate every pair of sites.
    Qmat=dict(edges);count=0
    for _ in range(n):
        for i,k in itertools.combinations(range(n),2):
            if (i,k) in Qmat:continue
            for j in range(n):
                if j in (i,k):continue
                ij=tuple(sorted((i,j)));jk=tuple(sorted((j,k)))
                if ij not in Qmat or jk not in Qmat:continue
                Qmat[(i,k)]=bracket(Qmat[ij],-Lfun(j,Qmat[jk]),J)
                count+=1;break
        if len(Qmat)==n*(n-1)//2:break
    assert len(Qmat)==n*(n-1)//2
    basis=[]
    for (i,j),Q in Qmat.items():
        basis.extend([Q,Lfun(i,Q),Lfun(j,Q),Lfun(i,Lfun(j,Q))])
        err=max(err,norm(Q-qs(i,j)))
    for i in range(n):
        j=adj[i,0];Q=Qmat[tuple(sorted((i,j)))]
        qi=bracket(Q,-Lfun(j,Q),J)
        # [Q_i²,K_i]/(i ω) = 2 Q_i P_i (symmetrized)
        pi=2*K[i]/w-qi
        di=Lfun(i,qi)/(-2)
        basis.extend([qi,pi,di])
        err=max(err,norm(qi-qs(i,i)),norm(pi-ps(i,i)),norm(di-qp(i,i)))
    ti=np.triu_indices(2*n)
    Bmat=np.stack([x[ti] for x in basis])
    rank=np.linalg.matrix_rank(Bmat,tol=1e-8);assert rank==n*(2*n+1)
    # Direct physical energy continuity / momentum Ward, reconstructed matrices.
    H=np.zeros((2*n,2*n));hs=[];curr={}
    for i in range(n):
        hi=(s*s*ps(i,i)+m*m/s**2*qs(i,i))/2
        nbr=list(adj[i])+[j for j in range(n) if i in adj[j]]
        for j in nbr:
            hi+=(qs(i,i)+qs(j,j)-2*qs(i,j))/(4*s*s)
            curr[i,j]=(qp(i,i)+qp(i,j)-qp(j,i)-qp(j,j))/2
        hs.append(hi);H+=hi
    we=0;ke=0
    for i in range(n):
        we=max(we,norm(bracket(hs[i],H,J)+sum(x for (k,l),x in curr.items() if k==i)))
    for z in range(D):
        Pmom=sum((qp(adj[i,z],i)-qp(i,adj[i,z]))/2 for i in range(n))
        ke=max(ke,norm(bracket(Pmom,H,J)),norm(sum(curr[i,adj[i,z]] for i in range(n))+Pmom))
    local_momentum_err=0.
    minus=np.argsort(adj,axis=0)
    for aidx in range(D):
        flux={}
        for i in range(n):
            ja=adj[i,aidx];ia=minus[i,aidx]
            for bidx in range(D):
                jb=adj[i,bidx]
                flux[i,bidx]=-(qs(jb,ja)-qs(jb,ia)-qs(i,ja)+qs(i,ia))/(2*s*s)
            z=(s*s*ps(i,ja)-m*m*qs(i,ja)/(s*s))/2
            for bidx in range(D):
                ib=minus[i,bidx];jab=adj[ib,aidx]
                z-=(qs(i,ja)-qs(i,jab)-qs(ib,ja)+qs(ib,jab))/(2*s*s)
            flux[i,aidx]-=z
        for i in range(n):
            pden=(qp(adj[i,aidx],i)-qp(minus[i,aidx],i))/2
            div=sum(flux[i,bidx]-flux[minus[i,bidx],bidx] for bidx in range(D))
            local_momentum_err=max(local_momentum_err,norm(bracket(pden,H,J)+div))
    assert err<1e-8 and we<1e-8 and ke<1e-8 and local_momentum_err<1e-8
    return dict(D=D,L=L,n=n,m=m,beta='vacuum' if np.isinf(beta) else beta,rank=rank,
        algebra_dimension=n*(2*n+1),nonedge_generated=count,operator_error=err,energy_Ward_error=we,momentum_Ward_error=ke,local_momentum_Ward_error=local_momentum_err)

def large_test(D,L,m,beta):
    cal=calibration(D,L,m,beta);x,adj=geometry(D,L);n=len(x)
    a,b,ad,bd,ao,bo=(cal[k] for k in ['a','b','ad','bd','ao','bo'])
    A,B,s=cal['A'],cal['B'],cal['s']
    assert min(abs(A-B),abs(A+B))>1e-8
    q=rng.normal(size=n);p=rng.normal(size=n)
    Q=s*q;P=p/s
    # exact scalar evaluation of recovered observables; p reverses orientation
    errs=[];W=[];direct=[];relerrs=[];site_d=np.empty(n)
    qdiag=.5*a*q*q+.5*b*p*p
    for z in range(D):
        j=adj[:,z]
        direct.append(float(.5*np.sum(p*q[j]-p[j]*q)))
        expr=cal['div']*(q*p-q[j]*p[j])+cal['orient']*(q*p[j]-q[j]*p)
        witness=-np.sum(expr)/(2*cal['orient'])
        W.append(float(witness));errs.append(abs(witness-direct[-1]))
        # Extract q_i q_j and p_i p_j from the two isolated modular cross phases.
        c=A*Q*Q[j]+B*P*P[j];d=B*Q*Q[j]+A*P*P[j]
        qr=(A*c-B*d)/(A*A-B*B)/s**2;pr=(A*d-B*c)/(A*A-B*B)*s*s
        errs.extend([np.max(abs(qr-q*q[j])),np.max(abs(pr-p*p[j]))])
        ep=.5*ad*(q*q+q[j]*q[j])+.5*bd*(p*p+p[j]*p[j])+ao*q*q[j]+bo*p*p[j]
        # all site and edge relative entropies unchanged by time reversal.
        em=.5*ad*(q*q+q[j]*q[j])+.5*bd*((-p)**2+(-p[j])**2)+ao*q*q[j]+bo*(-p)*(-p[j])
        relerrs.append(np.max(abs(ep-em)))
    # Local energy conservation for random q,p via physical nearest-neighbor Hamilton equations.
    h=.5*(p*p+m*m*q*q);pd=-m*m*q
    jdiv=np.zeros(n);dh=p*pd+m*m*q*p
    for z in range(D):
        j=adj[:,z];dq=q-q[j];dp=p-p[j]
        bond=dq*dq/4
        h+=bond;np.add.at(h,j,bond)
        f=-dq;pd+=f;np.add.at(pd,j,-f)
        flux=dq*(p+p[j])/2
        jdiv+=flux;np.add.at(jdiv,j,-flux)
    dh=p*pd+m*m*q*p
    for z in range(D):
        j=adj[:,z];v=.5*(q-q[j])*(p-p[j]);dh+=v;np.add.at(dh,j,v)
    we=np.max(abs(dh+jdiv))
    # Exact local momentum Ward: flux is generally nonsymmetric at finite mesh.
    minus=np.argsort(adj,axis=0)
    stress_err=0.
    for aidx in range(D):
        ja=adj[:,aidx];ia=minus[:,aidx]
        Dq=(q[ja]-q[ia])/2;Dp=(p[ja]-p[ia])/2
        dpi=pd*Dq+p*Dp
        flux=[-(q[adj[:,bidx]]-q)*Dq for bidx in range(D)]
        z=(p*p[ja]-m*m*q*q[ja])/2
        for bidx in range(D):
            bminus=minus[:,bidx];r=q-q[bminus]
            z-=r*r[ja]/2
        flux[aidx]-=z
        div=sum(f-f[minus[:,bidx]] for bidx,f in enumerate(flux))
        stress_err=max(stress_err,np.max(abs(dpi+div)))
    assert max(errs)<1e-8 and we<1e-8 and stress_err<1e-8
    return dict(D=D,L=L,n=n,m=m,beta='vacuum' if np.isinf(beta) else beta,
      orient=cal['orient'],AplusB=A+B,AminusB=A-B,
      modular_momentum=W,physical_momentum=direct,relative_record_time_reversal_error=max(relerrs),
      max_reconstruct_error=max(errs),max_local_Ward_error=we,max_local_momentum_Ward_error=stress_err)

def finite_fock_test():
    # Two oscillator cutoff has exact CCR on interior levels.
    N=10;an=np.diag(np.sqrt(np.arange(1,N)),1);x=(an+an.T)/np.sqrt(2);p=-1j*(an-an.T)/np.sqrt(2)
    I=np.eye(N);q0=np.kron(x,I);q1=np.kron(I,x);p0=np.kron(p,I);p1=np.kron(I,p)
    cal=calibration(1,32,.25)
    a,b,ad,bd,ao,bo=(cal[k] for k in ['a','b','ad','bd','ao','bo'])
    ki=(a*q0@q0+b*p0@p0)/2;kj=(a*q1@q1+b*p1@p1)/2
    kij=(ad*(q0@q0+q1@q1)+bd*(p0@p0+p1@p1))/2+ao*q0@q1+bo*p0@p1
    oracle=cal['div']*(q0@p0+p0@q0-q1@p1-p1@q1)/2+cal['orient']*(q0@p1-q1@p0)
    d=((ki-kj)@kij-kij@(ki-kj))/1j-oracle
    cols=[i*N+j for i in range(N-4) for j in range(N-4)]
    err=np.max(abs(d[:,cols]));assert err<1e-9
    return dict(cutoff=N,interior_columns=len(cols),commutator_error=float(err))
if __name__=='__main__':
    scan=[large_test(D,L,m,beta) for D,L in [(1,32),(2,12),(3,7)] for m in [.1,.25,1,3,10] for beta in [np.inf,.7]]
    graphs=[graph_test(D,L,m,beta) for D,L in [(1,5),(1,7),(2,3)] for m in [.25,3] for beta in [np.inf,.7]]
    print(json.dumps(dict(scan=scan,graphs=graphs,fock=finite_fock_test()),separators=(',',':'),default=lambda x:x.item()))
