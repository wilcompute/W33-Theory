import numpy as np,sympy as s,json,itertools as it,math
an=np.array([[1,0,0],[0,1,0],[0,0,1],[1,-1,0],[1,0,-1],[0,1,-1]],float)
g0=np.eye(3)-np.ones((3,3))/4
edges=np.array([e for e in it.product(range(2),repeat=3) if any(e)])
assert np.max(abs(an.T@an/4-g0))<1e-15
# Exact nonlinear two-cycle degeneracy and finite-lattice Jacobian at homogeneous R.
R0,d,c,h=s.symbols('R0 d c h',real=True, nonzero=True)
q_alt=s.expand(((R0+d)**2+(R0-d)**2-2*c*(R0*d*0+(R0+d)*(R0-d)))/h**2)
Reff2=R0**2+d*d*(1+c)/(1-c)
assert s.simplify(q_alt-2*(1-c)*Reff2/h**2)==0
assert s.simplify(s.diff(q_alt,d)+s.diff(q_alt,R0)*(-d*(1+c)/(R0*(1-c))))==0
def exact_cycle(N):
 T=s.zeros(N)
 for i in range(N):T[i,(i+1)%N]=1
 Q=2*s.eye(N)+T+T.T
 if N%2==0:
  assert Q.rank()==N-1
  v=s.Matrix([(-1)**i for i in range(N)])
  assert Q*v==s.zeros(N,1)
  return dict(N=N,rank=Q.rank(),nullity=1)
 coeff=[s.Rational((-1)**j*(N-2*j),4) for j in range(N)]
 inverse=s.Matrix(N,N,lambda i,j:coeff[(j-i)%N])
 assert Q*inverse==s.eye(N)
 assert all(v!=0 for v in coeff)
 h=2*np.pi/N;Rf=h/(4*np.sin(h/2));alpha=Rf*(1-np.cos(h))/h**2
 nrm=1/(alpha*(2-2*np.cos(np.pi/N)))
 return dict(N=N,rank=Q.rank(),nullity=0,dense_inverse_entries=N*N,alpha=float(alpha),
   inverse_norm=float(nrm),inverse_norm_over_N_squared=float(nrm/N**2),
   positive_unit_metric_kinetic_pullback_max=float(nrm**2),kinetic_max_over_N_fourth=float(nrm**2/N**4))
def tr(F,e):return np.roll(F,tuple(-int(i) for i in e),axis=(0,1,2))
def chord_test(N):
 h=2*np.pi/N; x=np.moveaxis(np.indices([N]*3)*h,0,-1)
 theta=np.einsum('...i,ji->...j',x,an)
 R=h/(4*np.sin(h/2));rh=np.ones(x.shape[:-1]+(6,))*R
 r_alt=rh.copy();delta=.15*R*np.tan(h/2);base=R*np.sqrt(1-.15**2)
 r_alt[...,0]=base+delta*(-1.)**np.indices([N]*3)[0]
 assert r_alt.min()>0
 def emb(r):return np.stack([r*np.cos(theta),r*np.sin(theta)],axis=-1).reshape(x.shape[:-1]+(12,))
 X,Y=emb(rh),emb(r_alt)
 lengths=lambda X,e:np.sum((tr(X,e)-X)**2,axis=-1)/h**2
 qerr=max(float(np.max(abs(lengths(X,e)-lengths(Y,e)))) for e in edges)
 expected=max(float(np.max(abs(lengths(Y,e)-e@g0@e))) for e in edges)
 next_err=float(np.max(abs(lengths(X,(2,0,0))-lengths(Y,(2,0,0)))))
 assert qerr<1e-12 and expected<1e-12 and next_err>1e-3
 return dict(N=N,native_radius=float(R),alternating_amplitude=float(delta),all_chord_residual=qerr,native_metric_residual=expected,nonneighbor_squared_chord_difference=next_err)
