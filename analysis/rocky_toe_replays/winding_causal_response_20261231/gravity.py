"""Recursive coherent phase ladder, orthogonal ternary carry cover and finite-branch HDA response."""
import math,itertools as it,json
import sympy as s,numpy as np
rng=np.random.default_rng(13160)
# Exact finite-level Berry pullback weights, infinite geometric expectation.
rho=s.Rational(1,2);C=1-rho/3
weights_checks=[]
for K in range(13):
 W=[C*rho**k/(1-(rho/3)**(K+1)) for k in range(K+1)]
 assert sum(W[k]/3**k for k in range(K+1))==1
 assert W[0]<=1 and sum(W)<=s.Rational(5,3)
 weights_checks.append(dict(K=K,weighted_action_identity=str(sum(W[k]/3**k for k in range(K+1))),total_action_weight=float(sum(W))))
# Global Hilbert overlap of finite-excitation ladder; alias phases exactly 0 below m.
# choose first action level I=.125, total .75; only one phase changes.
aliases=[]
for m in [0,1,2,4,8,12,16,20,24]:
 prod=1+0j
 for k in range(m+1,m+60):
  w=float(C*rho**k);phase=2*np.pi/3.**(k-m);prod*=1+.125*w*np.expm1(1j*phase)
 bound=2*.125*float(C*rho**(m+1)/(1-rho))
 assert abs(1-prod)<=bound+1e-14
 aliases.append(dict(m=m,p=2*np.pi*3.**m,overlap_real=prod.real,overlap_imag=prod.imag,state_norm_distance=float(np.sqrt(max(0,2-2*prod.real))),triangle_overlap_bound=bound))
# Finite ladder HDA compact surrogate on fixed CP6 metric; uniform Hess perturbation estimate.
def metric_tensor(p):return np.array([[p[0],p[3],p[4]],[p[3],p[1],p[5]],[p[4],p[5],p[2]]])
def pi_tensor(p):return metric_tensor(np.r_[p[:3],p[3:]/2])
A=np.array([[1,0,0],[0,1,0],[0,0,1],[1,-1,0],[1,0,-1],[0,1,-1]])
B=np.array([[aa[0,0],aa[1,1],aa[2,2],aa[0,1],aa[0,2],aa[1,2]] for aa in [np.outer(v,v) for v in A]]).T
G=(4*np.eye(3)-np.ones((3,3)))/8;V=math.sqrt(np.linalg.det(G));Gi=np.linalg.inv(G)
Pinv=np.linalg.inv(B.T)
def K(p):
 P=pi_tensor(Pinv@p);return (np.trace(G@P@G@P)-np.trace(G@P)**2/2)/V
basis=np.eye(6);H=np.array([[K(a+b)-K(a)-K(b) for b in basis] for a in basis])
hnorm=np.linalg.norm(H,2)
def Ufromgrad(grad):
 T=metric_tensor(B@grad);return V*(Gi@T@Gi-Gi*np.trace(Gi@T))
def compact_hess(p,L):
 yy=L*np.sin(p/L);c=np.cos(p/L)
 return c[:,None]*H*c[None,:]-np.diag(np.sin(p/L)*(H@yy)/L)
HDA=[]
# use common inputs to verify O(L^-2) convergence; gradient witness exact.
params=[rng.uniform(-3,3,size=6) for _ in range(100)]
params=[x/max(1,np.linalg.norm(x)/3.) for x in params]
for Kd in range(9):
 L=3.**Kd
 errors=[]
 for p in params:
  M=compact_hess(p,L);err=np.linalg.norm(M-H,2);bound=2*hnorm*np.linalg.norm(p)**2/L**2
  assert err<=bound+1e-12
  errors.append(err)
 p=np.zeros(6);p[0]=np.pi/4
 matrix=Ufromgrad(compact_hess(p,L)[:,0]-H[:,0]);a=matrix[0]
 expected=(np.cos(p[0]/L)-1)*np.array([2,1,1])
 assert np.max(abs(a-expected))<1e-13
 HDA.append(dict(depth=Kd,scale=L,max_sample_Hessian_error=float(max(errors)),explicit_HDA_divergence_residual=a.tolist()))
# Balanced ternary: n in [-(3^D−1)/2,(3^D−1)/2].
def decode(digits):return sum(d*3**j for j,d in enumerate(digits))
def encode(n,D):
 out=[]
 for _ in range(D):
  rem=(n+1)%3-1;out.append(rem);n=(n-rem)//3
 assert n==0
 return tuple(out)
def plus_digits(digits,step):
 assert step in [-1,1]
 d=list(digits);carry=step
 for j in range(len(d)):
  if not carry:break
  x=d[j]+carry
  if x>1:d[j]=-1;carry=1
  elif x<-1:d[j]=1;carry=-1
  else:d[j]=x;carry=0
 return tuple(d),carry
carries=[]
for D in range(1,9):
 maxn=(3**D-1)//2;states=range(-maxn,maxn+1);overflow=0;seen=0
 for n in states:
  digits=encode(n,D);assert decode(digits)==n
  for step in [-1,1]:
   out,c=plus_digits(digits,step)
   assert decode(out)+c*3**D==n+step
   back,_=plus_digits(out,-step);assert back==digits
   seen+=1;overflow+=bool(c)
 assert overflow==2
 carries.append(dict(digits=D,states=3**D,elementary_addition_controls=seen,overflow_transitions=overflow))
