#!/usr/bin/env python3
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, math,json,itertools
from scipy.special import gammainc,gamma
c=1/3-2/np.pi**2
w2=np.pi/(4*np.sqrt(c)); B0=3*np.pi*np.sqrt(c)
alpha=1/np.sqrt(24); hcluster=alpha/(24*np.log(216))
C1=8*B0+2/alpha
C2=(8*B0)**2+2*(2/alpha)**2
# Exact reflection dissemination on even cubic sizes, all six face prototypes
def reflect_check(L):
 faces=[]
 for x in itertools.product(range(L),repeat=3):
  for normal in range(3):
   for side in [0,1]:
    # image of fixed prototype side under alternating site reflection in each axis
    y=list(x); y[normal]=(x[normal]+(side if x[normal]%2==0 else 1-side))%L
    faces.append((normal,side,tuple(y)))
 N=L**3
 cnt=[]
 for norm in range(3):
  for side in [0,1]:
   obs=[f[2] for f in faces if f[:2]==(norm,side)]
   d=len(set(obs));assert d==N//2
   cnt.append(d)
 return dict(L=L,minimum=len(set([f[2] for f in faces if f[:2]==(0,0)])),N=N,disseminations=cnt)
reflect=[reflect_check(L) for L in [2,4,6,8,16]]
# Cube witnesses arbitrary connected clusters; check no plaquette can be witness >2 cubes
rng=np.random.default_rng(822)
L=8; witnesses=0
for _ in range(500):
 n=int(rng.integers(1,101)); ids=rng.choice(L**3,size=n,replace=False)
 cub=[np.unravel_index(i,(L,L,L)) for i in ids]
 fs=[]
 for x in cub:
  a=int(rng.integers(3));s=int(rng.integers(2));y=list(x);y[a]=(x[a]+s)%L
  fs.append((a,*y))
 assert len(set(fs))>=n/2
 witnesses+=n
