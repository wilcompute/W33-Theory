"""Exact E6 cubic centralizer of trinification H27 on magnetic multiplicity space."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_trinification_magnetic_intertwiner.py').read_text().split('# Compare central characters')[0])
import sympy as sp,json
from collections import defaultdict,Counter
# In monomial adapted basis, T is a permutation, identify cubic monomials.
perm=np.argmax(abs(T),axis=0);back=np.argsort(perm)
terms=[]
for k in range(3):
 for p in it.permutations(range(3)):
  s=(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
  terms.append((tuple(int(back[9*k+3*i+p[i]]) for i in range(3)),s))
for i,j,k in it.product(range(3),repeat=3):
 terms.append(((int(back[3*i+j]),int(back[9+3*j+k]),int(back[18+3*k+i])),-1))
assert len(terms)==45
# Commutant of irreducible H27 factor is A⊗I3, 81 unknown entries.
rows=defaultdict(lambda:np.zeros(81,dtype=np.int64))
for mon,c in terms:
 for k,i in enumerate(mon):
  m,f=divmod(i,3)
  for n in range(9):
   out=list(mon);out[k]=3*n+f;out=tuple(sorted(out))
   rows[out][9*m+n]+=c
Q=sp.Matrix(np.array(list(rows.values())).tolist());basis=[sp.Matrix(9,9,list(v)) for v in Q.nullspace()]
d=len(basis);assert d==8
B=sp.Matrix.hstack(*[M.reshape(81,1) for M in basis])
# Exact structure constants, adjoint Killing metric.
ads=[]
for X0 in basis:
 cols=[]
 for Y0 in basis:
  rhs=(X0*Y0-Y0*X0).reshape(81,1);c=B.gauss_jordan_solve(rhs)[0];assert B*c==rhs
  cols.append(c)
 ads.append(sp.Matrix.hstack(*cols))
K=sp.Matrix(d,d,lambda i,j:sp.trace(ads[i]*ads[j]))
assert K.det()!=0
# Semisimple complex Lie algebra of dimension8 with nondegenerate Killing is sl3.
Ki=K.inv();C=sum((Ki[i,j]*basis[i]*basis[j] for i,j in it.product(range(d),repeat=2)),sp.zeros(9))
assert all(C*M==M*C for M in basis)
ev=C.eigenvals()
# Decomposition into irreps: trace form and commutant identify multiplicity.
comm=[]
for X0 in basis:
 comm.append(sp.kronecker_product(X0,sp.eye(9))-sp.kronecker_product(sp.eye(9),X0.T))
commdim=81-sp.Matrix.vstack(*comm).rank()
# Compute cubic invariant trace on centralizer representation, distinguishes 3 vs bar3.
tr3=any(sp.trace(M**3)!=0 for M in basis)
# Check a generic diagonalizable element to get weight multiplicities.
H0=sum(((i+1)*M for i,M in enumerate(basis)),sp.zeros(9))
# If only fundamental/antifundamental copies, Casimir 4/9 and commutant dimension
# m²+n², m+n=3, so either 9 or5. Cubic index further distinguishes.
# Unique common-kernel multiplicity vector selects a canonical H27 copy.
sing=sp.Matrix.vstack(*basis).nullspace();assert len(sing)==1
s=sing[0];den=sp.ilcm(*[x.q for x in s]);s=s*den
assert C*s==sp.zeros(9,1) and ev=={1:8,0:1}
f=sp.symbols('f0:3')
y=sp.Matrix(np.rint(T.real).astype(int).tolist())*sp.Matrix([m*z for m in s for z in f])
blocks=[sp.Matrix(3,3,list(y[9*i:9*(i+1)])) for i in range(3)]
a,b,c=blocks
cub=sp.factor(a.det()+b.det()+c.det()-sp.trace(a*b*c))
# The normalized singlet is a distinguished geometric H27 embedding,
# determined up to a unitary scalar once the trinification H27 is fixed.
out=dict(canonical_singlet_multiplicity_vector=list(map(str,s)),singlet_norm_squared=str((s.T*s)[0]),
 singlet_cubic_unnormalized=str(cub),connected_compact_centralizer='PSU(3) (adjoint+trivial faithful image)',
 E6_branching='V_H27 tensor (1 + adjoint8 of PSU3)',
 cubic_monomials=len(terms),infinitesimal_constraints_rows=Q.rows,unknown_multiplicity_entries=81,
 exact_centralizer_dimension=d,Killing_determinant=str(K.det()),complex_Lie_algebra='sl3',
 multiplicity_rep_Casimir_eigenvalues={str(k):int(v) for k,v in ev.items()},
 multiplicity_rep_commutant_dimension=commdim,nonzero_cubic_trace_on_basis=tr3,
 basis_9x9=[[[str(M[i,j]) for j in range(9)]for i in range(9)]for M in basis],
 scope='Exact complex infinitesimal centralizer in cubic stabilizer (E6 model) for specified H27 embedding. Compact real form centralizer has Lie algebra su3. Global quotient, embedding of physical color/flavor and gauge dynamics not derived. Casimir normalized by adjoint Killing form.')
print(json.dumps({k:v for k,v in out.items() if k!='basis_9x9'},indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_E6_H27_centralizer.json').write_text(json.dumps(out,indent=2))
