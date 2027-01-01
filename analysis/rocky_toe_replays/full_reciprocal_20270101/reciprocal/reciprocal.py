"""Actual spin-3/2 reciprocal conjugate-pair parent: symmetry, force and metric."""
import json
from pathlib import Path
import sympy as s
import numpy as np
from scipy.linalg import expm
PTH=Path(__file__).parent
# Actual spin 3/2 representation; orthonormal traceless shear tensor basis.
I=s.I; r=s.Rational;rt=s.sqrt;j=r(3,2); m=[j-k for k in range(4)]
Jp=s.zeros(4)
for k in range(1,4):Jp[k-1,k]=rt(j*(j+1)-m[k]*(m[k]+1))
J=[(Jp+Jp.T)/2,(Jp-Jp.T)/(2*I),s.diag(*m)]
E=[s.diag(1,-1,0)/rt(2),s.diag(1,1,-2)/rt(6),s.Matrix([[0,1,0],[1,0,0],[0,0,0]])/rt(2),s.Matrix([[0,0,1],[0,0,0],[1,0,0]])/rt(2),s.Matrix([[0,0,0],[0,0,1],[0,1,0]])/rt(2)]
sm=lambda M:M.applyfunc(s.simplify)
GG=[sm(rt(r(2,3))*sum((e[k,l]*(J[k]*J[l]+J[l]*J[k])/2 for k in range(3)for l in range(3)),s.zeros(4)))for e in E]
Id=s.eye(4)
assert all(sm(a*b+b*a)==2*(i==k)*Id for i,a in enumerate(GG)for k,b in enumerate(GG))
A=s.zeros(4)
for i in range(4):A[i,3-i]=(-1)**i
assert A*A==-Id and all(sm(A*g.conjugate()*A.T)==g for g in GG)
Pn=(Id+GG[4])/2;Qn=Id-Pn
# Clifford single Kramers spectral Gram: symmetrized scalar, circular bright/dark.
G1,G2=GG[:2];D=(G1+I*G2)/rt(2);C=I*G1*G2
assert sm(Pn*D.H*D*Pn)==sm(Pn*(Id+C))
assert sm(Pn*C*C)==Pn
assert sm(Pn*D.H*D*Pn).eigenvals()=={0:3,2:1}
assert all(sm(Pn*(GG[i]*GG[k]+GG[k]*GG[i])*Pn)==2*(i==k)*Pn for i in range(4)for k in range(4))
# Exact rank-one secular algebra in gap coordinate x=Delta-E and stiffness.
x,g,delta,c=s.symbols('x g delta c',positive=True)
f=(1+c)/4/(x-delta)+(1-c)/2/x+(1+c)/4/(x+delta)
F=2*x*(x*x-delta*delta)-g*(2*x*x-(1-c)*delta*delta)
assert s.simplify((1-g*f)*2*x*(x*x-delta*delta)-F)==0
assert s.simplify(s.diff(F,x).subs(c,1).subs(g,(x*x-delta*delta)/x)-2*(x*x+delta*delta))==0
kappa=g*delta*delta/(2*(x*x+delta*delta))
metric=delta*delta/(x*x+delta*delta)
assert s.simplify(kappa-g*metric/2)==0
# Independent full matrix tests.
G=np.array([np.array(z.tolist(),complex)for z in GG])
eye=np.eye(4);iid=np.eye(16);bell=eye.flatten()/2; SS=np.outer(bell,bell.conj())
q=lambda n:np.einsum('i,ijk->jk',n,G)
p=lambda n:(eye+q(n))/2
def HP(n,m,delta,g):return delta*(np.kron(eye-p(n),eye)+np.kron(eye,(eye-p(m)).conj()))-g*SS
def gs(n,m,delta,g):return np.linalg.eigh(HP(n,m,delta,g))
def secular(E,c,delta,g):return 1-g*((1+c)/(4*(-E))+(1-c)/(2*(delta-E))+(1+c)/(4*(2*delta-E)))
rng=np.random.default_rng(20270101); north=np.eye(5)[4]; east=np.eye(5)[0]; maxerr=0.; proofs=[]
for delta in (.4,1.,2.7):
 for g in (.05,.3,1.,2.5,7.):
  xx=(g+np.sqrt(g*g+4*delta*delta))/2; ee=delta-xx; mm=delta*delta/(xx*xx+delta*delta); kk=g*mm/2
  R=np.sqrt(delta*delta+g*g/4);a=np.sqrt((1+delta/R)/2);b=np.sqrt((1-delta/R)/2)
  energies,vs=gs(north,north,delta,g);psi=(a*p(north)+b*(eye-p(north))).flatten()/np.sqrt(2)
  maxerr=max(maxerr,abs(energies[0]-ee),abs(energies[1]),np.linalg.norm(HP(north,north,delta,g)@psi-ee*psi))
  # Derivatives of ground state along common rotation.
  der=np.array([(a-b)*G[i].flatten()/(2*np.sqrt(2))for i in range(4)])
  M=der.conj()@der.T
  maxerr=max(maxerr,np.linalg.norm(M-mm*np.eye(4)),np.linalg.norm(np.array([HP(north,north,delta,g)@v-delta*v for v in der])))
  # Ground-state tangent response, all spectral weight at a single gap xx.
  common=np.array([-delta/2*(np.kron(G[i],eye)+np.kron(eye,G[i].conj()))@psi for i in range(4)])
  relative=np.array([-delta/2*(np.kron(G[i],eye)-np.kron(eye,G[i].conj()))@psi for i in range(4)])
  maxerr=max(maxerr,np.linalg.norm(common+xx*der),np.linalg.norm(common.conj()@common.T-xx*xx*mm*np.eye(4)),np.linalg.norm(relative.conj()@relative.T-delta*delta*mm*np.eye(4)),np.linalg.norm(common.conj()@relative.T))
  # Independent finite differences in the physical angle (one spin held fixed).
  h=1e-3;ns=np.cos(h)*north+np.sin(h)*east; ep=gs(north,ns,delta,g)[0][0]
  relerr=abs(2*(ep-ee)/h**2-kk)/kk
  assert relerr<3e-5
  proofs.append(dict(delta=delta,g=g,ground_energy=ee,triplet_gap=-ee,cross_gap=xx,metric=mm,rotational_stiffness=kk,stiffness_fd_relative_error=relerr,common_to_relative_spectral_ratio=(xx/delta)**2))
