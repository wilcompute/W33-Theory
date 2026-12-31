#!/usr/bin/env python3
"""Actual compact magnetic frustration Ward and integer string rounding."""
import numpy as np, scipy.sparse as sp, math,json,itertools as it
from scipy.sparse.linalg import eigsh,cg,LinearOperator
from scipy.optimize import linprog


def cube():
    V=list(it.product(range(2),repeat=3));edges=[]
    for x in V:
        for a in range(3):
            if x[a]==0:
                y=list(x);y[a]=1;edges.append((x,tuple(y)))
    C=[]
    for a in range(3):
        u,v=(a+1)%3,(a+2)%3
        for side in range(2):
            x=[0]*3;x[a]=side;p=[tuple(x)]
            x[u]=1;p.append(tuple(x));x[v]=1;p.append(tuple(x));x[u]=0;p.append(tuple(x));p.append(p[0])
            row=np.zeros(len(edges),dtype=int)
            for x,y in zip(p,p[1:]):
                if (x,y) in edges:row[edges.index((x,y))]+=1
                else:row[edges.index((y,x))]-=1
            C.append(row*(2*side-1))
    C=np.array(C);assert np.all(C.sum(0)==0);return C
C=cube()
def cube_case(K,R):
    n=np.indices((2*R+1,)*5,dtype=np.int16).reshape(5,-1).T-R
    n=n[(np.maximum(n.max(1),0)-np.minimum(n.min(1),0))<=R]
    N=len(n);E=n@C[:5];Q=(E**2).sum(1)/2
    b=2*R+1;m=b**np.arange(5);ids=(n+R)@m
    lookup=np.full(b**5,-1,dtype=int);lookup[ids]=np.arange(N)
    Ts=[]
    for step in np.concatenate([np.eye(5,dtype=int),-np.ones((1,5),dtype=int)]):
        q=n+step;valid=np.flatnonzero(np.max(abs(q),axis=1)<=R)
        dest=lookup[(q[valid]+R)@m];src=valid[dest>=0];dest=dest[dest>=0]
        Ts.append(sp.coo_matrix((np.ones(len(src)),(dest,src)),shape=(N,N)).tocsr())
    X=[(T+T.T)*.5 for T in Ts];Y=[(T-T.T)*.5 for T in Ts]
    H=sp.diags(Q)-K*sum(X,sp.csr_matrix((N,N)))
    v0=np.exp(-Q/(2*math.sqrt(K+1)));v0/=np.linalg.norm(v0)
    e,v=eigsh(H,k=1,which='SA',tol=2e-12,v0=v0);psi=v[:,0];A=H-sp.diags(np.full(N,e[0]))
    lop=LinearOperator((N,N),matvec=lambda z:A@z+psi*(psi@z))
    cos=np.array([psi@(x@psi) for x in X]);assert np.ptp(cos)<1e-8
    # exact finite-cutoff spectral resolvent for arbitrary magnetic sine direction
    S=np.column_stack([y@psi for y in Y]);S-=psi[:,None]*(psi@S)
    Z=np.column_stack([cg(lop,S[:,j],rtol=1e-10,atol=1e-12,maxiter=3000)[0] for j in range(6)])
    Mminus=S.T@Z;Mzero=S.T@S;Mone=S.T@(A@S)
    # frustration Hessian exactly K diag(cos)-2K² Mminus.
    Hfr=K*np.diag(cos)-2*K*K*Mminus
    assert np.linalg.eigvalsh(Hfr).min()>-1e-8
    # independent finite-difference ground twists, only inexpensive cases
    probe=np.ones(6)/math.sqrt(6);fd=None
    if R<=4:
        s=.001
        def twisted(s):
            Hs=sp.diags(Q,dtype=complex)-K*sum(((np.exp(1j*s*g)*t+np.exp(-1j*s*g)*t.T)*.5 for g,t in zip(probe,Ts)),sp.csr_matrix((N,N),dtype=complex))
            return eigsh(Hs,k=1,which='SA',return_eigenvectors=False,tol=1e-11,v0=psi.astype(complex))[0]
        plus=twisted(s);minus=twisted(-s);fd=(plus+minus-2*e[0])/s**2
        assert plus>=e[0]-1e-10 and minus>=e[0]-1e-10
        assert abs(fd-probe@Hfr@probe)<1e-4
    # continuum moment RHS via actual finite-cutoff angular density (no approximated cos).
    Ngrid=16;grid=2*np.pi*(np.arange(Ngrid)+.5)/Ngrid-np.pi
    arr=np.zeros((Ngrid,)*5,dtype=complex)
    np.add.at(arr,tuple((n%Ngrid).T),psi*np.exp(1j*grid[0]*n.sum(1)))
    prob=(abs(np.fft.ifftn(arr)*Ngrid**5)**2/Ngrid**5).ravel()
    angle=grid[np.array(np.unravel_index(np.arange(Ngrid**5),(Ngrid,)*5)).T]
    B=np.column_stack([angle,-angle.sum(1)]);cc=np.cos(B);mean=prob@cc
    assert np.max(abs(mean-cos))<1e-9
    var=float(np.mean(prob@(cc**2)-mean**2))
    # moment RHS U/2 E||C^T diag(cos)g||²
    rhs=.5*(C@C.T)*((cc*prob[:,None]).T@cc)
    longitudinal=np.ones(6)/math.sqrt(6)
    p0=float(longitudinal@Mzero@longitudinal);pm=float(longitudinal@Mminus@longitudinal)
    bound=math.sqrt(3*cos.mean()*var/K)
    return dict(K=K,R=R,N=N,cos=float(cos.mean()),cos_var=var,mminus_max=float(np.linalg.eigvalsh(Mminus).max()),
           exact_upper=float(cos.mean()/(2*K)),min_frustration_hessian=float(np.linalg.eigvalsh(Hfr).min()),
           longitudinal_m0=p0,longitudinal_mminus=pm,longitudinal_cov_bound=bound,
           frustration_fd=fd,moment_cutoff_res=float(abs(Mone-rhs).max()),longitudinal_curvature=float(longitudinal@Hfr@longitudinal))

