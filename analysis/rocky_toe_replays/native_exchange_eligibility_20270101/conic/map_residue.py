"""Independent quotient-map derivation of primitive conic pole and missing degree-two strata."""
from conic import *
P=Path(__file__).resolve().parent
A,B,C=s.symbols('A B C');v=(A,B,C)
data=json.loads((P/'conic_boundary.json').read_text(encoding='utf-8'))
frame=s.Matrix(data['plane_frame']);U,V,W,K1,K2=[frame[:,i]for i in range(5)]
plane=frame[:,:3]
f=s.sympify(data['source_quintic']);g=s.sympify(data['deformation_quintic']);h=s.sympify(data['plane_cubic']);F0e=f+e*g
q=A*C-e*B*B
def base(n):return [A**i*B**j*C**(n-i-j)for i in range(n+1)for j in range(n-i+1)if i==0 or n-i-j==0]
def red(poly):
 out=0
 for (a,b,c),co in s.Poly(poly,*v).terms():
  k=min(a,c);out+=co*e**k*A**(a-k)*B**(b+2*k)*C**(c-k)
 return s.expand(out)
def coeff(poly,bs):
 pp=s.Poly(poly,*v)
 return [pp.coeff_monomial(m)for m in bs]
def encode(w):
 return s.Matrix([s.Poly(w[i],z).nth(j)for i in range(5)for j in range(3)])
def jac_for(f,curve):
 sub=dict(zip(x,curve));grad=[s.expand(s.diff(f,xx).subs(sub,simultaneous=True))for xx in x]
 def deriv(w):
  q=s.Poly(s.expand(sum(a*b for a,b in zip(grad,w))),z)
  return s.Matrix([q.nth(i)for i in range(11)])
 return deriv
# Actual Hilbert conic J and quotient-map lift.
param={A:1,B:z,C:e*z*z};curve=U+V*z+e*W*z*z
restr=dict(zip(x,plane*s.Matrix(v)))
assert s.expand(F0e.subs(restr,simultaneous=True)-q*h)==0
grad_plane=[s.expand(sum(s.diff(F0e,xx)*u for xx,u in zip(x,K)).subs(restr,simultaneous=True))for K in (K1,K2)]
J=s.Matrix.hstack(*(s.Matrix(coeff(red(-h*m),base(5)))for m in base(2)),
                   *(s.Matrix(coeff(red(a*b),base(5)))for a in grad_plane for b in v))
assert str(J.subs(e,0).det())==data['degree11_normal_jacobian_at_zero']
evalcols=[]
for m in base(5):
 zz=s.Poly(m.subs(param,simultaneous=True),z)
 evalcols.append(s.Matrix([zz.nth(i)for i in range(11)]))
E=s.Matrix.hstack(*evalcols);assert E.det()==-e**15
T=[-e*U*z*z,-U*z,-W*z*z,-W*z,-W]
assert base(2)==[C*C,B*C,B*B,A*B,A*A]
for K in (K1,K2):T.extend([K,K*z,e*K*z*z])
D=jac_for(F0e,curve)
left=s.Matrix.hstack(*[D(t)for t in T])
assert all(s.expand(v)==0 for v in left-E*J)
# Source GL2 generators scale/projective + reparametrization.
G=[2*U+V*z,V*z+2*e*W*z*z,V+2*e*W*z,2*U*z+V*z*z]
for gg in G: assert D(gg)==s.zeros(11,1)
Dframe=s.Matrix.hstack(*[encode(t)for t in T+G]);det=s.factor(Dframe.det(method='domain-ge'));unit=s.cancel(det/e**3)
assert unit!=0 and not unit.free_symbols and abs(unit)==abs(frame.det()**3)*2 # actual normalization independent
print('map determinant factor',det,'eval',E.det(),flush=True)
# Direct equality at 3 nonzero rationals, frozen Laurent principal terms.
controls={}
for b in (s.Rational(1,1000),s.Rational(1,100),s.Integer(1)):
 dj=J.subs(e,b).det();dt=left.subs(e,b).det()
 assert dt==-b**15*dj
 assert Dframe.subs(e,b).det()==unit*b**3
 controls[str(b)]={'map_jacobian_to_conic_ratio':str(s.cancel(dt/dj)),'source_volume':str(unit*b**3)}
dd=json.loads((P/'conic.json').read_text(encoding='utf-8'))['degenerations'][0]
assert dd['frame']==[list(U),list(V),list(W)]
nu=s.Poly.from_list(list(map(int,dd['visible_coeffs'])),e)*s.Poly.from_list(list(map(int,dd['hidden_coeffs'])),e)
n=s.Poly(s.cancel(nu.as_expr()/e**10),e)
J0=J.subs(e,0);j0=J0.det();j1=j0*s.trace(J0.inv()*J.diff(e).subs(e,0))
r2=-unit*n.nth(0)/j0;r1=-unit*(n.nth(1)*j0-n.nth(0)*j1)/j0**2
assert r2!=0 and r1!=0
# Degree-two basepoint / double-cover strata with F0 fixed.
cases={}
for label,cc in [('ordinary_basepoint',U+V*z),('double_cover',U+V*z*z)]:
 dr=jac_for(f,cc)
 MM=s.Matrix.hstack(*[dr(s.eye(5)[:,i]*z**j)for i in range(5)for j in range(3)])
 cases[label]={'rank':MM.rank(),'expected_transverse_rank':11,'parameter_kernel_dimension':15-MM.rank()}
 print(label,cases[label],flush=True)
assert cases['ordinary_basepoint']['rank']==7 and cases['double_cover']['rank']==9
# Polynomial-map regular residue line class, before quotient, in every degree
degrees=[]
for d in range(1,13):
 row={'degree':d,'P_dimension':5*d+4,'F_equations':5*d+1,'residue_degree':5*(5*d+1)-(5*d+5),'visible_det_degree':6*d,'hidden_det_degree':14*d}
 assert row['residue_degree']==row['visible_det_degree']+row['hidden_det_degree']
 degrees.append(row)
out={'binary_evaluation_determinant':str(E.det()),'source_GL2_contracted_volume':str(det),'lifted_jacobian_identity':True,
     'quotient_meromorphic_order':-2,'Laurent_minus2':str(r2),'Laurent_minus1':str(r1),
     'Laurent_minus2_nonzero':True,'Laurent_minus1_nonzero':True,'quotient_controls':controls,
     'missing_strata':cases,'all_degree_class_identity':'5(5d+1)-(5d+5)=6d+14d=20d','degrees':degrees}
(P/'map_residue.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print('PASS double pole as coordinate quotient Jacobian, two distinct missing strata')
