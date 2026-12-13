"""Frame-tunable exactly unitary BCC quantum walk and protected rail compilation."""
import numpy as np,itertools as it,json
from pathlib import Path
X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]],complex);Z=np.diag([1.,-1.]).astype(complex)
sig=np.array([X,Y,Z]);I=np.eye(2,dtype=complex)
B=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)
assert np.array_equal(B.T@B,4*np.eye(3))
def axes(E):
 out=[]
 for b in B:
  u=E@b/8
  assert u@u<1
  a=np.eye(3)[np.argmin(abs(u))]
  v=np.cross(u,a);v=v/np.linalg.norm(v)*np.sqrt(1-u@u)
  out.extend([u+v,u-v])
 N=np.array(out)
 assert np.allclose(np.sum(N**2,axis=1),1)
 assert np.allclose(N.T@np.repeat(B,2,axis=0),E)
 return N
BB=np.repeat(B,2,axis=0)
def U(k,E):
 out=I.copy()
 for b,n in zip(BB,axes(E)):
  t=b@k;out=(np.cos(t)*I-1j*np.sin(t)*np.einsum('i,ijk->jk',n,sig))@out
 return out
E=np.diag(np.sqrt([.967857142857,1,1.032142857143]))
rng=np.random.default_rng(441)
for k in rng.normal(size=(40,3)):
 u=U(k,E);assert np.max(abs(u.conj().T@u-I))<1e-13
# Exact principal symbol with independently chosen frame, not tuning root weights.
der=[]
for i in range(3):
 d=(U(np.eye(3)[i]*1e-6,E)-U(-np.eye(3)[i]*1e-6,E))/(2e-6)
 der.append([(np.trace(1j*d@s)/2).real for s in sig])
assert np.max(abs(np.array(der).T-E))<1e-9
# Chern on a subdivided octahedron enclosing the origin.
def normalize(v):return v/np.linalg.norm(v)
tri=[]
for ss in it.product([-1,1],repeat=3):
 a,b,c=np.diag(ss)
 if np.linalg.det(np.array([a,b,c]))<0:b,c=c,b
 tri.append((a,b,c))
for _ in range(4):
 temp=[]
 for a,b,c in tri:
  d,e,f=normalize(a+b),normalize(b+c),normalize(c+a)
  temp.extend([(a,d,f),(d,b,e),(f,e,c),(d,e,f)])
 tri=temp
def spin(k):
 ev,V=np.linalg.eig(U(.03*k,E));return V[:,np.argmin(ev.imag)]
flux=0
for a,b,c in tri:
 u,v,w=map(spin,[a,b,c]);flux+=np.angle(np.vdot(u,v)*np.vdot(v,w)*np.vdot(w,u))
chern=flux/(2*np.pi)
assert abs(abs(chern)-1)<1e-10
# Other explicit nodes: because each shift is paired, translations preserve
# even/odd BCC sublattice and U(k+pi e_i)=U(k).
nodes=[]
for k in it.product([0,np.pi/2],repeat=3):
 if round(sum(k)/(np.pi/2))%2:continue
 k=np.array(k);assert np.max(abs(U(k,E)-I))<1e-12
 J=[]
 for j in range(3):
  d=(U(k+np.eye(3)[j]*1e-6,E)-U(k-np.eye(3)[j]*1e-6,E))/(2e-6)
  J.append([(np.trace(1j*d@s)/2).real for s in sig])
 assert np.max(abs(np.array(J).T-E))<1e-8
 nodes.append((k/(np.pi/2)).round().astype(int).tolist())
# Inhomogeneous frames, exact unitary product C(x) S_b C(x)^dagger.
L=8;pos=np.array([x for x in it.product(range(L),repeat=3) if x[0]%2==x[1]%2==x[2]%2])
index={tuple(x):i for i,x in enumerate(pos)};N=len(pos)
Es=[np.diag(np.sqrt([1+.2*np.cos(2*np.pi*x[2]/L),1-.2*np.cos(2*np.pi*x[2]/L),1])) for x in pos]
Ax=np.array([axes(e) for e in Es]);coins=[]
for j in range(8):
 cs=[]
 for n in Ax[:,j]:
  vals,V=np.linalg.eigh(np.einsum('i,ijk->jk',n,sig));C=V[:,::-1]
  assert np.allclose(C@Z@C.conj().T,np.einsum('i,ijk->jk',n,sig));cs.append(C)
 coins.append(np.array(cs))
def shift(psi,j,reverse=False):
 C=coins[j];b=BB[j].astype(int)*(-1 if reverse else 1)
 y=np.einsum('vji,vj->vi',C.conj(),psi)
 pp=[index[tuple((x-b)%L)] for x in pos];mm=[index[tuple((x+b)%L)] for x in pos]
 z=np.column_stack([y[pp,0],y[mm,1]])
 return np.einsum('vij,vj->vi',C,z)
psi=rng.normal(size=(N,2))+1j*rng.normal(size=(N,2));psi/=np.linalg.norm(psi)
z=psi.copy()
for j in range(8):z=shift(z,j)
assert abs(np.linalg.norm(z)-1)<1e-13
for j in reversed(range(8)):z=shift(z,j,True)
rev=float(np.linalg.norm(z-psi));assert rev<1e-13
# Rail shift compilation: on-site swap followed by disjoint cross-rail swaps.
for b in B.astype(int):
 rail=np.arange(2*N).reshape(N,2);a=rail[:,::-1].copy()
 for i,x in enumerate(pos):
  j=index[tuple((x+b)%L)]
  a[j,0],a[i,1]=a[i,1],a[j,0]
 pp=[index[tuple((x-b)%L)] for x in pos];mm=[index[tuple((x+b)%L)] for x in pos]
 assert np.array_equal(a,np.column_stack([rail[pp,0],rail[mm,1]]))
out=dict(tetrahedral_directions=B.astype(int).tolist(),frame=E.tolist(),principal_frame_error=float(np.max(abs(np.array(der).T-E))),
 Chern_number=float(chern),sphere_triangles=len(tri),explicit_additional_same_chirality_nodes_mod_pi=nodes,
 finite_BCC_sites=N,inhomogeneous_reversal_residual=rev,
 exact_conditional_shift_swap_compilation=True,logical_depth='8 substeps; each has on-site coin, rail swaps in two disjoint layers, inverse coin',
 limitation='Even number of shifts decouples two simple cubic sublattices; four explicit same-handed zero nodes mod pi imply additional compensating Weyl nodes elsewhere. Full node census not done.',
 scope='Exact single-particle unitary, engineered principal frame equals sqrt of scalar metric. Inhomogeneous coins introduce lower-order connections not demonstrated Levi-Civita. Encoded rail compilation is exact at abstract logical-gate level; no hardware noise, fermionic many-body locality or autonomous recovery proof. Frame choice supplied, not forced by Pin transport.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_tunable_frame_QCA.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
