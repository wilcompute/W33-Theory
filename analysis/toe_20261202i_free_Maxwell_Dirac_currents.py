import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,json,itertools
rng=np.random.default_rng(20261202)
def T(x,i,s=1):return np.roll(x,-s,axis=i)
def d(x,i):return T(x,i)-x
def b(x,i):return x-T(x,i,-1)
def curl(A):return {(i,j):d(A[j],i)-d(A[i],j) for i in range(3) for j in range(i+1,3)}
def adj(B):
 R=np.zeros((3,)+next(iter(B.values())).shape)
 for (i,j),v in B.items():R[j]-=b(v,i);R[i]+=b(v,j)
 return R
def avg(x,i):return (x+T(x,i,-1))/2
def density(E,B):return sum(avg(v*v/2,i) for i,v in enumerate(E))+sum(avg(avg(v*v/2,i),j) for (i,j),v in B.items())
def densdot(E,B,Ed,Bd):return sum(avg(v*w,i) for i,(v,w) in enumerate(zip(E,Ed)))+sum(avg(avg(v*Bd[i,j],i),j) for (i,j),v in B.items())
def current(E,B,c):
 J=np.zeros_like(E)
 for (i,j),v in B.items():
  J[i]+=c/2*avg(v*(E[j]+T(E[j],i)),j)
  J[j]-=c/2*avg(v*(E[i]+T(E[i],j)),i)
 return J
rows=[];c=np.sqrt(2)
for L in [4,8,12]:
 sh=(3,L,L,L);A=rng.normal(size=sh);E=adj(curl(rng.normal(size=sh)));B=curl(A);Ed=-c*adj(B);Bd={k:c*v for k,v in curl(E).items()}
 J=current(E,B,c);Jd=current(Ed,B,c)+current(E,Bd,c);de=densdot(E,B,Ed,Bd);r=de-sum(b(J[i],i) for i in range(3))
 assert np.max(abs(r))<1e-10 and np.max(abs(sum(b(E[i],i) for i in range(3))))<1e-10
 # local energy flux global momentum derivative; normalize by lattice volume.
 rows.append(dict(L=L,max_energy_residual=float(np.max(abs(r))),max_Gauss=float(np.max(abs(sum(b(E[i],i) for i in range(3))))),global_current_derivative_per_site=(Jd.sum(axis=(1,2,3))/L**3).tolist()))
# Free Dirac energy continuity using anticommutator density, without second-quantization assumption.
X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1]);I=np.eye(2);alpha=[np.kron(X,v) for v in [X,Y,Z]];beta=np.kron(Z,I)
ferm=[]
for L in [3,4,5]:
 pts=list(itertools.product(range(L),repeat=3));idx={x:i for i,x in enumerate(pts)};n=L**3;H=np.kron(np.eye(n),.7*beta).astype(complex)
 for x,i in idx.items():
  for j in range(3):
   y=idx[tuple((v+int(a==j))%L for a,v in enumerate(x))];H[4*i:4*i+4,4*y:4*y+4]+=c*alpha[j]/(2j);H[4*y:4*y+4,4*i:4*i+4]-=c*alpha[j]/(2j)
 psi=rng.normal(size=4*n)+1j*rng.normal(size=4*n);v=H@psi;w=H@v;dp=-1j*v;dv=-1j*w
 e=np.real(np.sum(psi.reshape(n,4).conj()*v.reshape(n,4),axis=1));ed=np.real(np.sum(dp.reshape(n,4).conj()*v.reshape(n,4)+psi.reshape(n,4).conj()*dv.reshape(n,4),axis=1))
 H2=H@H;J=np.zeros((n,n))
 for a in range(n):
  for b0 in range(n):
   if a!=b0:J[a,b0]=np.imag(np.vdot(psi[4*a:4*a+4],H2[4*a:4*a+4,4*b0:4*b0+4]@psi[4*b0:4*b0+4]))
 # dispersion group velocities: {H(k),dH(k)/dk_i}/2 = c² sin k_i cos k_i I
 errors=[]
 for k in rng.uniform(-np.pi,np.pi,(30,3)):
  hk=.7*beta+c*sum(np.sin(k[i])*alpha[i] for i in range(3))
  for i in range(3):
   vk=c*np.cos(k[i])*alpha[i];errors.append(np.max(abs((hk@vk+vk@hk)/2-c*c*np.sin(k[i])*np.cos(k[i])*np.eye(4))))
 assert np.max(abs(ed-J.sum(axis=1)))<1e-10
 ferm.append(dict(L=L,energy_continuity_residual=float(np.max(abs(ed-J.sum(axis=1)))),antisymmetry=float(np.max(abs(J+J.T))),velocity_identity=float(max(errors)),total_energy_derivative=float(ed.sum())))
print('RESULT '+json.dumps(dict(Maxwell=rows,Dirac=ferm,scope='Free noncompact lattice Maxwell energy continuity and global Poynting derivative; free naive Dirac single-particle local energy currents. No local symmetric stress Ward or chiral anomaly/fermion doubling repair, no dynamical universal coupling.')),flush=True)
