#!/usr/bin/env python3
"""Dilute unbound reciprocal matter: stoquastic hybrid bound and compact controls."""
import itertools,math,json
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import eigsh
from scipy.linalg import eigh

def open_geometry(L,full=True):
    xyz=np.array(list(itertools.product(range(L),repeat=3)),int)
    N=L**3;ix=np.arange(N).reshape((L,)*3)
    tails=[];heads=[];axes=[]
    for a in range(3):
      left=[slice(None)]*3;right=left.copy();left[a]=slice(0,-1);right[a]=slice(1,None)
      t=ix[tuple(left)].ravel();w=ix[tuple(right)].ravel()
      tails.extend(t);heads.extend(w);axes.extend([a]*len(t))
    tails=np.array(tails);heads=np.array(heads);axes=np.array(axes);m=len(tails)
    B=sparse.coo_matrix((np.r_[np.ones(m,int),-np.ones(m,int)],(np.r_[tails,heads],np.r_[np.arange(m),np.arange(m)])),shape=(N,m)).tocsr()
    eidx={(int(t),int(a)):i for i,(t,a) in enumerate(zip(tails,axes))}
    fr=[];fc=[];fv=[];p=0
    for a,b in itertools.combinations(range(3),2):
      ranges=[range(L)]*3;ranges[a]=range(L-1);ranges[b]=range(L-1)
      for x in itertools.product(*ranges):
        y=list(x);y[a]+=1;z=list(x);z[b]+=1
        for t,d,s in [(ix[x],a,1),(ix[tuple(y)],b,1),(ix[tuple(z)],a,-1),(ix[x],b,-1)]:
            fr.append(eidx[int(t),d]);fc.append(p);fv.append(s)
        p+=1
    F=sparse.coo_matrix((fv,(fr,fc)),shape=(m,p),dtype=np.int64).tocsr()
    assert not np.any((B@F).data)
    kl=math.pi/L;lev=4*math.sin(kl/2)**2;lam=3*lev
    v=math.sqrt(2/L)*np.cos(kl*(np.arange(L)+.5));d=(v[:-1]-v[1:])/math.sqrt(lev)
    pol=np.array([[1.,-1.,0.],[1.,1.,-2.]])
    pol/=np.linalg.norm(pol,axis=1)[:,None]
    uu=[]
    for e in pol:
        u=np.zeros(m)
        for a in range(3):
            mask=axes==a;xx=xyz[tails[mask]]
            val=e[a]*d[xx[:,a]]
            for j in range(3):
                if j!=a:val*=v[xx[:,j]]
            u[mask]=val
        assert abs(u@u-1)<1e-12
        assert max(abs(B@u))<1e-12 and max(abs(F@(F.T@u)-lam*u))<1e-12
        uu.append(u)
    assert abs(uu[0]@uu[1])<1e-12
    return B,F,np.array(uu),lam,tails,heads,axes

