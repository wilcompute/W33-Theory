"""Protected force-compiled affine excitation walk and interacting bound band."""
import itertools as it, math,json
import numpy as np, scipy.sparse as sp
from scipy.linalg import expm,eigh_tridiagonal
pi=math.pi
def mx(x):return float(np.max(np.abs(x)))
def affine(q):
 pts=list(it.product(range(q),repeat=2));ix={p:i for i,p in enumerate(pts)}
 C={}
 for d in range(q):
  u=set(pts)
  while u:
   a=min(u);line=[((a[0]+t)%q,(a[1]+d*t)%q) for t in range(q)];z=[ix[p]for p in line];s=tuple(sorted(z))
   sg=(-1)**sum(x>y for x,y in it.combinations(z,2));C[s]=np.eye(q,dtype=np.int64)[d]*sg;u.difference_update(line)
 return C
def lift(q):
 N=q*q;C=affine(q);s=list(it.combinations(range(N),q));r=list(it.combinations(range(N),q-1))
 ri={x:i for i,x in enumerate(r)};si={x:i for i,x in enumerate(s)}
 P=np.zeros((len(s),q),np.int64)
 for k,v in C.items():P[si[k]]=v
 A=np.arange(q*q).reshape(q,q);h=(A+A.T)+1j*(A-A.T)
 # Construct actual annihilation maps on full parent/daughter spaces.
 ls=[]
 for i in range(N):
  rr=[];cc=[];vv=[]
  for j,x in enumerate(s):
   if i in x:
    k=x.index(i);rr.append(ri[x[:k]+x[k+1:]]);cc.append(j);vv.append((-1)**k)
  ls.append(sp.csr_matrix((vv,(rr,cc)),shape=(len(r),len(s)),dtype=np.int64))
 E=[sp.csr_matrix(L@P) for L in ls]
 D=sp.hstack(E,format='csr')
 assert (D.T@D-sp.eye(N*q,dtype=np.int64)).nnz==0
 H=sum((e@sp.csr_matrix(h)@e.T for e in E),sp.csr_matrix((len(r),len(r)),dtype=complex))
 out=np.zeros_like(P,dtype=complex)
 for L,e in zip(ls,E):
  Z=H@e.toarray();assert mx(Z-e@h)==0
  out+=L.T@Z
 assert mx(out-q*P@h)==0
 # Any determinant pair from different directions shares one point.
 pairs=0
 for (a,u),(b,v) in it.combinations(C.items(),2):
  if np.argmax(abs(u))!=np.argmax(abs(v)):
   assert len(set(a)&set(b))==1;pairs+=1
 return dict(q=q,parent_determinants=len(s),daughter_determinants=len(r),syndrome_dimension=N*q,physical_loss_matrix_entries=sum(x.nnz for x in ls),logical_control_exact_residual=0,ET_daughter_residual=0,different_direction_pairs=pairs,offdiagonal_body_lower=q-1,ET_body_upper=q)
