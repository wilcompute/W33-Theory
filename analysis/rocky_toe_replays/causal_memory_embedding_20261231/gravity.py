import numpy as np, sympy as s, json
eta=np.diag([-1.,1.,1.,1.])
g0=np.eye(3)-np.ones((3,3))/4
E0=np.vstack([np.zeros((1,3)),np.linalg.cholesky(g0).T])
def deriv(f,h):
 return np.stack([(np.roll(f,-1,axis=j)-np.roll(f,1,axis=j))/(2*h) for j in range(3)],axis=-1)
def geometry(Y,h):
 E=deriv(Y,h)+E0
 g=np.einsum('...Ai,AB,...Bj->...ij',E,eta,E)
 b=np.linalg.solve(np.swapaxes(E[...,1:,:],-1,-2),E[...,0,:,None])[...,0]
 n=np.concatenate([np.ones(b.shape[:-1]+(1,)),b],axis=-1)
 n=n/np.sqrt(1-np.sum(b*b,axis=-1))[...,None]
 assert np.min(np.linalg.eigvalsh(g))>0
 return E,g,n
def vec(E,n,N,xi):return N[...,None]*n+np.einsum('...Ai,...i->...A',E,xi)
def tangent_coeff(E,g,B):
 return np.linalg.solve(g,np.einsum('...Ai,AB,...B->...i',E,eta,B)[...,None])[...,0]
def inner(a,b):return np.einsum('...A,AB,...B->...',a,eta,b)
def normal_diff(E,g,n,V,h):
 b=-np.einsum('...A,AB,...Bi->...i',n,eta,deriv(V,h))
 return np.einsum('...Ai,...i->...A',E,np.linalg.solve(g,b[...,None])[...,0])
def variation(E,g,n,N,xi,V,h):
 return N[...,None]*normal_diff(E,g,n,V,h)+np.einsum('...Ai,...i->...A',deriv(V,h),xi)
def bracket(Y,h,N,xi,M,zeta):
 E,g,n=geometry(Y,h)
 V=vec(E,n,N,xi);U=vec(E,n,M,zeta)
 B=variation(E,g,n,N,xi,U,h)-variation(E,g,n,M,zeta,V,h)
 H=-inner(n,B);D=tangent_coeff(E,g,B)
 reconstruction=np.max(abs(B-vec(E,n,H,D)))
 # Independent directional finite difference of full field-dependent vector map
 delta=1e-5
 Ep,gp,np_=geometry(Y+delta*U,h);Em,gm,nm=geometry(Y-delta*U,h)
 d1=(vec(Ep,np_,N,xi)-vec(Em,nm,N,xi))/(2*delta)
 Ep,gp,np_=geometry(Y+delta*V,h);Em,gm,nm=geometry(Y-delta*V,h)
 d2=(vec(Ep,np_,M,zeta)-vec(Em,nm,M,zeta))/(2*delta)
 fd=np.max(abs(B-(d1-d2)))
 return B,H,D,reconstruction,fd
