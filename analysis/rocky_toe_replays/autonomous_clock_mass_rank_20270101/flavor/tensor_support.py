"""Exact normalized tensor shape in the rational monomial cohomology bases."""
from rational_massey import *
R=s.Matrix.vstack(*rrm);pivot=next(j for j in range(R.cols)if any(R[:,j]))
vals={t:R[i,pivot]for i,t in enumerate(itertools.product(range(3),repeat=3))}
pairs=list(itertools.combinations(range(3),2))
M=s.Matrix([[vals[i,j,k]for j in range(3)]for i,k in pairs])
ref=next(x for x in M if x);M=M/ref
assert M==s.Matrix([[0,0,0],[0,0,0],[1,0,0]])
# Up-type light right kernel exactly e2; contraction of alternating tensor with it nonzero.
light=Y.nullspace()[0]
alt=s.zeros(3,3)
for (i,k),v in zip(pairs,M[:,0]):alt[i,k]=v;alt[k,i]=-v
contract=alt*light;assert any(contract)
# Q0,Q1 absent from boundary relations; any diagonal monomial metric leaves them orthogonal to Q2.
T=basis(C,2);I={m:i for i,(_,m)in enumerate(T)};rows=imrows(B,C,ten,2)
occurrences=[sum(bool(r.get(I[q],0))for r in rows)for q in Q]
assert occurrences[:2]==[0,0] and occurrences[2]>0
print(json.dumps(dict(pairs=pairs,e_basis=e_basis,u_basis=u,normalized_RRRR_tensor_shape=[[str(v)for v in M.row(i)]for i in range(3)],up_right_null=[str(v)for v in light],contraction_with_light=[str(v)for v in contract],Q_basis=Q,Q_relation_occurrences=occurrences,scope='rank-one class valued in H2(wedge3 V), common class scale removed; does not identify d pairing or physical mass eigenvectors'),indent=2))
