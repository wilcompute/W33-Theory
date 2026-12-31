"""Native comparison symplectic algebra, reference-mode Darboux repair and affine-circuit curvature cone."""
import itertools as it,json,math
import sympy as s,numpy as np
rng=np.random.default_rng(13158)
# rational stereographic Bloch vectors; PB of overlaps in KKS normalization.
def bloch(x,y):
 den=1+x*x+y*y
 return s.Matrix([2*x/den,2*y/den,(1-x*x-y*y)/den])
known=[s.Matrix([1,0,0]),s.Matrix([0,1,0]),s.Matrix([0,0,1])]
def overlap_controls(nvec):
 n=len(nvec);edges=list(it.combinations(range(n),2));d=len(edges)
 tang=[]
 for v in nvec:
  # exact tangent basis
  b=s.Matrix.hstack(*v.T.nullspace());assert b.shape==(3,2)
  tang.append(b)
 D=s.zeros(d,2*n);G=s.zeros(d,3*n);P=s.zeros(3*n)
 for i,v in enumerate(nvec):
  X=s.Matrix([[0,v[2],-v[1]],[-v[2],0,v[0]],[v[1],-v[0],0]])
  P[3*i:3*i+3,3*i:3*i+3]=2*X
 for row,(i,j) in enumerate(edges):
  D[row,2*i:2*i+2]=nvec[j].T*tang[i]/2;D[row,2*j:2*j+2]=nvec[i].T*tang[j]/2
  G[row,3*i:3*i+3]=nvec[j].T/2;G[row,3*j:3*j+3]=nvec[i].T/2
 B=G*P*G.T;V=s.Matrix.hstack(*nvec)
 assert V.rank()==3
 mom=sum(nvec,s.zeros(3,1));expect=2*n-4 if mom!=s.zeros(3,1) else 2*n-6
 assert D.rank()==2*n-3 and B.rank()==expect and B.T==-B
 return dict(n=n,total_spin_nonzero=bool(mom!=s.zeros(3,1)),record_rank=D.rank(),poisson_rank=B.rank())
bc=[]
for n in range(3,10):
 vs=known+[bloch(*map(s.Rational,rng.integers(-3,4,2).tolist())) for _ in range(n-3)]
 bc.append(overlap_controls(vs))
for n in [6,8,10]:
 vs=known+[bloch(*map(s.Rational,rng.integers(-3,4,2).tolist())) for _ in range(n//2-3)]
 bc.append(overlap_controls(vs+[-v for v in vs]))
# direct projector bracket identity with Pauli basis
sigma=[s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-s.I],[s.I,0]]),s.diag(1,-1)]
pr=lambda v:(s.eye(2)+sum((v[i]*sigma[i] for i in range(3)),s.zeros(2)))/2
Pi,Pj,Pk=[pr(v) for v in known]
assert s.simplify(-s.I*s.trace(Pi*(Pj*Pk-Pk*Pj)))==s.Rational(1,2)
# Berry Darboux proof for one independent mode with reference: z=sqrt(I)*e^(i theta), {I,theta}=1.
I=s.Symbol('I',positive=True);t=s.Symbol('theta',real=True)
z=s.sqrt(I)*s.exp(s.I*t);zb=s.conjugate(z)
pb=lambda f,g:s.simplify(s.diff(f,I)*s.diff(g,t)-s.diff(f,t)*s.diff(g,I))
assert pb(z,zb)==-s.I
A=np.array([[1,0,0],[0,1,0],[0,0,1],[1,-1,0],[1,0,-1],[0,1,-1]],int)
E=np.array([e for e in it.product(range(2),repeat=3) if any(e)],int)
cols=[]
for a in A:
 aa=np.outer(a,a);cols.append([aa[0,0],aa[1,1],aa[2,2],aa[0,1],aa[0,2],aa[1,2]])
B=s.Matrix(np.array(cols).T.tolist());assert abs(B.det())==1
Is=s.Matrix(s.symbols('I0:6'));ths=s.Matrix(s.symbols('theta0:6'))
metric=B*Is;pm=B.T.inv()*ths
def bracket(f,g):
 return s.expand(sum(s.diff(f,x)*s.diff(g,p)-s.diff(f,p)*s.diff(g,x) for x,p in zip(Is,ths)))
