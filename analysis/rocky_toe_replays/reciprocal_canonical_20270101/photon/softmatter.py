#!/usr/bin/env python3
"""Dressed localized reciprocal matter: soft magnetic pole and compact certificate."""
import math,json,itertools
import numpy as np
from scipy.linalg import eigh,expm
from scipy import sparse
from scipy.sparse.linalg import eigsh

def osc(n,w,U=1.):
    b=np.diag(np.sqrt(np.arange(1,n)),1)
    A=math.sqrt(U/(2*w))*(b+b.T)
    P=1j*math.sqrt(w/(2*U))*(b.T-b)
    H=np.diag(w*(np.arange(n)+.5))
    return b,A,P,H

def fourier_resistance(L,position):
    k=2*np.pi*np.arange(L)/L; lam=4*np.sin(k/2)**2
    den=lam[:,None,None]+lam[None,:,None]+lam[None,None,:];den[0,0,0]=1
    arg=k[:,None,None]*position[0]+k[None,:,None]*position[1]+k[None,None,:]*position[2]
    return float(np.mean(2*(1-np.cos(arg))/den))

def coupled_case(L,h,q,ns=12,nh=18):
    U=K=1.;w=2*math.sin(math.pi/L);wh=1.7
    b,A,P,Hs=osc(ns,w); bh,Ah,Ph,Hh=osc(nh,wh)
    ps=[(0,0,0),(0,1,0),(1,0,0),(1,1,0)]
    edges=[(0,1,1,.55),(0,2,0,-.55),(1,3,0,.55),(2,3,1,-.55)]
    # a non-wrapping square trap; exact normalized transverse first Fourier mode y-polarized
    k=2*math.pi/L;phase=.7;u0=math.sqrt(2/L**3)*math.cos(phase)
    chi=np.array([u0*p[1] for p in ps])
    upol=np.array([math.sqrt(2/L**3)*math.cos(k*ps[i][0]+phase) if axis==1 else 0 for i,j,axis,g in edges])
    rpol=upol-np.array([chi[j]-chi[i] for i,j,ax,g in edges])
    assert max(abs(rpol))<=math.sqrt(2/L**3)*k
    rbound=abs(q)*(math.sqrt(U*w/2)*max(abs(chi))+2*h*math.sqrt(U/(2*w))*max(abs(rpol)))
    rbare=2*h*abs(q)*math.sqrt(U/(2*w))*max(abs(upol))
    block=ns*nh;I=np.eye(block);n=4*block
    mbase=np.kron(Hs,np.eye(nh))+np.kron(np.eye(ns),Hh)
    B=np.kron(np.eye(4),np.kron(b,np.eye(nh)));M=math.sqrt(w/(2*K))*(B+B.T)
    # Full nonperturbative position-dependent Peierls exponentials of a hard mode remain.
    H=np.zeros((n,n),np.complex128)
    for i,p in enumerate(ps):
        sl=slice(i*block,(i+1)*block)
        VC=q*q/2*fourier_resistance(L,p)+q*q*np.dot(p,p)/(2*L**3)
        H[sl,sl]=mbase+VC*I+U*q*chi[i]*np.kron(P,np.eye(nh))+U*q*q*chi[i]**2/2*I
    for l,(i,j,axis,high) in enumerate(edges):
        T=np.kron(expm(1j*q*rpol[l]*A),expm(1j*q*high*Ah))
        H[j*block:(j+1)*block,i*block:(i+1)*block]=-h*T
        H[i*block:(i+1)*block,j*block:(j+1)*block]=-h*T.conj().T
    vals,vs=eigh(H,subset_by_index=[0,0],driver='evr')
    e=float(vals[0]);psi=vs[:,0]
    x=B@psi;y=B.conj().T@psi
    defect_minus=np.linalg.norm(H@x-(e-w)*x);defect_plus=np.linalg.norm(H@y-(e+w)*y)
    mpsi=M@psi;tot=float(np.vdot(mpsi,mpsi).real)
    res=H@mpsi-(e+w)*mpsi;error=float(np.vdot(res,res).real/tot)
    psi4=psi.reshape(4,ns,nh)
    ground_edge=float(np.sum(abs(psi4[:,ns-1,:])**2))
    hard_edge=float(np.sum(abs(psi4[:,:,nh-1])**2))
    matter_prob=np.sum(abs(psi4)**2,axis=(1,2))
    # Exact linked ground-state vectors imply full spectral Chebyshev concentration.
    return dict(L=L,h=h,q=q,oscillator_cutoffs=[ns,nh],total_dim=n,
      omega=w,normalized_frequency=L*w,soft_commutator_bound=rbound,bare_norm_bound=rbare,
      bound_ratio_to_omega=rbound/w,bare_ratio_to_omega=rbare/w,
      soft_ground_population=float(np.vdot(x,x).real),ground_annihilator_residual=float(defect_minus),
      created_excitation_residual=float(defect_plus),finite_probe_norm_ratio=tot/(w/2),
      magnetic_rms_deviation=math.sqrt(error),magnetic_relative_rms=math.sqrt(error)/w,
      scaled_residue=L*tot,ground_soft_boundary_probability=ground_edge,
      ground_hard_boundary_probability=hard_edge,matter_position_probabilities=matter_prob.tolist(),
      ground_hard_occupation=float(np.sum(abs(psi4)**2*np.arange(nh)[None,None,:])),
      ground_soft_occupation_bound=(rbound/w)**2,
      scaled_window_weight_lower=max(0.,1-error*L**3))

