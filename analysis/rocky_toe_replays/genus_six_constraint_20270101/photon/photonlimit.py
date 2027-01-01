#!/usr/bin/env python3
"""Compact photon finite-root controls, cubic topology, polynomial scale."""
import math,itertools,json
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import eigsh
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

def periodic(L,d):
    coord=list(itertools.product(range(L),repeat=d)); lut={x:i for i,x in enumerate(coord)}
    n=len(coord); pairs=list(itertools.combinations(range(d),2));triples=list(itertools.combinations(range(d),3))
    def inc(x,a):
        y=list(x);y[a]=(y[a]+1)%L;return tuple(y)
    def ve(x,a):return lut[x]*d+a
    def pf(x,p):return lut[x]*len(pairs)+pairs.index(p)
    B=np.zeros((n,d*n),dtype=np.int64);F=np.zeros((d*n,len(pairs)*n),dtype=np.int64)
    for x in coord:
      for a in range(d):
        j=ve(x,a);B[lut[x],j]=1;B[lut[inc(x,a)],j]-=1
      for a,b in pairs:
        p=pf(x,(a,b));F[ve(x,a),p]+=1;F[ve(inc(x,a),b),p]+=1;F[ve(inc(x,b),a),p]-=1;F[ve(x,b),p]-=1
    G=np.zeros((len(pairs)*n,len(triples)*n),dtype=np.int64)
    for x in coord:
      for t,(a,b,c) in enumerate(triples):
        j=lut[x]*len(triples)+t
        for p,z,s in [((b,c),a,1),((a,c),b,-1),((a,b),c,1)]:
          G[pf(inc(x,z),p),j]+=s;G[pf(x,p),j]-=s
    assert not np.any(B@F) and not np.any(F@G)
    return B,F,G,coord,pairs

def open_cube():
    cs=list(itertools.product(range(2),repeat=3));lut={x:i for i,x in enumerate(cs)};edges=[]
    for x in cs:
      for a in range(3):
        y=list(x);y[a]+=1
        if y[a]<2:edges.append((lut[x],lut[tuple(y)]))
    ei={e:i for i,e in enumerate(edges)}
    B=np.zeros((len(cs),len(edges)),int)
    for j,(u,v) in enumerate(edges):B[u,j]=1;B[v,j]=-1
    Fs=[]
    for x in cs:
      for a,b in itertools.combinations(range(3),2):
        if x[a] or x[b]:continue
        y=list(x);y[a]+=1;y=tuple(y);z=list(x);z[b]+=1;z=tuple(z);w=list(y);w[b]+=1;w=tuple(w)
        f=np.zeros(len(edges),int)
        for u,v,s in [(x,y,1),(y,w,1),(z,w,-1),(x,z,-1)]:f[ei[lut[u],lut[v]]]+=s
        Fs.append(f)
    F=np.array(Fs).T
    assert not np.any(B@F)
    par=list(range(len(cs)));tree=[];ch=[]
    def root(i):
      while par[i]!=i:i=par[i]
      return i
    for j,(u,v) in enumerate(edges):
      a,b=root(u),root(v)
      if a!=b:par[a]=b;tree.append(j)
      else:ch.append(j)
    C=np.zeros((len(edges),len(ch)),int);C[ch,:]=np.eye(len(ch),dtype=int)
    C[tree,:]=np.rint(np.linalg.solve(B[1:,tree],-B[1:,ch])).astype(int)
    P=F[ch,:];assert np.array_equal(C@P,F)
    return B,F,C,P

