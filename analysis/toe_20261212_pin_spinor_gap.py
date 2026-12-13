"""Orientation-selected Pin- spinor connection and certified local-to-global gap."""
from pathlib import Path
# Reuse the exact orbit and reflection permutations, without the vector spectrum pass.
exec(Path(__file__).with_name('toe_20261212_covariant_simplex_spectrum.py').read_text(encoding='utf-8').split('\nI9=')[0])
# 9 Hermitian complex gamma matrices, Gaussian integer entries.
I2=np.eye(2,dtype=complex);px=np.array([[0,1],[1,0]],complex);py=np.array([[0,-1j],[1j,0]],complex);pz=np.diag([1,-1]).astype(complex)
def kron(xs):
 a=np.ones((1,1),complex)
 for x in xs:a=np.kron(a,x)
 return a
G=[]
for j in range(4):
 for a in (px,py):G.append(kron([pz]*j+[a]+[I2]*(3-j)))
G.append(kron([pz]*4));I=np.eye(16,dtype=complex)
for i,j in it.product(range(9),repeat=2):assert np.array_equal(G[i]@G[j]+G[j]@G[i],2*(i==j)*I)
Gn=sum(G);K=[sum(int(z)*g for z,g in zip(a,G))@Gn for a in R]
assert all(np.array_equal(M@M,-162*I) and np.array_equal(M.conj().T,-M) for M in K)
# U(v,w) = sign f_v(a) K_a/sqrt(162), reversing edge reverses sign.
assert np.array_equal(X[perms,np.arange(120)[:,None]],-X.T)
assert np.array_equal(X!=0,(~fixed).T)
neighbors={int(perms[i,0]):i for i in range(120) if X[0,i]};assert len(neighbors)==84
tri=0;max_entry=0
for i,ri in neighbors.items():
 for rt in range(120):
  j=int(perms[rt,i])
  if j not in neighbors or j<=i:continue
  rj=neighbors[j]
  M=int(X[j,rj])*int(X[i,rt])*int(X[0,ri])*(K[rj]@K[rt]@K[ri])
  # Integer Gaussian products are exactly representable in complex128:
  # worst intermediate sum bounded by 16*max(abs(M))^2 < 2^53.
  b=int(np.max(abs(M.real)+abs(M.imag)));assert 16*b*b<2**53
  assert np.array_equal(M@M,-162**3*I) and np.array_equal(M.conj().T,-M)
  max_entry=max(max_entry,b);tri+=1
assert tri==756
# For a triangle, gauge-fix two links to I; holonomy eigenphases ±pi/2.
# Its Laplacian eigenvalues are 2-2*cos((±pi/2+2*pi*k)/3),
# hence minimum 2-sqrt(3). Every edge belongs to 18 triangles and
# every vertex to 756 triangles; global energy >= 756/18 times local bound.
edge_triangle_count=18;assert all(sum(int(perms[r,i]) in neighbors for r in range(120) if X[i,r])==18 for i in neighbors)
out=dict(states=1920,spinor_dimension=16,field_dimension=30720,triangle_tests=tri,max_integer_holonomy_entry=max_entry,
 triangle_holonomy_square='-I',triangle_minimum_laplacian='2-sqrt(3)',triangles_per_edge=18,triangles_per_vertex=756,
 global_covariant_laplacian_lower_bound='42*(2-sqrt(3))',global_bound=42*(2-np.sqrt(3)),
 normalized_bound=(2-np.sqrt(3))/2,antipodal_adjacency_anticommutation=True,
 scope='orientation-selected internal Pin- comparator; strict bound not exact gap, no physical spin-statistics, chirality or spacetime mass')
print(json.dumps(out,indent=2))