# angle/winding split: low m balanced digits, Q=q+3^m n; exact carry across angle seam.
angle_split_checks=0;seam_carries=0
for D in [3,5,7]:
 M=(3**D-1)//2
 for n in range(-M,M+1):
  digits=encode(n,D)
  for low in range(1,D):
   d=3**low;q=decode(digits[:low]);w=decode(digits[low:])
   assert n==q+d*w
   for step in [-1,1]:
    out,c=plus_digits(digits,step)
    q2=decode(out[:low]);w2=decode(out[low:])+c*3**(D-low)
    c_low=(q+step-q2)//d; assert c_low in [-1,0,1] and w2==w+c_low
    angle_split_checks+=1;seam_carries+=bool(c_low)
# Finite cyclic quantum translation Weyl residual only boundary.
weyl=[]
for D in [3,4,5,6]:
 nmax=(3**D-1)//2;delta=2*np.pi/27.;P=delta*np.arange(-nmax,nmax+1)
 for step in [-5,-1,1,4]:
  ind=(np.arange(len(P))+step)%len(P);bad=np.arange(len(P))+step!=ind
  eta=.731
  diff=np.exp(1j*eta*P[ind])-np.exp(1j*eta*delta*step)*np.exp(1j*eta*P)
  assert np.max(abs(diff[~bad]))<1e-13
  psi=rng.normal(size=len(P))+1j*rng.normal(size=len(P));psi/=np.linalg.norm(psi)
  err=np.linalg.norm(diff*psi);bd=2*np.linalg.norm(psi[bad])
  assert err<=bd+1e-13
  weyl.append(dict(D=D,step=step,support_seam_states=int(np.sum(bad)),nonseam_residual=float(np.max(abs(diff[~bad]))),state_residual=float(err),boundary_bound=float(bd)))
# Rectangular safe window exactly follows arbitrary signed finite shifts and superposed input support.
safe_checks=0
for D in [4,5,6]:
 nmax=(3**D-1)//2;initial=np.arange(-nmax//4,nmax//4+1)
 seq=rng.choice([-1,1],size=nmax//3)
 positions=initial.copy()
 for step in seq:
  positions=np.array([decode(plus_digits(encode(int(n),D),int(step))[0]) for n in positions])
  assert max(abs(positions))<=nmax
  safe_checks+=len(initial)
 assert np.array_equal(positions,initial+sum(seq))
# Bounded action operator no global CCR: verify lower bound for random finite unitaries.
action=[]
for d in [3,7,13,25]:
 Iop=np.diag(np.linspace(0,1,d));t=.13
 for _ in range(5):
  M=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));U,_=np.linalg.qr(M)
  residual=np.linalg.norm(U@Iop@U.conj().T-Iop-t*np.eye(d),2)
  assert residual>=abs(t)-1e-12
  action.append(float(residual))
# Smooth coherent winding tape via cardinal centered cubic B-spline.
t=s.Symbol('t',real=True);n=s.Symbol('n',integer=True)
W=[(1-t)**3/6,(4-6*t*t+3*t**3)/6,(1+3*t+3*t*t-3*t**3)/6,t**3/6]
lab=[n-1,n,n+1,n+2]
assert s.expand(sum(W)-1)==0
assert s.expand(sum(w*l for w,l in zip(W,lab))-(n+t))==0
assert s.expand(sum(w*l*l for w,l in zip(W,lab))-(n+t)**2-s.Rational(1,3))==0
# shifted seam: shared labels move left by one, outgoing/incoming vanish with zero first derivative.
assert W[0].subs(t,1)==W[-1].subs(t,0)==0
assert s.diff(W[0],t).subs(t,1)==s.diff(W[-1],t).subs(t,0)==0
for j in [1,2,3]:
 assert W[j].subs(t,1)==W[j-1].subs(t,0)
 assert s.diff(W[j],t).subs(t,1)==s.diff(W[j-1],t).subs(t,0)
def spline(x):
 n=math.floor(x);t=x-n
 ws=np.array([(1-t)**3,4-6*t*t+3*t**3,1+3*t+3*t*t-3*t**3,t**3])/6
 assert np.min(ws)>=0
 return np.arange(n-1,n+3),ws
spline_results=[]
for _ in range(100):
 p=rng.uniform(-50,50,6);means=[];vars=[]
 for x in p/(2*np.pi):
  nn,ws=spline(x);means.append(nn@ws);vars.append(nn*nn@ws-(nn@ws)**2)
 means=np.array(means);vars=np.array(vars)
 N2=np.outer(means,means)+np.diag(vars-1/3)
 exp=2*np.pi**2*np.sum(H*N2)
 assert np.max(abs(means-p/(2*np.pi)))<1e-13 and np.max(abs(vars-1/3))<1e-12
 assert abs(exp-K(p))<2e-11
 spline_results.append(abs(exp-K(p)))
print(json.dumps(dict(finite_Berry_pullback=weights_checks,infinite_total_action_weight='5/3',alias_sequence=aliases,recursive_HDA_response=HDA,carry_controls=carries,angle_winding_split_checks=angle_split_checks,seam_carries=seam_carries,weyl_safe_support=weyl,safe_window_state_checks=safe_checks,bounded_action_weyl_obstruction_trials=len(action),bounded_action_weyl_min_residual=min(action),spline_exact_identities=3,spline_seam_controls=8,spline_kinetic_expectation_controls=len(spline_results),spline_kinetic_expectation_max_residual=max(spline_results)),indent=2))