for i in range(120):
 n=rng.normal(size=5);n/=np.linalg.norm(n);m=rng.normal(size=5);m/=np.linalg.norm(m)
 delta=float(rng.uniform(.2,2));g=float(rng.uniform(.1,4));c=float(n@m)
 e,_=gs(n,m,delta,g);e0=delta-(g+np.sqrt(g*g+4*delta*delta))/2
 assert e[0]>=e0-1e-12 and e[0]<0
 maxerr=max(maxerr,abs(secular(e[0],c,delta,g)))
 assert e[1]>-1e-12
# More primitive interaction: same five elementary quadrupoles, not a Bell projector.
# H maps X to Delta X-Delta/2(Q_n X+X Q_m)-J sum Gamma_i X Gamma_i.
from itertools import combinations
Basis=[Id/2]+[z/2 for z in GG]+[GG[i]*GG[j]/2 for i,j in combinations(range(5),2)]
assert all(s.simplify(s.trace(a.H*b))==int(i==j)for i,a in enumerate(Basis)for j,b in enumerate(Basis))
for i,Bb in enumerate(Basis):
 char=5 if i==0 else (-3 if i<=5 else 1)
 assert sm(sum((z*Bb*z for z in GG),s.zeros(4)))==char*Bb
coupling=np.sum([np.kron(z,z.conj())for z in G],axis=0)
Jc,d,aa,bb=s.symbols("J d a b",real=True)
qn=aa*GG[4]+bb*GG[0];qm=aa*GG[4]-bb*GG[0]
HS=s.Matrix.hstack(*[sm(s.Matrix([s.trace(Z.H*(d*X-d*(qn*X+X*qm)/2-Jc*sum((z*X*z for z in GG),s.zeros(4))))for Z in Basis]))for X in Basis])
expected=[([0,5,9],s.Matrix([[d-5*Jc,-aa*d,0],[-aa*d,d+3*Jc,-bb*d],[0,-bb*d,d-Jc]])),([1],s.Matrix([[d+3*Jc]]))]
for inds,sgn in [([2,6,13],-1),([3,7,11],1),([4,8,10],-1)]:
 expected.append((inds,s.Matrix([[d+3*Jc,-bb*d,0],[-bb*d,d-Jc,sgn*aa*d],[0,sgn*aa*d,d-Jc]])))
