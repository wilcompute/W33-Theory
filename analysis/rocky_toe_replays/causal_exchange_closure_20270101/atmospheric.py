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
def geometric_test(frames):
    rg=np.random.default_rng(2027)
    gauged={};gs={}
    for b,Q in frames.items():
        z=rg.normal(size=(3,3))+1j*rg.normal(size=(3,3))
        G=np.linalg.qr(z)[0]
        gauged[b]=Q@G;gs[b]=G
    bases=[(8,0),(8,2)]
    out=[];ops={}
    for base in bases:
        L=loops(base)
        Ws={}
        for nm,path in L.items():
            U,s=wilson(path,frames)
            Ur,sr=wilson(path[::-1],frames)
            U2,s2=wilson(path,gauged)
            # reversed list starts at different vertex; use original base in actual inverse path
            Urev,_=wilson([path[0],*path[:0:-1]],frames)
            err=np.linalg.norm(U2-gs[base].conj().T@U@gs[base])
            inv=np.linalg.norm(Urev-U.conj().T)
            assert err<1e-10 and inv<1e-10
            # direct physical subspace holonomy unitary on base projected range
            phys=frames[base]@U@frames[base].conj().T
            assert np.linalg.norm(phys.conj().T@phys-frames[base]@frames[base].conj().T)<1e-10
            Ws[nm]=U
            out.append(dict(base=base,name=nm,path=path,min_overlap=s,gauge_error=float(err),inverse_error=float(inv),distance_identity=float(np.linalg.norm(U-np.eye(3))),eigenphases=np.sort(np.angle(np.linalg.eigvals(U))).tolist(),physical=physical_loop(path,frames,U)))
        pairs=[]
        for i,j in it.combinations(Ws,2):
            pairs.append((float(np.linalg.norm(Ws[i]@Ws[j]-Ws[j]@Ws[i])),i,j))
        out[-1]['max_commutator']=max(pairs)
        # Supplying path orientation and order remains a model assumption.
        # Evaluate fixed single loops and their reversals, not an optimized continuous rotation.
        # For additional independent two-history routes use chirp then coordinate in each order.
        for nm,U in list(Ws.items()):Ws[nm+'_inverse']=U.conj().T
        Ws['chirp_then_coordinate']=Ws['coordinate_cycle']@Ws['chirp_cycle']
        Ws['coordinate_then_chirp']=Ws['chirp_cycle']@Ws['coordinate_cycle']
        Ws['identity']=np.eye(3)
        ops[base]=Ws
    return out,ops
def flavor(X,W,XS,frames,ops):
    targets=np.array([7e-6,.0036,9.5e-4,.019,.013,.225,.041,.0037,3e-5])
    targetl=np.array([2.8e-4,.0588,1.6,.307/.693,.561/.439,.022,.0296])
    pairs=list(product(range(9),repeat=2));cases=[]
    # The three actual symmetric-up candidates from previous heightbranches certificate.
    for ids in [[8,0,3,6,1],[8,0,3,6,4],[8,2,2,6,3]]:
      a,b,k,l,m=ids;Q=frames[a,b]
      down=D@np.concatenate([X[k]@D,W[l]@D],axis=1)@Q/np.sqrt(2);V,t,_=np.linalg.svd(down);U,s,_=np.linalg.svd(D@XS[m]@D);db=t[0]
      C=U[:,::-1].conj().T@V[:,::-1];J=abs(np.imag(C[0,0]*C[1,1]*C[0,1].conj()*C[1,0].conj()))
      qv=np.array([s[2]/s[0],s[1]/s[0],t[2]/t[0],t[1]/t[0],t[0]/s[0],abs(C[0,1]),abs(C[1,2]),abs(C[0,2]),J]);assert ((qv>=targets/3)&(qv<=3*targets)).all()
      tables=np.array([(D@np.concatenate([X[i]@D,W[j]@D],axis=1)@Q).T/np.sqrt(2) for i,j in pairs])
      U,s,_=np.linalg.svd(tables);vals=np.array([s[:,2]/s[:,0],s[:,1]/s[:,0],s[:,0]/db]).T
      # Exact operational requirement: a common coordinate transport leaves
      # overlap U_l^dagger U_n invariant. Only relative neutrino routing tested.
      for mode,lam in [("rank_one",0.),("rank_one",1.),("rank_one",9.)]:
        nvs=[];nspec=[];ind=[]
        for i,Xs in enumerate(XS):
          h=allrays[i];Major=D@(Xs+lam*np.outer(h,h))@D
          assert np.max(abs(Major-Major.T))<1e-12
          if np.linalg.cond(Major)>1e10:continue
          mat=tables@np.linalg.solve(Major,tables.swapaxes(1,2));assert np.max(abs(mat-mat.swapaxes(1,2)))<1e-7
          un,sn,_=np.linalg.svd(mat);nvs.extend(un);nspec.extend(sn);ind.extend([(i,p) for p in pairs])
        nvs=np.array(nvs);ss=np.array(nspec)**2
        # The left light fields are dual (mass table contains Q^T), so use W^*.
        for nm,T in ops[a,b].items():
          L=T.conj()
          base=U[0].conj().T@nvs[0]
          common=(L@U[0]).conj().T@(L@nvs[0])
          assert np.linalg.norm(base-common)<1e-10
          nvt=L@nvs
          P=abs(U[:,None,:,::-1].conj().swapaxes(-1,-2)@nvt[None,:,:,::-1])**2
          with np.errstate(divide='ignore',invalid='ignore'):
              obs=np.stack([P[:,:,0,1]/P[:,:,0,0],P[:,:,1,2]/P[:,:,2,2],P[:,:,0,2],np.broadcast_to((ss[:,1]-ss[:,2])/(ss[:,0]-ss[:,2]),P.shape[:2])],axis=-1)
          rv=np.concatenate([np.broadcast_to(vals[:,None,:],obs.shape[:2]+(3,)),obs],axis=2)
          valid=np.isfinite(rv).all(-1)
          valid&=(np.min(abs(np.diff(s,axis=1))/s[:,:1],axis=1)[:,None]>1e-9)&(np.min(abs(np.diff(ss,axis=1))/np.maximum(ss[:,:1],1e-300),axis=1)[None,:]>1e-9)
          # Hold neutrino mass gaps and charged lepton masses fixed, check phase transport only.
          match=((rv>=targetl/3)&(rv<=targetl*3)).sum(-1)
          gd=np.argwhere(valid&(match==7));score=np.linalg.norm(np.log(np.maximum(rv,1e-50)/targetl),axis=-1);score[~valid]=np.inf
          ti,ui=np.argwhere(score<=score.min()+1e-8)[0]
          miss=(~((rv>=targetl/3)&(rv<=targetl*3)))[valid&(match==6)].sum(0)
          cases.append(dict(quark_ids=ids,quark_observables=qv.tolist(),lambda_rank1=lam,loop=nm,tested=int(valid.sum()),best=int(match[valid].max()),all7=len(gd),six_hit_missing=miss.tolist(),nearest_log_distance=float(score[ti,ui]),nearest=rv[ti,ui].tolist(),nearest_indices=[pairs[ti],ind[ui]],all7_examples=[dict(lep_indices=pairs[t],neutrino_indices=ind[u],observables=rv[t,u].tolist()) for t,u in gd[:10]]))
    return cases