def gaussian_case(L,h,q,ns=8):
    B,F,uu,lam,tails,heads,axes=open_geometry(L);N=B.shape[0]
    u=uu[0];w=math.sqrt(lam);U=K=1.
    a=np.diag(np.sqrt(np.arange(1,ns)),1);A=(a+a.T)/math.sqrt(2*w)
    eig,vec=eigh(A);Hosc=np.diag(w*(np.arange(ns)+.5))
    # Supplied degree diagonal and canceling static charge-offset potential
    # expose a delocalized matter band rather than pinning to a fixed source.
    deg=np.asarray(abs(B).sum(axis=1)).ravel()
    H=sparse.kron(sparse.eye(N),sparse.csr_matrix(Hosc),format='csr')+sparse.diags(np.repeat(h*deg,ns))
    rr=[];cc=[];vv=[]
    for l,(i,j) in enumerate(zip(tails,heads)):
       T=(vec*np.exp(1j*q*u[l]*eig))@vec.T
       R,C=np.indices((ns,ns))
       rr.extend((j*ns+R).ravel());cc.extend((i*ns+C).ravel());vv.extend((-h*T).ravel())
    H=H+sparse.coo_matrix((vv,(rr,cc)),shape=H.shape).tocsr()+sparse.coo_matrix((np.conjugate(vv),(cc,rr)),shape=H.shape).tocsr()
    # operator has complex entries, but initial uniform-matter x oscillator vacuum works
    init=np.zeros(N*ns);init[::ns]=1
    E,psi=eigsh(H,k=1,which='SA',tol=2e-10,v0=init)
    E=float(E[0]);psi=psi[:,0]
    p=psi.reshape(N,ns);mprob=np.sum(abs(p)**2,axis=1)
    # magnetic quadrature and oscillator occupation
    b=(p@a.T).ravel();M=(math.sqrt(lam)*(p@A.T)).ravel()
    tot=float(np.vdot(M,M).real);err=H@M-(E+w)*M
    rms=float(np.linalg.norm(err)/math.sqrt(tot))
    D=float(h*q*q*np.max(np.bincount(np.r_[tails,heads],weights=np.r_[u*u,u*u],minlength=N)))
    eps=D/lam
    lambda_err=max(np.max(abs(F@(F.T@x)-lam*x)) for x in uu)
    # Rest Hamiltonian at A=0 is graph Laplacian with bottom 0, no residual modes in control.
    occupation=float(np.vdot(b,b).real)
    return dict(L=L,N=N,h=h,q=q,physical_dim=N*ns,soft_frequency=w,scaled_frequency=L*w,
      polarization_max_abs=float(max(abs(u))),polarization_divergence=float(max(abs(B@u))),curl_eigen_residual=float(lambda_err),
      D_bound=D,epsilon=D/lam,occupation=occupation,occupation_bound=eps/4,
      ground_energy_above_soft_vacuum=E-w/2,ground_energy_excess_bound=eps*w/4,
      magnetic_relative_rms=rms/w,relative_residue=tot/(w/2),matter_participation_fraction=float(1/(N*np.sum(mprob*mprob))),
      soft_boundary_probability=float(np.sum(abs(p[:,-1])**2)),spectral_weight_bound_within_relative_halfwidth_half=max(0.,1-(rms/w)**2/.25))