def synthesis(q):
 d=q*q;I=np.eye(q);w=np.exp(2j*pi/q)
 F=w**(np.arange(q)[:,None]*np.arange(q)[None,:])/math.sqrt(q)
 x=np.repeat(np.arange(q),q);y=np.tile(np.arange(q),q)
 # Positive shifted contact residues; sum exponents = constant+(x-y)^2.
 weights=[(-r*r)%q for r in range(q)]
 expn=sum(weights[r]*((x-y-r)%q!=0)for r in range(q))
 assert np.all((expn-sum(weights)-(x-y)**2)%q==0)
 D=np.diag(w**((expn-sum(weights)-x*x-y*y)%q))
 cz=np.linalg.matrix_power(D,pow(-2,-1,q));assert mx(cz-np.diag(w**(x*y)))<1e-12
 S=np.kron(I,F.conj().T)@cz@np.kron(I,F)
 S0=np.zeros((d,d))
 for a,b in it.product(range(q),repeat=2):S0[q*a+(a+b)%q,q*a+b]=1
 assert mx(S-S0)<1e-12
 # Radon projector decomposition from conjugated one-register phases.
 prmax=0.
 def proj(a,b,phi):
  nonlocal prmax
  Z=np.eye(d,dtype=complex)
  count=np.zeros(d,dtype=int)
  for r in range(q):
   # physical SUM B->A (r): permutation
   P=np.zeros((d,d))
   for i,j in it.product(range(q),repeat=2):P[q*((i+r*j)%q)+j,q*i+j]=1
   Z=P.T@np.kron(np.diag(np.exp(-1j*phi/q*(np.arange(q)==(a+r*b)%q))),I)@P@Z
   count+=((x+r*y-a-r*b)%q==0)
  count+=(y==b)
  assert np.all(count-1==q*((x==a)&(y==b)))
  Z=np.exp(1j*phi/q)*np.kron(I,np.diag(np.exp(-1j*phi/q*(np.arange(q)==b))))@Z
  prmax=max(prmax,mx(Z-np.diag(np.exp(-1j*phi*((x==a)&(y==b))))))
  return Z
 for a,b in it.product(range(q),repeat=2):proj(a,b,.731)
 W=I.copy();W[:2,:2]=np.array([[1,1],[1,-1]])/math.sqrt(2)
 hopmax=0.
 for theta in (.17,.37,.91):
  V=np.kron(W,I)@proj(0,1,theta)@proj(1,1,-theta)@np.kron(W.T,I)
  R=S.conj().T@V@S
  K=np.zeros((d,d));K[1,q]=K[q,1]=1
  hopmax=max(hopmax,mx(R-expm(-1j*theta*K)))
 assert max(prmax,hopmax)<1e-12
 # Direct comparator on logical occupations 0,1 yields reciprocal density phase.
 U=np.array([w**(int(a!=b)-a-b)for a,b in it.product(range(2),repeat=2)])
 assert mx(U-np.array([w**(-2*a*b)for a,b in it.product(range(2),repeat=2)]))<1e-12
 return dict(q=q,shifted_contact_weights=weights,CZ_residual=mx(cz-np.diag(w**(x*y))),SUM_residual=mx(S-S0),Radon_projector_checks=q*q,projector_residual=prmax,logical_hopping_residual=hopmax,reciprocal_pair_phase_mod_q=-2%q)
def bloch(t1,t2,k):
 sx=np.array([[0,1],[1,0]],complex)
 sk=np.array([[0,np.exp(-1j*k)],[np.exp(1j*k),0]],complex)
 return (math.cos(t2)*np.eye(2)-1j*math.sin(t2)*sk)@(math.cos(t1)*np.eye(2)-1j*math.sin(t1)*sx)
def dispersion():
 rows=[];rr=0.;velocity_checks=0
 for t1,t2 in ((.37,.44),(.6,.6),(.6,.3)):
  for k in np.linspace(-pi,pi,257):
   u=bloch(t1,t2,k)
   tr=(np.trace(u)/2).real
   rhs=math.cos(t1)*math.cos(t2)-math.sin(t1)*math.sin(t2)*math.cos(k)
   rr=max(rr,abs(tr-rhs),mx(u.conj().T@u-np.eye(2)))
  m=abs(t1-t2);v2=(m/math.sin(m)if m else 1)*math.sin(t1)*math.sin(t2)
  a,b=sorted((t1,t2));sa,sb=math.sin(a),math.sin(b);ca,cb=math.cos(a),math.cos(b)
  for x in np.linspace(-1,1,257):
   lhs=1-(ca*cb-sa*sb*x)**2-sb*sb*(1-x*x)
   rhs=(sa*cb+ca*sb*x)**2
   assert abs(lhs-rhs)<1e-14;velocity_checks+=1
  rows.append(dict(theta1=t1,theta2=t2,gap=m,velocity_squared=v2,zone_edge_gap=pi-(t1+t2),exact_max_group_velocity=sa))
 ref=[];M=.35;theta=.6
 sx=np.array([[0,1],[1,0]],complex);sy=np.array([[0,-1j],[1j,0]],complex);sz=np.diag([1,-1])
 A=M*sx;B=math.sin(theta)**2*sz-math.sin(theta)*math.cos(theta)*sy
 assert mx(A@B+B@A)<1e-14 and mx(B@B-math.sin(theta)**2*np.eye(2))<1e-14
 for n in (8,16,32,64,128):
  eps=1/n;t1=theta+M*eps/2;t2=theta-M*eps/2;errs=[];gerrs=[]
  for p in (0,.25,.5,1.,2.):
   k=pi+p*eps
   tr=np.trace(bloch(t1,t2,k)).real/2
   E=math.acos(np.clip(tr,-1,1))/eps
   target=math.sqrt(M*M+math.sin(theta)**2*p*p)
   errs.append(abs(E-target));gerrs.append(mx(bloch(t1,t2,k)-expm(-1j*eps*(A+p*B)))/eps)
  ref.append(dict(refinement=n,max_energy_error=max(errs),max_generator_comparison=max(gerrs)))
 return dict(Bloch_checks=3*257,residual=rr,velocity_identity_checks=velocity_checks,branches=rows,continuum_mass=M,continuum_speed=math.sin(theta),refinement=ref)