def graph(L):
    vs=list(it.product(range(L),repeat=3));idx={x:i for i,x in enumerate(vs)};edges=[]
    for x in vs:
        for a in range(3):
            y=list(x);y[a]=(y[a]+1)%L;edges.append((idx[x],idx[tuple(y)],a,x))
    N=len(vs);M=len(edges)
    D=sp.coo_matrix((np.tile([-1,1],M),(np.array([(a,b) for a,b,_,_ in edges]).ravel(),np.repeat(np.arange(M),2))),shape=(N,M)).tocsr()
    return vs,edges,D

def rounding(x,edges,D,rng,det=False):
    # Fractional cycle rounding preserving integer divergence and sign.
    z=x.copy();lo=np.floor(x+1e-9);hi=np.ceil(x-1e-9);cost=np.sign(x)
    q=np.rint(D@x)
    for step in range(len(x)+1):
        fractional=np.flatnonzero(abs(z-np.rint(z))>1e-8)
        if len(fractional)==0:break
        G={};emap={}
        for e in fractional:
            a,b,*_=edges[e];G.setdefault(a,[]).append(b);G.setdefault(b,[]).append(a);emap[frozenset((a,b))]=e
        # Walk without immediate backtracking until a vertex repeats; fractional degree>=2.
        a=next(iter(G));path=[a];seen={a:0}
        while True:
            b=next(v for v in G[a] if len(path)==1 or v!=path[-2])
            if b in seen:
                nodes=path[seen[b]:]+[b];cy=list(zip(nodes[:-1],nodes[1:]));break
            seen[b]=len(path);path.append(b);a=b
        # find_cycle gives ordered edges.
        es=[];sign=[]
        for a,b in cy:
            e=emap[frozenset((a,b))];es.append(e);sign.append(1 if edges[e][:2]==(a,b) else -1)
        es=np.array(es);sg=np.array(sign)
        dp=min(np.where(sg>0,hi[es]-z[es],z[es]-lo[es]))
        dm=min(np.where(sg>0,z[es]-lo[es],hi[es]-z[es]))
        assert min(dp,dm)>1e-9
        slope=np.dot(cost[es],sg)
        choose= (slope<=0) if det else (rng.random()<dm/(dp+dm))
        z[es]+=sg*(dp if choose else -dm)
    zz=np.rint(z).astype(int);assert np.max(abs(z-zz))<1e-7
    assert np.max(abs(D@zz-q))<1e-7 and np.all(zz>=lo-1e-8) and np.all(zz<=hi+1e-8)
    if det:assert abs(zz).sum()<=abs(x).sum()+1e-7
    return zz

