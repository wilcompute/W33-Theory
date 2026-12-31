import numpy as np,json,itertools as it
from scipy.linalg import null_space,expm
basis=[]
for i,j in it.combinations_with_replacement(range(3),2):
 a=np.zeros((3,3));a[i,j]=a[j,i]=1 if i==j else 1/np.sqrt(2);basis.append(a)
basis=np.array(basis)
def vec(A):return np.einsum('aij,ij->a',basis,A)
def mat(a):return np.einsum('a,aij->ij',a,basis)
def system(d):
 r=d@d
 B=np.array([vec(r*np.eye(3)-np.outer(d,d))])
 M=np.array([[-2j*(a@d)[i] for a in basis] for i in range(3)])
 C=np.block([[B,np.zeros((1,6))],[np.zeros((3,6)),M]])
 # h potential Hessian
 V=np.array([vec(.5*(r*h-np.outer(d,h@d)-np.outer(h@d,d)+np.eye(3)*(d@h@d)+np.outer(d,d)*np.trace(h)-r*np.eye(3)*np.trace(h))) for h in basis]).T
 P=2*np.eye(6)-np.outer(vec(np.eye(3)),vec(np.eye(3)))
 J=np.block([[np.zeros((6,6)),np.eye(6)],[-np.eye(6),np.zeros((6,6))]])
 A=np.block([[np.zeros((6,6)),P],[-V,np.zeros((6,6))]])
 # Poisson between k and -k, i.e. adjoint C
 ward=C@J@C.conj().T
 flow=C@A
 target=np.zeros((4,4),complex);target[0,1:]=-1j*d
 return C,A,J,np.linalg.norm(ward),np.linalg.norm(flow-target@C),target
def tt(d):
 U=np.eye(3)-np.outer(d,d)/(d@d)
 return np.array([vec(U@h@U-U*np.trace(U@h)/2) for h in basis]).T
rng=np.random.default_rng(13163)
out=[]
for N in (3,9,27):
 worst=0;mx=0;count=0;null=0;pol=[]
 for k in it.product(range(-N//2+1,N//2+1),repeat=3):
  d=2*np.sin(np.pi*np.array(k)/N)
  if not np.any(d):null+=1;continue
  C,A,J,w,f,_=system(d);worst=max(worst,w,f);assert np.linalg.matrix_rank(C)==4
  T=tt(d);assert np.linalg.matrix_rank(T,tol=1e-10)==2
  E=np.block([[T,np.zeros_like(T)],[np.zeros_like(T),T]])
  Y=E@A@E; mx=max(mx,np.linalg.norm(Y@Y+(d@d)*E))
  count+=1
 assert worst<1e-11 and mx<1e-11
 out.append(dict(N=N,nonzero_modes=count,zero_modes=null,ward=worst,wave=mx,physical_pairs=2*count,homogeneous_pairs=6))
# actual mode with conserved vs nonconserved source; solve affine combined linear ODE
d=np.array([.7,-1.1,.5]);C,A,J,_,_,F=system(d)
T=tt(d);S=vec(mat(rng.normal(size=6)));S0=vec(mat(rng.normal(size=6)));j0=rng.normal(size=3)+1j*rng.normal(size=3);rho0=.3
r0=np.r_[rho0,j0];y0=np.linalg.pinv(C)@r0
# source exp time linear S(t)=S0+t S, integrate exactly via augmented clock basis
B=np.zeros((18,18),complex);B[:12,:12]=A;B[6:12,16]=S0/2;B[6:12,17]=S/2;B[12:16,12:16]=F
B[13:16,16]=-1j*(mat(S0)@d);B[13:16,17]=-1j*(mat(S)@d);B[17,16]=1
u=np.r_[y0,r0,1,0];maxres=0;bad=0
Bbad=B.copy();Bbad[13:16,17]=0
for t in np.linspace(0,2,21):
 v=expm(t*B)@u;vb=expm(t*Bbad)@u
 maxres=max(maxres,np.linalg.norm(C@v[:12]-v[12:16]));bad=max(bad,np.linalg.norm(C@vb[:12]-vb[12:16]))
assert maxres<1e-12 and bad>.1
# physical signed shear record p_TT, two components, wave source projector orthogonality.
spin=np.array([[0,1,0],[1,0,1],[0,1,0]],float);Ptt=T@vec(spin)
spinerr=0
for _ in range(100):
 # infinitesimal normal gauge shifts p by transverse trace, spatial gauges h by d⊗xi+xi⊗d.
 p=rng.normal(size=6);h=rng.normal(size=6);u=rng.normal(size=3)
 spinerr=max(spinerr,np.linalg.norm(T@(p+C[0,:6].real)-T@p),np.linalg.norm(T@vec(mat(h)+np.outer(d,u)+np.outer(u,d))-T@h),np.linalg.norm(T@vec(mat(p)-np.eye(3)*np.trace(mat(p))/3)-T@p))
assert spinerr<1e-12
print(json.dumps(dict(gauge_record_error=spinerr,census=out,source_ward=maxres,wrong_source_defect=bad,spin_shear_TT_norm=float(np.linalg.norm(Ptt)),TT_projection_rank=int(np.linalg.matrix_rank(T,tol=1e-10))),indent=2))
