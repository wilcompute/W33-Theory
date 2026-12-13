"""Exact centralizer-adapted E6 cubic, adjoint threshold and family selection."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_E6_H27_centralizer.py').read_text().split('# Check a generic')[0])
import json
f=sp.symbols('f0:3');z=sp.symbols('z0:27')
poly=sum(c*sp.prod(z[i] for i in mon) for mon,c in terms)
sing=[9,10,11];adj=[i for i in range(27) if i not in sing];m=[i for i in range(9) if i!=3]
assert sp.expand(poly.subs({z[i]:0 for i in adj}))==z[9]*z[10]*z[11]
count=Counter(sum(i in sing for i in mon) for mon,c in terms)
assert count[2]==0
at={z[i]:(f[i-9] if i in sing else 0) for i in range(27)}
H=sp.Matrix(24,24,lambda i,j:sp.diff(poly,z[adj[i]],z[adj[j]]).subs(at))
# regroup by family, 8-dimensional multiplicity blocks
ind=[3*i+j for j in range(3) for i in range(8)];H=H.extract(ind,ind)
# All quadratic adjoint blocks proportional to unique invariant bilinear.
B0=next(H[8*i:8*i+8,8*j:8*j+8].subs({x:1 for x in f}) for i,j in it.product(range(3),repeat=2) if H[8*i:8*i+8,8*j:8*j+8]!=sp.zeros(8))
assert B0.det()!=0
i0,j0=next((i,j) for i,j in it.product(range(8),repeat=2) if B0[i,j])
Kf=sp.Matrix(3,3,lambda i,j:H[8*i+i0,8*j+j0]/B0[i0,j0])
assert H==sp.kronecker_product(Kf,B0)
for A in basis:
 D=A.extract(m,m);assert D.T*B0+B0*D==sp.zeros(8)
# Compact Hermitian masses use Takagi singular values, not eigenvalues of holomorphic Hessian.
det=sp.factor(Kf.det());assert det!=0
# Exact cubic invariant tensor in adjoint sectors: same-family vs mixed.
pureadj=sp.expand(poly.subs({z[i]:0 for i in sing}))
grade=Counter(tuple(sorted(i%3 for i in mon)) for mon,c in terms if not any(i in sing for i in mon))
# Adjoint self cubic on one family and mixed multilinear form.
p0=pureadj.subs({z[i]:0 for i in adj if i%3!=0})
# Identify symmetric d and antisymmetric f channels by swapping family labels.
mixed=sum(c*sp.prod(z[i] for i in mon) for mon,c in terms if all(i in adj for i in mon) and len(set(i%3 for i in mon))==3)
swap={z[3*i+j]:z[3*i+(1-j if j<2 else j)] for i in m for j in range(3)}
sym=sp.expand((mixed+mixed.xreplace(swap))/2);anti=sp.expand((mixed-mixed.xreplace(swap))/2)
assert sym!=0 and anti!=0
# rank of cubic Hessian on distinguished triplet and complement.
rows=[]
for vals in [(1,1,1),(1,0,0),(1,1,0),(1,2,4)]:
 F0=Kf.subs(dict(zip(f,vals)));full=H.subs(dict(zip(f,vals)))
 ss=np.linalg.svd(np.array(F0,float),compute_uv=False)
 rows.append(dict(f=vals,family_rank=F0.rank(),adjoint_Hessian_rank=full.rank(),family_singular_values=ss.tolist()))
# Tree-level elimination with invariant positive adjoint mass and no linear source:
# adjoint=0 solves equation exactly for every f; implicit function theorem near zero.
out=dict(cubic_monomials_by_singlet_count=dict(count),singlet_polynomial='f0*f1*f2',adjoint_bilinear=B0.tolist(),family_mass_pencil=str(Kf),family_determinant=str(det),adjoint_hessian_det='det(Kf)^8 det(B0)^3',adjoint_cubic_by_family_grade={str(k):v for k,v in grade.items()},same_family_adjoint_cubic=str(p0),mixed_symmetric_cubic=str(sym),mixed_antisymmetric_cubic=str(anti),mass_rows=rows,
 scope='Exact supplied E6 cubic and fixed H27 embedding. No singlet-singlet-adjoint channel; tree-level integration of massive adjoint with no source cannot change singlet cubic. Threshold determinant is holomorphic Hessian, not physical mass or loop potential without kinetic and SUSY data.')
print(json.dumps({k:v for k,v in out.items() if k not in ['adjoint_bilinear','mixed_symmetric_cubic','mixed_antisymmetric_cubic','same_family_adjoint_cubic']},indent=2,default=str))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_E6_cubic_channels.json').write_text(json.dumps(out,indent=2,default=str))
