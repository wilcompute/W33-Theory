import numpy as np,json,itertools as it
from scipy.linalg import eigh,polar
from sympy.physics.wigner import wigner_6j
import sympy as sy
# Actual spin-one tensor operators.
Splus=np.sqrt(2)*np.array([[0,1,0],[0,0,1],[0,0,0]],float)
sx=(Splus+Splus.T)/2;syy=(Splus-Splus.T)/(2j);sz=np.diag([1.,0.,-1.]);ops=[sx,syy,sz]
def spin(site,O):
 A=np.array([[1.]])
 for i in range(4):A=np.kron(A,O if i==site else np.eye(3))
 return A
S=[[spin(i,o) for o in ops] for i in range(4)]
T=sum((sum(S[i][a] for i in range(4))@sum(S[i][a] for i in range(4)) for a in range(3)))
e,u=eigh(T.real);P=u[:,abs(e)<1e-9];assert P.shape==(81,3)
Dfull=sum(S[0][a]@S[1][a] for a in range(3));Bfull=sum(S[1][a]@S[2][a] for a in range(3))
d,U=eigh((P.T@Dfull@P).real);P=P@U;print("d",d,file=__import__("sys").stderr);assert np.max(abs(d-[-2,-1,1]))<1e-10
D=np.diag(d);B=(P.T@Bfull@P).real
# recoupling sign gauge: 6j definition in parallel paper
F=sy.Matrix(3,3,lambda i,j:sy.sqrt((2*i+1)*(2*j+1))*wigner_6j(1,1,i,1,1,j))
Ds=sy.diag(-2,-1,1);Bs=sy.simplify(F*Ds*F.T)
target=np.array(Bs).astype(float)
for s in it.product([-1,1],repeat=3):
 X=np.diag(s)
 if np.linalg.norm(X@B@X-target)<1e-10:break
else:raise AssertionError((B,target))
P=P@X;B=X@B@X
A=1j*(D@B-B@D)
# Actual scalar spin chirality identity.
eps=lambda i,j,k: 0 if len({i,j,k})<3 else (1 if (i,j,k) in [(0,1,2),(1,2,0),(2,0,1)] else -1)
chi=sum(eps(i,j,k)*S[0][i]@S[1][j]@S[2][k] for i,j,k in it.product(range(3),repeat=3))
assert np.linalg.norm(P.T@chi@P-A)<1e-12 and np.linalg.norm(np.linalg.eigvalsh(A)-[-np.sqrt(3),0,np.sqrt(3)])<1e-12
a,b,z=sy.symbols('a b z',real=True)
Hs=Bs+a*Bs*Bs+z*Ds*Ds+b*sy.I*(Ds*Bs-Bs*Ds)
assert sy.simplify(sy.im(Hs[0,1]*Hs[1,2]*Hs[2,0])-sy.Rational(5,3)*a*b*(a-1))==0
print('B',Bs,file=__import__('sys').stderr)
# Real parent H on selector 3 x orientation clock 3 x all four-spin states.
Xclock=np.roll(np.eye(3),-1,axis=0)
def block(g,h,Delta,k):
 w=np.exp(2j*np.pi*k/3)
 M1=g*B+h*w*D;M2=g*B-h*w.conjugate()*D
 M=np.vstack([M1,M2])
 H=np.block([[B,M.conj().T],[M,Delta*np.eye(6)]])
 aa=-2*g*g/Delta;dd=-2*h*h/Delta;bb=2*g*h*w.imag/Delta
 Eff=B+aa*B@B+dd*D@D+bb*A
 assert np.linalg.norm(Eff-(B-M.conj().T@M/Delta))<1e-12
 ev,V=eigh(H)
 assert ev[3]>=Delta-1e-9 and ev[2]<=1+1e-10
 # Exact direct rotation in the selector-return space; avoids arbitrary phase mixing.
 U0,_=polar(V[:3,:3]);Hex=U0@np.diag(ev[:3])@U0.conj().T
 def invariant(H):
  E,U=eigh(H);den=np.prod([E[j]-E[i] for i,j in [(0,1),(0,2),(1,2)]])
  I=float(np.imag(H[0,1]*H[1,2]*H[2,0]));return I,float(I/den),E
 I,J,E=invariant(Eff);Iex,Jex,Eex=invariant(Hex)
 assert abs(I-5/3*aa*bb*(aa-1))<1e-10
 # Ground selection check via Schur complement at k=0 ground.
 return dict(k=k,a=aa,d=dd,b=bb,energy=ev[:3].tolist(),leading_energy=E.tolist(),J=J,J_exact=Jex,triangle=I,triangle_exact=Iex,high_gap=float(ev[3]-ev[2]),direct_rotation_error=float(np.linalg.norm(Hex-Eff)),selector_ground_probability=float(np.linalg.norm(V[:3,0])**2)),H,Eff