def compact_cube(S,Q,R,h):
    B,F,uu,lam,tails,heads,axes=open_geometry(2);B=B.toarray();F=F.toarray();N=B.shape[0];m=B.shape[1]
    par=list(range(N));tree=[];ch=[]
    def root(i):
        while par[i]!=i:i=par[i]
        return i
    for l,(i,j) in enumerate(zip(tails,heads)):
        a,b=root(i),root(j)
        if a!=b:tree.append(l);par[a]=b
        else:ch.append(l)
    C=np.zeros((m,len(ch)),int);C[ch,:]=np.eye(len(ch),dtype=int);T=B[1:,tree]
    C[tree,:]=np.rint(np.linalg.solve(T,-B[1:,ch])).astype(int)
    P=F[ch,:];assert np.array_equal(C@P,F)
    freq=math.sqrt(lam);g=(F.T@uu[0])/freq
    assert abs(g@g-1)<1e-12
    # scalar static Coulomb energy off-set explicitly removed to test unpinned transport
    G=np.linalg.pinv(B@B.T);d=len(ch);width=2*R+1
    dim=width**d;powers=width**np.arange(d,dtype=np.int64)
    idx=np.arange(dim,dtype=np.int64);n=idx[:,None]//powers[None,:]%width-R
    Eall=n@C.T;sectors=[]
    deg=np.sum(abs(B),axis=1)
    for v in range(N):
        q=np.zeros(N,int);q[0]+=Q;q[v]-=Q
        ev=np.zeros(m,int);ev[tree]=np.rint(np.linalg.solve(T,q[1:])).astype(int)
        e=Eall+ev;mask=np.max(abs(e),axis=1)<=R;ids=idx[mask];nn=n[mask];ee=e[mask]
        mm=len(ids);lookup=np.full(dim,-1,np.int32);lookup[ids]=np.arange(mm)
        assert np.all(ee@B.T==q)
        H=sparse.diags(np.sum(ee.astype(float)**2,axis=1)/(2*S)+P.shape[1]*S-q@G@q/(2*S)+h*deg[v])
        M=sparse.csr_matrix((mm,mm),dtype=np.complex128)
        for a,p in zip(g,P.T):
            good=np.max(abs(nn+p),axis=1)<=R;ii=np.flatnonzero(good);jj=lookup[ids[ii]+p@powers];good=jj>=0;ii=ii[good];jj=jj[good]
            assert np.all(ee[jj]-ee[ii]==C@p)
            Tshift=sparse.coo_matrix((np.ones(len(ii)),(jj,ii)),shape=(mm,mm)).tocsr()
            H=H-S/2*(Tshift+Tshift.T);M=M+a*math.sqrt(S)/(2j)*(Tshift-Tshift.T)
        sectors.append(dict(H=H,M=M,lookup=lookup,ids=ids,n=nn,e=ee,ev=ev))
    offsets=np.cumsum([0]+[len(s['ids']) for s in sectors]);rr=[];cc=[];ph=[]
    for l,(i,j) in enumerate(zip(tails,heads)):
        disp=sectors[i]['ev']-sectors[j]['ev'];disp[l]+=Q
        shift=disp[ch];assert np.array_equal(C@shift,disp)
        ii=np.flatnonzero(np.max(abs(sectors[i]['n']+shift),axis=1)<=R)
        jj=sectors[j]['lookup'][sectors[i]['ids'][ii]+shift@powers];good=jj>=0;ii=ii[good];jj=jj[good]
        e=np.zeros(m,int);e[l]=Q;assert np.all(sectors[j]['e'][jj]-sectors[i]['e'][ii]==e)
        rr.extend(jj+offsets[j]);cc.extend(ii+offsets[i]);ph.extend([Q/math.sqrt(S)*uu[0,l]]*len(ii))
    T=sparse.coo_matrix((np.ones(len(rr)),(rr,cc)),shape=(offsets[-1],offsets[-1])).tocsr()
    H=sparse.block_diag([s['H'] for s in sectors],format='csr')-h*(T+T.T);M=sparse.block_diag([s['M'] for s in sectors],format='csr')
    vals,V=eigsh(H,k=1,which='SA',tol=2e-11,v0=np.ones(offsets[-1]));E=float(vals[0]);psi=V[:,0]
    y=M@psi;norm=float(np.vdot(y,y).real)
    res=H@y-(E+freq)*y
    ms=float(np.vdot(res,res).real/norm)
    p=[float(np.sum(abs(psi[offsets[i]:offsets[i+1]])**2)) for i in range(N)]
    ext=[]
    if S==1 and R==3:
        phase=np.array(ph);base=sparse.block_diag([x['H'] for x in sectors],format='csr')
        Dext=float(h*Q*Q/S*max(np.bincount(np.r_[tails,heads],weights=np.r_[uu[0]**2,uu[0]**2],minlength=N)))
        for t in [.25,.5,1.]:
            Tt=sparse.coo_matrix((np.exp(1j*t*phase),(rr,cc)),shape=T.shape).tocsr()
            Ht=base-h*(Tt+Tt.conj().T)
            et=float(eigsh(Ht,k=1,which='SA',tol=2e-11,v0=psi,return_eigenvectors=False)[0])
            assert et>=E-1e-8 and et-E<=Dext*t*t/2+1e-8
            ext.append(dict(external_phase_scale=t,energy_difference=et-E,upper_bound=Dext*t*t/2))
    return dict(S=S,Q=Q,R=R,h=h,states=int(offsets[-1]),actual_forward_hops=len(rr),
        mode_frequency=freq,magnetic_relative_residue=norm/(freq/2),full_residual_mse=ms,
        central_frequency=float(np.vdot(y,H@y-E*y).real/norm),relative_rms=math.sqrt(ms)/freq,
        participation_fraction=1/(N*sum(x*x for x in p)),matter_probabilities=p,external_matter_phase_stiffness_controls=ext)

if __name__=='__main__':
    gs=[gaussian_case(L,1.2,2.) for L in [3,4,6,8,12,16]]
    cs=[compact_cube(S,Q,R,.8) for S,Q,R in [(1,1,3),(2,1,4),(4,2,4),(4,2,5)]]
    print(json.dumps(dict(unbound_gaussian_cases=gs,unbound_compact_controls=cs,
        total_compact_states=sum(x['states'] for x in cs),total_forward_hops=sum(x['actual_forward_hops'] for x in cs)),indent=2))
