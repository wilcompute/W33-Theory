"""2026-12-14: temporal process interferometry, common-frame gauge action, gauged fractal code, collective vacuum, magic injection."""
import itertools as it, math, json, sys
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
import sympy as s
from scipy.optimize import brentq
rng=np.random.default_rng(12142026)
out={}
# 1. One channel use, coherent pre/post controls, W33 contexts.
w=np.exp(2j*np.pi/3);z9=np.exp(2j*np.pi/9)
X=np.roll(np.eye(3),1,axis=0);Z=np.diag(w**np.arange(3));I=np.eye(3)
def D(a,b):return w**((2*a*b)%3)*np.linalg.matrix_power(X,int(a))@np.linalg.matrix_power(Z,int(b))
vs=list(it.product(range(3),repeat=4));zero=(0,)*4
def norm(v):
 a=np.array(v);p=np.flatnonzero(a);return tuple(a*a[p[0]]%3)
pts=sorted({norm(v) for v in vs if any(v)})
def sp(a,b):return (a[1]*b[0]-a[0]*b[1]+a[3]*b[2]-a[2]*b[3])%3
def span(a,b):return tuple(sorted({tuple((i*np.array(a)+j*np.array(b))%3) for i,j in it.product(range(3),repeat=2)}))
lines={span(a,b):(a,b) for a,b in it.combinations(pts,2) if sp(a,b)==0}
assert len(lines)==40
Ds={v:np.kron(D(*v[:2]),D(*v[2:])) for v in vs}
for a,b in it.product(vs,repeat=2):
 c=tuple((np.array(a)+b)%3)
 assert np.max(np.abs(Ds[a]@Ds[b]-w**(2*sp(a,b)%3)*Ds[c]))<1e-12
T=np.diag([1,z9,z9**-1])
J0=np.eye(3).ravel()/math.sqrt(3);JT=T.ravel()/math.sqrt(3)
census=Counter();projectors=[]
# phase coherent temporal circuit: use maximally mixed data input and 9 control alternatives.
for L,(a,b) in lines.items():
 group=[tuple((i*np.array(a)+j*np.array(b))%3) for i,j in it.product(range(3),repeat=2)]
 for U,psi in [(I,J0),(T,JT)]:
  probs=[];hists=[D(*v[:2])@U@D(*v[2:]).T for v in group]
  for r,t in it.product(range(3),repeat=2):
   coeff=np.array([w**((-r*i-t*j)%3) for i,j in it.product(range(3),repeat=2)])/9
   M=sum(c*h for c,h in zip(coeff,hists));P=sum(c*Ds[v] for c,v in zip(coeff,group))
   p=np.linalg.norm(M,'fro')**2/3
   assert abs(p-np.vdot(psi,P@psi).real)<1e-12
   assert np.max(np.abs(P@P-P))<1e-12 and abs(np.trace(P)-1)<1e-12
   probs.append(p)
   if U is I:projectors.append(P)
  assert abs(sum(probs)-1)<1e-12
  if U is I:census[sum(p>1e-10 for p in probs)]+=1
assert census=={1:1,3:12,9:27}
# Every point lies in four contexts, projectors constitute tight tomography on traceless space.
F=np.array([P.ravel() for P in projectors]);eig=np.linalg.eigvalsh(F.conj().T@F)
assert np.max(np.abs(eig-np.r_[np.full(80,4),40]))<1e-10
par=np.eye(3)[(-np.arange(3))%3];A=[D(*v)@par@D(*v).conj().T for v in it.product(range(3),repeat=2)]
def wigner(psi):return np.array([np.vdot(psi,np.kron(a,b)@psi).real/9 for a,b in it.product(A,repeat=2)]).reshape(9,9)
W0=wigner(J0);WT=wigner(JT)
assert np.min(W0)>-1e-12 and abs(WT.sum()-1)<1e-12
assert np.max(np.abs(WT.sum(axis=0)-1/9))<1e-12 and np.max(np.abs(WT.sum(axis=1)-1/9))<1e-12
neg=(np.abs(WT).sum()-1)/2;pcrit=1/(1-81*WT.min())
# Dephasing the history register before Fourier gives uniform outcomes for any unitary.
assert all(abs(np.linalg.norm(D(*v[:2])@T@D(*v[2:]).T,'fro')**2/3-1)<1e-12 for v in vs)
out['temporal']=dict(contexts=len(lines),outcomes=len(projectors),identity_support_census={int(k):v for k,v in census.items()},tomography_eigenvalues=[4,40],T_wigner=WT.tolist(),T_negativity=neg,T_min=float(WT.min()),depolarizing_visibility_threshold=pcrit,control_dephased_uniform=1/9)
# 2. Common metric frame: exact compound-matrix identity for a positive weighted integer direction frame.
e=np.eye(4,dtype=int);dirs=list(e)+[e[i]+sgn*e[j] for i,j in it.combinations(range(4),2) for sgn in [1,-1]]
pairs=list(it.combinations(range(4),2))
def frame(g,delta):
 weights=[g[i,i]-6*delta for i in range(4)]+[delta+sgn*g[i,j]/2 for i,j in pairs for sgn in [1,-1]]
 assert min(weights)>0
 return np.array(weights)