# Actual two perpendicular plaquettes sharing a link, curl Gram [[4,1],[1,4]], exact sparse Fourier ground.
G=np.array([[4.,1.],[1.,4.]])
ev,vec=np.linalg.eigh(G);omega=np.sqrt(ev)
def ed(h,M):
 n=2*M+1; I=sp.eye(n,format='csr');off=sp.diags([np.ones(n-1)]*2,[-1,1],format='csr')
 grid=np.arange(-M,M+1); m=np.stack(np.meshgrid(grid,grid,indexing='ij'),axis=-1).reshape(-1,2)
 A=sp.diags(h/2*np.einsum('ni,ij,nj->n',m,G,m)+2/h)-(sp.kron(off,I)+sp.kron(I,off))/(2*h)
 e,u=sla.eigsh(A,k=1,which='SA',v0=np.ones(n*n),tol=1e-12);E=float(e[0]);u=u[:,0]
 # Shifted FFT density at regular plaquette angles.
 Mgrid=512
 pad=np.zeros((Mgrid,Mgrid));pad[Mgrid//2-M:Mgrid//2+M+1,Mgrid//2-M:Mgrid//2+M+1]=u.reshape(n,n)
 z=np.fft.fftshift(np.fft.ifft2(np.fft.ifftshift(pad)))
 pr=abs(z)**2;pr/=pr.sum()
 ang=(np.arange(Mgrid)-Mgrid//2)*2*np.pi/Mgrid
 b=np.stack(np.meshgrid(ang,ang,indexing='ij'),axis=-1)
 V=np.sum(1-np.cos(b),axis=-1)
 # Agmon identity inequality at α appropriate for ||G||=5 => C=10.
 a=1/np.sqrt(10)
 # finite precision: numerical wavefunction errors dominate hugely amplified remote tails for h too weak; test conservative α_cut
 # identity direct weighted sum normalized by max exponent; tiny h omitted for exponential weight check if unreliable
 aa=min(a,.9*h)
 fw=np.exp(2*aa*V/h)
 ag=float(np.sum(pr*fw*((1-5*aa**2)*V/h-E)))
 # reflection-positive pair chessboard Cauchy-Schwarz on threshold events
 thr=[.3,.6,.9,1.2,1.5]
 rp=[]; pair=[]
 for t1,t2 in itertools.product(thr,repeat=2):
  p12=float(np.sum(pr[np.logical_and(abs(b[:,:,0])>=t1,abs(b[:,:,1])>=t2)]))
  p11=float(np.sum(pr[np.logical_and(abs(b[:,:,0])>=t1,abs(b[:,:,1])>=t1)]))
  p22=float(np.sum(pr[np.logical_and(abs(b[:,:,0])>=t2,abs(b[:,:,1])>=t2)]))
  rp.append(max(0,p12*p12-p11*p22));pair.append([t1,t2,p12,p11,p22])
 assert max(rp)<1e-12
 # moments, inverse moment by ground-orthogonal solve; smoothed periodic primitive phase comparison.
 mode=[]
 for j in range(2):
  f=vec[:,j]/omega[j]
  p=np.sqrt(h)*(m@(G@f))*u
  p-=u*(u@p)
  norm=float(p@p);Ap=A@p-E*p
  m1=float(p@Ap)
  m3=float(Ap@((A@Ap)-E*Ap))
  def mv(x):return A@x-E*x+u*(u@x)
  sol,info=sla.cg(sla.LinearOperator(A.shape,matvec=mv),p,rtol=2e-10,maxiter=10000)
  assert info==0
  inv=float(p@sol); curv=1-2*inv
  theta=np.pi/2
  t=np.maximum(0,(abs(b)-theta)/(np.pi-theta))
  deriv=1-(np.pi/(np.pi-theta))*(1-np.cos(2*np.pi*t))
  smooth=(deriv-1)*f
  smootherr=float(np.sum(pr*np.einsum('...i,ij,...j->...',smooth,G,smooth)))
  sinerr=(np.cos(b)-1)*f
  sinerr=float(np.sum(pr*np.einsum('...i,ij,...j->...',sinerr,G,sinerr)))
  assert curv<=smootherr+3e-9 and curv<=sinerr+3e-9
  mode.append(dict(omega=float(omega[j]),intensity=norm,m1=m1,m3=m3,inverse=inv,twist_curvature=curv,smooth_primitive_error=smootherr,sine_error=sinerr,ratio_smooth_sine=smootherr/sinerr))
 # Shared-edge external charges: B e0=(1,1), longitudinal norm²=3/5.
 Kq=h/2*(np.einsum('ni,ij,nj->n',m,G,m)+2*m.sum(axis=1)+1)+2/h
 Aq=sp.diags(Kq)-(sp.kron(off,I)+sp.kron(I,off))/(2*h)
 Eq=float(sla.eigsh(Aq,k=1,which='SA',v0=np.ones(n*n),tol=1e-12,return_eigenvectors=False)[0])
 charge_excess=Eq-E-.3*h
 gg=np.linalg.solve(G,np.ones(2));err=(deriv-1)*gg
 charge_trial=h/2*float(np.sum(pr*np.einsum('...i,ij,...j->...',err,G,err)))
 assert charge_excess<=charge_trial+1e-9 and charge_excess>=-1e-9
 return dict(h=h,cutoff=M,E0=E,charge_excess=charge_excess,charge_smooth_trial=charge_trial,flux_p_second=float(np.sum(pr*(1-np.cos(b[:,:,0])))),flux_p_fourth=float(np.sum(pr*(1-np.cos(b[:,:,0]))**2)),p_bad=float(np.sum(pr[abs(b[:,:,0])>=np.pi/2])),chessboard_max_violation=max(rp),chessboard_tests=len(rp),agmon_lhs_scaledweight=ag,agmon_alpha=aa,modes=mode,pairs=pair)
rows=[ed(h,M) for h,M in [(.4,12),(.2,16),(.1,24),(.05,30),(.025,45),(.0125,60)]]
# Asymptotic explicit proof scales; bounds conservative and not simulated spectra.
theta=np.pi/3;v=1-np.cos(theta); cs=alpha*v/2; dmax=12
scale=[]
for L in [16,64,256,1024,4096,16384]:
 om=2*np.sin(np.pi/L)
 for tag,h in [('fixed',.001),('sharp',L**(-1.2)),('logarithmic',cs/(3*np.log(L)))]:
  # Hodge bound from smooth periodic angle; choose θ=π/3, sup derivative deviation=3
  if h<= v/(8*B0):
   bound=min(1,108*np.exp(-cs/h)/(om**2))
  else:bound=None
  # exact inverse-weight quadratic-energy spread upper conditional lower m_-1
  moment=None
  if bound is not None and bound<1:
   # m1/ω² between .5(1−C1 h), .5, m3/ω⁴ <= .5[1+12 C2 h²/ω²]
   moment=((C1*h)**2+12*C2*h*h/(om*om))/(1-bound)
  scale.append(dict(L=L,h=h,case=tag,omega=om,exponential_hodge_upper=bound,spread_upper=moment,h_over_omega=h/om))
print(json.dumps(dict(c=c,trial_w2=w2,B0=B0,alpha=alpha,hcluster=hcluster,C1=C1,C2=C2,reflections=reflect,cube_witness_checks=witnesses,ed=rows,scale=scale),indent=2))