for i0 in [12,14,15]:expected.append(([i0],s.Matrix([[d-Jc]])))
HH=s.zeros(16)
for inds,mat in expected:
 for i,i1 in enumerate(inds):
  for j,j1 in enumerate(inds):HH[i1,j1]=mat[i,j]
assert sm(HS-HH)==s.zeros(16)
# In aligned sector scalar block yields E=d-J-sqrt(d²+16J²).
# Schur complement of principal bright block at aligned energy:
rr=s.symbols("R",positive=True)
schur=rr+4*Jc-d*d*aa*aa/(rr-4*Jc)-d*d*bb*bb/rr
assert s.factor(schur.subs(d*d,rr*rr-16*Jc*Jc).subs(aa*aa,1-bb*bb))==s.factor(bb*bb*(4*Jc+16*Jc*Jc/rr))
primitive=[]
for d0 in [.4,1.,2.7]:
 for j0 in [.02,.1,.4,1.,4.]:
  R=np.sqrt(d0*d0+16*j0*j0)
  E0=d0-j0-R
  M0=(1-4*j0/R)/2
  K0=j0*d0*d0/(R*R)
  assert abs(K0-4*j0*M0*(1-M0))<1e-12
  def hq(n,m):return d0*(np.kron(eye-p(n),eye)+np.kron(eye,(eye-p(m)).conj()))-j0*coupling
  e0,VV=np.linalg.eigh(hq(north,north))
  assert abs(e0[0]-E0)<1e-12 and abs(e0[1]+j0)<1e-12
  eta=(np.sqrt(1-M0)*eye+np.sqrt(M0)*q(north)).flatten()/2
  assert np.linalg.norm(hq(north,north)@eta-E0*eta)<1e-12
  ds=np.array([np.sqrt(M0)*z.flatten()/2 for z in G[:4]])
  assert np.linalg.norm(ds.conj()@ds.T-M0*np.eye(4))<1e-12
  h0=.001; ee1=np.linalg.eigvalsh(hq(north,np.cos(h0)*north+np.sin(h0)*east))[0]
  err=abs(2*(ee1-E0)/(h0*h0)-K0)/K0
  assert err<1e-4
  for theta in np.linspace(.15,np.pi,21):
   ee=np.linalg.eigvalsh(hq(north,np.cos(theta)*north+np.sin(theta)*east))[0]
   assert ee>E0-1e-12
  primitive.append(dict(delta=d0,J=j0,aligned_energy=E0,triplet_gap=R-d0,metric=M0,stiffness=K0,stiffness_fd_relative_error=err))
# All-temperature reflection-positivity/Cauchy-Schwarz alignment bound.
# Duhamel k=1 word term gives Z(n,n)-Z(n,m) >= 4 J beta (1-e^-beta Delta)^2 (1-c).
from scipy.special import logsumexp
thermal=[]
for d0 in [.4,1.,2.7]:
 for j0 in [.05,.4,2.]:
  def hq(n,m):return d0*(np.kron(eye-p(n),eye)+np.kron(eye,(eye-p(m)).conj()))-j0*coupling
  ea=np.linalg.eigvalsh(hq(north,north))
  for beta in [.05,.2,1.,4.,12.]:
   la=logsumexp(-beta*ea);min_margin=float("inf")
   for theta in [.1,.4,1.2,np.pi]:
    em=np.linalg.eigvalsh(hq(north,np.cos(theta)*north+np.sin(theta)*east))
    lm=logsumexp(-beta*em)
    lower=4*j0*(1-np.exp(-beta*d0))**2*(1-np.cos(theta))*np.exp(-la)
    diff=(la-lm)/beta
    assert diff+1e-10>=lower>0
    min_margin=min(min_margin,diff-lower)
   # Use the exact finite-temperature spectral susceptibility instead of subtracting nearly
   # equal partition logarithms at tiny angle (platform-dependent cancellation).
   ev, Uv=np.linalg.eigh(hq(north,north)); prob=np.exp(-beta*ev-la)
   Hprime=-d0/2*np.kron(eye,G[0].conj())
   Hsecond=d0/2*np.kron(eye,G[4].conj())
   hp=Uv.conj().T@Hprime@Uv
   hpp=Uv.conj().T@Hsecond@Uv
   diff=ev[None,:]-ev[:,None]
   close=abs(diff)<1e-7
   coef=np.empty_like(diff)
   coef[close]=beta*np.broadcast_to(prob[:,None],diff.shape)[close]
   ii,jj=np.where(~close)
   coef[ii,jj]=(prob[ii]-prob[jj])/diff[ii,jj]
   stiffness=float(np.dot(prob,hpp.diagonal().real)-np.sum(coef*abs(hp)**2)+beta*float(np.dot(prob,hp.diagonal().real))**2)
   klower=4*j0*(1-np.exp(-beta*d0))**2*np.exp(-la)
   assert stiffness+1e-10>=klower>0
   thermal.append(dict(delta=d0,J=j0,beta=beta,free_energy_stiffness=stiffness,analytic_lower_bound=klower,minimum_margin=min_margin))
