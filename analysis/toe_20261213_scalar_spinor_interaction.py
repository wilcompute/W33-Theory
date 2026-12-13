"""Exact local scalar-spinor interaction strengths between squared spectral bands."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_pin_exact_spectrum.py').read_text(encoding='utf-8').split('# BM on localized moments')[0])
import sympy as sp
from fractions import Fraction as F
# Prove overlap shells are exactly stabilizer orbits using adjacent swaps.
D=X.astype(np.int64)@X[0].astype(np.int64);vals=[84,24,3,0,-3,-24,-84]
stab=[]
for k in range(8):
 a=np.zeros(9,int);a[k]=3;a[k+1]=-3
 p,s=action(a);stab.append(np.array([seen[w.tobytes()] for w in X[:,p]*s]))
for val in vals:
 g=set(np.flatnonzero(D==val));q=[min(g)];seen0=set(q)
 for i in q:
  for p in stab:
   j=int(p[i])
   if j not in seen0:seen0.add(j);q.append(j)
 assert seen0==g
# Integer polynomial projectors of squared bands; common denominator 3ab.
a,b=23328,58320;den=3*a*b
blocks=np.zeros((3,1920,32,16),dtype=np.int64)
for k in range(16):
 v=np.zeros((1920,32),dtype=np.int64);v[0,k]=1
 h2=sq(v);h4=sq(h2)
 blocks[0,:,:,k]=3*(a*b*v-(a+b)*h2+h4)
 blocks[1,:,:,k]=-5*(h4-b*h2)
 blocks[2,:,:,k]=2*(h4-a*h2)
assert np.array_equal(blocks.sum(0)[0,:16],den*np.eye(16,dtype=np.int64))
assert not np.any(blocks.sum(0)[1:])
# Local scalar operator M_phi. ||P_i M_phi P_j||_F² = phi^t K_ij phi.
# K_ij(v,w)=Re tr(P_i(w,v)^dagger P_j(w,v)); orbitals guarantee shell-constant.
def dot(u,v):return sum(int(x)*int(y) for x,y in zip(u.ravel(),v.ravel()))
data=Path(__file__).resolve().parents[1]/'data'
j=json.loads((data/'toe_20261213_pair_channels_holonomy_code.json').read_text())
P=sp.Matrix(j['association_scheme_eigenmatrix']);mu=j['primitive_multiplicities']
rows=[];eigmat={}
for i,k in it.combinations_with_replacement(range(3),2):
 ss=[]
 for val in vals:
  g=np.flatnonzero(D==val);ww=[dot(blocks[i,v],blocks[k,v]) for v in g]
  assert len(set(ww))==1
  ss.append(sp.Rational(ww[0],den**2))
 eig=P*sp.Matrix(ss)
 assert all(x>=0 for x in eig)
 eigmat[i,k]=eigmat[k,i]=eig
 rows.append(dict(bands=[i,k],shell_kernel=list(map(str,ss)),sector_eigenvalues=list(map(str,eig))))
# Completeness sum_j ||P_i M_phi P_j||² = Tr(P_i M_phi²).
for i,rank in enumerate([16832,11200,2688]):
 x=sum((eigmat[i,k] for k in range(3)),sp.zeros(7,1))
 assert x==sp.ones(7,1)*sp.Rational(rank,1920)
low=mu.index(112)
C=[[str(eigmat[i,k][low]) for k in range(3)] for i in range(3)]
out=dict(bands=['adjacency zero','adjacency squared 144','adjacency squared 360'],
 squared_band_multiplicities=[16832,11200,2688],shell_order=vals,all_shells_stabilizer_transitive=True,
 interaction_channels=rows,harmonic_scalar_band_coupling_matrix=C,
 scope='exact Hilbert-Schmidt squared norm of projected local scalar multiplication for each real scalar sector and squared spinor spectral band; not an assumed physical Yukawa Lagrangian, no chiral mass or scattering prediction.')
print(json.dumps(out,indent=2))
(data/'toe_20261213_scalar_spinor_interaction.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