controls=[]
for Delta in [10.,30.,100.,1000.]:
 for g0,h0 in [(1.,.5),(1.,1.),(.2,1.),(1.,2.),(2.,1.)]:
  g=g0*np.sqrt(Delta/2);h=h0*np.sqrt(Delta/2)
  rr=[];HH=[]
  for k in [0,1,2]:
   x,H,Eff=block(g,h,Delta,k);rr.append(x);HH.append(H)
  assert np.linalg.norm(HH[1].conj()-HH[2])<1e-12
  assert abs(rr[1]['J_exact']+rr[2]['J_exact'])<1e-10
  assert abs(rr[1]['energy'][0]-rr[2]['energy'][0])<1e-10
  assert rr[1]['energy'][0]<=rr[0]['energy'][0]+1e-10
  # Real 27D parent, actual Fourier diagonalization check.
  m1=np.kron(np.eye(3),g*B)+np.kron(Xclock,h*D)
  m2=np.kron(np.eye(3),g*B)-np.kron(Xclock.T,h*D)
  m=np.vstack([m1,m2]);HR=np.block([[np.kron(np.eye(3),B),m.T],[m,Delta*np.eye(18)]])
  assert np.max(abs(np.linalg.eigvalsh(HR)-np.sort(np.concatenate([np.linalg.eigvalsh(H) for H in HH]))))<1e-9
  controls.append(dict(Delta=Delta,g0=g0,h0=h0,orientation_energy_gain=rr[0]['energy'][0]-rr[1]['energy'][0],sectors=rr))
# Full 729D physical tensor matrix check, at one setting.
g=3.;h=2.;Delta=20.
m1=np.kron(np.eye(3),g*Bfull.real)+np.kron(Xclock,h*Dfull.real)
m2=np.kron(np.eye(3),g*Bfull.real)-np.kron(Xclock.T,h*Dfull.real)
m=np.vstack([m1,m2]);Hphys=np.block([[np.kron(np.eye(3),Bfull.real),m.T],[m,Delta*np.eye(486)]])
W=np.kron(np.eye(9),P)
Hp=W.T@Hphys@W
assert np.linalg.norm(Hphys@W-W@Hp)<1e-11
# exact orientation kernel check in symbolic B basis; strict orientation gain follows if ground can't lie there.
K=sy.I*(Ds*Bs-Bs*Ds);v=K.nullspace()[0];C=Bs+a*Bs**2+z*Ds**2
r=sy.simplify(C*v)
condition=sy.simplify(r.cross(v))
print('kernel',v,'condition',condition,file=__import__('sys').stderr)
# CP-odd hierarchy without setting a small observed number: small ratio g0 at h0=1.
hierarchy=[]
for g0 in [1.,.3,.1,.03,.01,.003,.001]:
 h0=1.;aa=-g0*g0;dd=-1.;bb=np.sqrt(3)/2*g0
 He=B+aa*B@B+dd*D@D+bb*A;E=np.linalg.eigvalsh(He);E0=np.linalg.eigvalsh(He-bb*A)
 I=np.imag(He[0,1]*He[1,2]*He[2,0]);J=I/np.prod([E[j]-E[i] for i,j in [(0,1),(0,2),(1,2)]])
 hierarchy.append(dict(g0=g0,leading_J=float(J),leading_J_over_g0cubed=float(J/g0**3),orientation_gain=float(E0[0]-E[0]),gain_over_g0squared=float((E0[0]-E[0])/g0**2),leading_gap_ratio=float((E[1]-E[0])/(E[2]-E[1]))))
print(json.dumps(dict(hierarchy=hierarchy,spin_singlet_dim=3,physical_dim=729,compact_B=target.tolist(),orientation_kernel=[str(x) for x in v],kernel_eigenvector_condition=[str(x) for x in condition],controls=controls,scope='actual spin1 selector exchange, real clock, effective mixing invariant; no physical CKM or mass fit'),indent=2))
