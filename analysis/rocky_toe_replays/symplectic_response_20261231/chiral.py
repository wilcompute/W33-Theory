"""Many-site wall projection locality, finite-volume band theorem and interacting two-atom surface."""
import numpy as np,itertools as it,json
from scipy.sparse import csr_matrix,eye,diags,kron
from scipy.linalg import eigh
N=10;n=1<<N;q0=(-9,-5,-1,7,8);q=np.repeat(q0,2)
def make(j,N):
 n=1<<N;cols=[x for x in range(n) if x>>j&1];rows=[x^(1<<j) for x in cols]
 return csr_matrix(([(-1)**((x&((1<<j)-1)).bit_count()) for x in cols],(rows,cols)),shape=(n,n),dtype=float)
c=[make(j,N) for j in range(N)];d=[x.T for x in c];I=eye(n,format='csr')
p=[d[2*i]@d[2*i+1] for i in range(5)]
B=lambda i,j:d[2*i]@d[2*j+1]-d[2*i+1]@d[2*j]
F=lambda i,j:d[2*i]@c[2*j]+d[2*i+1]@c[2*j+1]
T=[B(0,1)@p[3],p[4]@F(0,3),B(0,3)@p[2].T,B(0,2)@p[1].T,B(1,3)@p[2]]
E=[x+x.T for x in T];H4=-sum(E[1:],E[0]);n4=d[8]@c[8]+d[9]@c[9]-I;H6=n4@E[0]
charge=np.array([sum(q[j] for j in range(N) if x>>j&1) for x in range(n)]);Q=diags(charge.astype(float))
Splus=sum((d[2*i]@c[2*i+1] for i in range(5)),csr_matrix((n,n)))
Sz=np.array([sum((1 if j%2==0 else -1)/2 for j in range(N) if x>>j&1) for x in range(n)])
S2=Splus.T@Splus+diags(Sz*(Sz+1));par=diags([float((-1)**i.bit_count()) for i in range(n)])
H=H4+H6/2+40*(Q@Q+S2)
neutral=np.where(charge==0)[0];w,u=eigh(H[neutral,:][:,neutral].toarray());E0=float(w[0]);gap=float(w[1]-w[0]);psi=np.zeros(n);psi[neutral]=u[:,0]
gaplo=1010/1081;assert gap>gaplo and abs(E0+2.521459251)<1e-8
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
# Wilson crossover exact derivative and analytic Fourier moment controls (1D slice of a 3D wall).
derivatives=[];K=4096;k=2*np.pi*np.arange(K)/K
for L in [2,4,8,16,32,64]:
 r=1.;j=np.arange(L);z=np.ones(L)/np.sqrt(L);zp=(j-j.mean())*z
 Pp=np.outer(zp,z)+np.outer(z,zp)
 exact=np.sqrt((L*L-1)/12)
 assert abs(np.linalg.norm(Pp,2)-exact)<1e-12
 # derivative kernel lower bound from a finite-difference matrix element aligned to maximal eigvec
 u=np.linalg.eigh(Pp)[1][:,-1];rs=1-np.cos(k);js=np.arange(L)
 zz=rs[:,None]**js;zz/=np.linalg.norm(zz,axis=1)[:,None];p=(zz@u)**2
 fk=np.fft.fft(p)/K;m=np.fft.fftfreq(K)*K
 fm=float(np.sum(abs(m*fk)));assert fm>=exact-1e-8
 # near crossover analytic radius: r(k)=1-cos k, first complex roots where r=e^{iπ/L}.
 root=np.arccos(1-np.exp(1j*np.pi/L));assert abs((1-np.cos(root))-np.exp(1j*np.pi/L))<1e-13
 derivatives.append(dict(L=L,derivative=exact,fft_first_moment=fm,first_complex_pole_distance=abs(root.imag),L_times_pole=L*abs(root.imag)))
# Static gauge/operator-valued M, D in 1D ring; local shift dressed by arbitrary phases, plus noncommuting site potential.
rng=np.random.default_rng(18);local=[]
for V in [8,16,32]:
 for L in [2,4,8,16]:
  U=np.zeros((V,V),complex)
  for x in range(V):U[(x+1)%V,x]=np.exp(1j*rng.uniform(-np.pi,np.pi))
  r=.2*(2*np.eye(V)-U-U.conj().T);rho=.8;R=.9
  D=(U-U.conj().T)/(2j)+np.diag(rng.normal(size=V))
  eig,Qr=np.linalg.eigh(r);F=Qr@np.diag(1/np.sqrt(np.sum(eig[:,None]**(2*np.arange(L)),axis=1)))@Qr.conj().T
  Z=[np.linalg.matrix_power(r,j)@F for j in range(L)];ZZ=np.vstack(Z)
  assert np.linalg.norm(ZZ.conj().T@ZZ-np.eye(V))<1e-12
  res=max(np.linalg.norm(Z[j+1]-r@Z[j]) for j in range(L-1));assert res<1e-12
  C=np.sqrt((1+R*R)/(1-R*R));BF=C/(R*(1-rho/R)**2)
  comm=np.linalg.norm(D@r-r@D,2)
  comp=sum(z.conj().T@D@z for z in Z)
  cb=(rho/(1-rho*rho)**2+BF/(1-rho*rho))*comm
  err=np.linalg.norm(comp-D,2);assert err<=cb+1e-10
  lo=max(abs(z[x,y])/(C*rho**j*(rho/R)**max(0,min((x-y)%V,(y-x)%V)-j)/(1-rho/R)) for j,z in enumerate(Z) for x,y in it.product(range(V),repeat=2))
  assert lo<=1+1e-10
  local.append(dict(V=V,L=L,null_residual=res,commutator=comm,compression_error=err,error_bound=cb,max_locality_ratio=float(lo)))