assert all(bracket(metric[i],pm[j])==int(i==j) for i,j in it.product(range(6),repeat=2))
assert all(bracket(metric[i],metric[j])==bracket(pm[i],pm[j])==0 for i,j in it.product(range(6),repeat=2))
# native shared-edge chord PB at homogeneous phase gradient
h=s.Symbol('h',real=True);r=s.Symbol('r',positive=True)
dx=lambda e:s.Matrix([r*(1-s.exp(s.I*h*int(aa@e))) for aa in A])
a=dx(np.array([1,0,0]));b=dx(np.array([0,1,0]))
br=s.simplify(s.expand_complex((s.conjugate(a).T*b)[0]).as_real_imag()[1]*2)
assert s.trigsimp(br-2*r*r*(2*s.sin(h)-s.sin(2*h)))==0
# actual full chord differential in CP^6: row coefficients action and phase, 13 measurement types.
def chord_J(k,h,omit):
 z=np.exp(1j*(E@k));S=E@A.T;D=S**2;inds=[i for i in range(7) if i!=omit]
 # choose common I=r²=1 in dimensionless scaling; reference mode could rescale physical metrics.
 JI=np.concatenate([(1-np.cos(h))*(1+z[:,None])*D,(1-np.cos(2*h))*(1+z[inds,None]**2)*D[inds]/4])
 JT=np.concatenate([2*np.sin(h)*(z[:,None]-1)*S,2*np.sin(2*h)*(z[inds,None]**2-1)*S[inds]/4])
 return JI,JT
def ranks(k,h,omit):
 U,V=chord_J(k,h,omit);W=np.hstack([U,V]);P=U@V.conj().T-V@U.conj().T
 return tuple(int(np.linalg.matrix_rank(a,tol=1e-9)) for a in [U,V,W,P])
checker=0;gen=0;special=[]
for N in [4,6,8,12]:
 hval=2*np.pi/N
 for omit in range(7):
  for v in E:
   assert ranks(v*np.pi,hval,omit)==(6,3,9,6);checker+=1
  assert ranks(np.zeros(3),hval,omit)==(6,0,6,0)
  for _ in range(20):
   assert ranks(rng.uniform(-np.pi,np.pi,3),hval,omit)==(6,3,9,6);gen+=1
  # all discrete momenta for representative omission; report any nongeneric ranks.
  if omit==0:
   hist={}
   for q in it.product(range(N),repeat=3):
    rk=ranks(np.array(q)*hval,hval,omit);k=str(rk);hist[k]=hist.get(k,0)+1
   special.append(dict(N=N,histogram=hist))
# positive native link exchange: phase Hessian is PSD and scales k², not raw DeWitt.
kin=[]
for N in [4,8,16,32]:
 hv=2*np.pi/N;weights=np.cos(hv*(E@A.T))
 for vv in [np.array([1,0,0]),np.array([1,1,0]),np.array([1,1,1])]:
  k=hv*vv;evals=2*((abs(np.exp(1j*(E@k))-1)**2)[:,None]*weights).sum(axis=0)
  assert np.min(evals)>-1e-12
  kin.append(dict(N=N,direction=vv.tolist(),phase_kinetic_eigenvalues=evals.tolist(),max_per_k2=float(np.max(evals)/(k@k))))
# Check a nonlinear finite-difference directional Hessian on periodic N=4.
N=4;h0=2*np.pi/N;xx=np.stack(np.meshgrid(*([np.arange(N)*h0]*3),indexing='ij'),axis=-1)
base=xx@A.T;pert=rng.normal(size=base.shape);J=np.arange(1,8,dtype=float)/7
def phase_energy(t):
 z=np.exp(1j*(base+t*pert))
 return sum(j*np.sum(abs(np.roll(z,tuple(-v),axis=(0,1,2))-z)**2) for j,v in zip(J,E))
