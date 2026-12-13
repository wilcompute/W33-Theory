"""Three-dimensional BCC H27 quantum-link simulator, mobile color and metric qubit."""
import numpy as np,itertools as it,json
from pathlib import Path
from scipy.linalg import eigh
# Three noncoplanar BCC plaquettes sharing one tetrahedral-direction edge.
b=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
pos=np.vstack([np.zeros(3,int),b,b[0]+b[1:]])
tree=[(0,i) for i in range(1,5)]+[(1,i) for i in range(5,8)]
chords=[(i+2,i+5) for i in range(3)]
assert len(tree)==7 and len(chords)==3
assert all(np.all(abs(pos[i]-pos[j])==1) for i,j in tree+chords)
normals=np.cross(b[0],b[1:]);assert np.linalg.matrix_rank(normals)==2
# Planes distinct; entire cluster spans R3 (common line implies normals rank2).
assert np.linalg.matrix_rank(pos)==3
H=list(it.product(range(3),repeat=3));idx={h:i for i,h in enumerate(H)}
def mul(g,h):
 a,b,d=g;c,e,f=h;return ((a+c+b*f-d*e)%3,(b+e)%3,(d+f)%3)
def inv(g):return tuple(-x%3 for x in g)
om=np.exp(2j*np.pi/3);X=np.roll(np.eye(3),1,axis=0);Z=np.diag([1,om,om*om])
def rho(g):
 a,b,d=g;return om**((a+2*b*d)%3)*np.linalg.matrix_power(X,b)@np.linalg.matrix_power(Z,d)