# Independent metric Ricci tensor for g depending only x^1.
def Ricci(g,gp,gpp):
 inv=np.linalg.inv(g);invp=-inv@gp@inv
 Gamma=np.zeros((3,3,3));Gp=np.zeros_like(Gamma)
 for a,b,c in it.product(range(3),repeat=3):
  for d in range(3):
   S=(gp[d,c] if b==0 else 0)+(gp[d,b] if c==0 else 0)-(gp[b,c] if d==0 else 0)
   Sp=(gpp[d,c] if b==0 else 0)+(gpp[d,b] if c==0 else 0)-(gpp[b,c] if d==0 else 0)
   Gamma[a,b,c]+=inv[a,d]*S/2
   Gp[a,b,c]+=(invp[a,d]*S+inv[a,d]*Sp)/2
 Ric=np.zeros((3,3))
 for b,c in it.product(range(3),repeat=2):
  Ric[b,c]=Gp[0,b,c]-(sum(Gp[a,b,a] for a in range(3)) if c==0 else 0)
  Ric[b,c]+=sum(Gamma[a,b,c]*Gamma[d,a,d]-Gamma[a,b,d]*Gamma[d,a,c] for a,d in it.product(range(3),repeat=2))
 return float(np.sum(inv*Ric))
def curvature(eps,k,x,actual):
 R=.5+eps*np.cos(k*x);Rp=-eps*k*np.sin(k*x);Rpp=-eps*k*k*np.cos(k*x);Rppp=eps*k**3*np.sin(k*x)
 delta=R*R-.25;dp=2*R*Rp;dpp=2*(Rp*Rp+R*Rpp)
 u=1+1.5*delta;f=np.sqrt(u);fp=.75*dp/f;fpp=.75*dpp/f-.75*dp*fp/f**2
 A=.5+delta/(4*u);Ap=dp/(4*u*u)
 g=g0.copy();gp=np.zeros((3,3));gpp=np.zeros((3,3));g[1,1]+=delta;gp[1,1]=dp;gpp[1,1]=dpp
 if actual:
  A+=Rp*Rp;Ap+=2*Rp*Rpp
  g[0,0]+=Rp*Rp;gp[0,0]=2*Rp*Rpp;gpp[0,0]=2*(Rpp*Rpp+Rp*Rppp)
 warped=-2*fpp/(f*A)+fp*Ap/(f*A*A)
 independent=Ricci(g,gp,gpp)
 assert abs(warped-independent)<1e-10
 return warped

# Exact cubic leading coefficient for curvature difference at x=pi/4, unit wavenumber.
eps=s.symbols('eps',real=True);r=s.Rational(1,2)+eps/s.sqrt(2);r1=-eps/s.sqrt(2);r2=-eps/s.sqrt(2)
delta=r*r-s.Rational(1,4);dp=2*r*r1;dpp=2*(r1*r1+r*r2)
u=1+s.Rational(3,2)*delta
fr=s.Rational(3,4)*dp/u;frr=s.Rational(3,4)*dpp/u-s.Rational(9,16)*dp**2/u**2
A=s.Rational(1,2)+delta/(4*u);Ap=dp/(4*u*u);B=A+r1*r1;Bp=Ap+2*r1*r2
diff=-2*frr*(1/B-1/A)+fr*(Bp/B**2-Ap/A**2)
A0=s.Rational(1,2);r1c=-1/s.sqrt(2);r2c=-1/s.sqrt(2)
fr1=s.Rational(3,4)*r1c;frr1=s.Rational(3,4)*r2c
cubic=-2*frr1*(-r1c**2/A0**2)+fr1*(2*r1c*r2c/A0**2)
assert s.simplify(cubic+3*s.sqrt(2))==0

curv=[]
for eps in [.1,.05,.025,.0125]:
 x=np.pi/4;k=1
 a=curvature(eps,k,x,True);b=curvature(eps,k,x,False)
 curv.append(dict(epsilon=eps,actual_curvature=a,pointwise_curvature=b,difference=a-b,difference_over_epsilon_cubed=(a-b)/eps**3))
# Verify canonical density and scalar matter stress pullback using an independently discretized functional.
N=129;xx=np.arange(N)*2*np.pi/N
kk=np.fft.fftfreq(N,d=1/N)
def dx(F):
 dims=(N,)+(1,)*(F.ndim-1)
 return np.fft.ifft(1j*kk.reshape(dims)*np.fft.fft(F,axis=0),axis=0).real
