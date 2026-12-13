"""Mass-deformed vectorlike E6 vacuum and exact exceptional adjugate identity."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_E6_full_moment_map.py').read_text().split('rows=[]')[0])
# N is real cubic in adapted orthonormal permutation basis.
sub=dict(zip(z,grad))
for i,x in enumerate(grad):
 assert sp.expand(x.xreplace(sub)-N*z[i])==0
# W=m v.w+lambda(N(v)+N(w)), choose m=lambda=1.
# eliminate w=-grad N(v); Fv/Fw then (1+N(v))*v=0.
v0=sp.zeros(27,1)
for i in [0,4,8]:v0[int(back[i])]=-1
assert N.subs(dict(zip(z,v0)))==-1
assert grad.subs(dict(zip(z,v0)))==-v0
H=grad.jacobian(z).subs(dict(zip(z,v0)))
K=sp.BlockMatrix([[H,sp.eye(27)],[sp.eye(27),H]]).as_explicit()
spec=K.eigenvals();assert K.rank()==28 and sum(spec.values())==54
# Gauge tangent in 27+27bar; dual action -M^T.
orbit=sp.Matrix.hstack(*[(M*v0).col_join(-M.T*v0) for M in basis])
assert orbit.rank()==26 and K*orbit==sp.zeros(54,len(basis))
# Compact stabilizer: at this D-flat point complex stabilizer dim52 (F4).
stab=sp.Matrix.hstack(*[M*v0 for M in basis])
assert stab.rank()==26
# Equal real conjugate VEV; D-flat for all generators.
assert all((v0.T*(M-M.T)*v0)[0]==0 for M in basis)
# Canonical F-flat hierarchical previous configurations N=0 cannot survive m!=0.
# D-flat moduli quotient zero-dimensional at nonzero orbit: all Hessian
# null directions are gauge orbit. No physical hierarchy from mass term.
out=dict(adjugate_identity='grad N(grad N(v))=N(v) v',Fflat_nonzero_cubic_level='N(v)=-m^3/lambda^3 for equal cubic couplings',canonical_cubic_value=-1,
 full_superpotential_Hessian_rank=K.rank(),Hessian_eigenvalues={str(k):int(v) for k,v in spec.items()},gauge_orbit_dimension=orbit.rank(),stabilizer_dimension=78-stab.rank(),physical_Fflat_tangent_dimension=54-K.rank()-orbit.rank(),
 scope='Supplied vectorlike 27+27bar with equal cubic couplings and nonzero bilinear mass; exact rational adjugate identity, F/D-flat canonical vacuum, holomorphic Hessian. Nonzero determinant E6 orbit has F4 stabilizer by standard Albert algebra theory. Mass lifts previous flat hierarchical directions modulo gauge, does not select SM or chiral matter. No loop calculation or SUSY breaking.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_E6_mass_deformed_vacuum.json').write_text(json.dumps(out,indent=2))