def torus_geometry():
    # 2x2 periodic two-dimensional zero-winding control. Distinct positive
    # edges retained at L=2 rather than conflated as one undirected bond.
    L=2;coords=list(itertools.product(range(L),repeat=2));lut={x:i for i,x in enumerate(coords)}
    B=np.zeros((4,8),int);F=np.zeros((8,4),int)
    def step(x,a):
        y=list(x);y[a]=(y[a]+1)%2;return tuple(y)
    def ve(x,a):return 2*lut[x]+a
    for x in coords:
        for a in range(2):
            j=ve(x,a);B[lut[x],j]=1;B[lut[step(x,a)],j]-=1
        p=lut[x];F[ve(x,0),p]+=1;F[ve(step(x,0),1),p]+=1
        F[ve(step(x,1),0),p]-=1;F[ve(x,1),p]-=1
    assert not np.any(B@F)
    C=F[:,:3];P=np.c_[np.eye(3,dtype=int),-np.ones(3,dtype=int)]
    assert np.array_equal(C@P,F)
    # trap consists of four edges which don't wind; reference source paths.
    edges=[(0,1,1),(0,2,0),(1,3,2),(2,3,5)]
    for i,j,l in edges:
        e=np.zeros(4,int);e[i]=1;e[j]=-1;assert np.array_equal(B[:,l],e)
    ev=np.zeros((4,8),int);ev[1,1]=1;ev[2,0]=1;ev[3,0]=1;ev[3,5]=1
    return B,F,C,P,edges,ev

