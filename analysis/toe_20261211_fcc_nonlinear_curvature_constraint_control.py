"""Nonlinear local curvature interactions on FCC with exact *linear*
first-class constraints and no extra propagating spin-two modes.
Also demonstrates failure of naive local spatial generator closure.
Not Einstein cubic vertex or nonlinear diffeomorphism algebra."""
import numpy as np,itertools as it
from scipy.linalg import null_space
from toe_20261211_fcc_staggered_polynomial_spin2 import ops
L=3;N=L**3;shape=(L,)*3
pairs=list(it.combinations_with_replacement(range(3),2))
off=np.array([(np.eye(3)[i]+np.eye(3)[j])/2 for i,j in pairs]);offv=np.eye(3)/2
th=np.array(list(it.product(2*np.pi*np.fft.fftfreq(L),repeat=3)))
ks=[];es=[];gs=[];cs=[]
for t in th:
 q,M,K,E,G,c,w=ops(t);ks.append(K);es.append(E);gs.append(1j*G);cs.append(c[None,:])
ks,es,gs,cs=map(np.array,[ks,es,gs,cs])
def realmat(sym,oi,oo):
 ni,no=len(oi),len(oo)
 X=np.eye(N*ni).reshape(*shape,ni,N*ni)
 X=np.fft.fftn(X,axes=(0,1,2)).reshape(N,ni,N*ni)
 X*=np.exp(-1j*th@oi.T)[:,:,None]
 Y=np.einsum('kij,kjn->kin',sym,X)*np.exp(1j*th@oo.T)[:,:,None]
 Y=np.fft.ifftn(Y.reshape(*shape,no,N*ni),axes=(0,1,2)).reshape(N*no,N*ni)
 assert np.max(abs(Y.imag))<1e-10
 return Y.real
K=realmat(ks,off,off);E=realmat(es,off,off);G=realmat(gs,offv,off);C=realmat(cs,off,np.zeros((1,3)))
assert np.linalg.norm(E@G)<1e-10 and np.linalg.norm(C@G)<1e-10
assert np.linalg.norm(K-K.T)<1e-10 and np.linalg.norm(E-E.T)<1e-10
# C K lies in span of G.T, check using kernel of G.T.
assert np.linalg.norm(C@K@null_space(G.T))<1e-9
means=np.tile(np.eye(6),(1,N))
Q=null_space(np.vstack([G.T,C,means]))
assert Q.shape==(6*N,2*(N-1))
Kr=Q.T@K@Q;Er=Q.T@E@Q
assert np.linalg.eigvalsh(Kr)[0]>0 and np.linalg.eigvalsh(Er)[0]>0
# diagonal E(h) components (local finite derivatives) shifted tensors
# yield real gauge-invariant coordinates; local square deformation.
idx=[6*i+j for i in range(N) for j in [0,3,5]]
D=E[idx,:];assert np.linalg.norm(D@G)<1e-10
D=D@Q;lam=.08;g=.3;gamma=.2
# Scalar control with mass1 and primitive-direction gradient; no
# claim it has same finite-k cone as graviton. Positive Hamiltonian.
F=np.eye(N)
for i,x in enumerate(it.product(range(L),repeat=3)):
 for j in range(3):
  y=list(x);y[j]=(y[j]+1)%L;k=np.ravel_multi_index(y,shape)
  v=np.eye(N)[i]-np.eye(N)[k];F+=np.outer(v,v)
def pot(h,phi):
 u=D@h;v=u+g*u*u+gamma*np.repeat(phi*phi,3)
 energy=.5*h@Er@h+.5*phi@F@phi+lam*v@v
 dh=Er@h+2*lam*D.T@(v*(1+2*g*u))
 dp=F@phi+4*lam*gamma*phi*v.reshape(N,3).sum(1)
 return energy,dh,dp
rng=np.random.default_rng(13231)
h=rng.normal(size=Q.shape[1])*.02;p=rng.normal(size=len(h))*.02
phi=rng.normal(size=N)*.03;pi=rng.normal(size=N)*.03
u=D@h
assert abs(np.sum(u**3))>1e-10 and abs(u@np.repeat(phi*phi,3))>1e-10
# Nonzero cubic terms 2 lam*g sum u³ and 2 lam*gamma sum u phi².
print('nonzero cubic grav and matter potential terms',2*lam*g*np.sum(u**3),2*lam*gamma*u@np.repeat(phi*phi,3))
def energy():return .5*p@Kr@p+.5*pi@pi+pot(h,phi)[0]
e0=energy();maxdrift=0
for _ in range(1000):
 _,a,b=pot(h,phi);p-=.001*a;pi-=.001*b
 h+=.002*(Kr@p);phi+=.002*pi
 _,a,b=pot(h,phi);p-=.001*a;pi-=.001*b
 maxdrift=max(maxdrift,abs(energy()-e0)/e0)
assert maxdrift<1e-3
print('FCC cells',N,'reduced grav oscillators',len(h),'positive kinetic/potential minima',np.linalg.eigvalsh(Kr)[0],np.linalg.eigvalsh(Er)[0],'relative energy drift',maxdrift)
# Nonlinear potential is function of E(h), hence {M,V}=0;
# {C,V}=0 since both coordinate-only. First-class constraints remain
# exactly abelian. This is higher-derivative EFT interaction, not GR.
# Naive skew site-transport generators J_ij=pi_i phi_j-pi_j phi_i
# form so(N), commutator of two incident edges creates longer edge.
P=list(it.product(range(L),repeat=3))
# choose L=5 for unambiguous length2 non-neighbor
n=5;pts=list(it.product(range(n),repeat=3));npts=len(pts);ix={v:i for i,v in enumerate(pts)}
# FCC nearest primitive differences ±e_i, ±(e_i-e_j).
steps=[tuple(np.eye(3,dtype=int)[i]) for i in range(3)]+[tuple(np.eye(3,dtype=int)[i]-np.eye(3,dtype=int)[j]) for i,j in it.combinations(range(3),2)]
edges={tuple(sorted((i,ix[tuple((np.array(x)+s)%n)]))) for i,x in enumerate(pts) for s in steps}
a,b,c=[ix[(i,0,0)] for i in range(3)]
assert (a,b) in edges and (b,c) in edges and (a,c) not in edges
def J(a,b):
 m=np.zeros((npts,npts),int);m[a,b]=1;m[b,a]=-1;return m
assert np.array_equal(J(a,b)@J(b,c)-J(b,c)@J(a,b),J(a,c))
# Graph connected, repeated brackets along paths generate all pairs.
seen={0}
while True:
 new=seen|{v for a,b in edges for u,v in [(a,b),(b,a)] if u in seen}
 if new==seen:break
 seen=new
assert len(seen)==npts
print('nearest-neighbor site generator count',len(edges),'Lie closure dimension',npts*(npts-1)//2,'explicit nonlocal bracket witness',(a,b,c))
print('PASS nonlinear curvature-only FCC control; naive site-transport generators fail local closure, Einstein algebra unresolved')
