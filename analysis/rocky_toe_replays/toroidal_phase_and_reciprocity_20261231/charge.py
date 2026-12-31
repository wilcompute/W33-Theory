import numpy as np,json,itertools
from scipy.linalg import eigh,expm
from scipy.integrate import solve_ivp
n=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/np.sqrt(3)
pairs=list(itertools.combinations(range(4),2))
# Orthonormal tangent coordinates at four vertices.
T=np.zeros((12,8))
for i,v in enumerate(n):
 a=np.cross(v,[1,0,0]);a/=np.linalg.norm(a);b=np.cross(v,a);T[3*i:3*i+3,2*i:2*i+2]=np.column_stack([a,b])
J=np.array([(3/4)*(T[3*i:3*i+3].T@n[j]+T[3*j:3*j+3].T@n[i]) for i,j in pairs])
A=np.array([[int(len(set(x)&set(y))==1) for y in pairs] for x in pairs])
assert np.max(abs(4*J@J.T-(4*np.eye(6)-A)))<1e-12
u,s,v=np.linalg.svd(J,full_matrices=True); idx=np.argsort(s[:5]); B=T@v.T[:,idx]; kval=4*s[idx]**2
charge=np.round(2.5*kval-12).astype(int)
assert list(charge)==[-2,-2,-2,3,3]
def dirs(x):
 v=(B@x).reshape(4,3);r=np.linalg.norm(v,axis=1);return np.cos(r)[:,None]*n+np.sinc(r/np.pi)[:,None]*v
def orbital(x):
 d=dirs(x);return np.concatenate([np.ones((4,1))/2,np.sqrt(3)*d/2],axis=1)
def V(x,t,delta=1):
 L=orbital(x);G=L@L.T;return -.5*np.sum(np.sqrt(delta*delta+4*t*t*np.linalg.eigvalsh(G)))
def grad(x,t):
 e=1e-5;return np.array([(V(x+e*d,t)-V(x-e*d,t))/(2*e) for d in np.eye(5)])
def cubic(x,t,delta=1):
 v=(B@x).reshape(4,3);r=np.sum(v*v,axis=1)
 G1=.75*(n@v.T+v@n.T);G2=.75*(v@v.T-.5*(r[:,None]+r[None,:])*(n@n.T))
 d=delta*delta+4*t*t
 return 2*t**4/d**1.5*np.trace(G1@G2)-2*t**6/d**2.5*np.trace(G1@G1@G1)
def occupied(x,t):
 L=orbital(x);G=L@L.T
 # H = [Delta I, 2t L; 2t L^T,-Delta I]; negative graph over bottom.
 e,W=eigh(np.eye(4)+4*t*t*L.T@L)
 K=-2*t*L@W@np.diag(1/(1+np.sqrt(e)))@W.T
 e,W=eigh(np.eye(4)+K.T@K)
 F=np.vstack([K,np.eye(4)])@W@np.diag(e**-.5)@W.T
 H=np.block([[np.eye(4),2*t*L],[2*t*L.T,-np.eye(4)]])
 assert np.linalg.norm(H@F-F@(F.T@H@F))<1e-11
 return F
def berry_rect(n,dim,smax,w1,w2):
 a=np.diag(np.sqrt(np.arange(1,dim)),1);q=(a+a.T)/np.sqrt(2);p=(a-a.T)/(1j*np.sqrt(2))
 def state(s,w):
  H=((p-s*q)@(p-s*q)+w*w*q@q)/2
  val,vec=eigh(H);return vec[:,n]
 pts=[]
 for a,b in [((0,w1),(smax,w1)),((smax,w1),(smax,w2)),((smax,w2),(0,w2)),((0,w2),(0,w1))]:
  pts.extend([np.array(a)*(1-u)+np.array(b)*u for u in np.arange(100)/100])
 states=[state(*v) for v in pts]
 product=np.prod([np.vdot(x,y)/abs(np.vdot(x,y)) for x,y in zip(states,states[1:]+states[:1])])
 # Berry phase minus phase of Bargmann product
 return -np.angle(product),-(n+.5)*smax/2*(1/w1-1/w2)
from scipy import sparse as sp
def spin(J,k):
 z=np.arange(J,-J-1,-1);up=np.diag(np.sqrt((J-z[1:])*(J+z[1:]+1)),1);X=(up+up.T)/2
 W=X@X/(2*J)
 H=np.diag(J-z)+k*W
 E,U=eigh(H)
 return W,H,E,U

