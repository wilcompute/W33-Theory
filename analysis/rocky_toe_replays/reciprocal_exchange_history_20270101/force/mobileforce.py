#!/usr/bin/env python3
"""Exact finite Gauss-preserving charge-hopping and harmonic record recoil."""
import itertools,math,json
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import eigsh,expm_multiply

def grid(shape):
    coords=list(itertools.product(*(range(a) for a in shape))); lut={x:i for i,x in enumerate(coords)}
    edges=[]
    for x in coords:
      for a in range(len(shape)):
        y=list(x);y[a]+=1
        if y[a]<shape[a]:edges.append((lut[x],lut[tuple(y)]))
    lut_e={e:i for i,e in enumerate(edges)}
    F=[]
    for x in coords:
      for a,b in itertools.combinations(range(len(shape)),2):
        if x[a]+1>=shape[a] or x[b]+1>=shape[b]:continue
        y=list(x);y[a]+=1;y=tuple(y); z=list(x);z[b]+=1;z=tuple(z); w=list(y);w[b]+=1;w=tuple(w)
        f=np.zeros(len(edges),int)
        for u,v,s in [(x,y,1),(y,w,1),(z,w,-1),(x,z,-1)]: f[lut_e[lut[u],lut[v]]]=s
        F.append(f)
    F=np.array(F).T
    B=np.zeros((len(coords),len(edges)),int); par=list(range(len(coords))); tree=[];ch=[]
    def root(x):
      while par[x]!=x:x=par[x]
      return x
    for j,(u,v) in enumerate(edges):
      B[u,j]=1;B[v,j]=-1
      a,b=root(u),root(v)
      if a!=b:tree.append(j);par[a]=b
      else:ch.append(j)
    C=np.zeros((len(edges),len(ch)),int);C[ch,:]=np.eye(len(ch),dtype=int);C[tree,:]=np.rint(np.linalg.solve(B[1:,tree],-B[1:,ch])).astype(int)
    assert not np.any(B@C) and np.array_equal(F,C@F[ch,:])
    P=F[ch,:]; G=np.linalg.pinv(B@B.T); PT=np.eye(len(edges))-B.T@G@B
    d,W=np.linalg.eigh(F@F.T); good=d>1e-9
    assert max(abs((W[:,good]@W[:,good].T-PT).ravel()))<1e-10
    invroot=(W[:,good]/np.sqrt(d[good]))@W[:,good].T
    return B,F,C,P,G,PT,invroot,tree,ch,edges,np.sqrt(d[good])

def sector(B,C,P,tree,ch,S,R,Q,v,U,K):
    b=C.shape[1]; width=2*R+1;N=width**b;idx=np.arange(N,dtype=np.int64);powers=width**np.arange(b,dtype=np.int64)
    n=idx[:,None]//powers[None,:]%width-R
    q=np.zeros(B.shape[0],int);q[0]+=Q;q[v]-=Q
    e0=np.zeros(B.shape[1],int);e0[tree]=np.rint(np.linalg.solve(B[1:,tree],q[1:])).astype(int)
    E=n@C.T+e0;keep=np.max(abs(E),axis=1)<=R;idx=idx[keep];n=n[keep];E=E[keep]
    assert np.all(E@B.T==q)
    m=len(idx);lookup=np.full(N,-1,np.int32);lookup[idx]=np.arange(m)
    rr=[];cc=[]
    for p in P.T:
      good=np.max(abs(n+p),axis=1)<=R;ids=np.flatnonzero(good);dst=lookup[idx[ids]+p@powers];good=dst>=0
      rr.extend(ids[good]);cc.extend(dst[good])
    M=sparse.coo_matrix((np.ones(len(rr)),(rr,cc)),shape=(m,m)).tocsr()
    H=sparse.diags(U*np.sum(E.astype(float)**2,axis=1)/(2*S)+K*S*P.shape[1])-(K*S/2)*(M+M.T)
    vals,vec=eigsh(H,k=2,which='SA',tol=1e-12,v0=np.ones(m))
    order=np.argsort(vals); vals,vec=vals[order],vec[:,order]
    vec0=vec[:,0];vec0*=np.sign(vec0[np.argmax(abs(vec0))])
    return dict(idx=idx,n=n,E=E,lookup=lookup,powers=powers,H=H,evals=vals,ground=vec0,plaquette=len(rr),v=v,q=q)