def compact_case(S,Q,R,h):
    B,F,C,P,edges,ev=torus_geometry()
    bound=2*(R+Q); width=2*bound+1;dim=width**3;powers=width**np.arange(3,dtype=np.int64)
    idx=np.arange(dim,dtype=np.int64);n=idx[:,None]//powers[None,:]%width-bound
    ene=n@C.T;sectors=[]
    g=np.array([1.,1.,-1.,-1.])/2; w=2.
    assert np.array_equal(F.T@F@g,4*g) and np.linalg.norm(g)==1
    for v in range(4):
      e=ene+Q*ev[v];mask=np.max(abs(e),axis=1)<=R;I=idx[mask];nn=n[mask];ee=e[mask];mm=len(I)
      ell=np.zeros(4,int);ell[0]+=Q;ell[v]-=Q
      assert np.all(ee@B.T==ell)
      lookup=np.full(dim,-1,np.int32);lookup[I]=np.arange(mm)
      H=sparse.diags(np.sum(ee.astype(float)**2,axis=1)/(2*S)+4*S)
      M=sparse.csr_matrix((mm,mm),dtype=np.complex128)
      for a,p in zip(g,P.T):
         good=np.max(abs(nn+p),axis=1)<=bound;ii=np.flatnonzero(good);jj=lookup[I[ii]+p@powers];good=jj>=0;ii=ii[good];jj=jj[good]
         assert np.all(ee[jj]-ee[ii]==C@p)
         T=sparse.coo_matrix((np.ones(len(ii)),(jj,ii)),shape=(mm,mm)).tocsr()
         H=H-S/2*(T+T.T);M=M+a*math.sqrt(S)/(2j)*(T-T.T)
      sectors.append(dict(H=H,M=M,lookup=lookup,I=I,n=nn,e=ee))
    offsets=np.cumsum([0]+[len(s['I']) for s in sectors]);rows=[];cols=[]
    for i,j,l in edges:
       shift=ev[i]-ev[j];shift[l]+=1;coeff=np.rint(np.linalg.lstsq(C,shift,rcond=None)[0]).astype(int)*Q
       assert np.array_equal(C@coeff,Q*shift)
       ii=np.flatnonzero(np.max(abs(sectors[i]['n']+coeff),axis=1)<=bound)
       jj=sectors[j]['lookup'][sectors[i]['I'][ii]+coeff@powers];good=jj>=0;ii=ii[good];jj=jj[good]
       u=np.zeros(8,int);u[l]=Q
       assert np.all(sectors[j]['e'][jj]-sectors[i]['e'][ii]==u)
       rows.extend(jj+offsets[j]);cols.extend(ii+offsets[i])
    T=sparse.coo_matrix((np.ones(len(rows)),(rows,cols)),shape=(offsets[-1],offsets[-1])).tocsr()
    H=sparse.block_diag([s['H'] for s in sectors],format='csr')-h*(T+T.T);M=sparse.block_diag([s['M'] for s in sectors],format='csr')
    e,psi=eigsh(H,k=1,which='SA',tol=1e-11,v0=np.ones(offsets[-1]));e=float(e[0]);psi=psi[:,0]
    phi=M@psi;tot=float(np.vdot(phi,phi).real);r=H@phi-(e+w)*phi
    delta=float(np.vdot(r,r).real/tot)
    return dict(S=S,Q=Q,R=R,h=h,states=int(offsets[-1]),gauss_hop_count=len(rows),
      harmonic_soft_gap=w,full_magnetic_weight=tot,relative_residue=tot/(w/2),
      full_probe_mean=float(np.vdot(phi,H@phi-e*phi).real/tot),
      mean_square_error_to_harmonic_gap=delta,weight_lower_within_one=max(0.,1-delta),
      matter_position_probabilities=[float(np.sum(abs(psi[offsets[i]:offsets[i+1]])**2)) for i in range(4)])

def polariton_control():
    # Gauge-related dipole-square comparator at nonzero collective coupling.
    # det[(c²λ−ω²)(Δ²−ω²)−G²ω²]=0.
    out=[]
    for G in [0.,.5,1.,2.]:
      for L in [8,32,128,512]:
        bare=2*math.sin(math.pi/L); Delta=1.3
        total=Delta**2+bare**2+G**2
        upper=(total+math.sqrt(total**2-4*bare**2*Delta**2))/2
        lower=bare**2*Delta**2/upper
        out.append(dict(G=G,L=L,Delta=Delta,lower=math.sqrt(lower),upper=math.sqrt(upper),
                        lower_to_bare=math.sqrt(lower)/bare,
                        limiting_speed_ratio=Delta/math.sqrt(Delta**2+G**2)))
    return out

if __name__=='__main__':
    gauss=[coupled_case(L,h,q) for L in [4,8,16,32,64,128] for h,q in [(.8,1),(1.5,3)]]
    compact=[compact_case(S,int(math.sqrt(S)),math.ceil(4*math.sqrt(S))+1,h) for S in [1,4,16] for h in [.3,.8]]
    print(json.dumps(dict(gaussian_interacting_controls=gauss,compact_mobile_controls=compact,
                          actual_compact_states=sum(x['states'] for x in compact),
                          actual_gauss_preserving_hops=sum(x['gauss_hop_count'] for x in compact),collective_dipole_polariton_control=polariton_control()),indent=2))
