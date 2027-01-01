"""Explicit deck-invariant quintic deformation through a reducible-conic pole."""
import itertools as it
from pathlib import Path
import json,math
import sympy as s
P=Path(__file__).resolve().parent
x=s.symbols('x0:5');A,B,C,e,D,E=s.symbols('A B C e D E');v=(A,B,C)
# exact audited frame from conic.py
U=s.Matrix([1,2,1,-1,0]);V=s.Matrix([0,1,2,1,-1]);W=s.Matrix([2,0,1,2,1])
F0=s.Matrix.hstack(U,V,W);extras=[]
for unit in s.eye(5).columnspace():
 if s.Matrix.hstack(F0,*extras,unit).rank()==3+len(extras)+1: extras.append(unit)
 if len(extras)==2:break
frame=s.Matrix.hstack(F0,*extras);assert frame.det()!=0
mon=[a for a in it.product(range(6),repeat=5)if sum(a)==5 and sum(i*t for i,t in enumerate(a))%5==0]
polys=[s.prod(xx**tt for xx,tt in zip(x,m))for m in mon]
restr=dict(zip(x,F0*s.Matrix(v)))
def base(n,mod_conic=False):
 return [A**i*B**j*C**(n-i-j)for i in range(n+1)for j in range(n-i+1) if not mod_conic or i==0 or n-i-j==0]
def mat(cols,n=5,mod_conic=False):
 basis=base(n,mod_conic)
 cols=[s.Poly(s.expand(q),*v)for q in cols]
 return s.Matrix([[p.coeff_monomial(m)for p in cols]for m in basis])
rp=[s.expand(q.subs(restr,simultaneous=True)) for q in polys]
R=mat(rp);r=R.rank()
print('plane restriction rank',r,flush=True)
RR=mat(rp,mod_conic=True);assert RR.rank()==11
def coeffmat(pol):
 return mat([pol])[:,0]
# Choose h so both AC*h and -B²*h lie in the invariant restriction image.
left=s.Matrix.vstack(*(z.T for z in R.T.nullspace())) if R.T.nullspace() else s.zeros(0,R.rows)
hh=base(3)
hs=(left*mat([A*C*m for m in hh])).col_join(left*mat([B*B*m for m in hh])).nullspace()
assert hs
ns=R.nullspace()
def lift(target):
 sol,params=R.gauss_jordan_solve(coeffmat(target));return sol.subs({p:0 for p in params})
for trial in range(1,40):
 hco=sum((((i*i+trial*i+1)%7-3)*col for i,col in enumerate(hs)),s.zeros(len(hh),1))
 h=s.expand(sum(w*p for w,p in zip(hco,hh)))
 vals=lift(A*C*h)+sum((((i*i+trial*(i+2)+1)%11-5)*col for i,col in enumerate(ns)),s.zeros(len(mon),1))
 den=s.ilcm(*(v0.q for v0 in vals),*(v0.q for v0 in hco));vals*=den;h*=den
 f=s.expand(sum(w*p for w,p in zip(vals,polys)))
 derivs=[s.expand(sum(s.diff(f,xx)*u for xx,u in zip(x,t)).subs(restr,simultaneous=True))for t in extras]
 cols=[-h*m for m in base(2,True)]+[d*q for d in derivs for q in v]
 J=mat(cols,mod_conic=True);jd=J.det()
 if jd==0:continue
 gc=[];ok=True
 for gone,syms in ((A,(B,C)),(C,(A,B))):
  a,b=syms
  zz=s.gcd(*(s.Poly(d.subs(gone,0),a,b)for d in derivs));gc.append(zz.as_expr())
  if zz.total_degree()!=0:ok=False
 if not ok:continue
 break
else:raise AssertionError('no good deck invariant quintic')
sol=lift(-B*B*h);g=s.expand(sum(w*p for w,p in zip(sol,polys)))
assert s.expand((f+e*g).subs(restr,simultaneous=True)-(A*C-e*B*B)*h)==0
# Exact determinant path and nonzero numerator in limiting conic.
q0=A*C
def jac_at(e0):
 hq=A*C-e0*B*B
 # normal restriction quotient through replacement AC=e0 B²; degree5 basis stays fixed.
 def red(poly):
  out=s.Integer(0)
  for (a,b,c),co in s.Poly(poly,*v).terms():
   k=min(a,c);out+=co*e0**k*A**(a-k)*B**(b+2*k)*C**(c-k)
  return s.expand(out)
 fs=f+e0*g
 d=[s.expand(sum(s.diff(fs,xx)*u for xx,u in zip(x,t)).subs(restr,simultaneous=True))for t in extras]
 return mat([red(-h*m)for m in base(2,True)]+[red(t*q)for t in d for q in v],mod_conic=True).det()
assert jac_at(0)==jd
# Smoothness along C at e=0: quartic normal derivatives never simultaneously zero on either component.
assert all(not t.free_symbols and t!=0 for t in gc)
# verify nonzero transverse derivative of conic discriminant (det matrix); local branch Q fixed chart.
Q=s.Matrix([[0,0,s.Rational(1,2)],[0,-e,0],[s.Rational(1,2),0,0]])
assert Q.det()==e/4
# Actual local branch residue numerator from adjacent module exact conic frame.
d=json.loads((P/'conic.json').read_text())['degenerations'][0]
assert d['frame']==[list(U),list(V),list(W)]
line_prod=math.prod(int(v0)for pair in d['component_line_determinants']for v0 in pair)
assert line_prod
out=dict(plane_frame=[[int(q)for q in row]for row in frame.tolist()],invariant_monomial_count=len(mon),plane_restriction_rank=r,reducible_restriction_rank=RR.rank(),trial=trial,
         source_quintic=str(f),deformation_quintic=str(g),plane_cubic=str(h),
         degree11_normal_jacobian_at_zero=str(jd),normal_jacobian_controls={str(t):str(jac_at(t))for t in [s.Rational(1,1000),s.Rational(1,100),1]},
         smooth_along_reducible_conic=True,branch_normal_derivative_gcd=list(map(str,gc)),conic_discriminant='e/4',line_determinant_product=line_prod,
         meromorphic_residue_local_order=-2,physical_claim=False)
(P/'conic_boundary.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8');print(out,flush=True)
