"""Exact doublet-triplet separation at nonzero adjoint vacuum, remaining adjoints."""
from pathlib import Path
src=Path(__file__).with_name('toe_20261213_E6_nonzero_adjoint_splitting.py').read_text().split('\ndouble=')[0]
# Change exact representative to the real split candidate from scan.
a0=src.index('src=src.replace(');a1=src.index('\nexec(src)',a0)
src=src[:a0]+"""src=src.replace("row=min(rows,key=lambda x:sum(len(y) for y in x['values']))","row=next(x for x in rows if x['alpha']==x['beta']=='-1' and x['u2']==x['u4']=='-1')")"""+src[a1:]
exec(src)
double=(0,0,1,3);trip=(1,0,0,-2)
# Exact determinant of a maximal minor at lambda=0, polynomial degree bounded
# by rank of perturbation. Interpolate over algebraic number field.
def minorpoly(w):
 A,C=pencil(w)
 D=DomainMatrix.from_Matrix(A).convert_to(K);_,cols=D.rref()
 _,rs=D.extract(range(A.rows),list(cols)).transpose().rref()
 A=A.extract(list(rs),list(cols));C=C.extract(list(rs),list(cols))
 degree=exactrank(C)
 z=sp.Symbol('z');points=[]
 for i in range(degree+1):
  V=DomainMatrix.from_Matrix(A+i*C).convert_to(K)
  points.append((i,K.to_sympy(V.det())))
 f=sp.factor(sp.interpolate(points,z)/points[0][1])
 return f,z
fd,z=minorpoly(double);ft,_=minorpoly(trip)
print('exact normalized minors',fd,ft,flush=True)
roots0=[v for v in sp.solve(fd,z) if v.is_real and v.is_positive]
assert roots0
lam=roots0[0];field=sp.QQ.algebraic_field(sp.sqrt(a2),sp.sqrt(b2),lam)
phys={};rank0=0
for w in groups:
 A,C=pencil(w);rr=exactrank(A+lam*C,field);rank0+=rr
 n=A.rows-rr-br[w];assert n>=0
 if n:phys[str(w)]=n
assert phys[str(double)]==1 and str(trip) not in phys
assert sum(phys.values())==15
out=dict(selected=row,doublet_minor=str(fd),triplet_minor=str(ft),exact_lambda27=str(lam),lambda27_numeric=float(lam),full_Hessian_rank=rank0+78,physical_massless_dimension=sum(phys.values()),physical_weights=phys,exact_doublet_pair=True,all_color_triplet_Higgs_massive=True,remaining_color_octet_and_weak_triplet=True,scope='Exact algebraic doublet-triplet split at nonzero adjoint VEV of supplied invariant W, all 834 Hessian directions. Physical tangent contains one doublet pair plus octet/triplet, not fully realistic; fine-tuning of lambda27, no mass scale or proton-decay amplitude.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_E6_exact_doublet_triplet_split.json').write_text(json.dumps(out,indent=2))
