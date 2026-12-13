"""Fermionic metric-adaptive BCC walk, gauge covariance and native block erasure recovery."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_tunable_frame_QCA.py').read_text(encoding='utf-8').split('E=np.diag')[0])
import json
from scipy.optimize import root
from collections import Counter
E=np.diag(np.sqrt([.967857142857,1,1.032142857143]));Naxes=axes(E)
rng=np.random.default_rng(71)
# quaternion U=aI-i b.sigma for efficient full-domain node search
def quat(k):
 a=1.;b=np.zeros(3)
 for d,n in zip(BB,Naxes):
  t=d@k;c=np.cos(t);v=np.sin(t)*n
  a,b=c*a-v@b,c*b+a*v+np.cross(v,b)
 return a,b
nodes=[]
for k in rng.uniform(0,np.pi,(850,3)):
 z=root(lambda k:quat(k)[1],k,tol=1e-10)
 if np.linalg.norm(quat(z.x)[1])>1e-8:continue
 p=z.x%np.pi
 if any(np.linalg.norm((p-x+np.pi/2)%np.pi-np.pi/2)<1e-5 for x in nodes):continue
 nodes.append(p)
rows=[]
for k in nodes:
 a,b=quat(k);s=int(np.sign(a))
 J=np.column_stack([(quat(k+np.eye(3)[i]*1e-5)[1]-quat(k-np.eye(3)[i]*1e-5)[1])/(2e-5) for i in range(3)])
 det=float(np.linalg.det(J)*s)
 rows.append(dict(k_over_pi=(k/np.pi).tolist(),quasienergy=0 if s==1 else 'pi',determinant=det,chirality=int(np.sign(det)) if abs(det)>1e-5 else 0))
# Finite BCC, physical mode order (site,rail), gauge-covariant conditional shift.
L=4;pos=np.array([x for x in it.product(range(L),repeat=3) if x[0]%2==x[1]%2==x[2]%2])
idx={tuple(x):i for i,x in enumerate(pos)};n=len(pos);m=2*n
U0=np.eye(m,dtype=complex);phases=rng.uniform(-np.pi,np.pi,n)
G=np.diag(np.repeat(np.exp(1j*phases),2))
def substep(j,gauged=False):
 b=BB[j].astype(int);C=np.zeros((m,m),complex);S=C.copy()
 links=link[j]
 for i,x in enumerate(pos):
  a=.15*np.cos(2*np.pi*x[2]/L)
  nvec=axes(np.diag(np.sqrt([1+a,1-a,1])))[j]
  _,V=np.linalg.eigh(np.einsum('i,ijk->jk',nvec,sig));C[2*i:2*i+2,2*i:2*i+2]=V[:,::-1]
  t=idx[tuple((x+b)%L)]
  z=links[i]* (np.exp(1j*(phases[t]-phases[i])) if gauged else 1)
  S[2*t,2*i]=z;S[2*i+1,2*t+1]=z.conjugate()
 return C@S@C.conj().T
link=np.exp(1j*rng.uniform(-np.pi,np.pi,(8,n)))
U=U0.copy();Ug=U0.copy()
for j in range(8):U=substep(j)@U;Ug=substep(j,True)@Ug
assert np.linalg.norm(Ug-G@U@G.conj().T)<1e-12
# Second quantization on two-fermion space; antisymmetry encoded in coefficient matrix.
W=rng.normal(size=(m,m))+1j*rng.normal(size=(m,m));W=W-W.T;W/=np.linalg.norm(W)
onsite=np.zeros((m,m),complex);onsite[:]=1
for i in range(n):onsite[2*i,2*i+1]=onsite[2*i+1,2*i]=np.exp(-.37j)
def evolve(W,U):
 for j in range(4):W=(U@W@U.T)*onsite
 return W
Z=evolve(W,U);Zg=evolve(G@W@G.T,Ug)
assert np.linalg.norm(Z+Z.T)<1e-12 and abs(np.linalg.norm(Z)-1)<1e-12
assert np.linalg.norm(Zg-G@Z@G.T)<1e-12
# FSWAP sign, and independent Slater determinant check.
i,j=2,7;u=U[:,i];v=U[:,j];W0=np.zeros((m,m),complex);W0[i,j]=1;W0[j,i]=-1
assert np.linalg.norm(U@W0@U.T-(np.outer(u,v)-np.outer(v,u)))<1e-12
FS=np.array([[1,0,0,0],[0,0,1,0],[0,1,0,0],[0,0,0,-1]])
assert np.array_equal(FS@FS,np.eye(4))
# Exact native block single-carrier erasure recovery on 4 logical levels.
P=np.eye(9)-np.ones((9,9))/9
Q=np.linalg.qr((np.eye(9)[:,:8]-np.eye(9)[:,8,None]))[0]
K=np.eye(64);swap=K.reshape(8,8,8,8).transpose(1,0,2,3).reshape(64,64)
S=(K+swap)/2;A=(K-swap)/2;g=np.eye(8).ravel();Q1=np.outer(g,g)/8
T=np.einsum('ia,ib,ic->abc',Q,Q,Q).reshape(64,8);Q8=T@np.linalg.inv(T.T@T)@T.T
projs=[Q1,Q8,S-Q1-Q8,A];dims=[1,8,27,28]
enc=np.stack([P.ravel()/np.sqrt(d) for P,d in zip(projs,dims)],axis=-1).reshape(8,8,8,8,4)
psi=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4));psi/=np.linalg.norm(psi)
errs=[]
for i in range(4):
 V=np.moveaxis(enc,i,0).reshape(8,512,4)
 Wrec=np.transpose(V,(1,2,0)).reshape(512,32)*np.sqrt(8)
 assert np.max(abs(Wrec.conj().T@Wrec-np.eye(32)))<1e-12
 phys=np.einsum('epl,lr->epr',V,psi)
 # trace erased carrier, decode surviving 3 carriers
 dec=np.einsum('pa,epr->ear',Wrec.conj(),phys).reshape(8,4,8,4)
 rho=np.einsum('elkr,emks->lrms',dec,dec.conj()).reshape(16,16)
 err=float(np.linalg.norm(rho-np.outer(psi.ravel(),psi.ravel().conj())))
 assert err<1e-12;errs.append(err)
out=dict(numerical_nodes=rows,node_counts_by_quasienergy_chirality={str(k):v for k,v in Counter((r['quasienergy'],r['chirality']) for r in rows).items()},
 finite_BCC_sites=n,two_fermion_dimension=m*(m-1)//2,gauge_covariance_residual=float(np.linalg.norm(Ug-G@U@G.conj().T)),
 interacting_four_steps_gauge_covariance_residual=float(np.linalg.norm(Zg-G@Z@G.T)),
 erasure_recovery_entangled_state_residuals=errs,
 independent_erasure_block_success_lower_bound='(1-p)^4+4p(1-p)^3',
 scope='Numerical node search on reduced momentum cube, not certified exhaustive. Exact free Fock lift and supplied onsite density interaction with background U1 link fields; no dynamical gauge field or anomalous chiral continuum. Native four-carrier code recovers any known single erasure including reference entanglement; no physical encoded FSWAP fault simulation or full noisy circuit threshold.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_fermionic_gauge_walk.json').write_text(json.dumps(out,indent=2))
