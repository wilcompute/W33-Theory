"""Full E6 moment-map obstruction and vectorlike cancellation on F-flat family."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_E6_H27_centralizer.py').read_text().split('# Commutant of')[0])
from sympy.polys.matrices import DomainMatrix
import json
# Full cubic Lie algebra: 729 independent matrix entries, sparse constraints.
eq=defaultdict(lambda:defaultdict(int))
for mon,c in terms:
 for k,i in enumerate(mon):
  for j in range(27):
   out=list(mon);out[k]=j;out=tuple(sorted(out))
   eq[out][27*i+j]+=c
D={i:{j:sp.Integer(v) for j,v in row.items() if v} for i,row in enumerate(eq.values())}
A=DomainMatrix.from_dict_sympy(len(D),729,D).convert_to(sp.QQ)
basis=[sp.Matrix(27,27,list(v)) for v in A.nullspace().to_Matrix().tolist()]
assert len(basis)==78
# Compact real form uses standard Hermitian metric. Verify complex algebra
# closed under transpose in real rational basis.
for M in basis:
 assert A*DomainMatrix.from_Matrix(M.T.reshape(729,1)).convert_to(sp.QQ)==DomainMatrix.zeros((len(D),1),sp.QQ)
z=sp.symbols('z0:27');N=sum(c*sp.prod(z[i] for i in mon) for mon,c in terms)
grad=sp.Matrix([sp.diff(N,x) for x in z])
rows=[]
for fv,av in [((1,1,1),(1,1)),((1,2,4),(2,3)),((1,sp.Rational(1,10),sp.Rational(1,100)),(1,1))]:
 f=list(map(sp.Rational,fv));a=list(map(sp.Rational,av));t=sp.prod(f);a+=[t/sp.prod(a)];c=[t/(a[i]*f[i]) for i in range(3)]
 v=sp.zeros(27,1)
 for k,vec in enumerate([a,f,c]):
  for i,x in enumerate(vec):v[9*k+4*i]=x
 y=sp.Matrix(np.rint(T.real).astype(int).tolist()).T*v
 assert grad.subs(dict(zip(z,y)))==sp.zeros(27,1)
 moment=[(y.T*M*y)[0] for M in basis]
 assert any(moment)
 k=next(i for i,x in enumerate(moment) if x);M=basis[k]+basis[k].T
 cert=(y.T*M*y)[0];assert cert!=0
 # Add conjugate 27 with equal real y; dual generators -M^T.
 # Every moment cancels. Separate cubic superpotentials remain F-flat.
 assert all((y.T*(M-M.T)*y)[0]==0 for M in basis)
 rows.append(dict(f=list(map(str,f)),nonzero_moment_components=sum(x!=0 for x in moment),witness_symmetric_generator=[[i,j,str(M[i,j])] for i,j in it.product(range(27),repeat=2) if M[i,j]],witness_moment=str(cert),vectorlike_full_moment_zero=True))
out=dict(full_infinitesimal_cubic_stabilizer_dimension=len(basis),constraint_rows=len(D),unknowns=729,rows=rows,
 scope='Exact rational full E6 cubic stabilizer and real moment-map witnesses for the three explicit diagonal F-flat points. Adding equal conjugate partner cancels all E6 moments and remains F-flat for separate cubic superpotentials with no bilinear mass term. Extra fields and chosen superpotential supplied; no stabilized vacuum, anomaly/exotic decoupling or realistic mass derived.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_E6_full_moment_map.json').write_text(json.dumps(out,indent=2))
