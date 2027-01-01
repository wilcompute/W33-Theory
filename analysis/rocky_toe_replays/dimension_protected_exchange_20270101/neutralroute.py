"""Three-record minimal chirp selection, its CP order port, and symmetric E6 neutrino escape."""
import numpy as np,itertools as it,json
from pathlib import Path
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
from scipy.linalg import expm
w=np.exp(2j*np.pi/3);r=np.arange(3)
chirp=np.array([w**((p*r*r+k*r)%3)/np.sqrt(3) for p,k in it.product([1,2],range(3))])
fourier=np.array([w**(k*r)/np.sqrt(3) for k in range(3)])
allrays=np.vstack([chirp,np.eye(3)])

# actual previous E6 deterministic tensor/record comparator
D=np.diag([1/256,1/16,1]);rho=1/8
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

# Gauge-covariant transport on actual Grassmannian of spare-sector light nullspace
from itertools import product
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
def order_interference(X,W,XS,frames):
    ids=[8,0,3,6,1];q=frames[8,0]
    def table(i,j):return (D@np.concatenate([X[i]@D,W[j]@D],axis=1)@q).T/np.sqrt(2)
    m=table(2,7);H=m@m.conj().T;H/=np.trace(H).real
    di=table(4,6);M=D@(XS[7]+9*np.outer(allrays[7],allrays[7]))@D
    nu=di@np.linalg.solve(M,di.T)
    _,Wl,_=route_set((8,0),frames);R=Wl['mixed_square_inverse'].conj();nu=R@nu@R.T
    K=nu@nu.conj().T;K/=np.trace(K).real
    def dilation(A):
        v,U=np.linalg.eigh(np.eye(3)-A@A)
        B=(U*np.sqrt(np.maximum(v,0)))@U.conj().T
        return np.block([[A,B],[B,-A]])
    A=dilation(H);B=dilation(K)
    # two ancillas: first gate on ancilla a and family, second on b and family
    def embed(g,axis):
        C=np.zeros((12,12),complex)
        for a,b,i in product(range(2),range(2),range(3)):
            col=(2*a+b)*3+i
            for j in range(3):
              for z in range(2):
                row=(2*z+b)*3+j if axis==0 else (2*a+z)*3+j
                C[row,col]=g[z*3+j,(a if axis==0 else b)*3+i]
        return C
    A=embed(A,0);B=embed(B,1)
    assert np.linalg.norm(A.conj().T@A-np.eye(12))<1e-12
    assert np.linalg.norm(B.conj().T@B-np.eye(12))<1e-12
    # Opposite control arm order + recombination with a minus sign.
    eff=(A@B-B@A)[:3,:3]/2
    err=np.linalg.norm(eff-(H@K-K@H)/2);assert err<1e-12
    C=1j*(H@K-K@H);s=np.linalg.svd(C,compute_uv=False)
    rows=[]
    for gap in [1.,16.]:
        mat=np.block([[np.zeros((3,3)),C],[C.conj().T,gap*np.eye(3)]])
        E=np.linalg.eigvalsh(mat)[:3].sum()
        exact=-np.sum(2*s*s/(gap+np.sqrt(gap*gap+4*s*s)))
        assert abs(E-exact)<1e-12
        rows.append(dict(gap=gap,vacuum_energy=float(E),second_order=float(-np.sum(s*s)/gap)))
    return dict(order_block_residual=float(err),commutator_norm=float(np.linalg.norm(C)),filled_mediator=rows)
def prep():
    A,B=overlaps();X=np.array([Y(h)*A for h in allrays]);W=np.array([Y(h)*B for h in allrays]);XS=(X+X.transpose(0,2,1))/2
    return X,W,XS,frames_from(X,W)
def segment(q0,q1):
    # Principal geodesic connecting two rank-three projectors.
    U,s,Vh=np.linalg.svd(q1.conj().T@q0);V=Vh.conj().T
    X=q0@V;Y=q1@U
    angles=np.arccos(np.clip(s,-1,1));G=np.zeros((6,6),complex)
    for k,theta in enumerate(angles):
        if theta<1e-8:continue
        Z=(Y[:,k]-np.cos(theta)*X[:,k])/np.sin(theta)
        G+=theta*(np.outer(Z,X[:,k].conj())-np.outer(X[:,k],Z.conj()))
    R=expm(G)
    assert np.linalg.norm(G+G.conj().T)<1e-10
    assert np.linalg.norm(q1.conj().T@R@q0-U@Vh)<1e-8
    assert abs(np.linalg.norm(G,2)-max(angles))<1e-8
    return G,R,float(max(angles))