def samples(L,curved):
 h=2*np.pi/L;x=np.indices([L]*3)*h;a,b,c=x
 Y=np.stack([.12*np.sin(a+b)+.08*np.cos(c),.03*np.sin(b+c),.04*np.cos(a+c),.025*np.sin(a-b)],axis=-1)*curved
 N=.8+.3*np.sin(a+c);M=.5+.2*np.cos(a-b)+.1*np.sin(c)
 xi=np.stack([.2*np.cos(a),.3*np.sin(b+c),.25*np.cos(c+a)],axis=-1)
 zeta=np.stack([.25*np.sin(b),.21*np.cos(a+c),.18*np.sin(a-b)],axis=-1)
 E,g,n=geometry(Y,h);zero=np.zeros_like(N);zz=np.zeros_like(xi)
 B,H,D,rc,fd=bracket(Y,h,N,zz,M,zz)
 nDmn=np.einsum('...A,AB,...Bi->...i',n,eta,deriv(M[...,None]*n,h))
 nDnn=np.einsum('...A,AB,...Bi->...i',n,eta,deriv(N[...,None]*n,h))
 expected=np.linalg.solve(g,(-N[...,None]*nDmn+M[...,None]*nDnn)[...,None])[...,0]
 nn=float(np.max(abs(D-expected)));nnnorm=float(np.max(abs(H)))
 assert nn<1e-12 and nnnorm<1e-12 and rc<1e-12 and fd<5e-8
 if not curved:
  standard=np.linalg.solve(g,(N[...,None]*deriv(M,h)-M[...,None]*deriv(N,h))[...,None])[...,0]
  assert np.max(abs(D-standard))<1e-12
 rcmax=rc;fdmax=fd
 # D(N=0,xi) H(M,zeta=0)
 B,H,D,rc,fd=bracket(Y,h,zero,xi,M,zz)
 h_expected=-np.einsum('...i,...A,AB,...Bi->...',xi,n,eta,deriv(M[...,None]*n,h))
 assert np.max(abs(H-h_expected))<1e-12 and rc<1e-12 and fd<5e-8
 dH_excess=float(np.max(abs(D)));h_drift=float(np.max(abs(H-np.sum(xi*deriv(M,h),axis=-1))))
 if not curved:assert dH_excess<1e-12 and h_drift<1e-12
 rcmax=max(rcmax,rc);fdmax=max(fdmax,fd)
 # D-D exact tangent+normal decomposition; discrete normal leakage generally nonzero.
 B,H,D,rc,fd=bracket(Y,h,zero,xi,zero,zeta)
 standard=np.einsum('...i,...ji->...j',xi,deriv(zeta,h))-np.einsum('...i,...ji->...j',zeta,deriv(xi,h))
 dd_norm=float(np.max(abs(H)));dd_drift=float(np.max(abs(D-standard)))
 if not curved:assert dd_norm<1e-12 and dd_drift<1e-12
 assert rc<1e-12 and fd<5e-8
 return dict(L=L,curved=bool(curved),normal_normal_tangential_residual=nn,normal_normal_normal_component=nnnorm,
 displacement_normal_tangent_deformation=dH_excess,displacement_normal_normal_drift=h_drift,
 displacement_displacement_normal_deformation=dd_norm,displacement_displacement_tangent_drift=dd_drift,
 bracket_reconstruction_residual=max(rc,rcmax),directional_derivative_residual=max(fd,fdmax),
 min_spatial_metric_eig=float(np.min(np.linalg.eigvalsh(g))))
# Exact noncommuting local matter clock connection in 2-site 4-dimensional phase space.
J=s.zeros(4)
J[:2,2:]=s.eye(2);J[2:,:2]=-s.eye(2)
B1=s.diag(1,0,0,0) # q1^2/2 shear
B2=s.zeros(4);B2[2:,2:]=s.Matrix([[1,-1],[-1,1]]) # (p1-p2)^2/2 shear
A1=J*B1;A2=J*B2
assert A1*A1==s.zeros(4) and A2*A2==s.zeros(4) and A1*A2-A2*A1!=s.zeros(4)
t1,t2=s.symbols('t1 t2',real=True)
U=(s.eye(4)+t1*A1)*(s.eye(4)+t2*A2)
Ui=(s.eye(4)-t2*A2)*(s.eye(4)-t1*A1)
assert (U.T*J*U-J).applyfunc(s.expand)==s.zeros(4)
assert (U*Ui-s.eye(4)).applyfunc(s.expand)==s.zeros(4)
L1=(U.diff(t1)*Ui).applyfunc(s.expand);L2=(U.diff(t2)*Ui).applyfunc(s.expand)
assert (L2.diff(t1)-L1.diff(t2)-L1*L2+L2*L1).applyfunc(s.expand)==s.zeros(4)
z=s.Matrix(s.symbols('q1 q2 p1 p2',real=True))
Q1=(-z.T*J*L1*z)[0]/2;Q2=(-z.T*J*L2*z)[0]/2
grad=lambda f:s.Matrix([s.diff(f,v) for v in z])
PB=(grad(Q1).T*J*grad(Q2))[0]
assert s.expand(-Q2.diff(t1)+Q1.diff(t2)+PB)==0
# Matter coordinates in initial frame are exact Dirac observables U^-1 z.
for ti,Qi in [(t1,Q1),(t2,Q2)]:
 for v in Ui*z:assert s.expand(v.diff(ti)+(grad(v).T*J*grad(Qi))[0])==0
