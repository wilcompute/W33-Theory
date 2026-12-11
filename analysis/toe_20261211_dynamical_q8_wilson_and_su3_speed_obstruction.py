"""Dynamical Q8 (finite SU2 subgroup) gauge links with axial Wilson fermion.
Exact Gauss projection and dynamical electric transitions on two-site ring.
This is finite subgroup control, not full continuous SU2 Yang-Mills.
Also gives explicit SU3 static background obstruction to a free derivative bound.
"""
import numpy as np,itertools as it
from scipy.sparse import coo_matrix,eye,kron,diags
from scipy.linalg import eigh
X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1]);I=np.eye(2)
Q=[I,-I,1j*X,-1j*X,1j*Y,-1j*Y,1j*Z,-1j*Z]
def find(a):return next(i for i,b in enumerate(Q) if np.array_equal(a,b))
mul=np.array([[find(a@b) for b in Q] for a in Q]);inv=[find(a.conj().T) for a in Q]
assert all(np.isclose(np.linalg.det(a),1) for a in Q)
assert mul[2,6]!=mul[6,2]
states=list(it.product(range(2),range(8),range(8),range(2),range(2)))
idx={a:i for i,a in enumerate(states)};N=len(states)
def make(entries):
 rows=[];cols=[];vals=[]
 for i,v in enumerate(states):
  for w,a in entries(v):
   if a:rows.append(idx[w]);cols.append(i);vals.append(a)
 return coo_matrix((vals,(rows,cols)),shape=(N,N)).tocsr()
# U_i maps color at head -> tail, forward hopping uses U_i^dag.
def hop(v):
 p,u,w,a,b=v
 for c in range(2):yield (1-p,u,w,c,b),Q[[u,w][p]].conj().T[c,a]
S=make(hop);assert np.linalg.norm((S.conj().T@S-eye(N)).data)<1e-12
# Local gauge U_i -> g_i U_i g_(i+1)^dag, fundamental particle g_p,
# antifundamental spectator at vertex 0 transforms g_0^*.
def gauss(g,h):
 def f(v):
  p,u,w,a,b=v
  u1=mul[mul[g,u],inv[h]];w1=mul[mul[h,w],inv[g]]
  for c,d in it.product(range(2),repeat=2):
   yield (p,u1,w1,c,d),Q[[g,h][p]][c,a]*Q[g].conj()[d,b]
 return make(f)
P=sum(gauss(g,h) for g,h in it.product(range(8),repeat=2))/64
assert np.linalg.norm((P@P-P).data)<1e-12 and np.linalg.norm((P-P.conj().T).data)<1e-12
assert np.linalg.norm((P@S-S@P).data)<1e-12
ev,V=eigh(P.toarray());V=V[:,ev>.5];print('Q8 link+matter basis',N,'Gauss-invariant rank',V.shape[1])
# Electric averaging on each link is a central projector. Dynamics changes
# link configurations and commutes with every local gauge transformation.
def electric(link):
 def f(v):
  p,u,w,a,b=v
  for g in range(8):
   yield (p,mul[g,u],w,a,b) if link==0 else (p,u,mul[g,w],a,b),1/8
 return eye(N)-make(f)
E=electric(0)+electric(1);M=diags([1-np.trace(Q[u]@Q[w]).real/2 for p,u,w,a,b in states])
assert np.linalg.norm((P@E-E@P).data)<1e-12 and np.linalg.norm((P@M-M@P).data)<1e-12
assert np.linalg.norm((E@M-M@E).data)>1
def red(A):return V.conj().T@(A@V)
Sr=red(S);Er=red(E);Mr=red(M);n=Sr.shape[0]
assert np.allclose(Sr.conj().T@Sr,np.eye(n))
def Dfun(S):
 return sum(c*(np.linalg.matrix_power(S,j)-np.linalg.matrix_power(S.conj().T,j))/(2j) for c,j in zip([75/64,-25/384,3/640],[1,3,5]))
def Wfun(S):
 C=(S+S.conj().T)/2;return .75*(2*np.eye(n)/3-C+C@C@C/3)
for g in [0,.25,1.0]:
 H=np.kron(X,Dfun(Sr))+np.kron(Z,Wfun(Sr))+np.kron(I,g*Er+.3*Mr)
 vals=eigh(H,eigvals_only=True);assert np.allclose(H,H.conj().T)
 print('electric',g,'physical spinor dim',len(H),'lowest six energies',vals[:6])
# Axial infinite extension: same S in both Wilson and kinetic terms, so
# derivative squared operator is d'(argS)^2+.75² sin^6(argS)<=1
# by scalar functional calculus; E,M commute with tagged position.
# Finite ring: numerical derivative under uniform phase twist verifies norm.
eps=1e-5
def h(S):return np.kron(X,Dfun(S))+np.kron(Z,Wfun(S))
for k in np.linspace(-np.pi,np.pi,31):
 J=(h(np.exp(1j*(k+eps))*Sr)-h(np.exp(1j*(k-eps))*Sr))/(2*eps)
 assert np.linalg.norm(J,2)<=1+1e-8
print('PASS dynamical finite non-Abelian gauge control, axial tagged derivative cap')
# 3D SU3 static links: choose U_r with color 2x2 Hermitian block
# sign(n.r)*(sigma.r)^T/sqrt2 and third entry -1; det=1.
# d'(arg U)=U, w'=0 at eigenphases 0/pi. On alpha=X tensor sigma,
# X=+1 spin sector and maximally entangled spin-color pair, each active
# root contributes sqrt2/4, four roots => sqrt2.
R=np.array([np.eye(3)[i]+e*np.eye(3)[j] for i,j in it.combinations(range(3),2) for e in [-1,1]])
sig=[X,Y,Z];alph=[np.kron(X,a) for a in sig];J=np.zeros((12,12),complex);Us=[]
for r in R:
 a=sum(v*p for v,p in zip(r,sig));u=np.eye(3,dtype=complex)
 if r[0]:
  u[:2,:2]=np.sign(r[0])*a.T/np.sqrt(2);u[2,2]=-1
  assert np.isclose(np.linalg.det(u),1) and np.allclose(u@u,np.eye(3))
  J+=np.kron(sum(v*p for v,p in zip(r,alph)),u)*r[0]/4
 Us.append(u)
assert np.linalg.norm(Us[0]@Us[1]-Us[1]@Us[0])>1
ent=np.zeros(6);ent[0]=ent[4]=1/np.sqrt(2);v=np.kron(np.ones(2)/np.sqrt(2),ent)
assert np.allclose(J@v,np.sqrt(2)*v)
print('SU3 noncommuting static background derivative norm',np.linalg.norm(J,2),'witness eigenvalue sqrt2')
print('This falsifies the universal unit operator-norm derivative bound, not necessarily a band group velocity or a physical signal cone.')