def physical_loop(path,frames,W):
    # Actual finite-time six-mode Schrödinger evolution with engineered
    # principal geodesic projector and a gap on its orthogonal complement.
    q=frames[path[0]];E=q@q.conj().T;segs=[];cd=np.eye(6,dtype=complex);cost=0.
    for i,j in zip(path,path[1:]+path[:1]):
        q0,q1=frames[i],frames[j];G,R,theta=segment(q0,q1);segs.append((G,R,q0@q0.conj().T));cd=R@cd;cost+=theta
    assert np.linalg.norm(q.conj().T@cd@q-W)<1e-8
    assert np.linalg.norm((np.eye(6)-E)@cd@q)<1e-8
    rows=[]
    for DeltaT in [16.,64.,256.,1024.]:
        evo=np.eye(6,dtype=complex)
        for G,R,P in segs:
            # In co-moving frame, H_rot*T = DeltaT*(I-P)-iG exactly.
            evo=(R@expm(-1j*(DeltaT*(np.eye(6)-P)-1j*G)))@evo
        leak=np.linalg.norm((np.eye(6)-E)@evo@q,2)
        eff=q.conj().T@evo@q
        err=np.linalg.norm(eff-W,2)
        pol,_=polar(eff)
        # compositional local adiabatic norm bound via comparison to target:
        # two-level amplitude transition |b|<=2 theta/DeltaT. Difference
        # within initial eigenspace also has phase O(theta²/DeltaT).
        rows.append(dict(DeltaT=DeltaT,leak=float(leak),effective_error=float(err),polar_error=float(np.linalg.norm(pol-W,2))))
    return dict(principal_action=cost,cd_residual=float(np.linalg.norm(q.conj().T@cd@q-W)),bare_adiabatic=rows)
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
def neutral_chain(frames,base):
    C=np.array([[1,.2+.3j,.1],[.2+.3j,2,.4j],[.1,.4j,3.]])
    paths=loops(base);p=paths['mixed_square'];path=[p[0],*p[:0:-1],p[0]]
    # Chain along inverse physical path, so Schur gives desired W* C W^dagger.
    mu=2.;tau=mu/16;m=.1
    L=len(path)-1;d=3*(L+1);D0=mu*np.eye(d,dtype=complex)
    W0=np.eye(3,dtype=complex)
    for n,(i,j) in enumerate(zip(path,path[1:])):
        U,_=polar(frames[j].conj().T@frames[i]);W0=U@W0
        D0[3*(n+1):3*(n+2),3*n:3*(n+1)]=-tau*U
    M=np.zeros((d,d),complex);M[-3:,-3:]=C
    sterile=np.block([[np.zeros((d,d),complex),D0],[D0.T,M]])
    port=np.zeros((3,2*d),complex);port[:,:3]=m*np.eye(3)
    # In an isolated chain, all unitary links can be removed by
    # node-local basis rotations (fix endpoint frame); its full Takagi
    # spectrum cannot by itself discriminate route holonomy.
    Dflat=mu*np.eye(d,dtype=complex)
    for i in range(L):Dflat[3*(i+1):3*(i+2),3*i:3*(i+1)]=-tau*np.eye(3)
    flat=np.block([[np.zeros((d,d),complex),Dflat],[Dflat.T,M]])
    sp=np.linalg.svd(sterile,compute_uv=False);sp0=np.linalg.svd(flat,compute_uv=False)
    spectral_err=float(np.max(abs(sp-sp0)));assert spectral_err<1e-12
    direct=-port@np.linalg.solve(sterile,port.T)
    pref=(m/mu)**2*(tau/mu)**(2*L)
    expect=pref*W0.T@C@W0
    err=np.linalg.norm(direct-expect)/np.linalg.norm(expect)
    assert err<1e-10 and np.max(abs(sterile-sterile.T))<1e-12
    # Absolute scaling: mass of all heavy sterile and active mixing m -> c
    # scales final coefficient linearly if C scales too, ratios unchanged.
    scale=[]
    for c in [.5,2.,10.]:
        result=-(c*port)@np.linalg.solve(c*sterile,(c*port).T)
        assert np.linalg.norm(result-c*direct)<1e-12
        scale.append(float(np.linalg.norm(result)/np.linalg.norm(direct)))
    # The spurion C is placed on a neutral endpoint, and port m is Higgs-generated,
    # so no charged-lepton rotation is required; nevertheless this whole chain
    # and its orientation are supplied, not derived from a native local law.
    return dict(nodes=L+1,sterile_weyl_modes=2*d,prefactor=pref,relative_schur_error=float(err),isolated_spectrum_error=spectral_err,scale_tests=scale,baseline_singular=np.linalg.svd(C,compute_uv=False).tolist(),output_singular=(np.linalg.svd(direct,compute_uv=False)/pref).tolist())