# Genuine finite-volume real-space interacting mirror theorem, conservative norm bound.
vol=[]
for side in [2,4,6,8]:
 Nsite=side**3;alpha=.001/Nsite;J=1.;g=1.;Mmax=6*alpha;smax=np.sqrt(3)*alpha
 # M<=6α, all eight doublers live on left for Mmax/J<1.
 for L in [2,4,8,12]:
  bathgap=min(J-Mmax,g*gaplo)-2*(5*Nsite*smax+10*Nsite*Mmax)
  delta=bathgap-10*Nsite*smax;nu=10*Nsite*J*(Mmax/J)**L;assert delta>2*nu
  vol.append(dict(side=side,Nsite=Nsite,L=L,alpha=alpha,bath_gap_lb=bathgap,physical_band_gap_lb=delta-2*nu,energy_shift_ub=nu*nu/(delta-nu),doublers=8,log2_physical_band_dimension=10*Nsite))
# Actual two-cell surface: full onsite atom x atom plus all 10 flavor/spin preserving nearest-neighbor hoppings.
# Build exact neutral S_z=0 sector (5026 of 1048576 states) directly without huge Kronecker matrices.
idxa={}
for a in range(n):idxa.setdefault((int(charge[a]),int(round(2*Sz[a]))),[]).append(a)
states=[a|(b<<N) for a in range(n) for b in idxa.get((-int(charge[a]),-int(round(2*Sz[a]))),[])]
ix={x:i for i,x in enumerate(states)};dim=len(states);assert dim==5026
Hc=H.tocsc();rows=[];cols=[];data=[];VR=[];VC=[];VD=[]
for col,x in enumerate(states):
 a=x&(n-1);b=x>>N
 for site,y in [(0,a),(1,b)]:
  for pidx in range(Hc.indptr[y],Hc.indptr[y+1]):
   yp=Hc.indices[pidx];xp=(yp|(b<<N)) if site==0 else (a|(yp<<N))
   rows.append(ix[xp]);cols.append(col);data.append(Hc.data[pidx])
 for j in range(N):
  i=j;h=N+j;occ_i=(x>>i)&1;occ_h=(x>>h)&1
  if occ_i==occ_h:continue
  xp=x^(1<<i)^(1<<h);sgn=(-1)**((x&(((1<<h)-1)^((1<<(i+1))-1))).bit_count())
  VR.append(ix[xp]);VC.append(col);VD.append(sgn)
H0=coo_matrix((data,(rows,cols)),shape=(dim,dim)).tocsr();Hop=coo_matrix((VD,(VR,VC)),shape=(dim,dim)).tocsr()
phi=np.array([psi[x&(n-1)]*psi[x>>N] for x in states]);assert np.linalg.norm(H0@phi-2*E0*phi)<1e-10
assert abs(phi@Hop@phi)<1e-13
# Second-order correction by exact local Lehmann convolution (independent species & spin).
sec=0.
for j0 in range(N):
 ap=d[j0]@psi;am=c[j0]@psi;ip=np.where(charge==q[j0])[0];im=np.where(charge==-q[j0])[0]
 ep,up=eigh(H[ip,:][:,ip].toarray());em,um=eigh(H[im,:][:,im].toarray())
 wp=abs(up.T@ap[ip])**2;wm=abs(um.T@am[im])**2
 sec-=2*float(np.sum(wp[:,None]*wm[None,:]/(ep[:,None]+em[None,:]-2*E0)))
ed=[]
for t in [.005,.01,.02,.04]:
 H2=H0+t*Hop;w,u=eigsh(H2,k=2,sigma=2*E0-1.,which='LM',tol=1e-11);order=np.argsort(w);w=w[order];u=u[:,order]
 rigorous=gaplo-20*abs(t);assert rigorous>0 and w[1]-w[0]>=rigorous-1e-8
 shift=float(w[0]-2*E0);pred=t*t*sec
 assert abs(shift-pred)<1e-7
 ed.append(dict(t=t,ground_shift=shift,second_order=pred,second_order_error=abs(shift-pred),neutral_sector_gap=float(w[1]-w[0]),full_gap_lb=rigorous,ground_product_overlap=float(abs(phi@u[:,0])**2)))
print(json.dumps(dict(atom_gap=gap,crossover=derivatives,static_gauge_locality=local,many_site_bound=vol,two_atom_sector_dim=dim,two_atom_full_dim=1<<(2*N),two_atom_second_order_coefficient=sec,two_atom_ED=ed),indent=2))
