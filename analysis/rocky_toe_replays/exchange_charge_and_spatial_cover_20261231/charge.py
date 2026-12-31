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
def main():
 rng=np.random.default_rng(4);x0=rng.normal(size=5);x0/=np.linalg.norm(x0)
 # pick direction with largest cubic coefficient
 xs=rng.normal(size=(150,5));xs/=np.linalg.norm(xs,axis=1)[:,None]
 t=.6;k0=t**4/(1+4*t*t)**1.5;w=np.sqrt(k0*kval)
 x=max(xs,key=lambda z:abs(cubic(z,t)))
 cu=cubic(x,t);rows=[]
 for eps in [.1,.05,.025,.0125]:
  v=eps*x;meas=(V(v,t)-V(-v,t))/(2*eps**3)
  p=eps*rng.normal(size=5);g=grad(v,t);br=-np.sum((charge/w)*p*(g-w*w*v))
  rows.append({'epsilon':eps,'cubic_finite_difference':float(meas),'cubic_exact':float(cu),'charge_drift':float(br)})
 assert abs(rows[-1]['cubic_finite_difference']-cu)<1e-4
 # Actual supplied constant-mass tangent coordinate Hamiltonian; harmonic action Q need not conserve.
 def rhs(tt,y):
  return np.r_[y[5:],-grad(y[:5],t)]
 traj=solve_ivp(rhs,(0,30),np.r_[.15*x,.08*rng.normal(size=5)],rtol=1e-9,atol=1e-10,dense_output=True)
 arr=traj.sol(np.linspace(0,30,300));xx,pp=arr[:5],arr[5:]
 en=np.array([V(xx[:,i],t)+.5*sum(pp[:,i]**2) for i in range(xx.shape[1])])
 Q=np.sum(charge[:,None]*(pp**2+w[:,None]**2*xx**2)/(2*w[:,None]),axis=0)
 # First-order dressed quantum charge, finite occupation cutoff. Use direct cubic
 # polynomial polarization, all 35 monomials in 5 variables.
 import scipy.sparse as sp
 basis=np.eye(5); coeff={}
 def pol(a,b,c):
  return (cubic(a+b+c,t)-cubic(a+b,t)-cubic(a+c,t)-cubic(b+c,t)+cubic(a,t)+cubic(b,t)+cubic(c,t))/6
 for i,j,k in itertools.combinations_with_replacement(range(5),3):
  mul=1 if i==k else 3 if i==j or j==k else 6
  coeff[i,j,k]=mul*pol(basis[i],basis[j],basis[k])
 assert abs(sum(v*x[i]*x[j]*x[k] for (i,j,k),v in coeff.items())-cu)<1e-12
 dim=3; qs=[]
 for i in range(5):
  a=np.diag(np.sqrt(np.arange(1,dim)),1); q=(a+a.T)/np.sqrt(2*w[i]);op=sp.csr_matrix([[1.]])
  for k in range(5):op=sp.kron(op,sp.csr_matrix(q if i==k else np.eye(dim)),format='csr')
  qs.append(op)
 V3=sum(c*(qs[i]@qs[j]@qs[k]) for (i,j,k),c in coeff.items()).toarray()
 labels=np.array(list(itertools.product(range(dim),repeat=5)))
 E=labels@w;Qv=labels@charge;dE=E[:,None]-E[None,:];dQ=Qv[:,None]-Qv[None,:]
 bad=abs(dE)<1e-10
 assert np.max(abs(dQ[bad]))==0
 # [V,Q0] = -dQ*V; [H0,Q1]=dE*Q1
 Q1=np.divide(dQ*V3,dE,out=np.zeros_like(V3),where=~bad)
 residual=np.max(abs(dE*Q1-dQ*V3));assert residual<1e-10
 quantum={'dimension':len(E),'resonant_pairs':int(bad.sum()),'charge_changing_cubic_elements':int(np.sum(abs(dQ*V3)>1e-10)),'bare_commutator_norm':float(np.linalg.norm(dQ*V3,2)),'dressed_first_order_residual':float(residual),'dressing_norm':float(np.linalg.norm(Q1,2))}
 # Berry determinant on actual occupied orbital bundle (globally positive graph).
 bdata=[]
 for rad in [.1,.4,.8]:
  fs=[occupied(rad*(np.cos(z)*xs[0]+np.sin(z)*xs[1]),t) for z in np.arange(100)*2*np.pi/100]
  overlaps=[np.linalg.det(a.T@b) for a,b in zip(fs,fs[1:]+fs[:1])]
  bdata.append({'radius':rad,'min_overlap_det':min(overlaps),'Berry_sign':int(np.prod(np.sign(overlaps)))})
 # geometric phase from extra momentum shear on oscillator: sign/tunable charge via oriented loop.
 controls=[]
 for nn in [0,1,2,3]:
  for sign in [-1,1]:
   a,b=berry_rect(nn,38,sign*.5,.8,1.3)
   assert abs(a-b)<1e-4
   controls.append({'n':nn,'sign':sign,'numerical_phase':a,'exact_phase':b})
 print(json.dumps({'stiffness':kval.tolist(),'charge':charge.tolist(),'frequency':w.tolist(),'cubic_direction':x.tolist(),'nonlinear_charge':rows,'trajectory':{'energy_drift':float(np.ptp(en)),'charge_range':[float(min(Q)),float(max(Q))],'charge_initial':float(Q[0])},'quantum_dressing':quantum,'orbital_Berry':bdata,'controlled_shear_Berry':controls},indent=2))
if __name__=='__main__':main()
