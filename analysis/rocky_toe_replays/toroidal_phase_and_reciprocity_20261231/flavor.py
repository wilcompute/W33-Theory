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
# Real intercell matching spin exchanges on three tetrahedral vertices.
# Define projected rank-3 tensors with exact singlet projection, verify first/second/third.
from scipy.sparse import csr_matrix,kron,eye
from scipy.sparse.linalg import eigsh
from scipy.linalg import eigh
Sp=[S[i] for i in range(3)]
def projected(A):return P.conj().T@A@P
W2=np.zeros((9,9),complex);W3=np.zeros((9,9),complex);distinct=np.zeros((9,9),complex)
for i,j in it.product(range(3),repeat=2):
 for aa,bb in it.product(range(3),repeat=2):
  X=projected(Sp[i][aa]@Sp[j][bb]);W2+=np.kron(X,X)
for i,j,k in it.product(range(3),repeat=3):
 for aa,bb,cc in it.product(range(3),repeat=3):
  X=projected(Sp[i][aa]@Sp[j][bb]@Sp[k][cc]);add=np.kron(X,X);W3+=add
  if len({i,j,k})==3:distinct+=add
assert np.linalg.norm(distinct-np.kron(A,A))<1e-10
assert np.linalg.norm(W2-W2.conj().T)<1e-10 and np.linalg.norm(W3-W3.conj().T)<1e-10
# For selected local virtual ground eigenstates, conjugate sectors are generated in real parent.
g0=h0=1.;aa=-g0*g0;z=-h0*h0;b=np.sqrt(3)/2*g0*h0
H=B+aa*B@B+z*D@D+b*A
ev,U=eigh(H);vp=U[:,0];vm=vp.conj();assert abs(np.vdot(vp,A@vp).real)>1e-5
sc=[]
for va,vb in [(vp,vp),(vp,vm),(vm,vm)]:
 v=np.kron(va,vb)
 sc.append(dict(E2=float(-np.vdot(v,W2@v).real/2),E3=float(np.vdot(v,W3@v).real/4),distinct_E3=float(np.vdot(v,distinct@v).real/4),chiA=float(np.vdot(va,A@va).real),chiB=float(np.vdot(vb,A@vb).real)))
assert abs(sc[0]['E2']-sc[1]['E2'])<1e-10
assert abs((sc[0]['E3']-sc[1]['E3'])-(sc[0]['distinct_E3']-sc[1]['distinct_E3']))<1e-10
# Actual full 81^2 spin pair flattened local selected states, exact over spin DOFs.
# H_s=Delta_s(I-|psi><psi|), with both k± retained as separate orientation sectors.
V2=sum(kron(csr_matrix(Sp[i][a]),csr_matrix(Sp[i][a]),format='csr') for i in range(3) for a in range(3))
I81=eye(81,format='csr');exact=[]
for Delta_s in [1.,10.]:
 for J in [.005,.02,.1,.3,1.,3.]:
  row=[]
  for va,vb in [(vp,vp),(vp,vm)]:
   va=P@va;vb=P@vb;pa=csr_matrix(np.outer(va,va.conj()));pb=csr_matrix(np.outer(vb,vb.conj()))
   HH=Delta_s*(2*eye(81*81,format='csr')-kron(pa,I81,format='csr')-kron(I81,pb,format='csr'))+J*V2
   init=np.kron(va,vb)
   E,v=eigsh(HH,k=1,which='SA',v0=init,tol=1e-10);res=float(np.linalg.norm(HH@v[:,0]-E[0]*v[:,0]))
   row.append(dict(E=float(E[0]),overlap=float(abs(np.vdot(init,v[:,0]))**2),residual=res))
  pred=(sc[0]['E3']-sc[1]['E3'])*J**3/Delta_s**2
  exact.append(dict(Delta_s=Delta_s,J=J,same=row[0],opposite=row[1],same_minus_opposite=row[0]['E']-row[1]['E'],cubic_prediction=pred))
  print('flat',Delta_s,J,row[0]['E']-row[1]['E'],pred,flush=True,file=__import__('sys').stderr)
# Now remove spectral flattening: full 243-dimensional spin-selector local parent with singlet penalty.
Psing=P@P.T
def local(g0,h0,Delta,Delta_s,k):
 g=g0*np.sqrt(Delta/2);h=h0*np.sqrt(Delta/2);w=np.exp(2j*np.pi*k/3)
 m=np.vstack([g*Bfull+h*w*Dfull,g*Bfull-h*w.conjugate()*Dfull])
 HH=np.block([[Bfull,m.conj().T],[m,Delta*np.eye(162)]])+Delta_s*np.kron(np.eye(3),np.eye(81)-Psing)
 e,u=eigh(HH)
 # ground must be spin singlet, with supplied protection
 assert np.linalg.norm((np.eye(243)-np.kron(np.eye(3),Psing))@u[:,0])<1e-9
 return e,u
def response(ea,ua,eb,ub):
 e=ea[:,None]+eb[None,:]-ea[0]-eb[0];den=np.zeros_like(e);den[e>1e-9]=1/e[e>1e-9]
 matsA=[];matsB=[]
 for i in range(3):
  for a in range(3):
   op=np.kron(np.eye(3),Sp[i][a]);matsA.append(ua.conj().T@op@ua);matsB.append(ub.conj().T@op@ub)
 # V|00>, use actual complex selector and spin eigenstates
 q=sum(np.outer(a[:,0],b[:,0]) for a,b in zip(matsA,matsB))
 assert abs(q[0,0])<1e-10
 y=den*q
 E2=-np.vdot(q,y).real
 Vy=sum(a@y@b.T for a,b in zip(matsA,matsB))
 E3=np.vdot(y,Vy).real
 return float(E2),float(E3)
real=[]
for Delta in [10.,100.]:
 for Delta_s in [20.,100.,500.]:
  ep,up=local(1.,1.,Delta,Delta_s,1);em,um=local(1.,1.,Delta,Delta_s,2)
  assert np.linalg.norm(ep-em)<1e-9
  a2,a3=response(ep,up,ep,up);b2,b3=response(ep,up,em,um)
  real.append(dict(Delta=Delta,Delta_s=Delta_s,E2_same=a2,E2_opposite=b2,E3_same=a3,E3_opposite=b3,delta2=a2-b2,delta3=a3-b3))
  print('physical',Delta,Delta_s,a2-b2,a3-b3,flush=True,file=__import__('sys').stderr)
graphs=[]
for n0,edges in [(2,[(0,1)]),(3,list(it.combinations(range(3),2))),(4,list(it.combinations(range(4),2))),(5,[(i,(i+1)%5) for i in range(5)])]:
 energies=[(sum(s[i]*s[j] for i,j in edges),s) for s in it.product([-1,1],repeat=n0)]
 Eg=min(x[0] for x in energies);gs=[s for e,s in energies if e==Eg]
 graphs.append(dict(sites=n0,edges=edges,minimum=Eg,ground_count=len(gs),net_orientation_values=sorted(set(map(sum,gs)))))
print(json.dumps(dict(graphs=graphs,projected_distinct_residual=float(np.linalg.norm(distinct-np.kron(A,A))),flat_coefficients=sc,flat_exact=exact,unflattened_parent_response=real,scope='spin singlet cells and ordinary intercell Heisenberg exchange, relative orientation only, no physical CKM or gauge mass prediction'),indent=2))