# Uniform aligned-record network: physical time reversal makes conjugate bond equivalent
# to the same ordinary quadrupole contraction. Distinct edges cannot cancel two flips.
# Exact second-order bond = -8 J²/Delta times Kramers singlet projector.
_,Ub=np.linalg.eigh(p(north));Ub=Ub[:,-2:]
enc=np.kron(Ub,Ub)
qt=sum(np.kron(z,z) for z in G[:4])
Cbond=enc.conj().T@qt@qt@enc
sing=np.array([0,1,-1,0],complex)/np.sqrt(2); Ps=np.outer(sing,sing.conj())
assert np.linalg.norm(Cbond-16*Ps)<1e-12
from scipy import sparse
from scipy.sparse.linalg import eigsh
def place(n,dim,ops):
 ans=sparse.csr_matrix([[1.]])
 for j0 in range(n):ans=sparse.kron(ans,sparse.csr_matrix(ops.get(j0,np.eye(dim))),format='csr')
 return ans
network=[]
for n0 in [4,6,8]:
 edges=[(i,(i+1)%n0)for i in range(n0)]
 X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]],complex);Z=np.diag([1,-1])
 for ratio in [1.,.2]:
  H_eff=sparse.csr_matrix((2**n0,2**n0),dtype=complex)
  for ix,(a,b) in enumerate(edges):
   wgt=1. if ix%2==0 else ratio
   H_eff+=wgt*wgt*sum((place(n0,2,{a:sig,b:sig}) for sig in [X,Y,Z]),sparse.csr_matrix(H_eff.shape,dtype=complex))*2
   H_eff-=wgt*wgt*2*sparse.eye(2**n0)
  ev_eff=np.linalg.eigvalsh(H_eff.toarray());gap_eff=ev_eff[1]-ev_eff[0]
  row=dict(N=n0,weak_to_strong=ratio,effective_gap_units_J2_over_Delta=float(gap_eff))
  if n0<=6:
   # Dense local spinor terms in a sparse product basis. Projected subspace has 2^N states.
   H0=sum((place(n0,4,{i:eye-p(north)})for i in range(n0)),sparse.csr_matrix((4**n0,4**n0),dtype=complex))
   V0=sparse.csr_matrix(H0.shape,dtype=complex)
   for ix,(a,b) in enumerate(edges):
    wgt=1 if ix%2==0 else ratio
    for z0 in G:V0-=wgt*place(n0,4,{a:z0,b:z0})
   controls=[]
   for J0 in [.02,.05]:
    ee=np.sort(eigsh(H0+J0*V0,k=5,which='SA',tol=1e-10,v0=np.random.default_rng(33).normal(size=4**n0),return_eigenvectors=False))
    gg=ee[1]-ee[0]
    # Theoretical second-order convergence only, no uniform finite J claim.
    controls.append(dict(J=J0,actual_gap=float(gg),normalized_gap=float(gg/J0**2),relative_error_to_second_order=float(abs(gg/J0**2-gap_eff)/gap_eff)))
   row['actual_spinor_controls']=controls
  network.append(row)
