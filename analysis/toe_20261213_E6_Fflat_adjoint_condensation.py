"""F-flat exceptional cubic: hierarchical singlet moduli require adjoint condensation."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_E6_H27_centralizer.py').read_text().split('# Check a generic')[0])
import json
z=sp.symbols('z0:27');N=sum(c*sp.prod(z[i] for i in mon) for mon,c in terms)
grad=sp.Matrix([sp.diff(N,x) for x in z]);H=grad.jacobian(z)
sing=[9,10,11];adj=[i for i in range(27) if i not in sing]
f=sp.symbols('f0:3',nonzero=True)
g=grad.subs({z[i]:(f[i-9] if i in sing else 0) for i in range(27)})
assert list(g[9:12])==[f[1]*f[2],f[0]*f[2],f[0]*f[1]] and all(g[i]==0 for i in adj)
# In singlet-only cubic superpotential F-flat means at most one f_i nonzero.
# Check all nonzero singlet axis vacua: only 8 adjoint Hessian directions massive.
for i in sing:
 vals={x:int(j==i) for j,x in enumerate(z)}
 assert grad.subs(vals)==sp.zeros(27,1) and H.extract(adj,adj).subs(vals).rank()==8
# Full diagonal trinification matrices A,B,C admit toric F-flat solutions:
# det A=det B=det C=t and a_i b_i c_i=t for all i.
assert list(perm[9:12])==[9,13,17]
a=sp.symbols('a0:2',nonzero=True);t=sp.prod(f)
aa=[a[0],a[1],t/(a[0]*a[1])];cc=[t/(aa[i]*f[i]) for i in range(3)]
assert sp.simplify(sp.prod(cc)-t)==0
original=sp.zeros(27,1)
for k,vec in enumerate([aa,list(f),cc]):
 for i,x in enumerate(vec):original[9*k+4*i]=x
y=sp.Matrix(np.rint(T.real).astype(int).tolist()).T*original
assert all(sp.cancel(x)==0 for x in grad.subs(dict(zip(z,y))))
assert sp.simplify(N.subs(dict(zip(z,y))))==0
# F-flat family with arbitrary nonzero f; these are moduli, not hierarchy selection.
rows=[]
for fv,av in [((1,1,1),(1,1)),((1,2,4),(2,3)),((1,sp.Rational(1,10),sp.Rational(1,100)),(1,1))]:
 yy=y.subs(dict(zip([*f,*a],[*fv,*av])))
 assert grad.subs(dict(zip(z,yy)))==sp.zeros(27,1)
 h=H.subs(dict(zip(z,yy)))
 orbit=sp.Matrix.hstack(*[sp.kronecker_product(M,sp.eye(3))*yy for M in basis])
 rows.append(dict(f=list(map(str,fv)),A_first_two=list(map(str,av)),full_Hessian_rank=h.rank(),F_flat_tangent_dimension=27-h.rank(),centralizer_complex_orbit_rank=orbit.rank(),adjoint_Hessian_rank=h.extract(adj,adj).rank()))
 assert h.rank()==10
# D-flatness for compact centralizer: moment map expectation of all complexified
# Lie generators vanishes iff all <y, M y>=0 (real y here).
dflat=[]
for row,(fv,av) in zip(rows,[((1,1,1),(1,1)),((1,2,4),(2,3)),((1,sp.Rational(1,10),sp.Rational(1,100)),(1,1))]):
 yy=y.subs(dict(zip([*f,*a],[*fv,*av])))
 mom=[sp.cancel((yy.T*sp.kronecker_product(M,sp.eye(3))*yy)[0]) for M in basis]
 dflat.append(all(x==0 for x in mom))
 row['compact_centralizer_D_flat']=dflat[-1]
out=dict(singlet_only_F_flat_locus='union of three coordinate axes; at most one nonzero f, adjoint Hessian rank <=8',full_diagonal_F_flat_family='a0,a1 arbitrary nonzero; t=f0*f1*f2; a2=t/(a0*a1); c_i=t/(a_i f_i)',toric_family_complex_dimension=5,rows=rows,
 scope='Conditional cubic superpotential on E6 27; exact F-flatness and local Hessian at supplied diagonal trinification points, compact centralizer D-term check only, not full E6 D-flatness, physical SUSY breaking, stabilized hierarchy or removal of exotics. Rank10 Hessian leaves 17-dimensional infinitesimal F-flat tangent; not a proof of global vacuum moduli beyond explicit toric family.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_E6_Fflat_adjoint_condensation.json').write_text(json.dumps(out,indent=2))