def witness(X,W,XS,frames,ops):
    # Fixed previous successful tuple from geometric census, explicitly
    # identified as post-census illustrative witness rather than prediction.
    base=(8,0);path=loops(base)['mixed_square'];path=[path[0],*path[:0:-1]]
    q=frames[base];Q0,Wgeom=q,ops[base]['mixed_square_inverse']
    def table(i,j,Q):return (D@np.concatenate([X[i]@D,W[j]@D],axis=1)@Q).T/np.sqrt(2)
    lep=table(2,7,q);di=table(4,6,q);M=D@(XS[7]+9*np.outer(allrays[7],allrays[7]))@D
    n=di@np.linalg.solve(M,di.T);U=np.linalg.svd(lep)[0][:,::-1]
    S=np.linalg.svd(n,compute_uv=False);N=np.linalg.svd(n)[0][:,::-1]
    def angles(A,B):P=abs(A.conj().T@B)**2;return [float(P[0,1]/P[0,0]),float(P[1,2]/P[2,2]),float(P[0,2])]
    ref=angles(U,Wgeom.conj()@N)
    # Change the light basis by an arbitrary nontrivial qutrit unitary.
    J=np.array([[1,1,1],[1,w,w**2],[1,w**2,w]])/np.sqrt(3)
    Q=q@J;lg=table(2,7,Q);dg=table(4,6,Q);ng=dg@np.linalg.solve(M,dg.T)
    Ug=np.linalg.svd(lg)[0][:,::-1];Ng=np.linalg.svd(ng)[0][:,::-1]
    Wg=J.conj().T@Wgeom@J
    err=np.max(abs(np.array(ref)-angles(Ug,Wg.conj()@Ng)));assert err<1e-8
    # Congruence retains all singular values of the symmetric Majorana tensor.
    nt=Wgeom.conj()@n@Wgeom.conj().T
    assert np.max(abs(nt-nt.T))<1e-8 and np.allclose(np.linalg.svd(nt,compute_uv=False),S)
    # Actual finite-time projector transport; conditional no-leak polar
    # rotation only is compared to ideal coefficient congruence.
    segs=[segment(frames[i],frames[j])[:2]+(frames[i]@frames[i].conj().T,) for i,j in zip(path,path[1:]+path[:1])]
    rows=[]
    for dt in [16.,64.,256.,1024.]:
        evo=np.eye(6,dtype=complex)
        for G,R,P in segs:evo=(R@expm(-1j*(dt*(np.eye(6)-P)-1j*G)))@evo
        eff=q.conj().T@evo@q;Rpol,s=polar(eff)
        rows.append(dict(DeltaT=dt,angles=angles(U,Rpol.conj()@N),worst_survival=s*s))
    return dict(base=base,path=path,angular_observables_before=angles(U,N),angular_observables_after=ref,gauge_invariant_error=float(err),finite_time=rows)
def run():
    X,W,XS,frames=prep();geom,ops=geometric_test(frames)
    for r in geom:print(r,flush=True)
    cases=flavor(X,W,XS,frames,ops);return dict(geometry=geom,flavor=cases,witness=witness(X,W,XS,frames,ops))
if __name__=='__main__':
    result=run();Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