def transfer(src,dst,J,R,ch):
    n2=src['n']+J[ch];ids=np.flatnonzero(np.max(abs(n2),axis=1)<=R)
    target=dst['lookup'][src['idx'][ids]+J[ch]@src['powers']]
    good=target>=0;ids=ids[good];target=target[good]
    assert np.all(src['E'][ids]+J==dst['E'][target])
    # compare electric vector integral shift at every physical transition
    phi=np.zeros(len(dst['idx']));phi[target]=src['ground'][ids]
    return ids,target,phi

def run_case(shape,S,Q,U=1.,K=1.,coupled=True):
    B,F,C,P,G,PT,Z,tree,ch,edges,freq=grid(shape);n=B.shape[0]
    R=max(4,math.ceil((3.0 if len(shape)==3 else 7.)*math.sqrt(S))+Q)
    ss=[sector(B,C,P,tree,ch,S,R,Q,v,U,K) for v in range(n)]
    offsets=np.cumsum([0]+[len(s['idx']) for s in ss]);r=[];c=[]; proj=np.zeros((n,n));data=[]
    g=U*Q*Q/S; speed=np.sqrt(U*K)
    potentials=np.array([U/(2*S)*s['q']@G@s['q'] for s in ss])
    emission_err=[];overlap_err=[];max_lost=0
    for l,(i,j) in enumerate(edges):
      J=np.zeros(B.shape[1],int);J[l]=Q;ii,jj,phi=transfer(ss[i],ss[j],J,R,ch)
      norm=float(phi@phi);max_lost=max(max_lost,1-norm)
      # all actual hopping shifts satisfy Gauss exactly
      assert np.array_equal(B@J,ss[j]['q']-ss[i]['q'])
      amp=float(ss[j]['ground']@phi);proj[i,j]=proj[j,i]=amp
      exc=float(phi@(ss[j]['H']@phi)/norm-ss[j]['evals'][0])
      exctheory=float(g*PT[l,l]/2);amt=float(np.exp(-g/(4*speed)*Z[l,l]))
      data.append(dict(edge=l,vertices=[i,j],actual_amp=amp,harmonic_amp=amt,norm=norm,
                       actual_recoil=exc,harmonic_recoil=exctheory,resistance=1-PT[l,l],
                       harmonic_photon_mean=g/(2*speed)*Z[l,l]))
      emission_err.append(abs(exc-exctheory));overlap_err.append(abs(amp-amt))
      r.extend(ii+offsets[i]);c.extend(jj+offsets[j])
    d=dict(shape=shape,S=S,R=R,Q=Q,U=U,K=K,states=int(offsets[-1]),gauss_hops=len(r),
           plaquette_moves=sum(s['plaquette'] for s in ss),g=g,c=speed,edge_results=data,
           max_recoil_error=max(emission_err),max_hopping_error=max(overlap_err),max_cutoff_probability=max_lost,
           charge_ground_coulomb_error=float(max(abs(np.array([s['evals'][0]-ss[0]['evals'][0] for s in ss])-potentials))))
    # two routes from origin to opposite square corner; verify exact Wilson overlap
    if len(shape)==2:
      u,w=0,shape[1]+1; a,b=1,shape[1]
      paths=[]
      for via in [a,b]:
        J=np.zeros(B.shape[1],int)
        for v,t in [(u,via),(via,w)]:
          if (v,t) in edges:J[edges.index((v,t))]+=Q
          else:J[edges.index((t,v))]-=Q
        assert np.array_equal(B@J,ss[w]['q']-ss[u]['q'])
        _,_,phi=transfer(ss[u],ss[w],J,R,ch);paths.append((J,phi))
      loop=(paths[0][0]-paths[1][0])/Q; assert np.allclose(B@loop,0)
      d['two_path_overlap']=float(paths[0][1]@paths[1][1])
      d['two_path_theory']=float(np.exp(-g/(4*speed)*loop@Z@loop))
    if coupled:
      M=sparse.coo_matrix((np.ones(len(r)),(r,c)),shape=(offsets[-1],offsets[-1])).tocsr()
      M=M+M.T; H0=sparse.block_diag([s['H'] for s in ss],format='csr');es=np.array([s['evals'][0] for s in ss])
      d0=float(min(s['evals'][1] for s in ss)-max(es));degmax=max(np.count_nonzero(B,axis=1));couples=[]
      for h in [.025,.10,.25]:
        H=H0-h*M
        e,W=eigsh(H,k=n,which='SA',tol=2e-11,v0=np.random.default_rng(20270101).normal(size=offsets[-1]))
        order=np.argsort(e);e,W=e[order],W[:,order]
        spectral_residual=float(np.max(np.linalg.norm(H@W-W*e,axis=0)))
        assert spectral_residual<1e-7
        model=np.diag(es)-h*proj
        evals=np.linalg.eigvalsh(model); err=float(max(abs(e-evals)))
        bo=np.array([ss[i]['ground']@W[offsets[i]:offsets[i+1],:] for i in range(n)])
        leakage=1-np.sum(abs(bo)**2,axis=0)
        bound=(h*degmax)**2/(d0-2*h*degmax) if d0>2*h*degmax else None
        if bound is not None: assert err<=bound+1e-9
        # actual reciprocal transport: start in coincident ground sector; evolve once.
        init=np.zeros(offsets[-1]);init[:offsets[1]]=ss[0]['ground']
        tau=2.0; psi=expm_multiply(-1j*tau*H,init)
        prob=[float(np.vdot(psi[offsets[i]:offsets[i+1]],psi[offsets[i]:offsets[i+1]]).real) for i in range(n)]
        eobs=np.zeros(B.shape[1])
        for i in range(n):eobs+=(abs(psi[offsets[i]:offsets[i+1]])**2)@ss[i]['E']
        qobs=sum(p*s['q'] for p,s in zip(prob,ss));res=float(max(abs(B@eobs-qobs)))
        enerr=float(abs(np.vdot(psi,H@psi).real-np.vdot(init,H@init).real))
        couples.append(dict(h=h,spectral_residual=spectral_residual,projected_error=err,feshbach_bound=bound,max_excited_leakage=float(max(leakage)),
                            moved_prob=1-prob[0],gauss_expectation_residual=res,energy_conservation_residual=enerr))
      d['isolated_field_band_gap']=d0; d['full_evolutions']=couples
    return d