def finite_case(kind,S,R):
    if kind=='periodic2d':
        B,F,_,_,_=periodic(2,2)
        C=F[:,:3];P=np.c_[np.eye(3,dtype=int),-np.ones(3,dtype=int)]
        assert np.array_equal(C@P,F)
        # 2x2 dual graph diameter 2: |n|<=2R for all bounded link configurations
        bound=2*R
    else:
        B,F,C,P=open_cube();bound=R
    d=C.shape[1];width=2*bound+1;N=width**d
    idx=np.arange(N,dtype=np.int64);powers=width**np.arange(d,dtype=np.int64)
    n=idx[:,None]//powers[None,:]%width-bound;E=n@C.T;good=np.max(abs(E),axis=1)<=R
    idx=idx[good];n=n[good];E=E[good];m=len(idx);lookup=np.full(N,-1,np.int32);lookup[idx]=np.arange(m)
    assert not np.any(E@B.T)
    eig,vec=np.linalg.eigh(F.T@F);good=eig>1e-8;e=eig[good];freq=np.sqrt(e)
    lam=e[0];g=vec[:,np.flatnonzero(good)[0]]
    mult=np.count_nonzero(abs(e-lam)<1e-8)
    diag=np.sum(E.astype(float)**2,axis=1)/(2*S)+S*P.shape[1]; H=sparse.diags(diag,format='csr');shifts=[]
    for p in P.T:
        mask=np.max(abs(n+p),axis=1)<=bound;rr=np.flatnonzero(mask);cc=lookup[idx[rr]+p@powers];mask=cc>=0;rr=rr[mask];cc=cc[mask]
        assert np.array_equal(E[cc]-E[rr],np.broadcast_to(C@p,(len(rr),B.shape[1])))
        T=sparse.coo_matrix((np.ones(len(rr)),(cc,rr)),shape=(m,m)).tocsr()
        H=H-S/2*(T+T.T);shifts.append(T)
    vals,V=eigsh(H,k=int(mult+6),ncv=50,which='SA',tol=2e-12,v0=np.random.default_rng(1729).normal(size=m))
    ix=np.argsort(vals);vals=vals[ix];V=V[:,ix];psi=V[:,0]
    Mpsi=np.zeros(m,np.complex128)
    for a,T in zip(g,shifts):Mpsi+=a*(T@psi-T.T@psi)*math.sqrt(S)/(2j)
    weights=abs(V.conj().T@Mpsi)**2;tot=float(np.vdot(Mpsi,Mpsi).real)
    # Harmonic low gap sqrt(lam), magnetic residue sqrt(lam)/2 for U=K=1.
    harmonic_residue=math.sqrt(lam)/2; harmonic_gap=math.sqrt(lam);cl=vals[1:mult+1]-vals[0]
    Menergy=(H@Mpsi)-vals[0]*Mpsi
    mean=float(np.vdot(Mpsi,Menergy).real/tot)
    mse=float(np.vdot(Menergy-harmonic_gap*Mpsi,Menergy-harmonic_gap*Mpsi).real/tot)
    var=max(0.,mse-(mean-harmonic_gap)**2)
    # Full-spectrum Chebyshev weight, no eigenbasis completeness assumption.
    bounds={str(r):max(0.,1-mse/r**2) for r in [.25,.5,1.]}
    
    assert weights[0]<1e-10
    return dict(kind=kind,S=S,R=R,states=m,oscillator_modes=len(e),first_shell_multiplicity=int(mult),
      harmonic_gap=harmonic_gap,harmonic_residue=harmonic_residue,ground_energy=vals[0],
      harmonic_ground_energy=float(freq.sum()/2),first_shell_gap=cl.tolist(),next_returned_gap=float(vals[mult+1]-vals[0]),
      total_magnetic_weight=tot,first_shell_weight=float(weights[1:mult+1].sum()),
      first_shell_weight_fraction=float(weights[1:mult+1].sum()/tot),
      first_shell_weight_over_harmonic_residue=float(weights[1:mult+1].sum()/harmonic_residue),
      first_shell_max_gap_error=float(max(abs(cl-harmonic_gap))),
      full_probe_mean_frequency=mean,full_probe_variance=var,mean_square_error_to_harmonic=mse,
      full_spectrum_weight_lower_by_halfwidth=bounds)