# Spectral comparator: constant translation derivative on exact Galerkin product;
# use complex Fourier variables as linear change of basis. Multiplication no wrap.
def spectral(K,k,l):
 ks=np.arange(-K,K+1); d=np.diag(1j*ks)
 shift=lambda a:((ks[:,None]-ks[None,:])==a).astype(complex)
 H=lambda a:shift(a)
 e=np.max(abs(d@H(k)-H(k)@d-1j*k*H(k)))
 # normal bracket matrix on scalar: H_N = (pi^T N pi + phi^T grad* N grad phi)/2.
 # Hermitian representation; complex lapse pair use transpose on real functions, adjoint basis multiplication linear.
 D=np.diag(1j*ks)
 V=lambda a:-D@H(a)@D
 # bracket cross coefficient N V(M)-M V(N). Continuum expected = shift of lapse derivative difference times D, sign convention chosen.
 raw=H(k)@V(l)-H(l)@V(k)
 wanted=1j*(k-l)*H(k+l)@D
 # verify sign by low interior, report boundary discrepancy.
 delta=raw-wanted
 inside=np.abs(ks)<=K-abs(k)-abs(l)
 interior=float(np.max(abs(delta[:,inside]))) if np.any(inside) else 0.
 return dict(K=K,k=k,l=l,constant_derivative_residual=float(e),normal_bracket_interior_residual=interior,
 normal_bracket_full_residual=float(np.max(abs(delta))),boundary_vector_count=int(np.sum(np.max(abs(delta),axis=0)>1e-12)))