def compact_tests():
    rng=np.random.default_rng(11);report=[]
    for L in [3,4,6]:
        vs,edges,D=graph(L);N=L**3
        # compact primal link A and dual-oriented principal plaquette b. Face at dual
        # edge uses primal perpendicular plaquette at head vertex; divergence cancels Bianchi.
        for scale in [.3,.9,2.]:
            A=rng.normal(size=(3,L,L,L))*scale
            B=np.stack([np.roll(A[(i+2)%3],-1,axis=(i+1)%3)-A[(i+2)%3]-np.roll(A[(i+1)%3],-1,axis=(i+2)%3)+A[(i+1)%3] for i in range(3)])
            B=np.stack([np.roll(B[i],-1,axis=i) for i in range(3)])
            # exact curl as dual current is divergence-free with this convention
            B=(B+np.pi)%(2*np.pi)-np.pi;bf=np.moveaxis(B,0,-1).ravel()
            x=-bf/(2*np.pi);q=np.rint(D@x);assert np.max(abs(D@x-q))<1e-10
            # project sine onto ker C^T: dual grad + harmonic, by Fourier
            s=np.moveaxis(np.sin(B),0,-1).ravel();d=(D@s).reshape((L,)*3)
            w=2*np.pi*np.fft.fftfreq(L);lam=sum(np.reshape(4*np.sin(w/2)**2,[L if i==j else 1 for i in range(3)]) for j in range(3))
            pot=np.fft.ifftn(np.divide(np.fft.fftn(d),lam,out=np.zeros_like(np.fft.fftn(d)),where=lam>0)).real
            long=D.T@pot.ravel();harm=np.tile(s.reshape(-1,3).mean(0),N)
            xt=-(long+harm+bf-s)/(2*np.pi)
            assert np.max(abs(D@xt-q))<1e-10
            assert np.max(abs(xt.reshape(-1,3).sum(0)-x.reshape(-1,3).sum(0)))<1e-9
            v=rounding(xt,edges,D,rng,det=True)
            diff=xt.reshape(-1,3).sum(0)-v.reshape(-1,3).sum(0)
            wind=np.rint(diff/L).astype(int);assert np.max(abs(diff/L-wind))<1e-8
            vv=v.copy()
            for i in range(3):
                for e,(_,_,a,site) in enumerate(edges):
                    if a==i and all(site[j]==0 for j in range(3) if j!=i):vv[e]+=wind[i]
            assert np.max(abs(D@vv-q))<1e-8
            assert np.max(abs(vv.reshape(-1,3).sum(0)-xt.reshape(-1,3).sum(0)))<1e-8
            assert abs(vv).sum()<=3*abs(xt).sum()+1e-7
            report.append(dict(L=L,scale=scale,charges=int(abs(q).sum()),raw_flux_l1=float(abs(x).sum()),corrected_flux_l1=float(abs(xt).sum()),integer_l1=int(abs(v).sum()),fixed_sector_l1=int(abs(vv).sum())))
    # independent mean preservation control by repeated exact cycle-rounding.
    L=3;_,edges,D=graph(L);M=len(edges);x=np.zeros(M)
    for i,(_,_,a,site) in enumerate(edges):
        if a==0 and site[1:]==(0,0):x[i]=.37
    draws=np.array([rounding(x,edges,D,rng) for _ in range(5000)])
    return dict(cases=report,rounding_mean_res=float(abs(draws.mean(0)-x).max()))
if __name__=='__main__':
    print(json.dumps(dict(cube=[cube_case(K,R) for K,R in [(.1,3),(1,4),(10,5),(10,6)]],flows=compact_tests()),indent=2))