def geometry_check(L):
    B,F,G,coords,pairs=periodic(L,3);n=L**3
    vals=np.linalg.eigvalsh(F@F.T);target=[]
    for k in coords:
        if any(k):target.extend([4*sum(math.sin(math.pi*a/L)**2 for a in k)]*2)
    target=np.sort(np.r_[np.zeros(n+2),target]);res=float(max(abs(vals-target)))
    assert res<1e-8
    rng=np.random.default_rng(4000+L);delta=L**(-2.5)
    a=rng.normal(size=3*n);b=F.T@a;a*=delta/(2*np.linalg.norm(b));z=rng.integers(-3,4,size=3*n)
    lifted=a+2*np.pi*z;t=F.T@lifted;b2=(t+np.pi)%(2*np.pi)-np.pi;wrap=np.rint((t-b2)/(2*np.pi)).astype(int)
    assert np.array_equal(wrap,F.T@z) and not np.any(G.T@wrap)
    planes=[]
    for ip,(i,j) in enumerate(pairs):
        k=({0,1,2}-{i,j}).pop()
        for plane in range(L):
            planes.append(sum(int(wrap[v*3+ip]) for v,x in enumerate(coords) if x[k]==plane))
    assert not any(planes)
    # Exact integer nontrivial magnetic flux sheet: one xy plaquette on each z-plane.
    sheet=np.zeros(3*n,int)
    for v,x in enumerate(coords):
        if x[0]==x[1]==0:sheet[3*v+pairs.index((0,1))]=1
    assert not np.any(G.T@sheet)
    h=np.zeros(3*n);h[pairs.index((0,1))::3]=1/L**2
    flux=2*np.pi*(sheet-h)
    assert np.linalg.norm(F.T@np.linalg.lstsq(F.T,flux,rcond=None)[0]-flux)<1e-9
    principal=(flux+np.pi)%(2*np.pi)-np.pi
    assert abs(np.linalg.norm(principal)-2*np.pi/math.sqrt(L))<1e-9
    smith=None
    if L<=3:
        M=smith_normal_form(Matrix(F.tolist()),domain=ZZ);invs=[abs(int(M[k,k])) for k in range(min(M.shape)) if M[k,k]]
        assert len(invs)==2*n-2 and all(x==1 for x in invs);smith=len(invs)
    return dict(L=L,curl_rank=int(np.count_nonzero(vals>1e-8)),predicted_rank=2*n-2,
      fourier_max_error=res,integer_smith_unit_rank=smith,wrap_chart_residual=float(np.max(abs(b2-F.T@a))),
      nontrivial_flux_wrapped_norm=float(np.linalg.norm(principal)),chart_radius=delta)

def scale_table():
    out=[]
    for L in [4,8,16,32,64,128,256]:
      N=L**3;S=L**13;R=L**11;delta=L**(-2.5)
      k=4*np.sin(np.pi/L)**2;freq=math.sqrt(k)
      # Report order-of-magnitude factors: constants omitted, not interval certificates.
      out.append(dict(L=L,N=N,S=str(S),R=str(R),delta=delta,first_photon_gap=freq,
          wavelength_scaled_gap=L*freq,wavelength_scaled_harmonic_magnetic_residue=L*freq/2,
          angle_norm_loss_factor=N/(S*delta**2),angle_energy_error_factor=N*N/(S*delta**2),
          harmonic_potential_relative_error_times_volume=N*delta**2,
          angle_IMS_factor=1/(S*delta**2),electric_cutoff_norm_loss_factor=S*N/R**2,
          electric_cutoff_energy_error_factor=S*N*N/R**2,electric_IMS_factor=S*N/R**2,
          relative_low_level_error_factor=(N*N/(S*delta**2)+N*delta**2)/freq))
    return out

if __name__=='__main__':
    cases=[finite_case('periodic2d',S,R) for S,R in [(1,5),(2,7),(4,9),(8,13),(16,17),(32,24)]]
    cases += [finite_case('cube',S,R) for S,R in [(1,4),(2,5),(4,6)]]
    geom=[geometry_check(L) for L in [2,3,4]]
    print(json.dumps(dict(compact_spectral_controls=cases,geometry_controls=geom,
           polynomial_scaling_order_factors=scale_table(),exact_integer_states=sum(x['states'] for x in cases)),indent=2))