def spin_test(J,k1,k2,target):
 W,H,E,U=spin(J,k1);_,H2,E2,U2=spin(J,k2)
 d=np.diag(U.T@W@U)-np.diag(U2.T@W@U2)
 s=-target/(d[1]-d[0]); phases=-s*(d[:5]-d[0])
 # physical oscillator result W=q²/2, coefficient 1/(2sqrt(1+k))
 ds=.5*(1/np.sqrt(1+k1)-1/np.sqrt(1+k2))
 pred=-target/ds
 check=None
 if J<=8:
  ew,ww=eigh(W)
  path=[]
  for a,b in [((0,k1),(s,k1)),((s,k1),(s,k2)),((s,k2),(0,k2)),((0,k2),(0,k1))]:
   for u in np.arange(120)/120:path.append((np.array(a)*(1-u)+np.array(b)*u))
  states=[]
  for z,k in path:
   _,_,_,V=spin(J,k)
   states.append(ww@np.diag(np.exp(1j*z*ew))@ww.T@V[:,:3])
  overlaps=np.array([np.diag(a.conj().T@b) for a,b in zip(states,states[1:]+states[:1])]);berry=-np.angle(np.prod(overlaps/abs(overlaps),axis=0))
  diff=np.angle(np.exp(1j*(berry[1:]-berry[0]-phases[1:3])))
  check=float(np.max(abs(diff)))
 return {'J':J,'kappa_base':k1,'kappa_end':k2,'target_first_excitation_phase':target,'s_calibrated':float(s),'s_harmonic_prediction':float(pred),'relative_Berry_phases':phases.tolist(),'phase_errors':(phases-target*np.arange(5)).tolist(),'gap_min_endpoints':float(min(np.min(np.diff(E[:5])),np.min(np.diff(E2[:5])))),'direct_overlap_error':check}

def cubic_hamiltonian():
 t=.6; w=np.sqrt(t**4/(1+4*t*t)**1.5*kval)
 basis=np.eye(5); coeff={}
 def pol(a,b,c):return (cubic(a+b+c,t)-cubic(a+b,t)-cubic(a+c,t)-cubic(b+c,t)+cubic(a,t)+cubic(b,t)+cubic(c,t))/6
 for i,j,k in itertools.combinations_with_replacement(range(5),3):
  mul=1 if i==k else 3 if i==j or j==k else 6
  coeff[i,j,k]=mul*pol(basis[i],basis[j],basis[k])
 dim=3; ops=[];qs=[]
 for i in range(5):
  a=np.diag(np.sqrt(np.arange(1,dim)),1);op=sp.csr_matrix([[1.]])
  for k in range(5):op=sp.kron(op,sp.csr_matrix(a if i==k else np.eye(dim)),format='csr')
  ops.append(op.toarray());qs.append((op+op.T)/np.sqrt(2*w[i]))
 V3=sum(c*(qs[i]@qs[j]@qs[k]) for (i,j,k),c in coeff.items()).toarray()
 labels=np.array(list(itertools.product(range(dim),repeat=5))); E=labels@w; Q=labels@charge
 return E,Q,V3,ops
def spectral():
 E,Q,V,ops=cubic_hamiltonian(); ix=np.argsort(E); E=E[ix];Q=Q[ix];V=V[np.ix_(ix,ix)];ops=[a[np.ix_(ix,ix)] for a in ops]
 ds=np.diff(E);gap=float(ds[ds>1e-10].min());norm=float(np.linalg.norm(V,2));safe=gap/(2*norm)
 out=[]
 for lam in [safe/10,safe/2,safe*.99,safe*2,.02]:
  H=np.diag(E)+lam*V
  v,U=eigh(H); QQ=(U*Q[None,:])@U.T
  resid=np.linalg.norm(H@QQ-QQ@H,2);period=np.linalg.norm(expm(2j*np.pi*QQ)-np.eye(len(E)),2)
  assert resid<1e-9 and period<1e-9
  errors=[]
  for a,y in zip(ops,charge):
   A=U.T@a@U
   allowed=(Q[:,None]-Q[None,:])==-y
   bad=A*(~allowed); corrected=A*allowed
   err=float(np.linalg.norm(bad)/np.linalg.norm(A))
   assert np.max(abs((Q[:,None]-Q[None,:]+y)*corrected))<1e-12
   errors.append(err)
  out.append({'lambda':lam,'spectral_separation_certified':bool(lam<safe),'commutator':float(resid),'unit_period_error':float(period),'dressed_charge_operator_norm_change':float(np.linalg.norm(QQ-np.diag(Q),2)),'bare_hopping_forbidden_fraction_Frobenius':errors})
 # exact integer Diophantine small denominator, all occupation sums up to cutoff M.
 small=[]
 for M in [5,10,20,50,100,200,500]:
  best=min((abs(2*a+np.sqrt(6)*b),a,b) for a in range(-M,M+1) for b in range(-M,M+1) if a or b)
  bound=2/((2+np.sqrt(6))*M) # |4a²-6b²|>=2
  assert best[0]+1e-13>=bound
  small.append({'M':M,'min_dimensionless_spacing':best[0],'witness':list(best[1:]),'rigorous_lower_bound':bound})
 return {'dimension':len(E),'min_harmonic_cluster_gap':gap,'perturbation_norm':norm,'certified_radius':safe,'deformation':out,'small_denominators':small}
