"""Native signed-root voltage cover, exact acoustic dispersion and rank-three quotient."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261212_covariant_simplex_spectrum.py').read_text(encoding='utf-8').split('\nI9=')[0])
from collections import Counter,deque
from sympy import Matrix,Rational as F
from sympy.matrices.normalforms import hermite_normal_form,smith_normal_form
from sympy.polys.domains import ZZ
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import eigsh
from fractions import Fraction
n=len(X);ri,vi=np.where(~fixed);wi=perms[ri,vi]
vol=X[vi,ri,None].astype(np.int64)*R[ri]
assert np.all(vol.sum(1)==0)
order=np.argsort(vi);adj=wi[order].reshape(n,84);V=vol[order].reshape(n,84,9)
assert np.all(V.sum(1)==0)
P=9*np.eye(9,dtype=np.int64)-np.ones((9,9),dtype=np.int64)
assert np.all(np.einsum('vki,vkj->vij',V,V)==21*P)
# fundamental cycle lattice in first eight integral coordinates
pot=np.zeros((n,9),dtype=np.int64);visited={0};q=[0]
for v in q:
 for w,a in zip(adj[v],V[v]):
  if int(w) not in visited:visited.add(int(w));q.append(int(w));pot[w]=pot[v]+a
assert len(q)==n
cycles=(pot[vi]+vol-pot[wi])
cy=np.unique(cycles[:,:8],axis=0)
H=hermite_normal_form(Matrix(cy.T.tolist()))
assert H.shape==(8,8)
# compare with native root lattice in same coordinates
HR=hermite_normal_form(Matrix(R[:,:8].T.tolist()))
assert all(x.is_Integer for x in HR.inv()*H)
idx=int(abs(H.det()/HR.det()))
# scalar adjacency and local moments; evaluate exact sixth-order acoustic expansion.
A=csr_matrix((np.ones(len(vi),dtype=np.int64),(vi,wi)),shape=(n,n))
dirs=[np.array(x,int) for x in [(1,-1,0,0,0,0,0,0,0),(1,1,-1,-1,0,0,0,0,0),(2,-1,-1,0,0,0,0,0,0),(1,1,1,1,-1,-1,-1,-1,0)]]
rows=[]
for k in dirs:
 norm2=int(k@k);z=V@k
 mom=[np.sum(z**m,axis=1) for m in range(1,7)]
 assert not mom[0].any() and np.all(mom[1]==189*norm2)
 assert np.array_equal(A@mom[2],24*mom[2])
 means=[F(int(x.sum()),n) for x in mom]
 # scalar Bloch adjacency eigenvalue lambda=84+c2*t²+c4*t⁴+c6*t⁶
 # first two derivatives constant (first zero), cubic source in eig24.
 c2=-means[1]/2;c4=means[3]/24
 corr=F(int(mom[2]@mom[2]),n*36*60)
 c6=-means[5]/720+corr
 rows.append(dict(direction=k.tolist(),norm2=norm2,c2=str(c2),c4=str(c4),c6=str(c6),cubic_correction=str(corr),normalized=[str(c2/norm2),str(c4/norm2**2),str(c6/norm2**3)]))
 for t in [.015,.03]:
  B=csr_matrix((np.exp(1j*t*(vol@k)),(vi,wi)),shape=(n,n))
  lam=eigsh(B,k=1,which='LA',return_eigenvectors=False,tol=1e-12)[0]
  approx=84+float(c2)*t*t+float(c4)*t**4+float(c6)*t**6
  assert abs(lam-approx)<1e-5
  rows[-1].setdefault('Bloch',[]).append([t,float(lam),float(lam-approx)])
assert len({tuple(row['normalized']) for row in rows})==1
# Rank-three quotient from a chosen four-subset, axes of standard A3.
T=np.zeros((3,9),dtype=np.int64)
T[:,:4]=[[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]]
assert np.array_equal(T@T.T,4*np.eye(3,dtype=np.int64))
fullH=np.vstack([np.array(H,dtype=np.int64),-np.array(H,dtype=np.int64).sum(0)])
proj=hermite_normal_form(Matrix((T@fullH).tolist()))
projroot=hermite_normal_form(Matrix((T@R.T).tolist()))
# compare to BCC lattice of triples with same parity, after dividing scale.
bcc=Matrix([[2,0,1],[0,2,1],[0,0,1]])
def bccscale(B):
 for s in range(1,100):
  if B==hermite_normal_form(s*bcc):return s
 return None
# symmetry selection: A8 permutation acts naturally, full W irreducibility.
# All group-orbit local root covariance is isotropic; martingale CLT for projected walk.
out=dict(base_vertices=n,degree=84,cycle_rank=H.rank(),cycle_lattice_HNF=np.array(H,dtype=int).tolist(),root_lattice_HNF=np.array(HR,dtype=int).tolist(),cycle_index_in_root_lattice=idx,
 cycle_distinct_vectors=len(cy),local_drift_zero=True,local_covariance_integer_root_units='9/4 I on sum-zero R9',
 local_covariance_norm2_root_units='1/4 I',acoustic_rows=rows,rank3_projection_HNF=np.array(proj,dtype=int).tolist(),projected_root_HNF=np.array(projroot,dtype=int).tolist(),projected_cycle_BCC_scale=bccscale(proj),projected_root_BCC_scale=bccscale(projroot),
 scope='signed-root voltage rule supplied from existing cubic graph; connected infinite regular cover with rank-eight deck group, diffusive scaling dimension8; rank3 quotient requires choosing four simplex labels, not spontaneously selected. Acoustic band uses supplied scalar wave equation, not gravity.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_native_voltage_spacetime.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