analytical=sum(2*j*np.sum(np.cos(h0*(A@v))*(np.roll(pert,tuple(-v),axis=(0,1,2))-pert)**2) for j,v in zip(J,E))
eps=1e-4;fd=(phase_energy(eps)+phase_energy(-eps)-2*phase_energy(0))/eps**2
assert abs(fd/analytical-1)<1e-6
# affine circuit 3→3 exact from record_mass_20261231/moves.json
X=s.Matrix([[4,1,3,1],[0,2,1,4],[-2,0,4,1],[1,4,3,0],[3,-2,1,2],[-2,1,4,4]])
eta=s.diag(-1,1,1,1);w=s.Matrix([1,1,1,-1,-1,-1])
assert X.T*w==s.zeros(4,1) and sum(w)==0
assert X.row_join(s.ones(6,1)).rank()==5
pairs=list(it.combinations(range(6),2));G=s.zeros(15,24)
for a,(i,j) in enumerate(pairs):
 v=(X[i,:]-X[j,:])*eta
 G[a,4*i:4*i+4]=2*v;G[a,4*j:4*j+4]=-2*v
n=s.Matrix([w[i]*w[j] for i,j in pairs]);assert G.rank()==14 and G.T*n==s.zeros(24,1)
Y=s.Matrix(s.symbols('y0:6'));dq=s.Matrix([(Y[i]-Y[j])**2 for i,j in pairs])
assert s.expand(n.dot(dq)+(w.dot(Y))**2)==0
deltaH=s.Rational(3,178)*n*n.T
quartic=s.expand((dq.T*deltaH*dq)[0]/2-s.Rational(3,356)*(w.dot(Y))**4);assert quartic==0
# general affine-null matrix W: build 8 points for d4, k3; exact Gram normal cone signs/inertia.
X8=X.col_join(s.Matrix([[3,5,1,2],[2,3,-1,3]]));C=X8.row_join(s.ones(8,1))
W=s.Matrix.hstack(*C.T.nullspace());assert W.shape==(8,3)
checks=[]
def incr(Y,sign):
 gram=Y*sign*Y.T;diag=gram.diagonal().T
 DD=diag*s.ones(1,8)+s.ones(8,1)*diag.T-2*gram
 left=W.T*DD*W;right=-2*(Y.T*W).T*sign*(Y.T*W)
 assert left==right
 return left
for rdim in [1,2,3,5]:
 for q in [0,rdim//2,rdim]:
  sign=s.diag(*([1]*(rdim-q)+[-1]*q));Y=s.Matrix(rng.integers(-5,6,(8,rdim)).tolist())
  Cn=incr(Y,sign);vals=np.linalg.eigvalsh(np.array(Cn,dtype=float))
  pos=int(np.sum(vals>1e-7));neg=int(np.sum(vals<-1e-7))
  assert pos<=q and neg<=rdim-q
  checks.append(dict(added_spacelike=rdim-q,added_timelike=q,positive_normal=pos,negative_normal=neg,rank=Cn.rank()))
# realizability with k positive and negative: rational symmetric targets using signed square decomposition
# arbitrary symmetric T=0.5[(T+I)^2-(T-I)^2]/2? (T+I)^2-(T-I)^2=4T.
# let Z+ = (T-I)/2, Z-=(T+I)/2 => -2(Z+^TZ+-Z-^TZ-)=2T; choose T=Ctarget/2.
for _ in range(10):
 Q=s.Matrix(rng.integers(-4,5,(3,3)).tolist());target=Q+Q.T;T=target/2
 Z=(T-s.eye(3)).col_join(T+s.eye(3))/2
 Y=W*(W.T*W).inv()*Z.T
 assert incr(Y,s.diag(1,1,1,-1,-1,-1))==target
print(json.dumps(dict(bloch_rank_cases=bc,bargmann_identity='1/2 for orthonormal Bloch triple',canonical_metric_brackets=108,metric_action_matrix_determinant=int(B.det()),shared_native_chord_poisson='2*r^2*(2*sin(h)-sin(2*h))',checkerboard_fourier_cases=checker,generic_fourier_cases=gen,discrete_fourier_rank_histograms=special,pachner_flat_distance_jacobian_rank=G.rank(),pachner_normal_quartic_coefficient='3/356',affine_normal_cone_cases=checks,mixed_signature_surjectivity_controls=10,phase_kinetic_mesh=kin,phase_hessian_relative_control=float(abs(fd/analytical-1))),indent=2))