# Reflection/opposite-sector endpoint test and exact aligned holonomy on singlet and adjoint triplet.
for g in (.3,1.,1.7):
 ev,_=gs(north,-north,1.,g);assert abs(ev[0]-min(0,1-g))<1e-12
# A true time-dependent circular control on the original spinor, exact two-level rotating frame.
P0=p(north);Q0=eye-P0;C0=1j*G[0]@G[1]
cv,cu=np.linalg.eigh(P0@C0@P0);uplus=cu[:,-1];uminus=cu[:,0]
rabi=[]
for dd,ff,ww in [(1.,.1,1.),(1.,.25,1.),(1.7,.2,.8)]:
 hr=dd*Q0+ff*G[0]+ww*C0/2
 for t in [np.pi/(2*ff),.2,1.1,6.]:
  row=[]
  for sign,u in [(1,uplus),(-1,uminus)]:
   rot=expm(-ww*t*(G[0]@G[1])/2);v=rot@expm(-1j*t*hr)@u
   prob=float(np.linalg.norm(Q0@v)**2)
   om2=ff*ff+(dd-sign*ww)**2/4
   pred=ff*ff/om2*np.sin(t*np.sqrt(om2))**2
   assert abs(prob-pred)<1e-12
   row.append(prob)
  rabi.append(dict(delta=dd,coupling=ff,omega=ww,time=t,prob_plus=row[0],prob_minus=row[1]))
# Link to previous tetrahedral loops: single-qubit holonomy W on P, doubled adjoint W⊗W*.
VV=np.array([(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)])
edge=[VV[b]-VV[a] for a in range(4)for b in range(a+1,4)]
vecs=[]
for u in edge:
 u=u/np.linalg.norm(u);T=np.sqrt(1.5)*(np.outer(u,u)-np.eye(3)/3)
 vecs.append(np.array([np.trace(np.array(e.tolist(),float)@T)for e in E]))
pr=[p(v)for v in vecs]
_, U0=np.linalg.eigh(pr[0]);U0=U0[:,-2:]
ws=[]
for cycle in [[0,1,2,0],[0,1,3,0]]:
 w=pr[0];ps=1.
 for a,b in zip(cycle,cycle[1:]):w=pr[b]@w;ps*=(1+vecs[a]@vecs[b])/2
 ws.append(U0.conj().T@w@U0/np.sqrt(ps))
pair=[np.kron(w,w.conj())for w in ws];bs=np.eye(2).flatten()/np.sqrt(2)
trip= np.linalg.svd(np.eye(4)-np.outer(bs,bs.conj()))[0][:,:3]
for w in pair:assert np.linalg.norm(w@bs-bs)<1e-12
paircomm=pair[0]@pair[1]@pair[0].conj().T@pair[1].conj().T
assert np.linalg.norm(paircomm@bs-bs)<1e-12 and np.linalg.norm(trip.conj().T@paircomm@trip-np.eye(3))>1.
# Exact quadratic index ratio adjoint vs fundamental curvature generators.
sig=[s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-I],[I,0]]),s.diag(1,-1)]
fgen=[z/2 for z in sig];agen=[s.kronecker_product(z,s.eye(2))-s.kronecker_product(s.eye(2),z.conjugate())for z in fgen]
assert all(s.simplify(s.trace(a*b)-4*s.trace(fgen[i]*fgen[j]))==0 for i,a in enumerate(agen)for j,b in enumerate(agen))
# Trace identity adjoint representation χ3=|tr fundamental|²−1.
assert abs(np.trace(trip.conj().T@paircomm@trip).real-(4*(5143/16807)**2-1))<1e-12
assert maxerr<2e-12
out=dict(clifford_and_kramers=True,circular_syndrome_bright_dark=[0,2],rotating_frame_rabi=rabi,pair_controls=proofs,primitive_quadrupole_controls=primitive,primitive_exact_blocks=True,primitive_all_temperature_controls=thermal,aligned_network_second_order=network,adjoint_curvature_trace_index=4,pair_random_geometries=120,max_matrix_residual=float(f'{maxerr:.3e}'),pair_commutator_triplet_trace=str(4*r(5143,16807)**2-1),singlet_holonomy_identity=True)
(PTH/'reciprocal.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