def clock_test(M,tau,sign):
 J=4; k1,k2=3,1; smax=sign*.8; W,*_=spin(J,k1);ew,ww=eigh(W); d=len(ew)
 pts=[]
 for a,b in [((0,k1),(smax,k1)),((smax,k1),(smax,k2)),((smax,k2),(0,k2)),((0,k2),(0,k1))]:
  pts.extend([np.array(a)*(1-u)+np.array(b)*u for u in np.arange(M//4)/(M//4)])
 H=np.zeros((M*d,M*d),complex); F=np.zeros((M*d,M),complex); gap=1e9
 for i,(z,k) in enumerate(pts):
  _,h,e,v=spin(J,k);u=(ww*np.exp(1j*z*ew)[None,:])@ww.T
  h=u@h@u.conj().T-e[0]*np.eye(d)
  H[i*d:(i+1)*d,i*d:(i+1)*d]=h;F[i*d:(i+1)*d,i]=u@v[:,0]
  gap=min(gap,e[1]-e[0])
  j=(i+1)%M;H[i*d:(i+1)*d,j*d:(j+1)*d]=-tau*np.eye(d);H[j*d:(j+1)*d,i*d:(i+1)*d]=-tau*np.eye(d)
 P=F.conj().T@H@F
 overlap=np.array([P[i,(i+1)%M]/(-tau) for i in range(M)])
 flux=-np.angle(np.prod(overlap/abs(overlap)))
 e1=eigh(P,eigvals_only=True);e2=eigh(H,eigvals_only=True)[:M]
 # A local clock flux is observable in the orientation-odd derivative, not the real clock spectrum under conjugation.
 return {'clock_sites':M,'hopping':tau,'orientation':sign,'projected_Berry_flux':float(flux),'min_overlap':float(abs(overlap).min()),'minimum_local_spin_gap':float(gap),'full_survival_band_max_error':float(max(abs(e1-e2))),'perturbative_enclosure':float((2*tau)**2/(gap-4*tau))}

def main():
 data=[spin_test(J,k1,k2,tar) for J in [4,8,16,32,64,128] for k1,k2,tar in [(3,1,-.2),(5,2,.3)]]
 # Schwinger spin from microscopic spin-1/2 all-to-all pair twist:
 # W=Jx²/(2J)=1/4 I + (1/(4J)) sum_{a<b} XaXb
 from functools import reduce
 X=np.array([[0,1],[1,0.]]);I=np.eye(2)
 m=6;J=m/2
 op=[reduce(np.kron,[X if i==j else I for i in range(m)]) for j in range(m)]
 W=sum(op)@sum(op)/(8*J)
 W2=np.eye(2**m)/4+sum(op[i]@op[j] for i in range(m) for j in range(i+1,m))/(4*J)
 # symmetric Dicke compression
 S=np.zeros((2**m,m+1))
 for v in range(2**m):S[v,v.bit_count()]=1/np.sqrt(__import__('math').comb(m,v.bit_count()))
 Wj,*_=spin(J,0)
 assert np.max(abs(W-W2))<1e-12 and np.max(abs(S.T@W@S-Wj))<1e-12
 print(json.dumps({'finite_spin_Berry':data,'autonomous_clock':[clock_test(M,tau,sign) for M in [16,32] for tau in [.01,.04] for sign in [-1,1]],'microscopic_pair_twist_residual':float(np.max(abs(S.T@W@S-Wj))),'spectral_charge':spectral()},indent=2))
if __name__=='__main__':main()