def summed_paths(base,frames,paths,eta,raw,reciprocal,direct):
    # Coherent inverse-path transfer (D^-1 terminal,start) across all
    # available primitive branches, not a selected single loop.
    acc=np.eye(3,dtype=complex) if direct else np.zeros((3,3),complex)
    terms=[]
    for nm,p in paths.items():
        if nm in ('identity','chirp_then_coordinate','coordinate_then_chirp'):continue
        if not reciprocal and nm.endswith('_inverse'):continue
        # Each route is traversed backwards from active port to neutral endpoint.
        p=[p[0],*p[:0:-1]]
        T=np.eye(3,dtype=complex)
        for i,j in zip(p,p[1:]+p[:1]):
            v=frames[j].conj().T@frames[i];U,_=polar(v)
            T=(v if raw else U)@T
        val=eta**len(p)*T;acc+=val;terms.append((p,val))
    # A graph of independent vectorlike chains sharing only entrance and
    # terminal has exactly this transfer by triangular block inversion.
    n=2+sum(len(p)-1 for p,val in terms);target=n-1;DAG=np.eye(3*n,dtype=complex)
    if direct:DAG[-3:,:3]=-np.eye(3)
    node=1
    for p,val in terms:
        prev=0
        for z,(i,j) in enumerate(zip(p,p[1:]+p[:1])):
            nex=target if z==len(p)-1 else node
            if nex!=target:node+=1
            v=frames[j].conj().T@frames[i];U,_=polar(v)
            DAG[3*nex:3*nex+3,3*prev:3*prev+3]-=eta*(v if raw else U)
            prev=nex
    inverse=np.linalg.solve(DAG,np.eye(3*n))[-3:,:3]
    assert np.linalg.norm(inverse-acc)<1e-10
    if reciprocal:assert np.linalg.norm(acc-acc.conj().T)<1e-10
    # Loss or attenuation not normalized away before inverse check; for
    # relative flavor ratios only a common scalar is irrelevant.
    s=np.linalg.svd(acc,compute_uv=False)
    return acc/s[0],dict(eta=eta,raw_overlap=raw,reciprocal=reciprocal,direct=direct,nodes=n,singular=s.tolist(),dag_error=float(np.linalg.norm(inverse-acc)))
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
TL=np.array([2.8e-4,.0588,1.6,.307/.693,.561/.439,.022,.0296])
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
def selector_test():
    X,W,XS,frames=prep();out=[]
    for ids in [[8,0,3,6,1],[8,0,3,6,4],[8,2,2,6,3]]:
      base=tuple(ids[:2]);Q=frames[base];paths,mats,cost=route_set(base,frames);names=list(mats)
      # independent, cost-only choices; nontrivial excludes identity
      nontriv=[x for x in names if x!='identity']
      mincost=min(cost[x][0] for x in nontriv);maxsurv=max(cost[x][1] for x in nontriv)
      minpaths=sorted(x for x in nontriv if abs(cost[x][0]-mincost)<1e-10)
      highsurvs=sorted(x for x in nontriv if abs(cost[x][1]-maxsurv)<1e-10)
      minpath=minpaths[0];highsurv=highsurvs[0]
      synthetics={}
      for eta,raw,reciprocal,direct in product([1/16,1/8,1.], [False,True],[False,True],[False,True]):
        K,cert=summed_paths(base,frames,paths,eta,raw,reciprocal,direct)
        synthetics[(eta,raw,reciprocal,direct)]=(K,cert)
      for lam in [0.,1.,9.]:
        qv,U,s,vals,nvs,sn,MM,pairs,ind=quark_lepton_tables(X,W,XS,Q,ids,lam)
        data=[]
        for nm in names:
            M=mats[nm].conj();r,v,h,t,k,e1,e16=obs(U,s,vals,M@nvs,sn**2,True);data.append((r,v,h,t,k,e1,e16))
        matches=np.stack([z[2] for z in data]);valid=np.stack([z[1] for z in data]);trace=np.stack([z[3] for z in data]);kappa=np.stack([z[4] for z in data]);med1=np.stack([z[5] for z in data]);med16=np.stack([z[6] for z in data])
        chosen={}
        for lab,score in [('trace_max',trace),('trace_min',-trace),('comm_max',kappa),('comm_min',-kappa),('mediator_gap1',med1),('mediator_gap16',med16)]:
            ix=np.argmax(np.where(valid,score,-np.inf),axis=0)
            v=np.take_along_axis(valid,ix[None],axis=0)[0]
            r=np.take_along_axis(matches,ix[None],axis=0)[0]
            # Exact/tolerant ties are explicit rather than rewarding a
            # favorable numerical tie break.
            best=np.max(np.where(valid,score,-np.inf),axis=0)
            ties=(abs(score-best[None])<1e-10)&valid
            ix=np.argmax(ties,axis=0) # canonical first of a declared tie set
            yes=(ties&(matches==7)).any(0);allpass=np.all(~ties|(matches==7),axis=0)
            # Any passing maximizer is optimistic bound, all passing is robust.
            chosen[lab]=dict(tested=int(v.sum()),tied_success_upper=int((yes&v).sum()),robust_success_lower=int((allpass&v).sum()))
            hits=np.argwhere(allpass&v)
            if len(hits):
                i,j=hits[0];n=int(ix[i,j]);Wv=mats[names[n]].conj()
                V=U[i,:,::-1].conj().T@Wv@nvs[j,:,::-1]
                J=float(np.imag(V[0,0]*V[1,1]*V[0,1].conj()*V[1,0].conj()))
                mg=np.sqrt(sn[j,0]**2-sn[j,2]**2)
                Mphys=Wv@MM[j]@Wv.T
                T=U[i,:,::-1].conj().T@Mphys@U[i,:,::-1].conj()
                ratio=abs(T[0,0])/mg
                m_beta=np.sqrt(np.sum(abs(V[0,:])**2*sn[j,::-1]**2))/mg
                chosen[lab]['witness']=dict(route=names[n],lep=pairs[i],neutrino=ind[j],observables=data[n][0][i,j].tolist(),J_PMNS=J,m_bb_over_gap=float(ratio),m_beta_over_gap=float(m_beta),mass_sum_over_gap=float(sn[j].sum()/mg))
        for lab,nm in [('identity','identity'),('minimal_nontrivial_cost',minpath),('maximum_nontrivial_survival',highsurv)]:
            z=data[names.index(nm)];chosen[lab]=dict(name=nm,tested=int(z[1].sum()),all7=int((z[1]&(z[2]==7)).sum()))
            tied=[nm] if lab=='identity' else minpaths if lab=='minimal_nontrivial_cost' else highsurvs
            chosen[lab]['tied_names']=tied
            chosen[lab]['all_tied_hits']=sum(int((data[names.index(q)][1]&(data[names.index(q)][2]==7)).sum()) for q in tied)
        syn=[]
        for nm,(T,cert) in synthetics.items():
            M=T.T@MM@T;assert np.max(abs(M-M.swapaxes(1,2)))<1e-7
            V,sv,_=np.linalg.svd(M);r,v,h,_,_,_,_=obs(U,s,vals,V,sv**2)
            gt=np.argwhere(v&(h==7))
            syn.append(dict(**cert,tested=int(v.sum()),all7=len(gt),best=int(np.max(h[v])) if v.any() else 0,examples=[dict(lep=pairs[i],neutrino=ind[j],observables=r[i,j].tolist()) for i,j in gt[:3]]))
        out.append(dict(ids=ids,lam=lam,quark_observables=qv.tolist(),selectors=chosen,coherent_sums=syn))
    return out
def prep():
    A,B=overlaps();X=np.array([Y(h)*A for h in allrays]);W=np.array([Y(h)*B for h in allrays]);XS=(X+X.transpose(0,2,1))/2
    return X,W,XS,frames_from(X,W)
def main():
    X,W,XS,f=prep()
    out=dict(order_interference=order_interference(X,W,XS,f),chain=neutral_chain(f,(8,0)),base_costs=[dict(base=b,costs=route_set(b,f)[2]) for b in [(8,0),(8,2)]],selector_test=selector_test())
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