R=.5+.03*np.stack([np.cos(xx+j*.4)+.3*np.sin(2*xx+j) for j in range(6)],axis=1)
dR=np.stack([np.sin(xx+j*.7)+.2*np.cos(3*xx+j*.3) for j in range(6)],axis=1)
rp=dx(R);vp=dx(dR)
def metric(R):
 rp=dx(R);G=np.einsum('nj,ja,jb->nab',R*R,an,an)
 G[:,0,0]+=np.sum(rp*rp,axis=1)
 return G
def dmetric(R,dR):
 G=np.einsum('nj,ja,jb->nab',2*R*dR,an,an)
 G[:,0,0]+=2*np.sum(dx(R)*dx(dR),axis=1)
 return G
def pullback(S,R):
 local=2*R*np.einsum('ja,nab,jb->nj',an,S,an)
 derivative=-2*dx(S[:,0,0,None]*dx(R))
 return local,derivative
rng=np.random.default_rng(20261231);P=rng.standard_normal((N,3,3));P=(P+P.transpose(0,2,1))/2
p0,pd=pullback(P,R)
lhs=np.sum(P*dmetric(R,dR))/N;rhs=np.sum((p0+pd)*dR)/N
assert abs(lhs-rhs)<1e-12
phi= np.sin(xx)+.2*np.cos(2*xx);grad=np.zeros((N,3));grad[:,0]=dx(phi)
def energy(R,stress=False):
 G=metric(R);inv=np.linalg.inv(G);vol=np.sqrt(np.linalg.det(G))
 v=np.einsum('nab,nb->na',inv,grad)
 s0=np.einsum('na,na->n',grad,v)
 val=np.mean(.5*vol*s0)
 if not stress:return val
 S=vol[:,None,None]*(.25*s0[:,None,None]*inv-.5*np.einsum('na,nb->nab',v,v))
 return val,S
E,S=energy(R,True);sl,sd=pullback(S,R)
expected=np.sum((sl+sd)*dR)/N;localonly=np.sum(sl*dR)/N
fd=(energy(R+1e-5*dR)-energy(R-1e-5*dR))/(2e-5)
assert abs(fd-expected)<1e-8 and abs(fd-localonly)>1e-4
# Exact finite auxiliary constraint bracket ranks and strain action in pointwise radius chart.
for n in [5,8,9,16]:
 T=s.zeros(n)
 for i in range(n):T[i,(i+1)%n]=1
 Jn=2*s.eye(n)+T+T.T
 C=s.zeros(2*n);C[:n,n:]=-Jn;C[n:,:n]=Jn.T
 assert C.rank()==2*(n-(n%2==0))
aexact=s.Matrix([[1,0,0],[0,1,0],[0,0,1],[1,-1,0],[1,0,-1],[0,1,-1]])
gre=s.eye(3)-s.ones(3)/4
pairs=[(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]
B=s.Matrix([[aexact[j,u]*aexact[j,v] for j in range(6)] for u,v in pairs])
# xi gradient matrix L_i^j = partial_i xi^j; choose pure shear.
Xi=s.zeros(3);Xi[0,1]=1
strain=Xi*gre+gre*Xi.T
dr=B.inv()*s.Matrix([strain[u,v] for u,v in pairs]) # 2R=1 at flat
assert dr!=s.zeros(6,1)
assert B*dr==s.Matrix([strain[u,v] for u,v in pairs])
out=dict(auxiliary_constraint_matrix_rank_even="2(N-1)",auxiliary_constraint_matrix_rank_odd="2N", homogeneous_radius_shift_strain=list(map(str,dr)),exact_nonlinear_alternating_chord_identity=True,exact_null_tangent_along_equal_chord_family=True,
 cycle_jacobian=[exact_cycle(n) for n in [5,7,8,15,16,31,63]],alternating_native_chord_tests=[chord_test(n) for n in [4,8,16]],
 continuum_curvature=curv,exact_curvature_difference_cubic_coefficient='-3 sqrt(2)',canonical_density_pullback_lhs=float(lhs),canonical_density_pullback_rhs=float(rhs),
 scalar_stress_functional_derivative=float(expected),scalar_stress_finite_difference=float(fd),scalar_stress_local_only=float(localonly),
 scalar_stress_gradient_omission_error=float(abs(fd-localonly)),all_assertions_passed=True)
print(json.dumps(out,indent=2))
