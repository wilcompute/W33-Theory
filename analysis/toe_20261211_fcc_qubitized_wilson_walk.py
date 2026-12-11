"""Strictly local qubitization of FCC Wilson symbol.
One zero-momentum Dirac point in each selected quasienergy window;
not a single chiral Weyl fermion or local removal of all ancillary bands."""
import numpy as np,itertools as it
from scipy.linalg import block_diag
R=np.array([np.eye(3,dtype=int)[i]+e*np.eye(3,dtype=int)[j] for i,j in it.combinations(range(3),2) for e in [-1,1]])
B=np.array([[0,1,1],[1,0,1],[1,1,0]])
X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1]);I=np.eye(2)
A=[np.kron(X,s) for s in [X,Y,Z]];beta=np.kron(Z,I);I4=np.eye(4)
lam=.75
# H=sum_j a_j (V_j+V_j^dag)/2; V_j=e^(i k.r n) times Hermitian
# unitary (or -i times it for sine). Each pair is a local Hermitian involution.
terms=[(lam*6*(2/3)/(2*np.sqrt(6)),np.zeros(3,int),beta)]
for r in R:
 g=sum(x*a for x,a in zip(r,A))/np.sqrt(2)
 for n,c in [(1,75/64),(3,-25/384),(5,3/640)]:
  terms.append((abs(c)*np.sqrt(2)/4,n*r,-1j*np.sign(c)*g))
 # 2/3-cos t+cos³t/3 = 2/3 -3cos t/4+cos3t/12
 for n,c in [(1,-3/4),(3,1/12)]:
  terms.append((lam*abs(c)/(2*np.sqrt(6)),n*r,np.sign(c)*beta))
alpha=sum(a for a,r,g in terms)
# Include 2-dimensional orientation for each term. SELECT maps + to - with V
# and - to + with V†, squares to I; uniform weighted PREP.
n=len(terms);v=np.repeat(np.sqrt(np.array([a for a,r,g in terms])/(2*alpha)),2)
P=np.kron(v[:,None],I4);F=2*P@P.T-np.eye(8*n)
def model(k,full=False):
 H=np.zeros((4,4),complex);blocks=[]
 for a,r,g in terms:
  V=np.exp(1j*r@k)*g;H+=a*(V+V.conj().T)/2
  if full:blocks.append(np.block([[np.zeros((4,4)),V],[V.conj().T,np.zeros((4,4))]]))
 if not full:return H
 S=block_diag(*blocks);W=F@S
 assert np.allclose(P.T@S@P,H/alpha)
 assert np.allclose(W.conj().T@W,np.eye(len(W)))
 return H,W,S
def expected(k):
 t=R@k;u=np.sin(t);c=np.cos(t);p=R.T@(u*(1+u*u/6+3*u**4/40))/4
 w=lam*np.sum(2/3-c+c**3/3)/(2*np.sqrt(6))
 return sum(a*b for a,b in zip(A,p))+beta*w
rng=np.random.default_rng(12883)
for k in [np.zeros(3),np.array([.2,.3,.5]),np.array([1.,2.,3.])]:
 H,W,S=model(k,True);assert np.allclose(H,expected(k))
 e,U=np.linalg.eigh(H);ev=np.linalg.eigvals(W)
 # On span(P psi,S P psi), W=[[2h,1],[-1,0]] in nonorthogonal basis.
 for j,h in enumerate(e/alpha):
  a=P@U[:,j];b=S@a
  assert np.allclose(W@a,2*h*a-b) and np.allclose(W@b,a)
  assert min(abs(ev-np.exp(1j*np.arccos(h))))<1e-9
  assert min(abs(ev-np.exp(-1j*np.arccos(h))))<1e-9
 active=np.column_stack([P,S@P]);assert np.linalg.matrix_rank(active)==8
 assert sum(abs(ev.imag)>1e-8)==8
 print('k',k,'H eigenvalues',e,'active phases',np.angle(ev[abs(ev.imag)>1e-8]),flush=True)
for th in it.product([0,np.pi],repeat=3):
 k=np.linalg.solve(B.T,th);H=model(k);E=np.linalg.norm(H,2)
 if any(th):assert E>0
 else:assert E<1e-12
 print('TRIM',th,'distance from reference pi/2',np.arcsin(E/alpha))
# Strict locality: reflection on coin onsite; S shifts at most 5 roots.
# Reference pi/2 and -pi/2 each carries 4 active eigenvectors at Gamma;
# all other momenta gapped by W(k)>0, flat bands at 0,pi.
# Common free scalar recurrence after demodulation: cos delta = sqrt(1-E²/alpha²).
# Polynomial two-step shifted phase cos(2delta)=1-2E²/alpha²;
# no extra zero except Gamma, but degeneracies at pi if E=alpha excluded.
maxE=max(np.linalg.norm(model(np.linalg.solve(B.T,t)),2) for t in rng.uniform(-np.pi,np.pi,(400,3)))
assert maxE<alpha
print('LCU terms',n,'coin dimension',8*n,'alpha',alpha,'max sampled E',maxE,'strict shift radius',5*np.sqrt(2))
print('PASS strict local Dirac dilation, shared two-step scalar dispersion; +/-pi/2 windows and nonlocal spectral selection remain')