def interacting():
 # Exact effective hard-core two-particle relative bound band in uniform
 # continuous hopping comparator. Use finite relative chain to verify.
 t=1.;V=-3.;bound=[]
 for k in (0,pi/3,pi/2,2*pi/3,pi):
  J=2*t*math.cos(k/2);lam=-J/V
  E=V+J*J/V
  diag=np.zeros(80);diag[0]=V;off=np.full(79,-J)
  vals,vec=eigh_tridiagonal(diag,off);e=vals[0]
  assert abs(e-E)<1e-12
  p=vec[:,0]**2;expected=(1-lam*lam)*lam**(2*np.arange(80))
  assert mx(p-expected)<1e-12
  bound.append(dict(K=k,energy=E,finite_chain_energy=e,prob_residual=mx(p-expected),localization_ratio=lam,gap_to_scattering=(abs(V)-abs(J))**2/abs(V)))
 # Actual 2-excitation Floquet walk with nearest-neighbor contact phases.
 N=24;ss=list(it.combinations(range(N),2));ix={s:i for i,s in enumerate(ss)}
 n=len(ss);adj=np.array([int((b-a)%N in (1,N-1))for a,b in ss])
 dist=np.array([min(b-a,N-(b-a))for a,b in ss])
 def hoplayer(x,start,theta):
  z=x.copy()
  for i in range(start,N,2):
   j=(i+1)%N;u=z.copy()
   for k,s in enumerate(ss):
    contain_i=i in s;contain_j=j in s
    if contain_i==contain_j:continue
    r=ix[tuple(sorted((set(s)-{i if contain_i else j})|{j if contain_i else i}))]
    z[k]=math.cos(theta)*u[k]-1j*math.sin(theta)*u[r]
  return z
 results=[]
 for chi in (0,4*pi/5):
  x=np.zeros(n,complex);x[ix[0,1]]=1
  for k in range(32):
   x=hoplayer(x,0,.41);x=hoplayer(x,1,.41);x*=np.exp(-1j*chi*adj)
  p=abs(x)**2
  assert abs(sum(p)-1)<1e-12
  results.append(dict(contact_phase=chi,adjacent_probability=float(p@adj),mean_separation=float(p@dist),norm_residual=abs(float(sum(p))-1)))
 # Trotter convergence of force-compiled continuous comparator, full finite ring.
 N2=12;ss2=list(it.combinations(range(N2),2));ix2={s:i for i,s in enumerate(ss2)};n2=len(ss2)
 K=[]
 for parity in (0,1):
  H=np.zeros((n2,n2))
  for i in range(parity,N2,2):
   j=(i+1)%N2
   for k,s in enumerate(ss2):
    ii=i in s;jj=j in s
    if ii==jj:continue
    r=ix2[tuple(sorted((set(s)-{i if ii else j})|{j if ii else i}))]
    H[k,r]=-t
  K.append(H)
 B=np.diag([V if (b-a)%N2 in (1,N2-1) else 0 for a,b in ss2])
 target=expm(-1j*(K[0]+K[1]+B))
 trotter=[]
 for steps in (4,8,16,32):
  dt=1/steps
  # second-order symmetric factorization
  U=expm(-1j*dt*K[0]/2)@expm(-1j*dt*K[1]/2)@expm(-1j*dt*B)@expm(-1j*dt*K[1]/2)@expm(-1j*dt*K[0]/2)
  err=float(np.linalg.norm(np.linalg.matrix_power(U,steps)-target,2))
  trotter.append(dict(steps=steps,operator_norm_error=err))
 return dict(bound_band=bound,bound_inertial_mass=-V/(2*t*t),bare_hopping=t,attraction=V,Floquet_two_particle_sites=N,Floquet_steps=32,Floquet=results,Trotter=trotter)
def main():
 print(json.dumps(dict(affine_control=[lift(q)for q in (3,5)],gate_synthesis=[synthesis(q)for q in (3,5)],dispersion=dispersion(),interacting=interacting()),indent=2))
if __name__=='__main__':main()