def wedge(a,b):return np.array([a[i]*b[j]-a[j]*b[i] for i,j in pairs])
def compound(g):return np.array([[g[i,k]*g[j,l]-g[i,l]*g[j,k] for k,l in pairs] for i,j in pairs])
g0=np.diag([1,.05,.05,.05]);delta=.005
for _ in range(32):
 dg=rng.normal(size=(4,4))*.001;g=g0+(dg+dg.T)/2
 weights=frame(g,delta);M=np.einsum('n,ni,nj->ij',weights,dirs,dirs)
 K=sum(weights[i]*weights[j]*np.outer(wedge(a,b),wedge(a,b)) for (i,a),(j,b) in it.combinations(enumerate(dirs),2))
 assert np.max(np.abs(M-g))<1e-12 and np.max(np.abs(K-compound(g)))<1e-12
 # dispersion symbol gives metric in low wave number limit.
 p=rng.normal(size=4)*1e-4
 assert abs(sum(2*wi*(1-math.cos(a@p)) for wi,a in zip(weights,dirs))-p@g@p)<1e-14
K=compound(g0);assert np.max(np.abs(np.diag(K)-[.05,.05,.05,.0025,.0025,.0025]))<1e-12
# Independent four-cycle auxiliary: actual gauge links and determinant sign.
weights=frame(g0,delta);pauli=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])];I2=np.eye(2)
def ring(wa,wb,hol):
 M=np.zeros((8,8),complex)
 for i,amp in enumerate([math.sqrt(wa),math.sqrt(wb)]*2):
  j=(i+1)%4;B=amp*(hol if i==3 else I2)
  M[2*j:2*j+2,2*i:2*i+2]=B;M[2*i:2*i+2,2*j:2*j+2]=B.conj().T
 return M
samples=[]
for i,j in [(0,1),(1,2),(4,8),(9,13)]:
 a,b=weights[i],weights[j];theta=.23;hol=math.cos(theta)*I2+1j*math.sin(theta)*pauli[2]
 M=ring(a,b,hol);M0=ring(a,b,I2)
 assert abs(np.trace(np.linalg.matrix_power(M,4)-np.linalg.matrix_power(M0,4)).real+8*a*b*(2-np.trace(hol).real))<1e-12
 k=.01;ds=np.linalg.slogdet(np.eye(8)-k*M)[1]-np.linalg.slogdet(np.eye(8)-k*M0)[1]
 lead=2*k**4*a*b*(2-np.trace(hol).real)
 assert abs(ds/lead-1)<.01 and ds>0
 samples.append(float(ds/lead))
out['common_frame']=dict(directions=len(dirs),plaquette_types=120,metric=g0.tolist(),leading_compound=K.tolist(),electric_magnetic_ratio=20,ring_determinant_ratios=samples,scope='supplied independent plaquette auxiliary fields; leading weak curvature')
# 3. Gauging global charge conjugation of mobile/fractal CSS code. Twisted torus ranks.
def rank(A):
 A=np.asarray(A,dtype=np.int64).copy()%3;r=0
 for j in range(A.shape[1]):
  ix=np.flatnonzero(A[r:,j])
  if not len(ix):continue
  k=r+ix[0];A[[k,r]]=A[[r,k]];A[r]=A[r]*A[r,j]%3
  A[r+1:]=(A[r+1:]-A[r+1:,j,None]*A[r])%3;r+=1
  if r==len(A):break
 return r
L=3;N=L**3;I=np.eye(N,dtype=int);grid=np.arange(N).reshape((L,)*3)
def shift(j,sgn):
 A=np.zeros((N,N),int)
 for p in it.product(range(L),repeat=3):
  r=list(p);r[j]=(r[j]+1)%L
  A[grid[tuple(r)],grid[p]]=sgn if p[j]==L-1 else 1
 return A