def periodic(L):
    k=2*np.pi*np.arange(L)/L
    kh=2*np.sin(k/2)
    d=kh[:,None,None]**2+kh[None,:,None]**2+kh[None,None,:]**2
    nz=d>0
    inv=np.zeros_like(d);inv[nz]=1/np.sqrt(d[nz])
    diag=float(2/3*inv.mean())
    return dict(L=L,radial_inverse_sqrt_curl_diag=diag,vacuum_hopping=float(np.exp(-diag/4)),
                probability_zero_radiative_quanta=float(np.exp(-diag/2)),analytic_upper=2/3*(.75+1.75/L))

if __name__=='__main__':
    cases=[]
    for shape,S,Q,U,K,full in [
      ((2,2),1,1,1,1,True),((2,2),4,2,1,1,True),((2,2),16,4,1,1,True),((2,2),64,8,1,1,True),
      ((2,3),4,2,1,1,True),((2,3),16,4,1,1,True),((2,3),64,8,1,1,False),
      ((2,3),16,4,1,4,False),((2,3),16,8,.25,16,False),
      ((2,2,2),1,1,1,1,False),((2,2,2),2,1,1,1,False)]:
        cases.append(run_case(shape,S,Q,U,K,full))
    per=[periodic(L) for L in [2,4,8,16,32,64,128]]
    assert all(x['radial_inverse_sqrt_curl_diag']<=x['analytic_upper'] for x in per)
    print(json.dumps(dict(cases=cases,periodic_radiative_residue=per,
       physical_states=sum(x['states'] for x in cases),forward_gauge_hops=sum(x['gauss_hops'] for x in cases),
       forward_plaquette_moves=sum(x['plaquette_moves'] for x in cases)),indent=2))
