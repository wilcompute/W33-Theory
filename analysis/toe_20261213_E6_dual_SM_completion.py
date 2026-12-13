"""Full dual E6 stabilizer and adjoint completion at SM singlet VEVs."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_E6_351_SM_stabilizer.py').read_text().split('\nrows=[]')[0])
# Both conjugate representations necessary for D-flatness.
def orbit27dual(v):return sp.Matrix.hstack(*[-M.T*v for M in lie])
def orbit351dual(X):return sp.Matrix.hstack(*[-rep(M.T,X).reshape(729,1) for M in lie])
def dualpair27(v):return orbit27(v).col_join(orbit27dual(v))
def dualpair351(X):return orbit351(X).col_join(orbit351dual(X))
V=sp.Matrix.vstack(*[dualpair27(v) for v in sing])
X=sum(((i+1)*A for i,A in enumerate(sing351)),sp.zeros(27))
Q=dualpair351(X)
rows=[dict(sector='27 pair generic',dimension=78-rank(dualpair27(sing[0]+2*sing[1]))),
 dict(sector='351 pair generic',dimension=78-rank(Q)),
 dict(sector='27+351 pairs',dimension=78-rank(Q.col_join(dualpair27(sing[0]+2*sing[1])))),
 dict(sector='two 27 pairs+351 pair',dimension=78-rank(Q.col_join(V)))]
# Adjoint SM singlets solve [T,S]=0. Use small 78x78 coefficient system
# from exact Lie algebra coordinates, or sparse direct equations.
C=sp.Matrix.vstack(*[sp.Matrix.hstack(*[(M*A-A*M).reshape(729,1) for A in lie]) for M in sm])
central=[sum((c*A for c,A in zip(v,lie)),sp.zeros(27)) for v in C.nullspace()]
assert all(A*M==M*A for A in central for M in sm)
herm=[]
for A in central:
 for H in [A+A.T, A-A.T]:
  if H!=sp.zeros(27):herm.append(H)
# Use a real symmetric adjoint singlet to make [H,H†]=0.
Hs=[A+A.T for A in central]
A=sum(((i+1)*H for i,H in enumerate(Hs)),sp.zeros(27))
adj=sp.Matrix.hstack(*[(M*A-A*M).reshape(729,1) for M in lie])
rows.append(dict(sector='27+351 pairs+adjoint',dimension=78-rank(Q.col_join(dualpair27(sing[0]+2*sing[1])).col_join(adj))))
# Gauge boson mass rank for positive canonical kinetic terms equals rank of
# real compact orbit; complex simultaneous orbit rank same at D-flat point.
# SM dimension12, inclusion proven via singlet equations.
out=dict(SM_adjoint_singlet_dimension=len(central),rows=rows,SM_exact_if_dimension_12=True,
 scope='Explicit D-flat vectorlike 27 and 351-prime pairs and Hermitian adjoint VEV, exact stabilizer rank. Supplied directions, not solution of interacting F-term equations, no physical hierarchy or chiral spectrum.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_E6_dual_SM_completion.json').write_text(json.dumps(out,indent=2))