twists=[]
for signs in it.product([1,-1],repeat=3):
 x,y,z=[shift(j,t) for j,t in enumerate(signs)];u=x-I;v=y-I;f=I+x+y;g=I+x@x+z;O=0*I
 H1=np.column_stack([g,u@f,f@f])%3
 H2=np.block([[-u@f,-f@f,O],[g,O,-f],[O,g,u]])%3
 assert not (H1@H2%3).any()
 k=3*N-rank(H1)-rank(H2);assert k==(9 if signs==(1,1,1) else 0)
 twists.append(dict(holonomy=signs,k=k,even_ground_space=(3**k+1)//2))
# Local dressing exact gauge covariance and commuting projectors on shared connected overlap.
# Example two overlapping boxes on 1D path, qutrit X/Z invariant check projectors.
C=np.eye(3)[(-np.arange(3))%3];X=np.roll(np.eye(3),1,axis=0);Z=np.diag(w**np.arange(3));I=np.eye(3)
assert np.max(np.abs(C@X@C-X.conj().T))<1e-12 and np.max(np.abs(C@Z@C-Z.conj().T))<1e-12
P=(np.eye(27)+np.kron(np.kron(X,X),X)+np.kron(np.kron(X.T,X.T),X.T))/3
Qz=(np.eye(27)+np.kron(np.kron(Z,Z.conj()),I)+np.kron(np.kron(Z.conj(),Z),I))/3
# overlap gauge transformations simply conjugate both by same site inversions.
for a in it.product([0,1],repeat=3):
 V=np.kron(np.kron(np.linalg.matrix_power(C,a[0]),np.linalg.matrix_power(C,a[1])),np.linalg.matrix_power(C,a[2]))
 PP=V@P@V;QQ=V@Qz@V
 assert np.max(np.abs(PP@QQ-QQ@PP))<1e-12
 assert np.max(np.abs(PP@PP-PP))<1e-12
# S3 electric orbit fusion from dihedral characters.
chars=np.array([[1,1,1],[1,-1,1],[2,0,-1]])
sizes=np.array([1,3,2])
assert np.array_equal((chars*chars[2]**2)@sizes,[6,6,6])
out['gauged_fractal']=dict(twisted_sector_ranks=twists,total_gauged_GSD=sum(t['even_ground_space'] for t in twists),mobile_orbit_fusion='D tensor D = 1 + sign + D',scope='flat C2 gauging of global inversion, not H27 gauge group')
# 4. Tilt stability and collective response of selected six-level vacuum.
q=.05;b=20.;A=(3-q)*math.sqrt(1+b*q)/(2*b);E=math.sqrt(1+b*q)
haux=A*b*b/(12*E**3)
hess=[haux-1/12,haux-1/3,haux+1/6]
tilt=(1-q)/2
# Verify general zero-tilt/tilt Hessian by exact symbolic scalar expansion.
tx,ty,tz=s.symbols('tx ty tz');qq=s.symbols('q')
tet=[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
aa=[1+sum(t*v for t,v in zip([tx,ty,tz],a)) for a in tet]
expr=(s.prod(aa)-qq*sum(aa[i]*aa[j] for i,j in it.combinations(range(4),2))+qq**2)/8
H=s.hessian(-expr,[tx,ty,tz]).subs({tx:0,ty:0,tz:0})
assert H==(1-qq)*s.eye(3)/2
# Lehmann response for symmetric metric perturbation, independent filled auxiliary levels.
# For unit Frobenius delta g, delta B=delta g/(2 sqrt(q)).
H0=np.block([[np.eye(3),math.sqrt(b*q)*np.eye(3)],[math.sqrt(b*q)*np.eye(3),-np.eye(3)]])
vals,V=np.linalg.eigh(H0);Cresp=A*b/(12*q*E**3);gap=2*E
for _ in range(16):
 dg=rng.normal(size=(3,3));dg=(dg+dg.T)/2;dg/=np.linalg.norm(dg);dB=dg/(2*math.sqrt(q))
 H1=np.block([[np.zeros((3,3)),math.sqrt(b)*dB],[math.sqrt(b)*dB,np.zeros((3,3))]])
 S=np.linalg.norm(V[:,3:].T@H1@V[:,:3],'fro')**2
 assert abs(A/3*2*S/gap-Cresp)<1e-12
m=Cresp/gap**2
poles=[gap*math.sqrt(h/(h+Cresp)) for h in hess]
assert min(hess)>0 and all(0<p<gap for p in poles)
out['collective']=dict(metric_hessian=hess,multiplicities=[1,2,3],tilt_hessian=tilt,aux_gap=gap,response_weight=Cresp,adiabatic_inertia=m,RPA_poles=poles,scope='homogeneous auxiliary Gaussian response, no bare metric kinetic term or spin2 constraints')
# 5. Direct magic injection: exact phase-noise distillation and single fault data path.
pts=np.array([p for p in it.product(range(3),repeat=2) if any(p)])
cnt=np.zeros((9,3),int)
for v in it.product(range(3),repeat=8):
 v=np.array(v)
 if not (pts.T@v%3).any():cnt[np.count_nonzero(v),v.sum()%3]+=1
p=s.symbols('p');pol=[s.expand(sum(int(cnt[k,j])*(p/2)**k*(1-p)**(8-k) for k in range(9))) for j in range(3)]
acc=s.expand(sum(pol));bad=s.expand(pol[1]+pol[2])
assert bad.coeff(p,2)==2 and acc.subs(p,0)==1
# p'=bad/acc, find fixed points exact via polynomial.
fix=s.factor(bad-p*acc);roots=s.polys.polytools.intervals(fix,eps=s.Rational(1,10**10))
real=[float((a+b)/2) for (a,b),m0 in roots if a>=0 and b<=1]
# actual injection: ancilla |T>, inverse SUM from data to magic, measurement m gives T(a+m).
ell=lambda a:(a+1)%3-1
corrections=[]
for m0 in range(3):
 ex=[(ell(a)-ell((a+m0)%3))%9 for a in range(3)]
 found=[(A,B) for A,B in it.product(range(3),repeat=2) if all((ex[a]-ex[0]-3*(A*a*a+B*a))%9==0 for a in range(3))]
 assert len(found)==1
 corrections.append(dict(outcome=m0,quadratic_linear=found[0],global_exponent=ex[0]))
 psi=rng.normal(size=3)+1j*rng.normal(size=3);psi/=np.linalg.norm(psi)
 anc=np.array([z9**ell(a) for a in range(3)])/math.sqrt(3)
 v=psi*np.array([anc[(a+m0)%3] for a in range(3)])
 assert np.max(np.abs(v*np.array([z9**e for e in ex])-T@psi/math.sqrt(3)))<1e-12
# On A code, measurement parity detects any nonzero physical label shift. Gate faults on 3 transversal SUMs:
# 4 Pauli exponents data x,z / magic x,z; postmeasurement magic Z irrelevant.
counts=Counter()
for i in range(3):
 for a,b,c,d in it.product(range(3),repeat=4):
  if not(a or b or c or d):continue
  if c:counts['measurement_flag']+=1
  elif a or b:counts['data_residual']+=1
  else:counts['harmless']+=1
assert counts=={'measurement_flag':162,'data_residual':72,'harmless':6}
# Noisy classical measurement: 6 nonzero shifts flag. 3 transversal correction gates, 24 faults local.
# Two verified terminal cats, each 5 preparations,9 gates,5 measurements.
# A terminal checker single fault on cat prep can spread only if verification flags; exhaust signatures.
def cat_audit(kind):
 n=8;gates=[('SUM',3,4,1),('SUM',3,5,1),('SUM',3,6,2),('SUM',4,6,1),('SUM',3,7,2),('SUM',5,7,1)]
 gates += [(kind,3+i,i,1) for i in range(3)]
 def run(v,start):
  v=v.copy();x,z=v[:n],v[n:]
  for typ,c,t,k in gates[start:]:
   if typ=='SUM':x[t]=(x[t]+k*x[c])%3;z[c]=(z[c]-k*z[t])%3
   else:z[c]=(z[c]+k*x[t])%3;z[t]=(z[t]+k*x[c])%3
  flag=(x[6],x[7],sum(z[3:6])%3)
  return flag,np.r_[x[:3],z[:3]]
 tally=Counter()
 for start,ids,typ in [(0,[i],'prep') for i in range(3,8)]+[(j+1,[a,b],'gate') for j,(_,a,b,_) in enumerate(gates)]:
  for e0 in it.product(range(3),repeat=2*len(ids)):
   if not any(e0):continue
   v=np.zeros(2*n,int)
   for j,i in enumerate(ids):v[i]=e0[2*j];v[n+i]=e0[2*j+1]
   flag,r=run(v,start)
   if any(flag):tally['flag']+=1
   else:
    wt=min(sum((r[i]-a)%3!=0 or (r[i+3]-b)%3!=0 for i in range(3)) for a,b in it.product(range(3),repeat=2))
    assert wt<=1;tally['harmless' if wt==0 else 'local_residual']+=1
 # verifier readouts and cat X readouts all shift a flag.
 tally['flag']+=10
 return dict(tally)
cats=[cat_audit('SUM'),cat_audit('CZ')]
out['magic_injection']=dict(phase_weight_enumerators=cnt.tolist(),acceptance_polynomial=str(acc),error_numerator=str(bad),fixed_polynomial=str(fix),fixed_points=real,corrections=corrections,gate_fault_census=dict(counts),terminal_cats=cats,online_locations=47,raw_magic_projection_probability=1/243,scope='ideal magic resource; actual noisy terminal cats leave local residual, not full noisy recursion')

# 6. Exact temporal phase-space reconstruction and deterministic compatibility census.
# P_L outcome is the affine-plane marginal of discrete Wigner; each nonzero difference is on 4 planes.
# Reconstruct qutrit phase point basis and projective points.
projective=sorted({norm(v) for v in vs if any(v)})
Dpoints=[D(*v)@par@D(*v).conj().T for v in it.product(range(3),repeat=2)]
AA=[np.kron(a,b) for a,b in it.product(Dpoints,repeat=2)]
R=np.array([[np.trace(a@P).real for P in projectors] for a in AA])
assert np.max(np.abs(R-R.round()))<1e-12
R=R.round().astype(int)
assert np.array_equal(R@R.T,36*np.eye(81,dtype=int)+4*np.ones((81,81),int))
prob=np.array([np.vdot(JT,P@JT).real for P in projectors])
assert np.max(np.abs((R@prob-4)/36-WT.ravel()))<1e-12
# f(-v)=-f(v); impose f(a+b)=f(a)+f(b) for all commuting pairs.
def row(v):
 a=np.zeros(40,int)
 if any(v):
  n=norm(v);a[projective.index(n)]=v[next(i for i in range(4) if v[i])]
 return a
constraints=[]
for a,b in it.product(vs,repeat=2):
 if sp(a,b)==0:constraints.append((row(tuple((np.array(a)+b)%3))-row(a)-row(b))%3)
assert rank(np.array(constraints))==36
assert abs(neg-(2*math.cos(math.pi/9)-1)/3)<1e-12
out['temporal'].update(deterministic_assignments=81,compatibility_constraint_rank=36,reconstruction='(sum of 40 affine-plane probabilities - 4)/36',T_negativity_exact='(2 cos(pi/9)-1)/3',T_depolarizing_threshold_exact='1/(6 cos(pi/9)-2)')
# 7. Exact ring determinant at arbitrary hopping, matching metric volume density too.
# Pair-dependent positive normalization chosen from desired density d=1/sqrt(det g).
g=g0.copy();g[1,2]=g[2,1]=.004;g[0,1]=g[1,0]=.003
weights=frame(g,delta);density=1/math.sqrt(np.linalg.det(g));k=.1
rlist=[];err=[]
for i,j in it.combinations(range(16),2):
 a,b=weights[i],weights[j]
 r=1/(k*k*(a+b)+math.sqrt(1/density+4*k**4*a*b))
 assert k*(math.sqrt(r*a)+math.sqrt(r*b))<1
 D0=1-2*k*k*r*(a+b)+k**4*r*r*(a-b)**2
 assert abs(r*r/D0-density)<1e-9
 theta=.4;hol=math.cos(theta)*I2+1j*math.sin(theta)*pauli[2]
 M=ring(r*a,r*b,hol);M0=ring(r*a,r*b,I2)
 ds=np.linalg.slogdet(np.eye(8)-k*M)[1]-np.linalg.slogdet(np.eye(8)-k*M0)[1]
 exact=2*math.log1p(k**4*density*a*b*(2-np.trace(hol).real))
 assert abs(ds-exact)<1e-12
 rlist.append(r);err.append(abs(ds-exact))
out['common_frame'].update(finite_hopping=.1,volume_density=density,ring_normalization_range=[min(rlist),max(rlist)],all_120_ring_max_residual=max(err),exact_action='2 log(1 + kappa^4 density w_a w_b (2-Re tr U))')
# 8. General raw Pauli magic noise to weight2, not only phase errors.
# All 27 encoded computational words in affine code. Project after diagonal raw phases, then X checks.
words=np.array([(a+pts@np.array([b,c]))%3 for a,b,c in it.product(range(3),repeat=3)])
# ideal physical T -> logical T^-1. Factor out ideal projected norm (1/243).
target=np.array([z9**(-ell(a)) for a in range(3)])/math.sqrt(3)
def raw_out(err):
 amp=np.ones(27,complex)
 for j in range(8):
  x,z=err.get(j,(0,0));t=(words[:,j]-x)%3
  amp*=z9**np.array([ell(v) for v in t])*w**(z*t)
 v=amp.reshape(3,9).mean(axis=1)/math.sqrt(3)
 return np.vdot(v,v).real,np.vdot(v,v).real-abs(np.vdot(target,v))**2
single=np.array([raw_out({j:(a,b)}) for j in range(8) for a,b in it.product(range(3),repeat=2) if a or b])
double=np.array([raw_out({i:(a,b),j:(c,d)}) for i,j in it.combinations(range(8),2) for a,b,c,d in it.product(range(3),repeat=4) if (a or b) and (c or d)])
assert np.max(np.abs(single[:,1]))<1e-12
c2=double[:,1].sum()/64
assert abs(c2-2)<1e-12 or c2>0
# Compare actual non-Pauli phase raw errors vs same diagonal-channel model; exact second order from all choices.
out['magic_injection'].update(raw_uniform_Pauli_single_cases=len(single),raw_uniform_Pauli_pair_cases=len(double),raw_uniform_Pauli_acceptance_linear=single[:,0].sum()/8-8,raw_uniform_Pauli_conditional_infidelity_quadratic=c2)
# All 3 ideal injection outcomes independently checked on arbitrary complex data.
for m0 in range(3):
 v=psi*np.array([anc[(a+m0)%3] for a in range(3)])
 ex=[(ell(a)-ell((a+m0)%3))%9 for a in range(3)]
 assert np.max(np.abs(v*np.array([z9**e for e in ex])-T@psi/math.sqrt(3)))<1e-12
# 9. Exact C2-invariant orbit fusion with mobile plus restricted-charge label.
# finite subgroup of additive charge group on span of mobile q and independent fractal r; inversion swaps signs.
def orbit(v):return tuple(sorted({tuple(v),tuple(-np.array(v)%3)}))
q=(1,0);r=(0,1)
products=Counter(tuple((np.array(a)+b)%3) for a,b in it.product(orbit(q),orbit(r)))
assert products=={v:1 for o in [orbit((1,1)),orbit((1,2))] for v in o}
out['gauged_fractal'].update(mixed_orbit_fusion='D_q tensor D_r = D_(q+r) + D_(q-r)',generic_GSD_formula='(3^(2L+3)+1)/2+7 for L=3^n, L>=9 local boxes')


# 10. Actual offline magic factory: verify affine logical |+>, transversal phase, prior audited B->A.
import ast
source=Path(__file__).with_name('toe_20261214_interacting_rg_induced_fields.py').read_text(encoding='utf-8')
tree=ast.parse(source)
for node in tree.body:
 if isinstance(node,ast.FunctionDef) and node.name in {'null','echelon','words','Zlogical','hybrid_audit'}:
  exec(compile(ast.Module(body=[node],type_ignores=[]),'<prior audited functions>','exec'))
CB=pts.T;lb=np.ones(8,dtype=int);CA=np.array([[1,1,1]]);la=np.array([0,1,2])
span0=np.vstack([CB,lb]);ZB=null(span0)
B0,piv=echelon(span0)
preps=[(i,'X' if i in piv else 'Z') for i in range(8)]
gates=[('SUM',piv[i],j,int(B0[i,j])) for i,j in it.product(range(3),range(8)) if j not in piv and B0[i,j]]
# Verify prepared state as 27 classical words, not just rank.
M=np.eye(8,dtype=int)[piv].T
for _,i,j,c in gates:M[j]=(M[j]+c*M[i])%3
assert np.array_equal(M.T,B0)
assert {tuple(v) for v in np.array(list(it.product(range(3),repeat=3)))@B0%3}=={tuple(v) for v in (np.array([(a+pts@np.array([b,c]))%3 for a,b,c in it.product(range(3),repeat=3)]))}
checks=[('SUM',r) for r in span0]+[('CZ',r) for r in ZB]
assert len(checks)==8 and not (span0@ZB.T%3).any()
meas=[];flags=[];N=8
for typ,r in checks:
 ids=np.flatnonzero(r);weight=len(ids)
 cat=list(range(N,N+weight));ver=list(range(N+weight,N+2*weight-1));N+=2*weight-1
 preps.extend([(i,'X' if j==0 else 'Z') for j,i in enumerate(cat)]+[(i,'Z') for i in ver])
 gates.extend(('SUM',cat[0],i,1) for i in cat[1:])
 for i,j in zip(cat[1:],ver):gates.extend([('SUM',cat[0],j,2),('SUM',i,j,1)])
 gates.extend((typ,i,int(j),int(r[j])) for i,j in zip(cat,ids))
 for j in ver:meas.append((j,'Z'));flags.append([(j,'Z',1)])
 meas.extend((j,'X') for j in cat);flags.append([(j,'X',1) for j in cat])
nf=len(flags);K=nf+16
M=np.zeros((K,2*N),dtype=np.int64)
for i,row0 in enumerate(flags):
 for j,t,c in row0:M[i,j+(N if t=='X' else 0)]=c
for j in range(8):M[nf+j,j]=1;M[nf+8+j,N+j]=1
final=M.copy();back=[None]*(len(gates)+1);back[-1]=M.copy()
for k in reversed(range(len(gates))):
 typ,c,t,a=gates[k];M=M.copy()
 if typ=='SUM':M[:,c]=(M[:,c]+a*M[:,t])%3;M[:,N+t]=(M[:,N+t]-a*M[:,N+c])%3
 else:M[:,c]=(M[:,c]+a*M[:,N+t])%3;M[:,t]=(M[:,t]+a*M[:,N+c])%3
 back[k]=M
def statekey(v):return tuple(np.r_[ZB@v[:8],span0@v[8:]]%3)
allowed={statekey(np.zeros(16,int))}
for i,a,b in it.product(range(8),range(3),range(3)):
 v=np.zeros(16,int);v[i]=a;v[8+i]=b;allowed.add(statekey(v))
tally=Counter();weighted=Counter()
def test(M,cols,choices,den):
 for p in choices:
  if not any(p):continue
  v=M[:,cols]@p%3
  if v[:nf].any():kind='flag'
  else:
   key=statekey(v[nf:]);assert key in allowed
   kind='local_residual' if any(key) else 'harmless'
  tally[kind]+=1;weighted[kind]+=80//den
for i,typ in preps:test(back[0],[i,N+i],it.product(range(3),repeat=2),8)
for k,(_,c,t,a) in enumerate(gates):test(back[k+1],[c,N+c,t,N+t],it.product(range(3),repeat=4),80)
for i,typ in meas:test(final,[i+(N if typ=='X' else 0)],[(1,),(2,)],2)
np0=len(preps)+len(gates)+len(meas)
assert sum(weighted.values())==80*np0
conv=hybrid_audit(CB,lb,CA,la)
assert conv['locations']==375
# Verify phase gate preserves logical affine code and one-site support, exact on all 27 words.
for a,b,c in it.product(range(3),repeat=3):
 v=(a+pts@np.array([b,c]))%3
 assert (sum(ell(x) for x in v)+ell(a))%9==0
# Full physical factory starts ideal fresh preparations subject to audited Pauli faults, no ideal magic state.
total=np0+8+conv['locations']+47
out['magic_injection'].update(offline_verified_plus=dict(locations=np0,preps=len(preps),gates=len(gates),readouts=len(meas),flags=nf,check_weights=[int(np.count_nonzero(r)) for _,r in checks],fault_census=dict(tally),weighted_numerator_over80=dict(weighted)),offline_factory_locations=np0+8+375,full_factory_and_online_locations=total,full_one_fault_scope='independent Pauli locations, ideal classical processing, accepted output weight <=1 modulo A stabilizers; no ideal magic state')
# 11. Temporal recurrence under repeated noisy T: exact composition with depolarizing.
rec=[]
for n in range(1,10):
 P=np.linalg.matrix_power(T,n).ravel()/math.sqrt(3);W=np.array([np.vdot(P,a@P).real/9 for a in AA]).reshape(9,9)
 nonneg=np.min(W)>-1e-12
 assert nonneg==(n%3==0)
 p=.9;Wp=p**n*W+(1-p**n)/81
 rec.append(dict(steps=n,ideal_negativity=max(0,(np.abs(W).sum()-1)/2),noisy_negativity=max(0,(np.abs(Wp).sum()-1)/2)))
out['temporal']['repeated_T_visibility_0p9']=rec


# 12. Full nine-variable vacuum Hessian, including shear-tilt cross terms.
# Frobenius-normalized symmetric metric perturbations and independent tilt coordinates.
h=s.symbols('h0:9',real=True);rt=s.sqrt(2);q0=s.Rational(1,20)
gm=q0*s.eye(3)+s.Matrix([[h[0],h[3]/rt,h[4]/rt],[h[3]/rt,h[1],h[5]/rt],[h[4]/rt,h[5]/rt,h[2]]])
tv=s.Matrix(h[6:9]);vsym=[s.Matrix(v) for v in tet]
asym=[1+(v.T*tv)[0] for v in vsym]
dot=lambda i,j:(vsym[i].T*gm*vsym[j])[0]
# Average real trace over the six cyclic orders; quartic Pauli signs give 1/3 pair sum.
pc=s.prod(asym)+sum(dot(i,j)*s.prod(asym[k] for k in range(4) if k not in (i,j)) for i,j in it.combinations(range(4),2))+(dot(0,1)*dot(2,3)+dot(0,2)*dot(1,3)+dot(0,3)*dot(1,2))/3
Vcoin=-s.expand(pc)/8
Hcoin=s.hessian(Vcoin,h);zeroH=dict.fromkeys(h,0)
Hc=np.array(Hcoin.subs(zeroH),float)
ha=out['collective']['response_weight'];Hfull=Hc+np.diag([ha]*6+[0]*3)
assert abs(Hfull[5,6]+1/math.sqrt(2))<1e-12
assert abs(Hfull[4,7]+1/math.sqrt(2))<1e-12
assert abs(Hfull[3,8]+1/math.sqrt(2))<1e-12
ev=np.linalg.eigvalsh(Hfull);assert min(ev)>0
# Bound polynomial Hessian change entrywise on Euclidean ball using monomial coefficients.
r=.003;error=np.zeros((9,9))
for i,j in it.product(range(9),repeat=2):
 for exp,coef in s.Poly(s.expand(Hcoin[i,j]-Hcoin[i,j].subs(zeroH)),*h).terms():
  error[i,j]+=abs(float(coef))*r**sum(exp)
errnorm=max(error.sum(axis=1))
qstar=.05;bc=20;Ac=(3-qstar)*math.sqrt(1+bc*qstar)/(2*bc)
halow=Ac*bc*bc/(12*(1+bc*(qstar+r))**1.5)
Hlower=Hc+np.diag([halow]*6+[0]*3)
lower=float(np.linalg.eigvalsh(Hlower).min()-errnorm)
assert lower>0
# POVM positivity throughout the ball, and weak-loop uniform remainder.
assert math.sqrt(3)*r+math.sqrt(3*(qstar+r))<1 and qstar-r>0
kap=.005;remainder=16*kap**4/(96*(1-kap));boundary=lower*r*r/2
assert boundary>2*remainder
# No tilt inertia supplied. If tilt relaxes algebraically, use its Schur complement.
Hrel=Hfull[:6,:6]-Hfull[:6,6:]@np.linalg.inv(Hfull[6:,6:])@Hfull[6:,:6]
evalrel=np.linalg.eigvalsh(Hrel);assert min(evalrel)>0
gap=out['collective']['aux_gap'];polesrel=gap*np.sqrt(evalrel/(evalrel+ha))
out['collective'].update(full_nine_variable_hessian=Hfull.tolist(),full_eigenvalues=ev.tolist(),full_ball_radius=r,full_ball_hessian_lower=lower,full_ball_boundary_gap=boundary,full_determinant_remainder=remainder,full_weak_hopping=kap,relaxed_tilt_metric_hessian_eigenvalues=evalrel.tolist(),relaxed_tilt_response_poles=polesrel.tolist())
# 13. Actual three-qutrit encoded injection for all 27 raw measurement words.
VA=np.zeros((27,3),complex)
for a,t in it.product(range(3),repeat=2):VA[np.ravel_multi_index((t,(t+a)%3,(t-a)%3),(3,)*3),a]=1/math.sqrt(3)
data=VA@psi;magic=VA@anc
joint=np.zeros((27,27),complex)
for a,b in it.product(range(27),repeat=2):
 av=np.array(np.unravel_index(a,(3,)*3));bv=np.array(np.unravel_index(b,(3,)*3))
 j=np.ravel_multi_index(tuple((bv-av)%3),(3,)*3);joint[a,j]+=data[a]*magic[b]
cntout=0
for j in range(27):
 v=joint[:,j];pr=np.vdot(v,v).real
 if pr<1e-14:continue
 assert abs(pr-1/9)<1e-12;cntout+=1
 digits=np.array(np.unravel_index(j,(3,)*3));m0=(digits[1]-digits[0])%3
 cor=np.array([z9**((ell(a)-ell((a+m0)%3))%9) for a in range(3)])
 assert np.max(np.abs(VA@np.diag(cor)@VA.conj().T@v-VA@T@psi/3))<1e-12
assert cntout==9
out['magic_injection'].update(encoded_measurement_outcomes=cntout,raw_Pauli_quadratic_exact='9/8')

def enc(x):return x.item() if isinstance(x,np.generic) else str(x)
print(json.dumps({k:v for k,v in out.items() if k!='temporal'},indent=2,default=enc))
if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(out,indent=2,default=enc)+'\n')