# Higher-codimension flat intrinsic torus with six independent radial metric channels.
directions=s.Matrix([[1,0,0],[0,1,0],[0,0,1],[1,-1,0],[1,0,-1],[0,1,-1]])
g_exact=s.eye(3)-s.ones(3)/4
assert directions.T*directions/4==g_exact
symidx=[(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]
symforms=s.Matrix([[directions[j,u]*directions[j,v] for j in range(6)] for u,v in symidx])
assert symforms.det()!=0
ed=[x for x in __import__('itertools').product(range(2),repeat=3) if any(x)]
Ebin=s.Matrix(ed); Q=Ebin*directions.T
radial_map=Q.applyfunc(lambda x:x*x)
assert radial_map.rank()==6 and Q.rank()==3
assert all(x in (-1,0,1) for x in Q)
assert s.Matrix([sum(radial_map[i,j] for j in range(6))/s.Integer(4) for i in range(7)])==s.Matrix([(s.Matrix([e])*g_exact*s.Matrix(e))[0] for e in ed])
def circle_sample(L,curved):
 h=2*np.pi/L
 xx=np.indices([L]*3)*h
 a,b,c=xx
 theta=np.einsum('ji,ixyz->xyzj',np.array(directions,float),xx)
 R=h/(4*np.sin(h/2))
 Y=np.zeros((L,L,L,13));Y[...,0]=curved*(.06*np.sin(a+b)+.04*np.cos(c+a))
 Y[...,1::2]=R*np.cos(theta);Y[...,2::2]=R*np.sin(theta)
 # Static spatial chord metric equality, separately from curved time profile.
 length_error=0.
 for e in ed:
  diff=np.roll(Y[...,1:],tuple(-v for v in e),axis=(0,1,2))-Y[...,1:]
  err=np.max(abs(np.sum(diff*diff,axis=-1)/h**2-np.array(e)@g0@np.array(e)))
  length_error=max(length_error,float(err))
 et=np.diag([-1.]+[1.]*12);t0=np.zeros(13);t0[0]=1
 E=deriv(Y,h);g=np.einsum('...Ai,AB,...Bj->...ij',E,et,E)
 a0=np.einsum('...Ai,AB,B->...i',E,et,t0)
 b0=np.linalg.solve(g,a0[...,None])[...,0]
 ntilde=t0-np.einsum('...Ai,...i->...A',E,b0)
 norm=np.sqrt(-np.einsum('...A,AB,...B->...',ntilde,et,ntilde))
 n=ntilde/norm[...,None]
 N=.8+.3*np.sin(a+c);M=.5+.2*np.cos(a-b)+.1*np.sin(c)
 def dn(V):
  dE=deriv(V,h);dg=np.einsum('...Ai,AB,...Bj->...ij',dE,et,E)+np.einsum('...Ai,AB,...Bj->...ij',E,et,dE)
  da=np.einsum('...Ai,AB,B->...i',dE,et,t0)
  db=np.linalg.solve(g,(da-np.einsum('...ij,...j->...i',dg,b0))[...,None])[...,0]
  dnt=-np.einsum('...Ai,...i->...A',dE,b0)-np.einsum('...Ai,...i->...A',E,db)
  return (dnt+n*np.einsum('...A,AB,...B->...',n,et,dnt)[...,None])/norm[...,None]
 B=N[...,None]*dn(M[...,None]*n)-M[...,None]*dn(N[...,None]*n)
 hn=-np.einsum('...A,AB,...B->...',n,et,B)
 shift=np.linalg.solve(g,np.einsum('...Ai,AB,...B->...i',E,et,B)[...,None])[...,0]
 resid=B-hn[...,None]*n-np.einsum('...Ai,...i->...A',E,shift)
 ext=float(np.max(np.linalg.norm(resid,axis=-1)))
 assert length_error<1e-12 and np.max(abs(hn))<1e-12
 if not curved:assert ext<1e-12
 return dict(L=L,curved=bool(curved),native_chord_metric_residual=length_error,extra_normal_bracket_component=ext)

if __name__=='__main__':
 rows=[samples(L,b) for L in [6,12,24] for b in [0,1]]
 for key in ['displacement_normal_tangent_deformation','displacement_normal_normal_drift','displacement_displacement_normal_deformation','displacement_displacement_tangent_drift']:
  assert rows[-1][key]<rows[-3][key]*.4
 spec=[spectral(K,k,l) for K in [4,8,16] for k,l in [(1,2),(2,-1),(1,-1)]]
 cs=[circle_sample(L,b) for L in [6,12,24] for b in [0,1]]
 assert cs[1]['extra_normal_bracket_component']>1e-5 and cs[-1]['extra_normal_bracket_component']<cs[-3]['extra_normal_bracket_component']*.4
 assert all(row['normal_bracket_interior_residual']==0 and row['constant_derivative_residual']==0 for row in spec)
 assert all(row['normal_bracket_full_residual']==row['K']*(row['K']+1) for row in spec if row['l']<0)
 print(json.dumps(dict(embedding_tests=rows,circle_geometry_tests=cs,circle_radial_metric_rank=radial_map.rank(),circle_angular_displacement_rank=Q.rank(),circle_second_fundamental_determinant=int(symforms.det()),clock_connection_curvature="exact zero",clock_nonzero_matter_Poisson=str(s.factor(PB)),
   clock_K1=str(s.factor(Q1)),clock_K2=str(s.factor(Q2)),initial_matter_observables="four exact for each clock constraint",spectral=spec),indent=2))
