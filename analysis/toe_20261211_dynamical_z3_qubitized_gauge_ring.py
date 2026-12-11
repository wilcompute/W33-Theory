"""Dynamical Z3 gauge ring: exact Gauss projection and compressed
qubitized update, including noncommuting electric and hopping terms.
One spatial direction control, not an interacting 3D chiral gauge QCA."""
import numpy as np,itertools as it
from scipy.linalg import block_diag,eigh
N=3;w=np.exp(2j*np.pi/3);cfg=list(it.product(range(3),repeat=N))
basis=[(a,x) for a in cfg for x in range(N)];idx={z:i for i,z in enumerate(basis)};n=len(basis)
def mat(fn):
 M=np.zeros((n,n),complex)
 for j,(a,x) in enumerate(basis):
  b,y,z=fn(a,x);M[idx[b,y],j]=z
 assert np.allclose(M.conj().T@M,np.eye(n))
 return M
T=mat(lambda a,x:(a,(x+1)%N,w**a[x]))
def gauge(g):
 return mat(lambda a,x:(tuple((a[j]+g[(j+1)%N]-g[j])%3 for j in range(N)),x,w**(g[x]-g[0])))
Gs=[gauge(g) for g in cfg];Pg=sum(Gs)/len(Gs);assert np.allclose(Pg@Pg,Pg) and np.allclose(Pg,Pg.conj().T)
e,Q=eigh(Pg);Q=Q[:,e>.5];assert Q.shape[1]==9
E=[]
for j in range(N):
 E.append(mat(lambda a,x:(tuple((a[k]+int(k==j))%3 for k in range(N)),x,1)))
B=np.diag([w**sum(a) for a,x in basis])
for M in [T,*E,B]:assert all(np.allclose(M@g,g@M) for g in Gs)
assert np.linalg.norm(E[0]@T-T@E[0])>1
T=Q.conj().T@T@Q;E=[Q.conj().T@x@Q for x in E];B=Q.conj().T@B@Q
print('Gauss invariant matter/link dimension',Q.shape[1],'from',n)
X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1]);I=np.eye(2)
gamma=np.kron(X,X);beta=np.kron(Z,I);I4=np.eye(4)
# axial improved sine and quartic Wilson mass, electric and magnetic
# gauge Hamiltonians. Each matrix coefficient of a unitary T is grouped.
K=[(.5*(.75*2/3)*beta,None)]
for j,b,a in [(1,75/64,-.75*3/4),(3,-25/384,.75/12),(5,3/640,0)]:
 K.append(((a*beta-1j*b*gamma)/2,np.linalg.matrix_power(T,j)))
for M in E:K.append((-.12*I4,M))
K.append((-.08*I4,B))
P=[];S=[];alpha=0;d=Q.shape[1];H=np.zeros((4*d,4*d),complex)
for a,M in K:
 if M is None:
  s=np.linalg.norm(2*a,2);P.append(np.sqrt(s)*I4);S.append(np.kron(2*a/s,np.eye(d)));alpha+=s
  H+=np.kron(2*a,np.eye(d))
 else:
  u,s,v=np.linalg.svd(a);p=np.sqrt(s)[:,None]*u.conj().T;q=np.sqrt(s)[:,None]*v
  R=p.conj().T@p+q.conj().T@q;z=np.trace(R).real/4
  assert np.allclose(R,z*I4);alpha+=z;P.extend([p,q])
  M=np.kron(I4,M);O=np.zeros_like(M);S.append(np.block([[O,M],[M.conj().T,O]]))
  H+=np.kron(a,M[:d,:d])+np.kron(a.conj().T,M[:d,:d].conj().T)
P=np.kron(np.vstack(P)/np.sqrt(alpha),np.eye(d));S=block_diag(*S)
assert np.allclose(P.conj().T@P,np.eye(4*d)) and np.allclose(S@S,np.eye(len(S)))
assert np.allclose(P.conj().T@S@P,H/alpha)
W=(2*P@P.conj().T-np.eye(len(S)))@S
assert np.allclose(W.conj().T@W,np.eye(len(W)))
e,V=eigh(H)
for j,h in enumerate(e/alpha):
 a=P@V[:,j];b=S@a;assert np.allclose(W@a,2*h*a-b) and np.allclose(W@b,a)
print('physical H dimension',len(H),'unitary dimension',len(W),'alpha',alpha,'spectrum extremes',e[[0,-1]])
print('electric/hopping commutator norm',np.linalg.norm(sum(E)+sum(a.conj().T for a in E) @ np.eye(d) if False else (sum(E)+sum(a.conj().T for a in E))@T-T@(sum(E)+sum(a.conj().T for a in E))))
print('PASS dynamical finite gauge physical subspace and exact unitary spectral lift')