R=np.array([rho(g) for g in H])
assert all(np.allclose(R[idx[mul(g,h)]],R[i]@R[j]) for i,g in enumerate(H) for j,h in enumerate(H))
conj=np.array([[idx[mul(mul(h,g),inv(h))] for g in H]for h in H])
central=np.array([sum(mul(g,h)==mul(h,g) for h in H) for g in H])
assert sorted(set(central))==[9,27]
pure=int(sum(int(c)**3 for c in central)//27)
matterdim=int(round(sum(int(c)**3*abs(np.trace(R[i]))**2 for i,c in enumerate(central))/27))
assert pure==2835 and matterdim==19683
# Gauge-fixed state: metric qubit, mobile fundamental location, 3 holonomies,
# mobile fundamental color and static antifundamental color. Residual conjugation.
shape=(2,8,27,27,27,3,3)
psi=np.zeros(shape,complex);psi[:,0,0,0,0]=np.eye(3)/np.sqrt(6)
assert abs(np.vdot(psi,psi)-1)<1e-12
def gauge_error(psi):
 res=[]
 for h in [(0,1,0),(0,0,1)]:
  j=idx[h];p=conj[idx[inv(h)]]
  u=np.take(np.take(np.take(psi,p,axis=2),p,axis=3),p,axis=4)
  u=R[j]@u@R[j].conj().T
  res.append(float(np.linalg.norm(u-psi)))
 return max(res)
def hop(s,u,v,theta,U=None):
 a=s[u].copy();b=s[v].copy();c=np.cos(theta);d=-1j*np.sin(theta)
 if U is None:s[u]=c*a+d*b;s[v]=c*b+d*a
 else:s[u]=c*a+d*(U.conj().swapaxes(-1,-2)@b);s[v]=c*b+d*(U@a)
def step(psi):
 for z in range(2):
  s=psi[z];alpha=.19+.13*z;beta=.27-.09*z;theta=.23+.1*z
  # electric projector onto uniform link state, magnetic class potential
  for j in range(3):
   ax=1+j;s+=(np.exp(-1j*alpha)-1)*s.mean(axis=ax,keepdims=True)
   sh=[1]*6;sh[ax]=27
   s*=np.exp(-1j*beta*(1-np.trace(R,axis1=1,axis2=2).real/3)).reshape(sh)
  for u,v in tree:hop(s,u,v,theta)
  for j,(u,v) in enumerate(chords):
   sh=[1]*5;sh[j]=27;sh[-2:]=[3,3]
   hop(s,u,v,theta,R.reshape(sh))
 # Quantum metric update, controlled couplings followed by a metric rotation.
 a=psi[0].copy();b=psi[1].copy();psi[0]=np.cos(.17)*a-np.sin(.17)*b;psi[1]=np.sin(.17)*a+np.cos(.17)*b
 return psi
# Native exact single-erasure recovery of metric qubit as subcode of 4-level block.
P=np.eye(9)-np.ones((9,9))/9;Q=np.linalg.qr(np.eye(9)[:,:8]-np.eye(9)[:,8,None])[0]
I=np.eye(64);swap=I.reshape(8,8,8,8).transpose(1,0,2,3).reshape(64,64)
g=np.eye(8).ravel();Q1=np.outer(g,g)/8
T=np.einsum('ia,ib,ic->abc',Q,Q,Q).reshape(64,8);Q8=T@np.linalg.inv(T.T@T)@T.T
enc=np.stack([Q1.ravel(),Q8.ravel()/np.sqrt(8)],axis=-1).reshape(8,8,8,8,2)
def recovery(psi,i):
 # compress environment to exact Schmidt reference of rank<=2.
 flat=psi.reshape(2,-1);G=flat@flat.conj().T
 ev,V=eigh(G);amp=(V*np.sqrt(np.maximum(ev,0)))@V.conj().T
 A=np.moveaxis(enc,i,0).reshape(8,512,2);W=A.transpose(1,2,0).reshape(512,16)*np.sqrt(8)
 assert np.max(abs(W.conj().T@W-np.eye(16)))<1e-12
 phys=np.einsum('epl,lr->epr',A,amp)
 dec=np.einsum('pa,epr->ear',W.conj(),phys).reshape(8,2,8,2)
 rho=np.einsum('elkr,emks->lrms',dec,dec.conj()).reshape(4,4)
 return float(np.linalg.norm(rho-np.outer(amp.ravel(),amp.ravel().conj())))
rows=[]
for j in range(4):
 step(psi);norm=float(np.vdot(psi,psi).real);ge=gauge_error(psi);er=recovery(psi,j)
 assert abs(norm-1)<1e-12 and ge<1e-12 and er<1e-12
 flat=psi.reshape(2,-1);e=eigh(flat@flat.conj().T,eigvals_only=True);entropy=float(-sum(x*np.log2(x) for x in e if x>1e-14))
 prob=np.sum(abs(psi)**2,axis=(0,2,3,4,5,6))
 rows.append(dict(step=j+1,normalization=norm,gauge_residual=ge,metric_erasure_recovery_residual=er,metric_environment_entropy_bits=entropy,mobile_site_probabilities=prob.tolist()))
 print(rows[-1],flush=True)
assert rows[-1]['metric_environment_entropy_bits']>1e-4
out=dict(BCC_sites=pos.tolist(),tree_edges=tree,chord_edges=chords,cycle_rank=3,finite_gauge_group_order=27,
 pure_gauge_invariant_dimension=pure,matter_pair_invariant_dimension_per_location=matterdim,physical_dimension_with_mobile_location_and_metric=2*8*matterdim,
 gauge_fixed_simulated_dimension=int(np.prod(shape)),rows=rows,
 scope='Finite non-Abelian H27 lattice gauge comparator, spanning-tree gauge fixed with exact residual Gauss invariance. One mobile fundamental fermion and fixed conjugate source; no many-fermion exchange in one-particle sector. Metric is supplied control qubit with dynamical rotation, not Einstein backreaction. Known single-carrier erasure ideal recovery on compressed Schmidt reference; no circuit-level noisy implementation, non-Abelian continuum SU3 or gravitational helicities.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_H27_quantum_links_metric.json').write_text(json.dumps(out,indent=2))
